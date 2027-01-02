#!/usr/bin/env python3
"""
Le tre grane degli interni (Tools/modelli/finiture.py): legno chiaro a venature, vernice data a rullo, tessuto a trama. Quasi bianche, ripetibili, 512 px: il colore
lo mette la tinta del materiale, così una texture sola serve a tutti i mobili e a tutte le pareti dipinte. Fatte di soli conti, niente foto.

    python3 Tools/modelli/finiture_texture.py     scrive Assets/Salento/Resources/Salento/Textures/props/fin_*.png
"""
import os

import numpy as np
from PIL import Image

QUI = os.path.dirname(os.path.abspath(__file__))
USCITA = os.path.join(QUI, "..", "..", "Assets", "Salento", "Resources", "Salento", "Textures", "props")
N = 512


def rumore(seme, cx, cy):
    """Macchie morbide che si ripetono senza giunture, fra -1 e 1: cx per cy per lato."""
    g = np.random.default_rng(seme).random((cy, cx))
    t = np.asarray(Image.fromarray((np.tile(g, (3, 3)) * 255).astype(np.uint8)).resize((N * 3, N * 3), Image.BICUBIC), float)[N:2 * N, N:2 * N]
    return t / 127.5 - 1


def salva(nome, t, tono):
    rgb = np.clip(t, 0, 1)[..., None] * 255 * np.array(tono)[None, None] ** (1.6 * (1 - np.clip(t, 0, 1))[..., None])
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(os.path.join(USCITA, nome + ".png"), optimize=True)


yy, xx = np.mgrid[0:N, 0:N] / N
# legno: fibre verticali (la lunghezza del pezzo), anelli che ondeggiano, qualche fiammatura, pori scuri corti
onda = 0.010 * rumore(1, 2, 1) + 0.0035 * rumore(2, 6, 3)
anelli = 0.5 + 0.5 * np.sin(2 * np.pi * (13 * xx + 66 * onda))
fibre = 0.6 * rumore(3, 170, 4) + 0.4 * rumore(4, 85, 3)
pori = np.clip(rumore(5, 200, 22) - 0.45, 0, 1) * 1.6
t = 0.945 - 0.055 * anelli ** 3 * (0.6 + 0.4 * rumore(7, 9, 1)) - 0.04 * fibre - 0.09 * pori + 0.02 * rumore(6, 4, 2)
salva("fin_legno", t, (1.0, 0.86, 0.68))
# vernice: buccia fine, passate di rullo larghe appena diverse, qualche segno
buccia = 0.5 * rumore(11, 190, 190) + 0.5 * rumore(12, 96, 96)
passate = rumore(13, 9, 2)
segni = np.clip(rumore(14, 60, 14) * rumore(15, 9, 7) - 0.42, 0, 1)
t = 0.932 + 0.024 * buccia + 0.016 * passate + 0.014 * rumore(16, 3, 3) - 0.16 * segni
salva("fin_vernice", t, (1.0, 0.97, 0.92))
# tessuto: trama e ordito, 96 fili per lato, ognuno un po' diverso dal vicino, e la mano del tempo
F = 96
caso = np.random.default_rng(21)
fx, fy = (xx * F) % 1, (yy * F) % 1
ix, iy = (xx * F).astype(int), (yy * F).astype(int)
sopra = (ix + iy) % 2 == 0
filo = np.where(sopra, np.sin(np.pi * fx) * (0.75 + 0.25 * np.sin(np.pi * fy)), np.sin(np.pi * fy) * (0.75 + 0.25 * np.sin(np.pi * fx)))
tono = np.where(sopra, caso.uniform(-1, 1, F)[ix], caso.uniform(-1, 1, F)[iy])
t = 0.86 + 0.13 * filo + 0.018 * tono + 0.014 * rumore(22, 5, 5)
salva("fin_tessuto", t, (1.0, 0.95, 0.9))
for n in ("fin_legno", "fin_vernice", "fin_tessuto"):
    a = np.asarray(Image.open(os.path.join(USCITA, n + ".png")), float)
    print(n, "media", np.round(a.mean((0, 1)) / 255, 3))
