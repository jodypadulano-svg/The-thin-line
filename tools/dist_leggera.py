"""Dist leggera: copia il gioco in dist/_staging, comprime solo la copia e costruisce i pacchetti.

Sul PC di Jody il gioco resta in alta qualità (WebP lossless/originali, MP3 originali).
Nella copia per la dist (Jody 07/12/2026):
  - CG e immagini .webp  -> WebP lossy qualità 82 (stesso nome; si tiene l'originale se più leggero)
  - audio .mp3/.wav      -> OGG Vorbis q4 (~128 kbps), stesso nome senza estensione:
                            _file_audio() cerca prima .ogg, quindi il codice non cambia
Gli script della copia vengono limitati agli Episodi 1 e 2 e ricompilati prima della distribuzione.

Uso, dalla cartella del gioco:
    python tools/dist_leggera.py                 copia, comprime e costruisce win, linux, mac
    python tools/dist_leggera.py --solo-copia    prepara solo dist/_staging (per provarla con i test)
    python tools/dist_leggera.py --verifica      controlla solo i pacchetti già costruiti
Dopo la costruzione controlla che nei pacchetti non ci siano contenuti esclusi; esce con 1 se ne trova.
"""
import os, re, shutil, subprocess, sys, tarfile, zipfile
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGING = os.path.realpath(os.path.join(RADICE, "dist", "_staging", "the-thin-line"))
RENPY_SDK = os.environ.get("RENPY_SDK", r"C:\Users\Jody\RenPy\renpy-8.5.3-sdk")
QUALITA_WEBP = 82
QUALITA_OGG = "4"
SALTA = ("saves", "cache", "corrette")
## La 0.2.1 contiene soltanto gli Episodi 1 e 2. Gli asset del 24 che erano stati
## archiviati sotto ep3 vengono copiati nella cartella ep2 della sola distribuzione.
ESCLUDI_CARTELLE = ("game/episodio3", "game/images/cg/ep3", "game/images/video/ep3", "game/test")
ESCLUDI_FILE = (
    "game/episodio2/ep2_teaser.rpy", "game/episodio2/ep2_teaser.rpyc",
    "game/percorsi/secondi_appuntamenti.rpy", "game/percorsi/secondi_appuntamenti.rpyc",
    "game/percorsi/howard_abito.rpy", "game/percorsi/howard_abito.rpyc",
    "game/percorsi/howard_pigiama.rpy", "game/percorsi/howard_pigiama.rpyc",
    "game/core/debug.rpy", "game/core/debug.rpyc",
    "game/audio/musica/disturbing_perfection.ogg", "game/audio/musica/valzer_ballo.ogg",
    *("game/images/cg/ep2/" + nome for nome in (
        "teaser_simon.webp", "teaser_pranzo_famiglie.webp", "teaser_josh.webp",
        "teaser_jacob.webp", "teaser_howard.webp", "teaser_editore.webp", "teaser_barbara.webp")),
)
CG_EP2_DA_SPOSTARE = {
    "d31_orecchino.webp": "d24_simon_orecchino.webp",
    "d31_howard_spia.webp": "d24_simon_howard_spia.webp",
    "d31_tardi_josh.webp": "d24_simon_tardi_josh.webp",
    "d33_j4_chiuso_cappotto.webp": "jacob1_01b_locale_chiuso.webp",
}
TRONCA_DA = {
    "game/percorsi/jacob_incontri.rpy": "label jacob_incontro_2:",
    "game/percorsi/inchiesta_caselle.rpy": "label inchiesta_helga:",
    "game/percorsi/palestra_sessioni.rpy": "label palestra_lat_machine:",
    "game/percorsi/barbara_convocazioni.rpy": "default barbara_visita_spontanea = False",
}


def percorso_staging(relativo):
    p = os.path.realpath(os.path.join(STAGING, relativo.replace("/", os.sep)))
    if os.path.commonpath((STAGING, p)) != STAGING:
        raise ValueError("Percorso fuori dallo staging: " + relativo)
    return p


def sostituisci(relativo, vecchio, nuovo):
    p = percorso_staging(relativo)
    with open(p, encoding="utf-8") as f:
        testo = f.read()
    if testo.count(vecchio) != 1:
        raise RuntimeError("Atteso un solo blocco in %s: %s" % (relativo, vecchio[:70]))
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(testo.replace(vecchio, nuovo))


