#!/usr/bin/env python3
"""Simulatore sperimentale delle scelte Ren'Py: nessun eval/exec del gioco."""
from __future__ import annotations
import argparse
import ast
import collections
import copy
import io
import json
import operator
import re
import tokenize
from pathlib import Path
from genera_grafo import read_scenes

ROUTES = ("daniel", "simon", "howard", "editore", "amica", "ex", "amico", "capa")
SCORES = {"corruption": "sara_corruption", "confidence": "sara_confidence",
          "suspicion": "josh_suspicion", "josh": "interest_josh"}
THRESHOLDS = dict(zip(("simon", "ex", "amico", "daniel", "amica", "editore", "howard", "capa"),
                      (15, 25, 35, 45, 55, 65, 75, 85)))
SPECIAL = {"segreto", "rifiuto_howard", "acceleratore"}
PRESENTATION = {"cg", "cg13", "quadro", "musica", "ambiente", "suono", "filmato"}
BIN = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod}
CMP = {ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt,
       ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge,
       ast.In: lambda a,b: a in b, ast.NotIn: lambda a,b: a not in b,
       ast.Is: operator.is_, ast.IsNot: operator.is_not}

class Unsupported(Exception):
    pass

def strip_comment(text):
    # Il carattere # dentro una stringa non e' un commento.
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT:
                return text[:tok.start[1]].rstrip()
    except (tokenize.TokenError, IndentationError):
        pass
    return text.rstrip()

def initial(root):
    s = {}
    for p in sorted((root/"game").rglob("*.rpy")):
        if any(x in {"test","tests","tl","cache"} for x in p.relative_to(root).parts[:-1]):
            continue
        for line in p.read_text(encoding="utf-8-sig").splitlines():
            m = re.match(r"^default\s+(\w+)\s*=\s*(.+)$", line)
            if m:
                try:
                    s[m[1]] = ast.literal_eval(strip_comment(m[2]))
                except (SyntaxError, ValueError):
                    pass
    for k,v in {"sara_corruption":0, "sara_confidence":20, "josh_suspicion":0,
                "interest_josh":80, "giorno":0, "episodio":1, "fatti":{},
                "segreti":{}, "segreti_trovati":[], "complesso_crocerossina":False,
                "nome_compagno":"Josh", "_return":None, "luogo_corrente":""}.items():
        s.setdefault(k,v)
    s["percorsi"] = {r:dict(interest=0,tappa=0,chiuso=False,incontrato=False,
                           sa_sara=[],sai_tu=[]) for r in ROUTES}
    return s

def canonical(value):
    # Distinguere tuple/liste, insiemi e chiavi di tipi diversi.
    if isinstance(value, dict):
        return ("dict", tuple(sorted(((canonical(k),canonical(v)) for k,v in value.items()),key=repr)))
    if isinstance(value, (list,tuple,set)):
        seq = tuple(canonical(v) for v in value)
        return (type(value).__name__, tuple(sorted(seq,key=repr)) if isinstance(value,set) else seq)
    return (type(value).__name__,value)

