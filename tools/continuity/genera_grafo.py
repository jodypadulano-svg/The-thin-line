#!/usr/bin/env python3
"""The Thin Line: estrazione statica dei grafi da Ren'Py (Python 3.10+, stdlib).
Non esegue il gioco e non modifica i file .rpy. Uso: python genera_grafo.py --root .
"""
from __future__ import annotations
import argparse, json, re
from dataclasses import dataclass, field
from pathlib import Path

LABEL = re.compile(r'^label\s+([\w.]+)(?:\s*\(.*\))?\s*:\s*(?:#.*)?$')
DAY = re.compile(r'ep[12]_giorno(\d+)\.rpy$')
TRANSFER = re.compile(r'^(call|jump)\s+(.+)$')
EFFECT = re.compile(r'^\$\s*(?:corruption|confidence|suspicion|interest|interesse|segna|setattr|renpy\.jump|renpy\.call)\s*\(|^\$\s*(?:\w*(?:corruption|interest|confidence|suspicion)\w*)\s*[+\-*/]?=')
CHOICE = re.compile(r'^([\"\'])(?:\\.|(?!\1).)*\1\s*(?:\(.*\)\s*)?(?:if\s+.*?)?\s*:\s*$')

@dataclass
class Line:
    line: int
    text: str
    indent: int
    children: list[Line] = field(default_factory=list)

@dataclass
class Scene:
    name: str
    path: str
    line: int
    body: list[Line]


def tree(lines):
    root = Line(0, '', -1)
    stack = [root]
    for i, raw in lines:
        raw = raw.expandtabs(4)
        t = raw.strip()
        if not t or t.startswith('#'): continue
        ind = len(raw) - len(raw.lstrip())
        while len(stack) > 1 and stack[-1].indent >= ind: stack.pop()
        node = Line(i, t, ind)
        stack[-1].children.append(node)
        stack.append(node)
    return root.children


def read_scenes(root):
    scenes, warnings = {}, []
    for p in sorted((root/'game').rglob('*.rpy')):
        rel = p.relative_to(root).as_posix()
        if any(x in {'test','tests','tl','cache'} for x in p.relative_to(root).parts[:-1]): continue
        text = p.read_text(encoding='utf-8-sig').splitlines()
        current, body, global_label = None, [], ''
        def flush():
            if current:
                name, i = current
                if name in scenes: warnings.append(f'Label duplicata: {name} ({rel}:{i})')
                else: scenes[name] = Scene(name, rel, i, tree(body))
        for i, raw in enumerate(text, 1):
            t = raw.strip()
            if raw and not raw[0].isspace() and t and not t.startswith('#'):
                flush(); current, body = None, []
                m = LABEL.match(t)
                if m:
                    name = m[1]
                    if name.startswith('.'):
                        if not global_label: warnings.append(f'Label locale senza contesto: {rel}:{i}')
                        name = global_label + name
                    else: global_label = name
                    current = name, i
            elif current: body.append((i, raw))
        flush()
    return scenes, warnings


def target(text, scene):
    m = TRANSFER.match(text)
    if not m: return None
    op, arg = m.groups()
    if re.match(r'^(expression|screen)\b',arg): return op, None, arg
    n = re.match(r'([\w.]+)',arg)
    if not n: return op, None, arg
    name=n[1]
    if name.startswith('.'): name=scene.name.split('.')[0]+name
    return op, name, arg


def clean(t):
    return t.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;').replace('>','&gt;').replace('#','&#35;').replace('\\','&#92;').replace('|','&#124;').replace('\n',' ')

class Flow:
    def __init__(self, scene):
        self.scene=scene; self.nodes=[]; self.edges=[]; self.calls=[]; self.warnings=[]
        self.entry=self.node('label '+scene.name,scene.line,'start')
        self.end=self.node('Fine / ritorno',scene.line,'end')

    def node(self, text, line, kind='action'):
        n=f'n{len(self.nodes)}'; self.nodes.append(dict(id=n,text=text,line=line,kind=kind)); return n

    def link(self, incoming, dest):
        self.edges.extend(dict(source=n,target=dest,caption=c) for n,c in incoming)

    def chain(self, lines, incoming):
        i=0
        while i<len(lines):
            l=lines[i]; t=l.text; i+=1
            if not incoming:
                self.warnings.append(f'{self.scene.path}:{l.line}: istruzione dopo terminatore o ramo senza uscita')
            if t.startswith('if ') and t.endswith(':'):
                outs=[]; remaining=incoming; branches=[l]
                while i<len(lines) and (lines[i].text.startswith('elif ') or lines[i].text=='else:'):
                    branches.append(lines[i]); i+=1
                for b in branches:
                    if b.text=='else:':
                        outs+=self.chain(b.children,remaining); remaining=[]
                    else:
                        cond=self.node(b.text,b.line,'condition'); self.link(remaining,cond)
                        outs+=self.chain(b.children,[(cond,'Sì')]); remaining=[(cond,'No')]
                incoming=outs+remaining; continue
            if re.match(r'^menu(?:\s+\w+)?\s*:$',t):
                m=self.node('Scelta del giocatore',l.line,'menu'); self.link(incoming,m); outs=[]
                options=[c for c in l.children if CHOICE.match(c.text)]
                if not options:
                    self.warnings.append(f'{self.scene.path}:{l.line}: menu non riconosciuto'); incoming=[(m,'da verificare')]; continue
                for c in options:
                    opt=self.node(c.text[:-1],c.line,'choice'); self.link([(m,'')],opt)
                    outs+=self.chain(c.children,[(opt,'')])
                incoming=outs; continue
            if t.startswith('while ') and t.endswith(':'):
                m=self.node(t,l.line,'condition'); self.link(incoming,m)
                self.link(self.chain(l.children,[(m,'Sì')]),m); incoming=[(m,'No')]; continue
            tr=target(t,self.scene)
            if tr:
                op,dest,arg=tr; m=self.node(t,l.line, 'call' if dest else 'dynamic'); self.link(incoming,m)
                self.calls.append(dict(source=self.scene.name,target=dest,line=l.line,kind=op,expression=arg))
                incoming=[] if op=='jump' else [(m,'ritorno')]; continue
            if re.match(r'^return(?:\s|$)',t):
                m=self.node(t,l.line,'end'); self.link(incoming,m); self.link([(m,'')],self.end); incoming=[]; continue
            if EFFECT.search(t) or re.match(r'^\$\s*\w+\s*[+\-*/]?=',t):
                m=self.node(t,l.line,'effect'); self.link(incoming,m); incoming=[(m,'')]; continue
            if re.match(r'^(python(?:\s+\w+)*|for\s+.+|try|with\s+.+):$',t) or t in ('break','continue'):
                m=self.node(t+' [analisi manuale]',l.line,'dynamic'); self.link(incoming,m); incoming=[(m,'')]
                self.warnings.append(f'{self.scene.path}:{l.line}: blocco dinamico non interpretato: {t}'); continue
            if l.children and not t.startswith(('show ','scene ','hide ','camera ','transform ')):
                m=self.node(t+' [blocco non interpretato]',l.line,'dynamic'); self.link(incoming,m); incoming=[(m,'')]
                self.warnings.append(f'{self.scene.path}:{l.line}: blocco non interpretato: {t}')
        return incoming

    def run(self):
        self.link(self.chain(self.scene.body,[(self.entry,'')]),self.end)
        return dict(label=self.scene.name,file=self.scene.path,line=self.scene.line,nodes=self.nodes,edges=self.edges,calls=self.calls,warnings=self.warnings)