def tronca(relativo, inizio):
    p = percorso_staging(relativo)
    with open(p, encoding="utf-8") as f:
        testo = f.read()
    if testo.count(inizio) != 1:
        raise RuntimeError("Punto di taglio non univoco in " + relativo)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(testo.split(inizio, 1)[0].rstrip() + "\n")


def rimuovi_intervallo(testo, inizio, fine, relativo):
    if testo.count(inizio) != 1 or testo.count(fine) != 1:
        raise RuntimeError("Sezione futura non univoca in " + relativo)
    a, b = testo.index(inizio), testo.index(fine)
    if b <= a:
        raise RuntimeError("Sezione futura invertita in " + relativo)
    return testo[:a] + testo[b:]


def limita_a_ep2():
    ## I quadri usati davvero nell'Episodio 2 non devono dipendere da ep3.
    for origine, nuovo in CG_EP2_DA_SPOSTARE.items():
        shutil.copy2(os.path.join(RADICE, "game", "images", "cg", "ep3", origine),
                     percorso_staging("game/images/cg/ep2/" + nuovo))
        sorgente = ("game/percorsi/jacob_incontri.rpy" if origine.startswith("d33_")
                    else "game/episodio2/ep2_giorno24.rpy")
        sostituisci(sorgente, "images/cg/ep3/" + origine,
                   "images/cg/ep2/" + nuovo)

    for file, inizio in TRONCA_DA.items():
        tronca(file, inizio)

    inchiesta = "game/percorsi/inchiesta_caselle.rpy"
    p = percorso_staging(inchiesta)
    with open(os.path.join(RADICE, *inchiesta.split("/")), encoding="utf-8") as f:
        sorgente = f.read()
    inizio_ep2 = "## --- Il fotografo e l'auto"
    fine_ep2 = "## --- L'enoteca"
    if sorgente.count(inizio_ep2) != 1 or sorgente.count(fine_ep2) != 1:
        raise RuntimeError("Scene investigative dell'Episodio 2 non univoche")
    with open(p, "a", encoding="utf-8", newline="\n") as f:
        f.write("\n" + sorgente[sorgente.index(inizio_ep2):sorgente.index(fine_ep2)])
    with open(p, encoding="utf-8") as f:
        testo = f.read()
    testo = rimuovi_intervallo(testo,
        '        if store.giorno >= 29 and not fatto("inchiesta_hotel_gaston"):',
        '        return None', inchiesta)
    testo = rimuovi_intervallo(testo,
        '        if (store.giorno >= 29 and store.inchiesta_secondarie_offerte is not None',
        '        return parziali, infruttuose', inchiesta)
    testo = rimuovi_intervallo(testo,
        '        if len(offerte) < 2 and "inchiesta_taxi" in infruttuose',
        '        # Prima di riempire il secondo posto', inchiesta)
    testo = rimuovi_intervallo(testo,
        '        "Meet the woman Dawn knows." if "inchiesta_helga" in _inchiesta_azioni:',
        '    $ confidence(1, "Sara followed a lead on her own.")', inchiesta)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(testo)

    sostituisci("game/percorsi/howard_faccende.rpy",
               '        ## Nell\'Episodio 2 al massimo la divisa sexy (Jody 06/12): seminuda e nuda dall\'Episodio 3.\n'
               '        if store.episodio <= 2:\n'
               '            return "sexy" if corruzione >= 100 else "classica"\n'
               '        if corruzione > 300:\n'
               '            return "nuda"\n'
               '        if corruzione >= 200:\n'
               '            return "seminuda"\n'
               '        if corruzione >= 100:\n'
               '            return "sexy"\n'
               '        return "classica"',
               '        return "sexy" if corruzione >= 100 else "classica"')

    flusso = "game/episodio2/ep2_flusso.rpy"
    p = percorso_staging(flusso)
    with open(p, encoding="utf-8") as f:
        testo = f.read()
    separatore = "## Fine dell'Episodio 2"
    if testo.count(separatore) != 1 or testo.count("    call ep2_teaser\n") != 1:
        raise RuntimeError("Struttura inattesa in " + flusso)
    testo = testo.split(separatore, 1)[0].replace("    call ep2_teaser\n", "")
    testo += ('label ep2_fine:\n'
              '    $ musica(None, dissolvenza=0)\n'
              '    $ luogo_corrente = ""\n'
              '    scene bg nero with fade\n'
              '    n "{size=+20}End of Episode 2{/size}"\n'
              '    n "Thank you for playing."\n'
              '    return\n')
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(testo)

    sostituisci("game/episodio2/ep2_giorno18.rpy",
               '"images/cg/ep3/d32_howard_tazze.webp" if giorno >= 32 else "images/cg/ep1/d11_08_tazze_nuove.webp"',
               '"images/cg/ep1/d11_08_tazze_nuove.webp"')
    sostituisci("game/episodio2/ep2_giorno26.rpy",
               '"images/cg/ep3/d32_howard_tende.webp" if giorno >= 32 else "images/cg/ep2/d26_c2_tende.webp"',
               '"images/cg/ep2/d26_c2_tende.webp"')
    sostituisci("game/episodio2/ep2_giorno26.rpy",
               '## Richiamata anche dal giorno 30 (ep3_d30_da_howard): le righe legate al venerdì dipendono da giorno.\n',
               '')
    sostituisci("game/episodio2/ep2_giorno24.rpy",
               '            if giorno == 24:\n                $ segna("ep2_d24_tardi")\n            elif giorno == 33:\n                $ segna("ep3_d33_tardi")\n            else:\n                $ segna("ep3_d31_tardi")',
               '            $ segna("ep2_d24_tardi")')
    sostituisci("game/percorsi/argomenti_simon.rpy",
               "ep2_d24_appuntamento != 'simon' and fatto('ep3_d31_primo') != 'simon'",
               "ep2_d24_appuntamento != 'simon'")
    sostituisci("game/core/diario.rpy",
               'if getattr(store, "sara_stagista", False) and not store.fatti.get("ep3_d30_contratto_firmato") and not store.fatti.get("ep3_d33_contratto_firmato"):',
               'if getattr(store, "sara_stagista", False):')

    telefono = "game/core/telefono.rpy"
    p = percorso_staging(telefono)
    with open(p, encoding="utf-8") as f:
        testo = f.read()
    testo = rimuovi_intervallo(testo, "    D30_ORA_INVITO =", "    def d24_archivia_esclamativi():", telefono)
    testo = rimuovi_intervallo(testo, "    def _aggiorna_storico_d30():", "    ## --- Messaggi a schermo", telefono)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(testo)


