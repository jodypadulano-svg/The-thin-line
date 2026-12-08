"""Stato delle immagini di un giorno: quante sono fatte, quali mancano, dove scheda e codice non tornano.

Uso, dalla cartella del gioco:
    python tools/immagini/stato_giorno.py 28            riepilogo e percentuale
    python tools/immagini/stato_giorno.py 28 --breve    solo la riga della percentuale

Conta come fatta un'immagine che esiste su disco (game/images o riferimenti/), luoghi nuovi compresi;
i video sono contati a parte. Il totale viene dalla tabella della scheda d'inquadrature
(docs/prompt-immagini/inquadrature-giorno-NN.md); senza scheda, dalle CG citate nel codice.
I percorsi composti nel codice (con %s) non si controllano.
Segnala anche: righe ✅ senza file, file presenti ma non segnati ✅, CG citate nel codice che mancano.
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scheda as sk

sys.stdout.reconfigure(encoding="utf-8")

VIDEO = (".webm", ".mp4")


def cg_nel_codice(giorno):
    """Percorsi images/... citati nei .rpy (test esclusi) che appartengono al giorno: prefisso dNN_ o file del giorno."""
    prefisso = "d%02d_" % giorno
    trovati = {}
    game = os.path.join(sk.RADICE, "game")
    for cartella, sotto, files in os.walk(game):
        sotto[:] = [s for s in sotto if s not in ("test", "saves", "cache")]
        for f in files:
            if not f.endswith(".rpy"):
                continue
            p = os.path.join(cartella, f)
            del_giorno = ("giorno%02d" % giorno) in f
            for m in re.finditer(r'"(images/[^"]+\.(?:webp|png|jpg|jpeg|webm|mp4))"', open(p, encoding="utf-8").read()):
                img = m.group(1)
                if "%" in img or "{" in img:
                    continue  # percorso composto nel codice (es. d28_volto_%s): non si controlla qui
                if del_giorno or os.path.basename(img).startswith(prefisso):
                    trovati.setdefault(img, set()).add(os.path.relpath(p, sk.RADICE).replace("\\", "/"))
    return trovati


def percentuale(fatte, totale):
    return "%d/%d (%d%%)" % (fatte, totale, round(100 * fatte / totale) if totale else 100)


def main():
    argomenti = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not argomenti or not argomenti[0].isdigit():
        raise SystemExit(__doc__)
    giorno = int(argomenti[0])
    breve = "--breve" in sys.argv

    codice = cg_nel_codice(giorno)
    mancano_codice = sorted(i for i in codice if not os.path.exists(os.path.join(sk.RADICE, "game", i)))
    s = sk.leggi(giorno)

    if s and s["cg"]:
        file_scheda, segnati = [], set()
        for riga in s["cg"]:
            for f in riga["file"]:
                if f not in file_scheda:
                    file_scheda.append(f)
                if riga["fatto"]:
                    segnati.add(f)
        immagini = [f for f in file_scheda if not f.lower().endswith(VIDEO)]
        video = [f for f in file_scheda if f.lower().endswith(VIDEO)]
        presenti = {f for f in file_scheda if sk.trova(f)}
        origine = os.path.relpath(s["percorso"], sk.RADICE).replace("\\", "/")
    else:
        immagini = sorted(os.path.basename(i) for i in codice if not i.lower().endswith(VIDEO))
        video = sorted(os.path.basename(i) for i in codice if i.lower().endswith(VIDEO))
        presenti = {os.path.basename(i) for i in codice if i not in mancano_codice}
        segnati = None
        origine = "codice (nessuna scheda d'inquadrature con la tabella delle CG)"

    fatte = [f for f in immagini if f in presenti]
    print("Immagini del giorno %d: %s" % (giorno, percentuale(len(fatte), len(immagini))))
    if breve:
        return
    print("  totale da: %s" % origine)
    if video:
        print("  video: %s" % percentuale(sum(1 for v in video if v in presenti), len(video)))
    mancanti = [f for f in immagini + video if f not in presenti]
    if mancanti:
        print("  da fare (%d): %s" % (len(mancanti), ", ".join(mancanti)))
    if segnati is not None:
        senza_file = sorted(f for f in segnati if f not in presenti)
        non_segnati = sorted(f for f in presenti if f not in segnati)
        if senza_file:
            print("  segnate ✅ ma non trovate su disco: %s" % ", ".join(senza_file))
        if non_segnati:
            print("  su disco ma senza ✅ nella scheda: %s" % ", ".join(non_segnati))
        prefisso = "d%02d_" % giorno  # le CG riusate da altri giorni non contano
        fuori_scheda = sorted(os.path.basename(i) for i in codice
                              if os.path.basename(i).startswith(prefisso) and os.path.basename(i) not in set(immagini + video))
        if fuori_scheda:
            print("  nel codice ma non nella scheda (%d): %s" % (len(fuori_scheda), ", ".join(fuori_scheda)))
    if mancano_codice:
        print("  ATTENZIONE, citate nel codice ma assenti in game/:")
        for i in mancano_codice:
            print("    %s  (%s)" % (i, ", ".join(sorted(codice[i]))))
    else:
        print("  codice: tutte le %d immagini citate esistono" % len(codice))


if __name__ == "__main__":
    main()
