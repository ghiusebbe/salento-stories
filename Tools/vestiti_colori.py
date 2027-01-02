#!/usr/bin/env python3
"""
Le immagini dei vestiti di Uccio: mani uguali dappertutto, via i marchietti, e gli altri colori di ogni capo.

    python3 Tools/vestiti_colori.py <cartella dei corpi> <cartella d'uscita> [--colori] [id ...]

  Senza --colori copia le cartelle <corpo>_tex in uccio_<nome>_tex, pulite. Con --colori scrive una sola immagine per variante,
  uccio_colori_tex/<variante>.jpg: pieghe, cuciture e sporco restano quelli della fotografia, cambia la tinta.
  Una variante nuova: una riga in COLORI. Serve numpy e pillow.
"""
import glob
import os
import shutil
import sys

import numpy as np
from PIL import Image, ImageFilter

NOMI = {"b102": "maglione", "b106": "serafino", "b111": "militare", "b117": "cappuccio", "s04": "sport", "b114": "chino", "b118": "neri", "b104": "imbottita", "b105": "gilet", "b107": "sportiva"}
MANI = "b027"                                                  # le mani vere di Uccio: in tutti i corpi hanno lo stesso disegno
MANICA_LUNGA = ("b102", "b117", "b107", "b104", "b105")        # dove si vede solo la mano; con la pelle del braccio scoperta non si tocca
N = 1024
YY, XX = np.mgrid[0:N, 0:N]


def apri(f): return np.asarray(Image.open(f).convert("RGB").resize((N, N), Image.LANCZOS), np.float32) / 255
def colore(corpi, b): return glob.glob(os.path.join(corpi, b + "_tex", "*body_color.png"))[0]
def sfuma(m, r): return np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def pulisci(corpi, b, im):
    if b in MANICA_LUNGA:
        m = apri(colore(corpi, MANI)); k = sfuma(((YY > 878) & ((XX < 232) | (XX > 792)) & (np.abs(im.max(2)) > .02)).astype(float), 3)[..., None]; im = im * (1 - k) + m * k
    if b == "b117":                                            # il marchietto sul petto: si copre con l'altra meta', specchiata
        q = im.copy(); y0, y1, x0, x1 = 503, 534, 530, 580; q[y0:y1, x0:x1] = im[y0:y1, 1017 - np.arange(x0, x1)]; k = np.zeros((N, N)); k[y0 + 3:y1 - 3, x0 + 4:x1 - 4] = 1; k = sfuma(k, 2)[..., None]; im = im * (1 - k) + q * k
    return im


def luce(im): return im @ np.array((.3, .59, .11), np.float32)
def tingi(im, zona, tinta, forza=1., morbida=1.2):
    """Cambia tinta e tiene il chiaroscuro: la luce di ogni punto rispetto a quella di mezzo della zona."""
    l = luce(im); m = np.median(l[zona > .5]); d = np.clip(l / max(m, .03), .25, 1.9) ** forza; t = np.asarray(tinta, np.float32); k = sfuma(zona.astype(np.float32), morbida)[..., None]
    return im * (1 - k) + np.clip(t * d[..., None], 0, .86) * k


PELLE = (YY > 866) & ((XX < 240) | (XX > 784)); SCARPE = (YY > 820) & ((XX < 332) | (XX > 690)) | (YY > 715) & ((XX > 236) & (XX < 334) | (XX > 690) & (XX < 790))
GAMBE = (YY < 440) & ((XX < 310) | (XX > 714)); SOPRA = ~GAMBE & ~PELLE & ~SCARPE


def felpa(im, tinta, polsi=None):
    """La giacca a vento a tre colori diventa una felpa di un colore solo."""
    l = luce(im); cielo = (im[..., 2] > im[..., 1] * 1.55) & (im[..., 2] > .10); blu = (im[..., 2] > im[..., 0] * 1.7) & (im[..., 2] > .12) | cielo; nera = (l < .16) & ~blu
    s = SOPRA | (YY > 820) & (XX > 300) & (XX < 724) | cielo; lampo = (np.abs(XX - np.interp(YY, [480, 520, 560, 600, 640, 700, 760, 800], [509.5, 507, 505.5, 504, 504, 506.5, 507.5, 508])) < 4.6) & (YY > 430) & (YY < 815) | (XX > 485) & (XX < 540) & (YY > 825) & ~cielo
    polso = (YY > 786) & ((XX < 245) | (XX > 780)) | (YY > 778) & (YY < 830) & (XX > 330) & (XX < 692) | (YY < 50) & (XX > 330) & (XX < 692)
    chiara = s & ~blu & ~nera & ~lampo; o = im.copy()
    for z in (blu & s, nera & s & (im.max(2) > .03), chiara): o = tingi(o, z & ~lampo, tinta, .85)
    o = np.where(lampo[..., None], l[..., None] * 1.05 + .06, o); g = np.asarray(Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(9)), np.float32) / 255      # via il filo fra un colore e l'altro
    bordo = np.zeros((N, N)); 
    for z in (blu, nera, chiara): z = (z & s).astype(np.float32); bordo = np.maximum(bordo, 4 * sfuma(z, 1.6) * (1 - sfuma(z, 1.6)))
    k = (np.clip(bordo * 1.6 - .3, 0, 1) * (s & ~lampo))[..., None]; o = o * (1 - k) + g * k
    if polsi is not None: o = tingi(o, polso & s & ~lampo, polsi, .9)
    return o