def versione():
    for riga in open(os.path.join(RADICE, "game", "options.rpy"), encoding="utf-8"):
        if riga.startswith("define config.version"):
            return riga.split('"')[1]
    raise SystemExit("config.version non trovata")


def copia():
    base = os.path.realpath(os.path.join(RADICE, "dist", "_staging"))
    if os.path.commonpath((base, STAGING)) != base or STAGING == base:
        raise RuntimeError("Staging fuori dalla cartella prevista")
    if os.path.exists(STAGING):
        shutil.rmtree(STAGING)
    ignora = shutil.ignore_patterns(*SALTA)
    shutil.copytree(os.path.join(RADICE, "game"), os.path.join(STAGING, "game"), ignore=ignora)
    tolti = 0
    for c in ESCLUDI_CARTELLE:
        p = percorso_staging(c)
        if os.path.isdir(p):
            tolti += sum(len(f) for _, _, f in os.walk(p))
            shutil.rmtree(p)
    for c in ESCLUDI_FILE:
        p = percorso_staging(c)
        if os.path.isfile(p):
            os.remove(p)
            tolti += 1
    limita_a_ep2()
    ## Tutti i compilati devono essere rigenerati dalle fonti sanitizzate.
    for cartella, _, files in os.walk(os.path.join(STAGING, "game")):
        for f in files:
            if f.endswith(".rpyc"):
                os.remove(os.path.join(cartella, f))
    for cartella, _, files in os.walk(os.path.join(STAGING, "game")):
        for f in files:
            if f.endswith(".rpy"):
                p = os.path.join(cartella, f)
                testo = open(p, encoding="utf-8").read().lower()
                if "ep3" in testo or "episodio 3" in testo:
                    raise RuntimeError("Riferimento all'Episodio 3 nello staging: " + p)
    print("esclusi %d file dell'Episodio 3; ricollocati %d quadri usati nell'Episodio 2" % (tolti, len(CG_EP2_DA_SPOSTARE)))


