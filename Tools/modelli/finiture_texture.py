#!/usr/bin/env python3
"""
Le tre grane degli interni (Tools/modelli/finiture.py): legno chiaro a venature, vernice data a rullo, tessuto a trama. Quasi bianche, ripetibili, 512 px: il colore
lo mette la tinta del materiale, così una texture sola serve a tutti i mobili e a tutte le pareti dipinte. Fatte di soli conti, niente foto.
Di ogni grana, e di quelle in RILIEVI, scrive anche il rilievo (<nome>_r.png): lo usano lo shader degli interni e luce_mappa.py.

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


RILIEVI = {"fin_legno": 1.6, "fin_vernice": 2.2, "fin_tessuto": 2.0, "tab_noce": 1.2, "cas_graniglia": 0.7, "uvs_gres": 1.4, "uvs_soffitto": 1.2, "bou_parquet": 1.0, "tab_conci": 1.6, "tab_intonaco": 1.6, "bar_cementine": 0.5, "bar_piastrelle": 1.0}


def rilievo(nome, forza):
    """Scuro = incavato. Non è una "normal map" di Unity: sono i tre numeri in chiaro, x y z da 0 a 1."""
    f = os.path.join(USCITA, nome + ".png")
    if not os.path.exists(f):
        return
    im = Image.open(f).convert("L")
    im = im.resize((max(512, im.width),) * 2, Image.BICUBIC) if im.width < 512 else im
    h = np.asarray(im, float) / 255 * forza * 6
    h = (h + np.roll(h, 1, 0) + np.roll(h, 1, 1) + np.roll(h, (1, 1), (0, 1))) / 4
    x, y = (np.roll(h, 1, 1) - np.roll(h, -1, 1)) / 2, (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2      # y verso l'alto dell'immagine
    l = np.sqrt(x * x + y * y + 1)
    Image.fromarray(np.clip(np.stack([x / l, y / l, 1 / l], -1) * 127.5 + 127.5, 0, 255).astype(np.uint8)).save(os.path.join(USCITA, nome + "_r.png"), optimize=True)


for n, k in RILIEVI.items():
    rilievo(n, k)
