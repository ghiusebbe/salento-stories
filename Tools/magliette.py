#!/usr/bin/env python3
"""
Le magliette di Uccio: stoffa, girocollo, orli e stampa sulle immagini della maglietta Rocketbox (Male_Adult_16, MIT).

    python3 Tools/magliette.py <cartella con m019_body_color.tga e _normal.tga> [id ...] [--fuori <cartella>] [--stampa <file.png>]

  Scrive <fuori>/<id>_tex/m019_body_{color,normal}.png. Il modello e' sempre uccio_su_maglietta.fbx: cambia solo la cartella.
  Le stampe (utente, gennaio 2027) NON devono sembrare fatte dall'IA: scritte college a un colore solo, piene, ad arco, col nome
  del paese. Niente mascotte, retini, ombre, doppi contorni o proverbi. Carattere: Graduate (OFL), in Tools/caratteri/.
  Serve: pip install numpy pillow scipy
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

QUI = os.path.dirname(os.path.abspath(__file__))
BLU = (28, 44, 76)
N = 2048


def lettera(l, px, grasso, alta):
    """Una lettera piena, ingrossata tenendo gli spigoli vivi, e quanto e' larga."""
    f = ImageFont.truetype(os.path.join(QUI, "caratteri", "Graduate-Regular.ttf"), px)
    w = f.getlength(l)
    im = Image.new("L", (int(w) + 200, px * 2), 0)
    ImageDraw.Draw(im).text((100, px * 1.5), l, font=f, fill=255, anchor="ls")
    if grasso: im = Image.fromarray(nd.maximum_filter(np.asarray(im), grasso | 1))
    return im.resize((im.width, round(im.height * alta)), Image.LANCZOS), w, px * 1.5 * alta


def riga(tela, testo, px, raggio, base, spazio, grasso, alta=1.28):
    """Le lettere una a una sull'arco di cerchio; base = altezza della linea di base al centro."""
    pezzi = [lettera(l, px, grasso, alta) for l in testo]
    x = -(sum(w + spazio for _, w, _ in pezzi) - spazio) / 2
    for im, w, y0 in pezzi:
        a = (x + w / 2) / raggio
        foglio = Image.new("L", tela.size, 0)
        cx = tela.width / 2
        foglio.paste(im, (round(cx - im.width / 2), round(base - y0)))
        foglio = foglio.rotate(-math.degrees(a), Image.BICUBIC, center=(cx, base + raggio))
        tela.paste(255, (0, 0), foglio)
        x += w + spazio


def college(sopra, sotto, colore):
    t = Image.new("L", (2800, 1300), 0)
    riga(t, sopra, 464, 3500, 800, 44, 29)
    if sotto: riga(t, sotto, 184, 1e5, 1180, 68, 9)
    im = Image.new("RGBA", t.size, colore + (0,))
    im.putalpha(t)
    return im.crop(t.getbbox())


def contornata(sopra, sotto, colore):
    """Lettere piene col filo attorno, come sulle felpe delle squadre: pieno, stacco di stoffa, contorno."""
    strati = []
    for g in (41, 79, 121):
        t = Image.new("L", (2800, 1400), 0)
        riga(t, sopra, 428, 3000, 860, 56, g)
        strati.append(np.asarray(t, np.float32) / 255)
    pieno, stacco, fuori = strati
    lab, _ = nd.label(stacco < .5)                      # dentro G e A niente schegge di contorno: solo quello che tocca l'esterno
    filo = np.minimum(fuori, 1 - stacco) * nd.binary_dilation(lab == lab[0, 0], iterations=3)
    t = Image.fromarray((np.maximum(pieno, filo) * 255).astype(np.uint8))
    riga(t, sotto, 300, 1e5, 1290, 48, 23)
    d = ImageDraw.Draw(t)
    for x in (660, 1880): d.rectangle((x, 1134, x + 260, 1162), fill=255)
    im = Image.new("RGBA", t.size, colore + (0,))
    im.putalpha(t)
    return im.crop(t.getbbox())