class Model:
    def __init__(self,s):
        self.s=s

    def score(self,k):
        if k in SCORES: return self.s[SCORES[k]]
        if k in ROUTES: return self.s["percorsi"][k]["interest"]
        raise Unsupported("statistica sconosciuta: "+str(k))

    def change(self,k,d):
        if k in ROUTES:
            p=self.s["percorsi"][k]
            if not p["chiuso"]: p["interest"]=max(0,min(100,p["interest"]+d))
        elif k in SCORES:
            key=SCORES[k]; v=max(0,self.s[key]+d)
            self.s[key]=v if k=="corruption" else min(100,v)
        else: raise Unsupported("statistica sconosciuta: "+str(k))

    def expr(self,src):
        return self.value(ast.parse(src,mode="eval").body)

    def value(self,n):
        s=self.s
        if isinstance(n,ast.Constant): return n.value
        if isinstance(n,ast.Name):
            if n.id not in s: raise Unsupported("variabile non inizializzata: "+n.id)
            return s[n.id]
        if isinstance(n,(ast.List,ast.Tuple,ast.Set)):
            vals=[self.value(x) for x in n.elts]
            return {ast.List:list,ast.Tuple:tuple,ast.Set:set}[type(n)](vals)
        if isinstance(n,ast.Dict):
            return {self.value(k):self.value(v) for k,v in zip(n.keys,n.values)}
        if isinstance(n,ast.Subscript): return self.value(n.value)[self.value(n.slice)]
        if isinstance(n,ast.Attribute):
            obj=self.value(n.value)
            if isinstance(obj,dict) and n.attr=="aperto" and "incontrato" in obj:
                return obj["incontrato"] and not obj["chiuso"]
            if isinstance(obj,dict) and n.attr in obj: return obj[n.attr]
        if isinstance(n,ast.UnaryOp):
            v=self.value(n.operand)
            if isinstance(n.op,ast.Not): return not v
            if isinstance(n.op,ast.USub): return -v
            if isinstance(n.op,ast.UAdd): return +v
        if isinstance(n,ast.BinOp) and type(n.op) in BIN:
            return BIN[type(n.op)](self.value(n.left),self.value(n.right))
        if isinstance(n,ast.BoolOp):
            for sub in n.values:
                v=self.value(sub)
                if isinstance(n.op,ast.And) and not v: return v
                if isinstance(n.op,ast.Or) and v: return v
            return v
        if isinstance(n,ast.Compare):
            a=self.value(n.left)
            for op,b in zip(n.ops,n.comparators):
                b=self.value(b)
                if type(op) not in CMP: raise Unsupported("comparatore")
                if not CMP[type(op)](a,b): return False
                a=b
            return True
        if isinstance(n,ast.IfExp): return self.value(n.body if self.value(n.test) else n.orelse)
        if isinstance(n,ast.Call) and isinstance(n.func,ast.Name):
            return self.call(n)
        raise Unsupported("espressione non supportata: "+ast.unparse(n))

    def call(self,n):
        name=n.func.id
        if name in PRESENTATION: return None
        a=[self.value(x) for x in n.args]
        if any(k.arg is None for k in n.keywords): raise Unsupported("kwargs dinamici")
        kw={k.arg:self.value(k.value) for k in n.keywords}
        s=self.s
        if name=="fatto": return s["fatti"].get(a[0],False)
        if name=="segna": s["fatti"][a[0]]=a[1] if len(a)>1 else kw.get("valore",True); return
        if name=="valore_interest": return self.score(a[0])
        if name=="percorso": return s["percorsi"][a[0]]
        if name=="gentile_con_josh": return self.score("josh")>=30
        if name=="oltre_soglia": return self.score("corruption")>=THRESHOLDS[a[0]]
        if name in ("corruption","confidence","suspicion"): self.change(name,a[0]); return
        if name=="interest": self.change(a[0],a[1]); return
        if name in ("incontra","chiudi","tappa","nota_sara","retroscena"):
            p=s["percorsi"][a[0]]
            if name=="incontra": p["incontrato"]=True
            elif name=="chiudi": p["chiuso"]=True
            elif name=="tappa" and not p["chiuso"]: p["tappa"]=max(p["tappa"],a[1])
            elif name in ("nota_sara","retroscena"):
                dest=p["sa_sara" if name=="nota_sara" else "sai_tu"]
                if a[1] not in dest: dest.append(a[1])
            return
        if name=="segreto":
            if a[0] not in s["segreti"]:
                s["segreti"][a[0]]=a[1]; self.change("suspicion",a[2] if len(a)>2 else kw.get("sospetto",3))
            return
        if name=="segreto_trovato":
            if a[0] not in s["segreti_trovati"]: s["segreti_trovati"].append(a[0])
            return
        if name=="vai": s["luogo_corrente"]=a[1]; return
        if name in ("len","min","max","abs","bool","int","str","sorted"):
            return {"len":len,"min":min,"max":max,"abs":abs,"bool":bool,"int":int,"str":str,"sorted":sorted}[name](*a,**kw)
        raise Unsupported("funzione non modellata: "+name)

    def assign(self,n,v):
        if isinstance(n,ast.Name): self.s[n.id]=v
        elif isinstance(n,ast.Subscript): self.value(n.value)[self.value(n.slice)]=v
        else: raise Unsupported("assegnazione non supportata: "+ast.unparse(n))

    def statement(self,text):
        body=ast.parse(text).body
        if len(body)!=1: raise Unsupported("istruzione multipla")
        n=body[0]
        if isinstance(n,ast.Expr): self.value(n.value)
        elif isinstance(n,ast.Assign) and len(n.targets)==1: self.assign(n.targets[0],self.value(n.value))
        elif isinstance(n,ast.AugAssign) and type(n.op) in BIN:
            self.assign(n.target,BIN[type(n.op)](self.value(n.target),self.value(n.value)))
        else: raise Unsupported("istruzione Python non modellata")