CARNE = lambda im: (im[..., 0] > im[..., 2] * 1.25) & (im[..., 0] > .30) & ((XX < 330) | (XX > 690)) & (YY > 560)
ROSSO = lambda im: (im[..., 0] > im[..., 1] * 2.1) & (im[..., 0] > .08)
COLORI = {
    # felpe col cappuccio
    "cappuccio_grigia": ("b117", lambda i: felpa(i, (.47, .475, .48))), "cappuccio_nera": ("b117", lambda i: felpa(i, (.085, .085, .09))), "cappuccio_bordeaux": ("b117", lambda i: felpa(i, (.30, .065, .085))),
    "cappuccio_verde": ("b117", lambda i: felpa(i, (.13, .20, .15))), "cappuccio_panna": ("b117", lambda i: felpa(i, (.70, .65, .55))), "cappuccio_senape": ("b117", lambda i: felpa(i, (.58, .38, .10), (.10, .10, .11))),
    # maglioni, serafini, camicie
    "maglione_blu": ("b102", lambda i: tingi(i, SOPRA, (.10, .14, .25))), "maglione_panna": ("b102", lambda i: tingi(i, SOPRA, (.72, .67, .56))), "maglione_verde": ("b102", lambda i: tingi(i, SOPRA, (.17, .25, .17))),
    "serafino_grigio": ("b106", lambda i: tingi(i, ROSSO(i), (.50, .50, .50))), "serafino_blu": ("b106", lambda i: tingi(i, ROSSO(i), (.10, .15, .28))),
    "militare_sabbia": ("b111", lambda i: tingi(i, SOPRA & ~CARNE(i), (.62, .54, .40), .8)), "militare_bianca": ("b111", lambda i: tingi(i, SOPRA & ~CARNE(i), (.76, .76, .74), .55)),
    # giacche
    "imbottita_bordeaux": ("b104", lambda i: tingi(i, SOPRA & (luce(i) < .28) & (np.ptp(i, 2) < .09), (.27, .06, .075), .8)), "imbottita_blu": ("b104", lambda i: tingi(i, SOPRA & (luce(i) < .28) & (np.ptp(i, 2) < .09), (.08, .12, .23), .8)),
    "jeans_nero": ("b007", lambda i: tingi(i, SOPRA & ((luce(i) < .62) | (i[..., 2] > i[..., 0] * 1.12)), (.13, .13, .14), .8)), "gilet_verde": ("b105", lambda i: tingi(i, SOPRA & (luce(i) > .30), (.26, .29, .17), .9)), "gilet_nero": ("b105", lambda i: tingi(i, SOPRA & (luce(i) > .30), (.11, .11, .12), .9)),
    "sportiva_sabbia": ("b107", lambda i: tingi(i, SOPRA & (np.ptp(i, 2) < .07), (.58, .50, .38), .8)), "sportiva_blu": ("b107", lambda i: tingi(i, SOPRA & (np.ptp(i, 2) < .07), (.10, .14, .24), .9)),
    # pantaloni
    "chino_blu": ("b114", lambda i: tingi(i, GAMBE, (.11, .14, .22))), "chino_oliva": ("b114", lambda i: tingi(i, GAMBE, (.30, .30, .19))), "chino_bordeaux": ("b114", lambda i: tingi(i, GAMBE, (.33, .10, .11))),
    "cargo_nero": ("b104", lambda i: tingi(i, GAMBE, (.10, .10, .105))), "cargo_sabbia": ("b104", lambda i: tingi(i, GAMBE, (.55, .47, .33))), "jeans_celesti_nero": ("b111", lambda i: tingi(i, GAMBE, (.11, .11, .12), .8)),
    "pantaloncini_nero": ("s04", lambda i: tingi(i, GAMBE & (i.min(2) > .45) & (np.ptp(i, 2) < .12), (.09, .09, .10), 1.4)), "canotta_bianca": ("s04", lambda i: tingi(i, SOPRA & (i[..., 2] > i[..., 0] * 1.3), (.76, .76, .74), .35)), "canotta_nera": ("s04", lambda i: tingi(i, SOPRA & (i[..., 2] > i[..., 0] * 1.3), (.09, .09, .10), .5)),
}


def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    corpi, fuori = a[:2]; solo = [x for x in a[2:] if x != "--colori"]
    if "--colori" in a:
        d = os.path.join(fuori, "uccio_colori_tex"); os.makedirs(d, exist_ok=True)
        for k in solo or COLORI:
            b, f = COLORI[k]; im = pulisci(corpi, b, apri(colore(corpi, b))); Image.fromarray((np.clip(f(im), 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(d, k + ".jpg"), quality=92)
        print("colori", len(solo or COLORI)); return
    for b in solo or NOMI:
        da, d = os.path.join(corpi, b + "_tex"), os.path.join(fuori, "uccio_%s_tex" % NOMI[b]); os.makedirs(d, exist_ok=True)
        for f in os.listdir(da):
            if "head" in f: continue
            if f.endswith("body_color.png"): Image.fromarray((np.clip(pulisci(corpi, b, apri(os.path.join(da, f))), 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(d, f))
            else: shutil.copyfile(os.path.join(da, f), os.path.join(d, f))
        print("pulito", NOMI[b])


if __name__ == "__main__": main()
