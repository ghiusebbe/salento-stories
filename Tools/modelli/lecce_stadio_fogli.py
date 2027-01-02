#!/usr/bin/env python3
"""
I fogli disegnati dello stadio di Lecce (lecce_stadio): seggiolini, cartelloni a bordo campo, tabellone, insegne, tettoia.

    python3 Tools/modelli/lecce_stadio_fogli.py        (dopo: Modelli/lecce_stadio.py, che li mette sul modello)

Squadre e marchi sono quelli inventati del gioco (Tools/pubblicita.json, SalentoRadio.cs): mai quelli veri.
Scrive in Modelli/textures/lecce_sta_*.png.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Modelli", "textures"))
K = 4                                                  # si disegna quattro volte più grande e si rimpicciolisce
GIALLO, ROSSO, NERO, BIANCO = (238, 186, 44), (150, 26, 32), (22, 22, 24), (240, 238, 230)


def font(n, serif=False):
    return ImageFont.truetype("DejaVuSerif-Bold.ttf" if serif else "DejaVuSans-Bold.ttf", int(n))


def salva(im, nome, lato=None):
    if lato:
        im = im.resize(lato, Image.LANCZOS)
    im.convert("RGB").save(os.path.join(OUT, f"lecce_sta_{nome}.png"))


def scritta(d, riquadro, testo, colore, serif=False, pieno=0.86):
    x0, y0, x1, y1 = riquadro
    n = (y1 - y0) * pieno
    while True:
        f = font(n, serif)
        a, b, c, e = d.textbbox((0, 0), testo, font=f)
        if (c - a <= (x1 - x0) * 0.94 and e - b <= (y1 - y0) * pieno) or n < 8:
            break
        n *= 0.95
    d.text(((x0 + x1 - a - c) / 2, (y0 + y1 - b - e) / 2), testo, font=f, fill=colore)


def grana(im, forza, seme, macchie=0.0):
    rng = np.random.default_rng(seme)
    a = np.asarray(im.convert("RGB")).astype(float)
    h, w = a.shape[:2]
    g = 1 + rng.normal(0, forza, (h, w, 1))
    if macchie:
        m = Image.fromarray((rng.uniform(0, 1, (8, 8)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        g += (np.asarray(m).astype(float)[..., None] / 255 - 0.5) * macchie
    return Image.fromarray(np.clip(a * g, 0, 255).astype(np.uint8))


def seggiolini(nome, colore, seme):
    """due metri di fila, quattro posti. Dal basso: bordo davanti, seduta, schienale, retro (un quarto d'altezza ciascuno)."""
    rng = np.random.default_rng(seme)
    n = 256 * K
    im = Image.new("RGB", (n, n), (74, 70, 64))
    d = ImageDraw.Draw(im)
    c = np.array(colore, float)
    q = n // 4
    for i in range(4):
        t = c * rng.uniform(0.92, 1.06)
        x0, x1 = i * q + 0.045 * q, (i + 1) * q - 0.045 * q
        tinta = lambda k: tuple(int(v) for v in np.clip(t * k, 0, 255))
        y = lambda parte, v: n - (parte + v) * q                                   # parte 0 in basso
        d.rectangle([x0, y(0, 1), x1, y(0, 0.15)], fill=tinta(0.62))               # bordo davanti
        d.rectangle([x0, y(1, 1), x1, y(1, 0)], fill=tinta(0.90))                  # seduta, con la conca
        d.ellipse([x0 + 0.10 * q, y(1, 0.93), x1 - 0.10 * q, y(1, 0.10)], fill=tinta(0.80))
        d.ellipse([x0 + 0.20 * q, y(1, 0.80), x1 - 0.20 * q, y(1, 0.22)], fill=tinta(0.86))
        d.ellipse([(x0 + x1) / 2 - 0.03 * q, y(1, 0.54), (x0 + x1) / 2 + 0.03 * q, y(1, 0.46)], fill=tinta(0.35))
        for p, k in ((2, 1.0), (3, 0.72)):                                         # schienale e retro, con gli angoli tondi in alto
            d.rounded_rectangle([x0, y(p, 0.95), x1, y(p, 0)], radius=0.20 * q, fill=tinta(k))
            d.rounded_rectangle([x0 + 0.06 * q, y(p, 0.90), x1 - 0.06 * q, y(p, 0.72)], radius=0.10 * q, fill=tinta(k * 1.10))
        d.rectangle([x0, y(1, 1), x1, y(1, 0.97)], fill=tinta(0.55))
        d.rectangle([x0 + 0.38 * q, y(3, 0.55), x1 - 0.38 * q, y(3, 0)], fill=tinta(0.5))      # attacco dietro
    salva(grana(im.resize((256, 256), Image.LANCZOS), 0.025, seme, 0.10), nome)


CARTELLI = [("CAFFÈ QUINTA", (74, 36, 18), (255, 244, 220), True), ("FORZA LUPI!", (150, 26, 32), (255, 212, 0), False),
            ("BIRRA RUFFO", (15, 61, 122), BIANCO, False), ("RADIO NORMA", (200, 36, 28), BIANCO, False),
            ("OLIO SANTU ULIVU", (46, 94, 30), (255, 246, 213), True), ("TELERAMO  canale 12 e mezzo", (91, 42, 107), (255, 233, 168), False),
            ("PASTICCERIA DE PAOLIS", (38, 78, 64), (240, 226, 190), True), ("FERROVIE DEL SUD ESTREMO", (31, 78, 121), BIANCO, False)]


def cartelloni():
    """otto cartelli a bordo campo da 6 x 0,9 m, in due colonne."""
    w, h = 1024, 156
    im = Image.new("RGB", (2 * w * 2, 4 * h * 2), NERO)
    d = ImageDraw.Draw(im)
    for i, (t, fondo, col, serif) in enumerate(CARTELLI):
        x, y = (i % 2) * w * 2, (i // 2) * h * 2
        d.rectangle([x + 6, y + 6, x + 2 * w - 7, y + 2 * h - 7], fill=fondo)
        d.rectangle([x + 22, y + 22, x + 2 * w - 23, y + 2 * h - 23], outline=col, width=5)
        scritta(d, (x + 60, y + 30, x + 2 * w - 60, y + 2 * h - 30), t, col, serif, 0.62)
    salva(im, "cartelloni", (2048, 624))


def tabellone():
    """lo schermo in cima alla tribuna est: 12 x 7 m."""
    im = Image.new("RGB", (1024 * 2, 600 * 2), (16, 24, 44))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 2047, 190], fill=ROSSO)
    scritta(d, (40, 20, 2008, 170), "STADIO VIA DEL MARE", GIALLO, False, 0.72)
    for x, a, b, c1, c2 in ((60, "LUPI", "LECCE", GIALLO, ROSSO), (1348, "GRANATA", "NARDÒ", (122, 24, 44), BIANCO)):
        d.rounded_rectangle([x, 250, x + 640, 800], 40, fill=c1)
        scritta(d, (x + 30, 270, x + 610, 520), a, c2, False, 0.7)
        scritta(d, (x + 30, 540, x + 610, 780), b, c2, False, 0.6)
    scritta(d, (720, 330, 1328, 720), "0-0", BIANCO, False, 0.8)
    d.rectangle([60, 860, 1988, 1130], fill=(10, 14, 26))
    scritta(d, (80, 880, 1968, 1110), "12:30   FORZA LUPI!", (255, 190, 60), False, 0.66)
    a = np.asarray(im.resize((1024, 600), Image.LANCZOS)).astype(float)
    a[::4] *= 0.82                                                                  # le righe dello schermo a led
    salva(Image.fromarray(a.astype(np.uint8)), "tabellone")


