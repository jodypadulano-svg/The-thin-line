"""Dist leggera: copia il gioco in dist/_staging, comprime solo la copia e costruisce i pacchetti.

Sul PC di Jody il gioco resta in alta qualità (WebP lossless/originali, MP3 originali).
Nella copia per la dist (Jody 07/12/2026):
  - CG e immagini .webp  -> WebP lossy qualità 82 (stesso nome; si tiene l'originale se più leggero)
  - audio .mp3/.wav      -> OGG Vorbis q4 (~128 kbps), stesso nome senza estensione:
                            _file_audio() cerca prima .ogg, quindi il codice non cambia
I .rpy e i .rpyc si copiano identici: i nomi delle istruzioni non cambiano e i salvataggi restano validi.

Uso, dalla cartella del gioco:
    python tools/dist_leggera.py                 copia, comprime e costruisce win, linux, mac
    python tools/dist_leggera.py --solo-copia    prepara solo dist/_staging (per provarla con i test)
"""
import os, shutil, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGING = os.path.join(RADICE, "dist", "_staging", "the-thin-line")
RENPY_SDK = os.environ.get("RENPY_SDK", r"C:\Users\Jody\RenPy\renpy-8.5.3-sdk")
QUALITA_WEBP = 82
QUALITA_OGG = "4"
SALTA = ("saves", "cache", "corrette")


def versione():
    for riga in open(os.path.join(RADICE, "game", "options.rpy"), encoding="utf-8"):
        if riga.startswith("define config.version"):
            return riga.split('"')[1]
    raise SystemExit("config.version non trovata")


def copia():
    if os.path.exists(STAGING):
        shutil.rmtree(STAGING)
    ignora = shutil.ignore_patterns(*SALTA)
    shutil.copytree(os.path.join(RADICE, "game"), os.path.join(STAGING, "game"), ignore=ignora)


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
    cmd = [renpy, os.path.join(RENPY_SDK, "launcher"), "distribute", STAGING, "--destination", dest,
           "--package", "win", "--package", "linux", "--package", "mac"]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    for f in sorted(os.listdir(dest)):
        if f.startswith("TheThinLine"):
            print("%6.0f MB  %s" % (os.path.getsize(os.path.join(dest, f)) / 1e6, os.path.join(dest, f)))


if __name__ == "__main__":
    copia()
    comprimi()
    if "--solo-copia" not in sys.argv:
        costruisci()