def diagram(flow):
    shapes={'condition':('{{','}}'),'menu':('{{','}}'),'start':('([','])'),'end':('([','])'),'dynamic':('[',']')}
    s=['```mermaid','flowchart TD']
    for n in flow['nodes']:
        a,b=shapes.get(n['kind'],('[',']')); s.append(f'    {n["id"]}{a}"{clean(n["text"])} · L{n["line"]}"{b}')
    for e in flow['edges']:
        s.append(f'    {e["source"]} -->'+(f'|"{clean(e["caption"])}"|' if e['caption'] else '')+f' {e["target"]}')
    s+=['    classDef dynamic stroke-dasharray: 5 5','    classDef effect stroke-width:2px']
    for k in ['dynamic','effect']:
        ns=[n['id'] for n in flow['nodes'] if n['kind']==k]
        if ns:s.append('    class '+','.join(ns)+' '+k)
    return '\n'.join(s+['```'])


def generate(root,out):
    scenes,warnings=read_scenes(root)
    if not scenes: raise SystemExit('Nessuna label trovata: indica la cartella principale del repository.')
    flows=[Flow(s).run() for s in scenes.values()]
    days={}
    shared=[]
    for f in flows:
        m=DAY.search(f['file'])
        if m: days.setdefault(int(m[1]),[]).append(f)
        else: shared.append(f)
        for c in f['calls']:
            if c['target'] and c['target'] not in scenes: warnings.append(f"{f['file']}:{c['line']}: destinazione non trovata: {c['target']}")
        warnings.extend(f['warnings'])
    out.mkdir(parents=True,exist_ok=True)
    (out/'grafo.json').write_text(json.dumps(dict(days=sorted(days),flows=flows,warnings=warnings),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    index=['# The Thin Line — Grafo automatico','',f'{len(days)} giornate nei file; {len(flows)} label (incluse quelle condivise).','', 'Analisi statica: le condizioni sono trascritte, non risolte. I salti dinamici, le schermate e il Python arbitrario richiedono analisi ulteriore. Le chiamate sono nodi con ritorno presunto; consultare le label di destinazione. Il grafo non dimostra la raggiungibilità e non calcola ancora il massimo delle statistiche.','', '## Giornate']
    def write_group(filename,title,items):
        md=[f'# {title}','', 'Grafi per label. Ogni numero L indica la riga nel sorgente.']
        for f in items:
            md+=['',f"## `{f['label']}`",f"`{f['file']}:{f['line']}`",'',diagram(f)]
        (out/filename).write_text('\n'.join(md)+'\n',encoding='utf-8')
    for d,items in sorted(days.items()):
        fn=f'giorno-{d:02}.md'; write_group(fn,f'Giorno {d}',items);index.append(f'- [Giorno {d}](./{fn}) — {len(items)} label')
    if shared:
        groups={}
        index+=['','## Percorsi e motore condivisi']
        for f in shared: groups.setdefault(f['file'],[]).append(f)
        for p,items in sorted(groups.items()):
            fn='condiviso-'+p.replace('/','-').removesuffix('.rpy')+'.md';write_group(fn,p,items);index.append(f'- [{p}](./{fn}) — {len(items)} label')
    index+=['','## Dati e controlli','- [Grafo JSON](grafo.json)','- [Avvisi](avvisi.txt)']
    (out/'README.md').write_text('\n'.join(index)+'\n',encoding='utf-8')
    (out/'avvisi.txt').write_text('\n'.join(dict.fromkeys(warnings))+'\n',encoding='utf-8')
    print(f'{len(days)} giorni, {len(flows)} label, {len(set(warnings))} avvisi. Output: {out}')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path.cwd());p.add_argument('--output',type=Path,default=None);a=p.parse_args();generate(a.root.resolve(),(a.output or a.root/'docs'/'grafo_generato').resolve())