def insegne():
    """quattro righe da 1024 x 128: nome dello stadio, settori, ingressi, striscione."""
    righe = [("STADIO VIA DEL MARE", ROSSO, GIALLO), ("CURVA NORD", GIALLO, ROSSO), ("CURVA SUD", GIALLO, ROSSO), ("LUPI DEL SALENTO", ROSSO, GIALLO),
             ("TRIBUNA EST", GIALLO, ROSSO), ("TRIBUNA CENTRALE", GIALLO, ROSSO), ("INGRESSO", BIANCO, ROSSO), ("BIGLIETTERIA", BIANCO, ROSSO)]
    im = Image.new("RGB", (2048, 8 * 256), NERO)
    d = ImageDraw.Draw(im)
    for i, (t, fondo, col) in enumerate(righe):
        d.rectangle([0, i * 256, 2047, i * 256 + 255], fill=fondo)
        d.rectangle([14, i * 256 + 14, 2033, i * 256 + 241], outline=col, width=8)
        scritta(d, (60, i * 256 + 26, 1988, i * 256 + 230), t, col, False, 0.74)
    salva(grana(im.resize((1024, 1024), Image.LANCZOS), 0.012, 4, 0.05), "insegne")


def lamiera(nome, colore, righe, seme):
    """lamiera grecata: le nervature corrono in verticale."""
    n = 256
    x = np.arange(n) * righe / n % 1.0
    luce = np.where(x < 0.12, 0.78, np.where(x < 0.5, 1.05, np.where(x < 0.62, 0.86, 0.97)))
    t = np.ones((n, n, 3)) * np.array(colore, float) * luce[None, :, None]
    t[:3] *= 0.8
    salva(grana(Image.fromarray(np.clip(t, 0, 255).astype(np.uint8)), 0.02, seme, 0.14), nome)


def lampade():
    """il pannello di una torre faro: 6 x 4 fari tondi."""
    im = Image.new("RGB", (256 * K, 256 * K), (70, 72, 74))
    d = ImageDraw.Draw(im)
    for r in range(4):
        for c in range(6):
            x, y = (c + 0.5) * 256 * K / 6, (r + 0.5) * 64 * K
            a, b = 18 * K, 26 * K
            d.ellipse([x - a, y - b, x + a, y + b], fill=(40, 42, 44))
            d.ellipse([x - a * 0.86, y - b * 0.86, x + a * 0.86, y + b * 0.86], fill=(226, 228, 220))
            d.ellipse([x - a * 0.4, y - b * 0.5, x + a * 0.3, y + b * 0.1], fill=(255, 255, 250))
    salva(im.filter(ImageFilter.GaussianBlur(2)), "lampade", (256, 256))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    seggiolini("giallo", (236, 176, 38), 1)
    seggiolini("rosso", (150, 30, 38), 2)
    seggiolini("blu", (38, 74, 160), 3)
    cartelloni()
    tabellone()
    insegne()
    lamiera("tettoia", (212, 138, 104), 8, 5)
    lamiera("soffitto", (176, 172, 162), 10, 6)
    lampade()
    print("fogli scritti in", OUT)
