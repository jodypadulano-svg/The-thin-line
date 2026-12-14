"""Disegna la pagina di taccuino del menu principale (game/gui/taccuino.png)
e la freccetta rossa a matita della voce in hover (game/gui/taccuino_freccia.png).

Niente immagini generate: carta avorio, righe azzurre, margine rosso, spirale e
ombra sono disegnati qui, a 3x e poi ridotti. Le misure (righe, margine) sono
le stesse usate in game/screens.rpy: se cambiano qui, vanno cambiate là.

Uso, dalla cartella del gioco:  python tools/interfaccia/taccuino.py
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

S = 3  # supercampionamento

## Misure della pagina (in pixel a 1920x1080), da tenere allineate con screens.rpy.
PAGINA_W, PAGINA_H = 440, 520
BORDO = 40              # spazio attorno alla pagina per ombra e spirale
PRIMA_RIGA = 132        # y della prima riga dall'alto della pagina
PASSO = 60              # distanza fra le righe
MARGINE_X = 74          # linea rossa verticale

CARTA = (251, 245, 230)
RIGA = (150, 186, 214, 150)
MARGINE = (204, 70, 88, 150)
FILO = (70, 66, 78)
FORO = (60, 52, 50)

GIOCO = Path(__file__).resolve().parents[2] / "game" / "gui"


def pagina():
    W, H = (PAGINA_W + 2 * BORDO) * S, (PAGINA_H + 2 * BORDO) * S
    x0, y0 = BORDO * S, BORDO * S
    x1, y1 = x0 + PAGINA_W * S, y0 + PAGINA_H * S

    ## Ombra morbida, spostata in basso a destra.
    ombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ombra).rectangle((x0 + 8 * S, y0 + 12 * S, x1 + 8 * S, y1 + 12 * S), fill=(30, 15, 40, 110))
    ombra = ombra.filter(ImageFilter.GaussianBlur(14 * S))

    ## Carta con una grana leggera e i bordi appena più caldi.
    carta = Image.new("RGBA", (PAGINA_W, PAGINA_H), CARTA + (255,))
    rnd = random.Random(14)
    px = carta.load()
    for y in range(PAGINA_H):
        for x in range(PAGINA_W):
            g = rnd.randint(-5, 4)
            d = min(x, y, PAGINA_W - 1 - x, PAGINA_H - 1 - y)
            v = max(0, 18 - d) * 0.6  # bordo leggermente ingiallito
            r, gg, b, a = px[x, y]
            px[x, y] = (int(r + g - v * 0.3), int(gg + g - v * 0.6), int(b + g - v * 1.2), 255)
    carta = carta.resize((PAGINA_W * S, PAGINA_H * S), Image.BICUBIC)

    img = Image.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 0)), ombra)
    img.alpha_composite(carta, (x0, y0))

    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)

    ## Righe orizzontali e margine rosso.
    y = PRIMA_RIGA
    while y < PAGINA_H - 30:
        d.line((x0, y0 + y * S, x1, y0 + y * S), fill=RIGA, width=2 * S // 2 + 1)
        y += PASSO
    d.line((x0 + MARGINE_X * S, y0, x0 + MARGINE_X * S, y1), fill=MARGINE, width=S + 1)
    img = Image.alpha_composite(img, over)

    ## Spirale: fori nella carta e anelli di filo che escono dal bordo alto.
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    n = 11
    passo = (PAGINA_W - 60) / (n - 1)
    for i in range(n):
        cx = x0 + (30 + i * passo) * S
        cy = y0 + 22 * S
        r = 6 * S
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=FORO + (255,))
        ## anello: ellisse stretta che passa nel foro e scavalca il bordo alto
        box = (cx - 7 * S, cy - 34 * S, cx + 7 * S, cy + 1 * S)
        d.arc(box, 115, 425, fill=FILO + (255,), width=4 * S)
        d.arc((box[0] + 2 * S, box[1] + 2 * S, box[2] - 2 * S, box[3] - 2 * S), 200, 300, fill=(205, 203, 215, 255), width=S)
    img = Image.alpha_composite(img, over)

    img = img.resize((W // S, H // S), Image.LANCZOS)
    img.save(GIOCO / "taccuino.png", optimize=True)
    print("taccuino.png", img.size)


def freccia():
    """Freccetta rossa a matita, un po' storta, per la voce in hover."""
    W, H = 40, 28
    img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rosso = (179, 36, 63, 235)
    pts = [(3, 15), (12, 14.2), (22, 14.6), (31, 13.8)]
    d.line([(x * S, y * S) for x, y in pts], fill=rosso, width=3 * S, joint="curve")
    d.line([(22 * S, 6 * S), (32 * S, 13.8 * S), (23 * S, 22 * S)], fill=rosso, width=3 * S, joint="curve")
    img = img.resize((W, H), Image.LANCZOS)
    img.save(GIOCO / "taccuino_freccia.png", optimize=True)
    print("taccuino_freccia.png", img.size)


if __name__ == "__main__":
    pagina()
    freccia()
