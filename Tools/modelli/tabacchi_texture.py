#!/usr/bin/env python3
"""
I materiali del tabacchi (Tools/modelli/tabacchi.py): noce, intonaco, conci di pietra leccese, marmo. I fogli coi pacchetti, le riviste e
i cartelli sono quelli di negozio_texture.py. Legno e grana dell'intonaco: Poly Haven, CC0 (wood_cabinet_worn_long, plastered_wall).

    python3 Tools/modelli/tabacchi_texture.py       scrive Assets/Salento/Resources/Salento/Textures/props/tab_*.png (512 px, ripetibili)
"""
import os

import numpy as np
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento", "Textures", "props")
FOTO = os.path.join(QUI, "..", "ref_models", "polyhaven")
N = 512
Q = N // 4                                                             # un quarto di lato: l'altezza di un concio


def foto(nome):
    """La grana della foto: quanto ogni punto è più chiaro o più scuro della media (1 = uguale)."""
    a = np.asarray(Image.open(os.path.join(FOTO, nome, "diffuse.jpg")).convert("L").resize((N, N), Image.LANCZOS), float)
    return a / a.mean()


def morbido(seme, celle):
    """Macchie larghe che si ripetono senza giunture, fra -1 e 1."""
    g = np.random.default_rng(seme).random((celle, celle))
    t = np.asarray(Image.fromarray((np.tile(g, (3, 3)) * 255).astype(np.uint8)).resize((N * 3, N * 3), Image.BICUBIC), float)[N:2 * N, N:2 * N] / 127.5 - 1
    return t


def salva(nome, rgb):
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).quantize(256, dither=Image.Dither.NONE).convert("RGB").save(os.path.join(USCITA, nome + ".png"), optimize=True)


def tinta(colore, forza):
    return np.array(colore, float)[None, None] * forza[..., None]


grana = np.clip(foto("plastered_wall"), 0.8, 1.2)
legno = foto("wood_cabinet_worn_long")
salva("tab_noce", tinta((126, 76, 44), 0.62 + 0.38 * np.clip(legno, 0.3, 1.9)))
salva("tab_intonaco", tinta((238, 216, 168), 0.5 + 0.5 * grana + 0.022 * morbido(3, 5) + 0.012 * morbido(4, 17)))

# conci 50 x 25 cm: il lato = 1 m, quattro file sfalsate, ogni pietra col suo tono
yy, xx = np.mgrid[0:N, 0:N]
fila = yy // Q
x = (xx + (fila % 2) * Q) % N
toni = np.random.default_rng(8).uniform(0.96, 1.03, (4, 2))[fila, x // (2 * Q)]
bordo = np.minimum(np.minimum(x % (2 * Q), 2 * Q - 1 - x % (2 * Q)), np.minimum(yy % Q, Q - 1 - yy % Q))
pietra = tinta((232, 208, 160), toni * (0.45 + 0.55 * grana + 0.03 * morbido(6, 23)))
pietra[bordo < 2] *= 0.84
pietra[(bordo >= 2) & (bordo < 4)] *= 0.95
salva("tab_conci", pietra)

# marmo di Carrara: velature grigie larghe e poche vene sottili, che si perdono
vena = np.zeros((N, N))
for k, celle in enumerate((3, 5, 8)):
    v = np.clip(1 - np.abs(morbido(21 + k, celle) + 0.35 * morbido(31 + k, celle * 3)) * (5 + 4 * k), 0, 1)
    vena = np.maximum(vena, v ** 2 * np.clip(0.5 + 0.9 * morbido(41 + k, 4), 0, 1) * (0.9, 0.7, 0.5)[k])
salva("tab_marmo", tinta((236, 232, 224), 0.98 + 0.025 * morbido(13, 4) - 0.17 * vena))
