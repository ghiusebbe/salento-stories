#!/usr/bin/env python3
"""
I fogli disegnati dello stadio di Nardò (nardo_stadio): seggiolini bianchi e granata, cartelloni, insegne, lamiere, fari.

    python3 Tools/modelli/nardo_stadio_fogli.py        (dopo: Modelli/nardo_stadio.py, che li mette sul modello)

Squadra e marchi sono inventati (la squadra è la "Granata Nardò" del tabellone di Lecce): mai quelli veri.
Scrive in Modelli/textures/nardo_sta_*.png.
"""
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lecce_stadio_fogli as L

OUT = L.OUT
GRANATA, BIANCO, NERO = (118, 26, 44), (238, 236, 228), (24, 24, 26)


def salva(im, nome):
    im.convert("RGB").save(os.path.join(OUT, f"nardo_sta_{nome}.png"))


L.salva = lambda im, nome, lato=None: salva(im.resize(lato, Image.LANCZOS) if lato else im, nome)
CARTELLI = [("GRANATA NARDÒ", GRANATA, BIANCO, False), ("BAR DELLA PIAZZA", BIANCO, (30, 60, 110), True),
            ("OLIO SANTU ULIVU", (250, 246, 222), (46, 94, 30), True), ("RADIO NORMA", BIANCO, (200, 36, 28), False),
            ("BIRRA RUFFO", (15, 61, 122), BIANCO, False), ("PASTICCERIA DE PAOLIS", BIANCO, (38, 78, 64), True),
            ("FORZA GRANATA!", BIANCO, GRANATA, False), ("TELERAMO  canale 12 e mezzo", (238, 232, 242), (91, 42, 107), False)]


def scudo(d, x, y, k, col, fondo):
    """scudetto inventato, metà granata e metà a righe, con le iniziali: k = larghezza."""
    p = [(0, 0), (1, 0), (1, 0.62), (0.86, 0.90), (0.5, 1.18), (0.14, 0.90), (0, 0.62)]
    d.polygon([(x + a * k, y + b * k) for a, b in p], fill=col)
    d.polygon([(x + (0.5 + (a - 0.5) * 0.90) * k, y + (0.55 + (b - 0.55) * 0.90) * k) for a, b in p], fill=fondo)
    d.polygon([(x + (0.5 + (a - 0.5) * 0.83) * k, y + (0.55 + (b - 0.55) * 0.83) * k) for a, b in p], fill=col)
    L.scritta(d, (x + 0.1 * k, y + 0.16 * k, x + 0.9 * k, y + 0.78 * k), "GN", fondo, True, 0.95)


def pannello():
    """il pannello bianco accanto alla cabina stampa: 5,9 x 3,1 m."""
    im = Image.new("RGB", (2048, 1076), (232, 229, 218))
    d = ImageDraw.Draw(im)
    for i in range(1, 6):
        d.line([(0, i * 179), (2048, i * 179)], fill=(206, 202, 190), width=4)
    L.scritta(d, (90, 300, 1250, 470), "GRANATA", GRANATA, False, 0.8)
    L.scritta(d, (90, 460, 1250, 760), "NARDÒ", GRANATA, False, 0.86)
    scudo(d, 1420, 290, 430, GRANATA, (232, 229, 218))
    salva(L.grana(im.resize((512, 269), Image.LANCZOS).resize((512, 256), Image.LANCZOS), 0.012, 3, 0.05), "pannello")


def cartelloni():
    w, h = 2048, 312
    im = Image.new("RGB", (2 * w, 4 * h), NERO)
    d = ImageDraw.Draw(im)
    for i, (t, fondo, col, serif) in enumerate(CARTELLI):
        x, y = (i % 2) * w, (i // 2) * h
        d.rectangle([x + 6, y + 6, x + w - 7, y + h - 7], fill=fondo)
        d.rectangle([x + 22, y + 22, x + w - 23, y + h - 23], outline=col, width=5)
        a = 60
        if "GRANATA" in t:
            scudo(d, x + 90, y + 46, 180, col, fondo)
            a = 300
        L.scritta(d, (x + a, y + 40, x + w - 60, y + h - 40), t, col, serif, 0.62)
    salva(im.resize((2048, 624), Image.LANCZOS), "cartelloni")


INSEGNE = [("STADIO GIOVANNI PAOLO II", (222, 218, 205), GRANATA), ("STADIO COMUNALE", (196, 174, 132), (92, 72, 44)), ("GRADINATA", BIANCO, GRANATA), ("TRIBUNA", BIANCO, GRANATA),
           ("SPOGLIATOI", BIANCO, (40, 44, 52)), ("BIGLIETTERIA", BIANCO, GRANATA), ("CURVA", BIANCO, GRANATA), ("FORZA GRANATA", GRANATA, BIANCO)]


def insegne():
    im = Image.new("RGB", (2048, 2048), NERO)
    d = ImageDraw.Draw(im)
    for i, (t, fondo, col) in enumerate(INSEGNE):
        d.rectangle([0, i * 256, 2047, i * 256 + 255], fill=fondo)
        if i > 1:
            d.rectangle([14, i * 256 + 14, 2033, i * 256 + 241], outline=col, width=8)
        L.scritta(d, (60, i * 256 + 26, 1988, i * 256 + 230), t, col, i == 1, 0.74)
    salva(im.resize((1024, 1024), Image.LANCZOS), "insegne")


def settori():
    """i nomi dei settori sul muro in cima alla tribuna: otto riquadri da 2,6 x 0,65 m, in granata sul beige dei pannelli."""
    im = Image.new("RGB", (1024, 1024), (176, 170, 154))
    d = ImageDraw.Draw(im)
    for i in range(8):
        x, y = (i % 2) * 512, (i // 2) * 256
        L.scritta(d, (x + 20, y + 20, x + 492, y + 236), "SETT. " + "ABCDEFGH"[i], GRANATA, False, 0.8)
    salva(im.resize((512, 512), Image.LANCZOS), "settori")


if __name__ == "__main__":
    L.seggiolini("posti_bianchi", (226, 224, 216), 1)
    L.seggiolini("posti_granata", (140, 34, 54), 2)
    cartelloni()
    insegne()
    settori()
    pannello()
    L.lamiera("tettoia", (222, 222, 216), 10, 5)
    L.lamiera("soffitto", (122, 120, 114), 8, 6)
    L.lamiera("pannelli", (186, 180, 164), 5, 7)
    L.lampade()
    print("fogli scritti in", OUT)
