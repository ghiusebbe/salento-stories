"""
Occlusione ambientale finta sulle texture delle facciate (29/12/2026): una sfumatura scura
 - in basso sul piano terra (muro che tocca il marciapiede),
 - sotto ogni cornice dei piani alti.
Si disegna una volta nella texture: in gioco non costa niente. Il canale alfa (dove possono comparire le crepe) non si tocca.

Sicura da rilanciare: ogni PNG già trattato porta il segno "ao" nei metadati e viene saltato.
genera_texture_citta.py rifà le facciate da zero: dopo, rilanciare questo script.

    python3 Tools/ao_facciate.py            # tratta tutte le facciate
    python3 Tools/ao_facciate.py --prova    # dice quante tratterebbe, senza scrivere
Intensità: costanti qui sotto (0 = niente effetto).
"""
import glob
import os
import sys

import numpy as np
from PIL import Image
from PIL.PngImagePlugin import PngInfo

TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento", "Textures")
BASE = 0.42      # forza in basso sul piano terra
PIANO = 0.30     # forza sotto ogni cornice dei piani alti
FONDO = 0.12     # leggero scurimento in fondo all'ultimo piano, verso il piano terra


def ao(a, piani):
    h = a.shape[0]
    y = np.linspace(0, 1, h)[:, None]
    m = np.ones((h, 1))
    if piani == 1:
        m *= 1 - BASE * np.clip((y - 0.60) / 0.40, 0, 1) ** 1.3
    else:
        for k in range(1, piani):
            t = (y - k / piani) * piani
            sotto = np.clip(1 - t / 0.30, 0, 1)
            m *= 1 - PIANO * np.where(t >= 0, sotto ** 1.6, 0)
        t = (y - (piani - 1) / piani) * piani
        m *= 1 - FONDO * np.where(t > 0.7, np.clip((t - 0.7) / 0.3, 0, 1) ** 1.5, 0)
    a[..., :3] *= m[..., None]
    return a


def main():
    prova = "--prova" in sys.argv
    fatte = saltate = 0
    for f in sorted(glob.glob(os.path.join(TEX, "facciata_*.png"))):
        nome = os.path.basename(f)
        if nome.endswith("_n.png"):
            continue                       # mappe di rilievo
        im = Image.open(f)
        if "ao" in im.info:
            saltate += 1
            continue
        piani = 1 if nome.startswith("facciata_pt_") else 4
        fatte += 1
        if prova:
            continue
        a = np.asarray(im.convert("RGBA")).astype(float)
        out = Image.fromarray(ao(a, piani).clip(0, 255).astype("uint8"), "RGBA")
        info = PngInfo()
        info.add_text("ao", "1")
        out.save(f, pnginfo=info, optimize=True)
    print(("Tratterebbe" if prova else "Trattate"), fatte, "facciate;", saltate, "già fatte")


if __name__ == "__main__":
    main()