def option(text,model,allow_secrets):
    # Ren'Py: "frase" (requisito=valore) if condizione:
    t=strip_comment(text).removesuffix(":").strip()
    depth=0; predicate=None
    for token in tokenize.generate_tokens(io.StringIO(t).readline):
        if token.string in ("(","[","{"): depth+=1
        elif token.string in (")","]","}"): depth-=1
        elif token.string=="if" and token.type==tokenize.NAME and depth==0:
            predicate=t[token.end[1]:].strip(); t=t[:token.start[1]].strip(); break
    if predicate is not None and not model.expr(predicate): return False
    node=ast.parse(t,mode="eval").body
    if isinstance(node,ast.Constant) and isinstance(node.value,str): return True
    if not isinstance(node,ast.Call) or not isinstance(node.func,ast.Constant) or not isinstance(node.func.value,str) or node.args:
        raise Unsupported("sintassi opzione non modellata")
    for kw in node.keywords:
        k=kw.arg
        if k is None: raise Unsupported("requisiti dinamici")
        if k=="segreto" and not allow_secrets: return False
        if k=="rifiuto_howard" and model.value(kw.value) and model.s["complesso_crocerossina"]: return False
        if k in SPECIAL: continue
        v=model.value(kw.value)
        if k.endswith("_max"):
            if model.score(k[:-4])>v: return False
        elif model.score(k)<v: return False
    return True

class Program:
    def __init__(self,scenes):
        self.code=[]; self.entries={}
        for name,scene in scenes.items():
            end=self.add("unsupported","fine label senza return/jump esplicito",scene.path,scene.line)
            self.entries[name]=self.block(scene.body,end,scene.path)

    def add(self,kind,text,file,line,**kw):
        i=len(self.code); self.code.append(dict(kind=kind,text=text,file=file,line=line,**kw)); return i

    def block(self,lines,after,file):
        groups=[]
        for l in lines:
            t=strip_comment(l.text)
            if (t.startswith("elif ") or t=="else:") and groups and strip_comment(groups[-1][0].text).startswith("if "):
                groups[-1].append(l)
            else: groups.append([l])
        for g in reversed(groups):
            l=g[0]; t=strip_comment(l.text)
            if t.startswith("if ") and t.endswith(":"):
                fallback=after
                for b in reversed(g):
                    bt=strip_comment(b.text)
                    yes=self.block(b.children,after,file)
                    if bt=="else:": fallback=yes
                    else: fallback=self.add("if",bt.split(" ",1)[1][:-1],file,b.line,yes=yes,no=fallback)
                after=fallback
            elif re.fullmatch(r"menu(?:\s+\w+)?:",t):
                opts=[]; unknown=False
                for c in l.children:
                    ct=strip_comment(c.text)
                    if ct.startswith(('"',"'")) and ct.endswith(":"):
                        opts.append((ct,self.block(c.children,after,file),c.line))
                    elif c.children or ct.startswith(("set ","with ","$")):
                        unknown=True
                after=self.add("unsupported" if unknown or not opts else "menu",t,file,l.line,options=opts,next=after)
            elif t.startswith("while ") and t.endswith(":"):
                idx=self.add("if",t[6:-1],file,l.line,no=after)
                self.code[idx]["yes"]=self.block(l.children,idx,file); after=idx
            else:
                kind="step"
                if l.children: kind="unsupported"
                after=self.add(kind,t,file,l.line,next=after)
        return after