def comprimi_webp(p):
    prima = os.path.getsize(p)
    im = Image.open(p)
    im.load()
    tmp = p + ".tmp"
    im.save(tmp, "WEBP", quality=QUALITA_WEBP, method=6)
    if os.path.getsize(tmp) < prima:
        os.replace(tmp, p)
    else:
        os.remove(tmp)
    return prima, os.path.getsize(p)


def comprimi_audio(p):
    prima = os.path.getsize(p)
    ogg = os.path.splitext(p)[0] + ".ogg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-c:a", "libvorbis", "-q:a", QUALITA_OGG, ogg], check=True)
    os.remove(p)
    return prima, os.path.getsize(ogg)


def comprimi():
    game = os.path.join(STAGING, "game")
    immagini, audio = [], []
    for cartella, _, files in os.walk(game):
        for f in files:
            p = os.path.join(cartella, f)
            if f.lower().endswith(".webp") and os.sep + "images" + os.sep in p:
                immagini.append(p)
            elif f.lower().endswith((".mp3", ".wav")) and os.sep + "audio" + os.sep in p:
                ogg = os.path.splitext(p)[0] + ".ogg"
                if os.path.exists(ogg):
                    raise SystemExit("Esistono sia %s sia il .ogg: quale va usato?" % p)
                audio.append(p)
    with ProcessPoolExecutor() as ex:
        ri = list(ex.map(comprimi_webp, immagini, chunksize=8))
        ra = list(ex.map(comprimi_audio, audio))
    for nome, r in (("immagini", ri), ("audio", ra)):
        print("%-8s %4d file: %5.0f MB -> %5.0f MB" % (nome, len(r), sum(a for a, _ in r) / 1e6, sum(b for _, b in r) / 1e6))


def costruisci():
    dest = os.path.join(RADICE, "dist", versione())
    os.makedirs(dest, exist_ok=True)
    renpy = os.path.join(RENPY_SDK, "renpy.exe")
    lint_log = os.path.join(RADICE, "dist", "_staging", "lint-0.2.1.txt")
    with open(lint_log, "w", encoding="utf-8") as out:
        subprocess.run([renpy, STAGING, "lint"], check=True, stdout=out, stderr=subprocess.STDOUT)
    with open(lint_log, encoding="utf-8-sig") as f:
        lint = f.read()
    if "lint report" not in lint or re.search(r"(?m)^game/", lint):
        raise RuntimeError("Lint dello staging non superato: " + lint_log)
    cmd = [renpy, os.path.join(RENPY_SDK, "launcher"), "distribute", STAGING, "--destination", dest,
           "--package", "win", "--package", "linux", "--package", "mac"]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    for f in sorted(os.listdir(dest)):
        if f.startswith("TheThinLine"):
            print("%6.0f MB  %s" % (os.path.getsize(os.path.join(dest, f)) / 1e6, os.path.join(dest, f)))


def escluso(nome):
    """True se il percorso dentro un pacchetto appartiene ai contenuti non rilasciati."""
    nome = nome.replace("\\", "/")
    if any("/" + c + "/" in "/" + nome for c in ESCLUDI_CARTELLE):
        return True
    return any(nome.endswith("/" + c) for c in ESCLUDI_FILE)


def verifica():
    dest = os.path.join(RADICE, "dist", versione())
    pacchetti = [f for f in sorted(os.listdir(dest)) if f.startswith("TheThinLine")] if os.path.isdir(dest) else []
    if not pacchetti:
        raise SystemExit("Nessun pacchetto in %s" % dest)
    trovati = 0
    for f in pacchetti:
        p = os.path.join(dest, f)
        if f.endswith(".zip"):
            nomi = zipfile.ZipFile(p).namelist()
        else:
            with tarfile.open(p) as t:
                nomi = t.getnames()
        cattivi = [n for n in nomi if escluso(n)]
        trovati += len(cattivi)
        print("%-40s %s" % (f, "ok" if not cattivi else "CONTIENE %d file esclusi, es. %s" % (len(cattivi), cattivi[0])))
    if trovati:
        sys.exit(1)


if __name__ == "__main__":
    if "--verifica" in sys.argv:
        verifica()
        sys.exit(0)
    copia()
    comprimi()
    if "--solo-copia" not in sys.argv:
        costruisci()
        verifica()