def stoffa_e_rilievo(da):
    """Toglie stampa straniera, marchietto e orologio; da' immagine, rilievo, maschera della stoffa, pieghe e girocollo."""
    apri = lambda q: np.asarray(Image.open(os.path.join(da, "m019_body_%s.tga" % q)).convert("RGB"), np.float32) / 255
    c, r = apri("color").copy(), apri("normal").copy()
    yy, xx = np.mgrid[0:N, 0:N]
    c[1180:, 1480:] = c[1180:, :568][:, ::-1]           # il braccio con l'orologio = specchio dell'altro
    m = r[1180:, :568][:, ::-1].copy(); m[..., 0] = 1 - m[..., 0]; r[1180:, 1480:] = m
    luce = c @ np.array([.3, .59, .11], np.float32)
    st = (c[..., 2] > c[..., 0] * 1.12) & (c[..., 2] > .06)
    st &= ((xx > 640) & (xx < 1400) & (yy < 1790)) | ((yy > 860) & (yy < 1230) & ((xx < 660) | (xx > 1390)))
    st = nd.binary_closing(nd.binary_opening(st), iterations=6) | st
    buco = ((xx > 870) & (xx < 1180) & (yy > 1075) & (yy < 1520)) | ((xx > 1000) & (xx < 1060) & (yy > 860) & (yy < 915))
    ok = (st & ~buco).astype(np.float32); num = np.zeros_like(luce); den = np.zeros_like(luce)
    for s, p in ((14, 1), (40, .02), (120, .0004)):     # si riempie da intorno, le pieghe tornano dal rilievo
        num += p * nd.gaussian_filter(luce * ok, s); den += p * nd.gaussian_filter(ok, s)
    nx, ny = (r[..., 0] - .5) * 2, (r[..., 1] - .5) * 2
    pieno = num / np.maximum(den, 1e-9) * (1 + .22 * nd.gaussian_filter(ny, 1.5) + .1 * nd.gaussian_filter(nx, 1.5))
    a = nd.gaussian_filter(buco.astype(np.float32), 5)
    luce = luce * (1 - a) + pieno * a
    pieghe = luce / np.median(luce[st & (yy > 950) & (yy < 1700) & (xx > 800) & (xx < 1250)])
    collo = (xx > 930) & (xx < 1120) & (yy > 920) & (yy < 1042) & (pieghe < .72)
    lab, _ = nd.label(nd.binary_closing(collo, iterations=4))
    collo = nd.binary_fill_holes(lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    giro = np.clip(18.5 - nd.distance_transform_edt(~collo), 0, 1)
    orlo = np.maximum(giro, np.clip((yy - 1124.) / 1.5, 0, 1) * ((xx < 660) | (xx > 1390)) * (yy < 1230))
    return c, r, nd.gaussian_filter(st.astype(np.float32), .8)[..., None], pieghe, orlo[..., None], xx


def veste(base, bordo, melange, stampa, pieghe, orlo, xx, larga=372, y0=1120):
    caso = np.random.default_rng(7); rum = lambda s: nd.gaussian_filter(caso.normal(0, 1, (N, N)).astype(np.float32), s)
    fino, fili = rum(.8), rum((.9, 4.5)) + .7 * rum((4, 1.))
    fino /= fino.std(); fili /= fili.std()
    alb = np.array(base, np.float32) * (1 + .018 * fino + melange * fili)[..., None]
    im = stampa.resize((larga, round(larga * stampa.height / stampa.width)), Image.LANCZOS)   # circa 11 pixel per cm
    p = np.asarray(im, np.float32) / 255
    z = (slice(y0, y0 + im.height), slice(N // 2 - larga // 2, N // 2 - larga // 2 + larga))
    a = p[..., 3:] * .97 * (1 - .10 * np.clip(np.abs(fino[z]) - 1.3, 0, 1))[..., None]         # lavata qualche volta
    alb[z] = alb[z] * (1 - a) + p[..., :3] * a
    alb = alb * (1 - orlo) + np.array(bordo, np.float32) * (1 + .1 * np.sin(xx * 1.05))[..., None] * orlo
    return np.clip(alb * (np.clip(pieghe, .25, 1.25) ** 1.15)[..., None], 0, 1)


# id: stoffa, bordi (girocollo e maniche), melange, stampa (riga ad arco, riga sotto, inchiostro)
MAGLIETTE = {
    # in attesa della scelta dell'utente: quella scelta diventa "uccio_maglietta"
    "prova_a": ((.66, .665, .675), (.11, .17, .29), .05, (contornata, "GALATINA", "1793", BLU)),
    "prova_b": ((.66, .665, .675), (.11, .17, .29), .05, (college, "GALATINA", "SALENTO", BLU)),
}


def main():
    a, pos, fuori, prova = sys.argv[1:], [], os.path.join(QUI, "..", "Assets/Salento/Resources/Salento/Personaggi"), None
    while a:
        x = a.pop(0)
        if x == "--fuori": fuori = a.pop(0)
        elif x == "--stampa": prova = a.pop(0)
        else: pos.append(x)
    if not pos: sys.exit(__doc__)
    c, r, st, pieghe, orlo, xx = stoffa_e_rilievo(pos[0])
    pelle = np.clip(c * np.array([.8213, .7625, .7717], np.float32), 0, 1)      # il colore delle mani di Uccio
    for k in pos[1:] or MAGLIETTE:
        base, bordo, mel, scritta = MAGLIETTE[k]
        s = scritta[0](*scritta[1:])
        if prova: s.save(prova)
        v = pelle * (1 - st) + veste(base, bordo, mel, s, pieghe, orlo, xx) * st
        d = os.path.join(fuori, k + "_tex"); os.makedirs(d, exist_ok=True)
        for q, im in (("color", v), ("normal", r)):
            Image.fromarray((im * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(os.path.join(d, "m019_body_%s.png" % q), optimize=True)
        print("fatta", d)


if __name__ == "__main__":
    main()