def explore(root,entry="ep1_inizio",until_day=25,allow_secrets=False,max_states=50000):
    scenes,parse_warnings=read_scenes(root)
    program=Program(scenes)
    if entry not in program.entries: raise ValueError("Label assente: "+entry)
    q=collections.deque([(program.entries[entry],(),initial(root),())])
    seen=set(); blockers=collections.Counter(); samples={}; best={}; completed=0; reached=set()
    def block(reason,node,trace):
        key=f'{node["file"]}:{node["line"]}: {reason}'
        blockers[key]+=1; samples.setdefault(key,list(trace))
    def finish(s,trace):
        nonlocal completed
        completed+=1
        m=Model(s)
        for k in (*SCORES,*ROUTES):
            v=m.score(k)
            if k not in best or v>best[k]["value"]:
                best[k]={"value":v,"choices":list(trace)}
    while q and len(seen)<max_states:
        pc,stack,s,trace=q.pop()
        state=(pc,stack,canonical(s))
        if state in seen: continue
        seen.add(state); reached.add(pc)
        n=program.code[pc]; t=n["text"]; kind=n["kind"]; m=Model(s)
        try:
            if kind=="unsupported": raise Unsupported(t)
            if kind=="if":
                q.append((n["yes"] if m.expr(t) else n["no"],stack,s,trace)); continue
            if kind=="menu":
                # Valutare tutte le opzioni; una sconosciuta e' un blocco, non un rifiuto.
                count=0
                for choice,dest,line in n["options"]:
                    try:
                        if option(choice,Model(copy.deepcopy(s)),allow_secrets):
                            count+=1
                            q.append((dest,stack,copy.deepcopy(s),trace+((n["file"],line,choice),)))
                    except (Unsupported,ValueError,TypeError,KeyError,IndexError,SyntaxError,tokenize.TokenError) as e:
                        block(str(e),dict(n,line=line),trace)
                if not count: block("nessuna opzione riconosciuta come disponibile",n,trace)
                continue
            if t.startswith("$"):
                m.statement(t[1:].strip())
            elif re.match(r"^return(?:\s|$)",t):
                s["_return"]=m.expr(t[6:].strip()) if t[6:].strip() else None
                if not stack: finish(s,trace); continue
                q.append((stack[-1],stack[:-1],s,trace)); continue
            elif t.startswith(("call ","jump ")):
                op,arg=t.split(" ",1)
                day=re.fullmatch(r"nuovo_giorno\((\d+),\s*.+\)",arg)
                if op=="call" and day:
                    d=int(day[1])
                    if d>until_day: finish(s,trace); continue
                    s["giorno"]=d; s["luogo_corrente"]=""; s["_return"]=None
                elif re.fullmatch(r"[\w.]+",arg) and arg in program.entries:
                    q.append((program.entries[arg],stack+(n["next"],) if op=="call" else stack,s,trace)); continue
                else: raise Unsupported("chiamata/salto dinamico o parametrico: "+arg)
            elif t=="pass" or re.match(r"^(scene|hide|pause|with|play|stop|voice|window)\b",t):
                pass
            elif t.startswith("show ") and not t.startswith("show screen "):
                pass
            elif re.match(r'^(?:\w+\s+)?["\']',t):
                pass
            else: raise Unsupported("istruzione Ren'Py non modellata: "+t)
            q.append((n["next"],stack,s,trace))
        except (Unsupported,ValueError,TypeError,KeyError,IndexError,SyntaxError,ZeroDivisionError,tokenize.TokenError) as e:
            block(str(e),n,trace)
    return dict(entry=entry,until_day=until_day,allow_secrets=allow_secrets,
                states=len(seen),pending=len(q),completed_states=completed,
                reached_instructions=len(reached),model_exhausted=not q,
                complete_for_model=not q and not blockers and not parse_warnings and completed>0,
                maxima_on_completed_states=best,blockers=dict(blockers),blocker_examples=samples,
                parser_warnings=parse_warnings,
                validation="Experimental subset; not a proof of full Ren'Py reachability.")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,default=Path.cwd()); p.add_argument("--entry",default="ep1_inizio")
    p.add_argument("--until-day",type=int,default=25); p.add_argument("--secrets",action="store_true")
    p.add_argument("--max-states",type=int,default=50000); p.add_argument("--output",type=Path)
    a=p.parse_args()
    report=explore(a.root.resolve(),a.entry,a.until_day,a.secrets,a.max_states)
    if a.output:
        a.output.parent.mkdir(parents=True,exist_ok=True)
        a.output.write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in {"blocker_examples","maxima_on_completed_states"}},ensure_ascii=False,indent=2))
    print("Massimi sui soli stati completati:",{k:v["value"] for k,v in report["maxima_on_completed_states"].items()})
    return 0 if report["complete_for_model"] else 2

if __name__=="__main__":
    raise SystemExit(main())
