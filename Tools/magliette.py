#!/usr/bin/env python3
"""
Le magliette di Uccio: stoffa, taglio e stampa sulle immagini della maglietta Rocketbox (Male_Adult_16, MIT).

    python3 Tools/magliette.py <cartella con m019_body_color.tga e _normal.tga> [id ...] [--fuori <cartella>]

  Scrive <fuori>/<id>_tex/m019_body_{color,normal}.png. Il modello e' sempre uccio_su_maglietta.fbx: cambia solo la cartella.
  Le stampe (utente, gennaio 2027) NON devono sembrare fatte dall'IA: ogni maglietta copia un TIPO che esiste (college, palestra,
  staff di festa, surf a righe, baseball, torneo, officina, concerto, souvenir) e non due volte lo stesso. Uno o due inchiostri
  pieni, scritte vere del posto; niente mascotte, retini, ombre o proverbi. Niente marchi veri: solo nomi del gioco o di paesi.
  A PIOMBO: la stampa non segue la pelle del modello (le lettere si storcevano su petto e scapole) ma la maglietta che cade, con le
  braccia giu': Tools/sorgenti/magliette/forma.npz dice per ogni punto dell'immagine quanto sta di lato (misurato sulla stoffa) e a che
  altezza. Se cambia il modello si rifa': python3 Tools/magliette.py --forma <uccio_su_maglietta.fbx>
  Serve: pip install numpy pillow scipy
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

QUI = os.path.dirname(os.path.abspath(__file__))
N = 2048
FORMA = os.path.join(QUI, "sorgenti", "magliette", "forma.npz")
BLU, BIANCO, ROSSO, NERO, CREMA = (28, 44, 76), (238, 236, 228), (168, 30, 36), (24, 24, 26), (236, 224, 196)


class Stampa:
    """Un foglio trasparente di 2800 pixel: righe di testo, dritte o ad arco, una tinta per volta."""
    def __init__(self, alto=3000):
        self.im, self.l = Image.new("RGBA", (2800, alto), (0, 0, 0, 0)), 2800

    def maschera(self, testo, base, px, car="Graduate-Regular", raggio=None, spazio=0, grasso=0, alta=1., x=None, larga=None):
        f = lambda q: ImageFont.truetype(os.path.join(QUI, "caratteri", car + ".ttf"), q)
        conta = lambda q: sum(f(q).getlength(c) for c in testo) + spazio * (len(testo) - 1)
        if larga: px = int(px * (larga - spazio * (len(testo) - 1)) / (conta(px) - spazio * (len(testo) - 1)))
        t = Image.new("L", self.im.size, 0); cx = self.l / 2 if x is None else x
        if not raggio and not spazio:                   # corsivi e righe semplici: il testo intero, le lettere restano legate
            pezzi = [(testo, f(px).getlength(testo))]
        else: pezzi = [(c, f(px).getlength(c)) for c in testo]
        giu = -(sum(w + spazio for _, w in pezzi) - spazio) / 2
        for c, w in pezzi:
            m = Image.new("L", (int(w) + 2 * px, px * 3), 0)
            ImageDraw.Draw(m).text((px, px * 2), c, font=f(px), fill=255, anchor="ls")
            if grasso: m = Image.fromarray(nd.maximum_filter(np.asarray(m), grasso | 1))
            m = m.resize((m.width, round(m.height * alta)), Image.LANCZOS)
            o = (round(cx + (0 if raggio else giu + w / 2) - w / 2 - px), round(base - px * 2 * alta))
            if raggio:
                z = Image.new("L", t.size, 0); z.paste(m, o)
                z = z.rotate(-math.degrees((giu + w / 2) / raggio), Image.BICUBIC, center=(cx, base + raggio))
                t.paste(255, (0, 0), z)
            else: t.paste(255, o, m)
            giu += w + spazio
        return t

    def tinta(self, m, colore): self.im.paste(tuple(colore) + (255,), (0, 0), m if isinstance(m, Image.Image) else Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)))
    def riga(self, testo, base, px, colore, **k): self.tinta(self.maschera(testo, base, px, **k), colore)
    def barra(self, x0, y0, x1, y1, colore): ImageDraw.Draw(self.im).rectangle((x0, y0, x1, y1), fill=tuple(colore) + (255,))

    def filo(self, testo, base, px, colore, strati, **k):
        """Lettere piene, stacco di stoffa e contorno fuori; dentro G e A niente schegge."""
        pieno, stacco, fuori = (np.asarray(self.maschera(testo, base, px, grasso=g, **k), np.float32) / 255 for g in strati)
        lab, _ = nd.label(stacco < .5)
        self.tinta(np.maximum(pieno, np.minimum(fuori, 1 - stacco) * nd.binary_dilation(lab == lab[0, 0], iterations=3)), colore)

    def finita(self):
        b = self.im.getbbox()
        assert b[0] > 0 and b[1] > 0 and b[2] < self.l and b[3] < self.im.height, "stampa tagliata dal bordo del foglio"
        return self.im.crop(b)


def college():
    """Felpa di squadra: nome ad arco col filo attorno, anno fra due righe (1793: Galatina diventa citta')."""
    s = Stampa()
    s.filo("GALATINA", 860, 428, BLU, (41, 79, 121), raggio=3000, spazio=56, alta=1.28)
    s.riga("1793", 1290, 300, BLU, spazio=48, grasso=23, alta=1.28)
    for x in (660, 1880): s.barra(x, 1134, x + 260, 1162, BLU)
    return s.finita()


def palestra():
    """Ora di ginnastica, anni '80: PROPRIETA' DI ..., nome, taglia in un ovale, materia sotto."""
    s = Stampa()
    s.riga("LICEO VALLONE", 690, 262, ROSSO, car="ArchivoBlack", raggio=2300, spazio=12)
    d = ImageDraw.Draw(s.im)
    d.ellipse((980, 800, 1820, 1290), outline=ROSSO + (255,), width=34)
    s.riga("XL", 1175, 360, ROSSO, grasso=23)
    s.riga("EDUCAZIONE FISICA", 1560, 250, ROSSO, car="ArchivoBlack", larga=2300)
    s.riga("GALATINA", 1810, 200, ROSSO, car="ArchivoBlack", larga=1150)
    return s.finita()


def festa():
    s = Stampa()
    s.riga("FESTA PATRONALE", 500, 250, NERO, car="BebasNeue", larga=1900)
    s.riga("SANTI PIETRO E PAOLO", 780, 250, NERO, car="BebasNeue", larga=1900)
    s.barra(450, 850, 2350, 872, NERO)
    s.riga("GALATINA  28 - 29 - 30 GIUGNO", 1075, 200, NERO, car="BebasNeue", larga=1900)
    return s.finita()


def staff():
    s = Stampa(); s.riga("STAFF", 1200, 900, NERO, car="ArchivoBlack", larga=2500); return s.finita()


def surf():
    s = Stampa(); s.riga("Gallipoli", 1200, 700, (30, 62, 84), car="Shrikhand", larga=2300); return s.finita()


def baseball():
    """Corsivo in salita con la coda sotto, e il numero piccolo a lato."""
    s = Stampa()
    m = np.asarray(s.maschera("Galatina", 1200, 700, car="OleoScript-Bold", larga=2100), np.float32) / 255
    c = Image.new("L", s.im.size, 0)
    su = [(2440 - 1830 * t, 1215 + 150 * math.sin(math.pi * min(1, t * .9)) + 60 * t) for t in np.linspace(0, 1, 60)]
    giu = [(x + 20, y + 14 + 92 * math.sin(math.pi * min(1, .12 + .88 * (1 - i / 59))) ** .8) for i, (x, y) in enumerate(su)]
    ImageDraw.Draw(c).polygon(su + giu[::-1], fill=255)
    t = Image.fromarray((np.maximum(m, np.asarray(c, np.float32) / 255) * 255).astype(np.uint8)).rotate(9, Image.BICUBIC, center=(1400, 1200))
    s.tinta(t, BLU)
    s.riga("17", 2060, 480, BLU, grasso=35, x=1980)
    return s.finita()


def torneo():
    s = Stampa()
    s.riga("TORNEO DI CALCETTO", 500, 250, BIANCO, car="Oswald", grasso=9, larga=2000)
    s.riga("RIONI DI GALATINA", 800, 250, BIANCO, car="Oswald", grasso=9, larga=2000)
    s.riga("ESTATE '94", 1200, 250, BIANCO, car="Oswald", grasso=13, larga=1500)
    return s.finita()


def dieci():
    s = Stampa(); s.riga("10", 2000, 1500, BIANCO, car="ArchivoBlack"); return s.finita()


def officina(grande):
    s = Stampa(); g = (236, 184, 40)
    if not grande:
        s.riga("Don Mimmo", 1200, 600, g, car="OleoScript-Bold", larga=2000); return s.finita()
    s.riga("OFFICINA", 500, 300, BIANCO, car="ArchivoBlack", larga=2300)
    s.riga("Don Mimmo", 1000, 600, g, car="OleoScript-Bold", larga=2300)
    s.barra(250, 1180, 2550, 1206, BIANCO)
    s.riga("MECCANICA - GOMME - CARROZZERIA", 1390, 200, BIANCO, car="Oswald", larga=2300)
    s.riga("GALATINA (LE)", 1640, 200, BIANCO, car="Oswald", larga=1000)
    return s.finita()


def concerto():
    s = Stampa()
    s.riga("PIZZICA", 800, 700, BIANCO, car="BebasNeue", larga=2300)
    s.riga("IN PIAZZA", 1400, 700, ROSSO, car="BebasNeue", larga=2300)
    s.riga("RADIO NORMA  -  ESTATE SALENTINA", 1680, 150, BIANCO, car="BebasNeue", larga=2300)
    return s.finita()


def date():
    s = Stampa(3000); y = 400
    s.riga("PIZZICA IN PIAZZA", y, 300, ROSSO, car="BebasNeue", larga=2100)
    for g, p in (("12/7", "GALATONE"), ("19/7", "MARTANO"), ("26/7", "OTRANTO"), ("2/8", "GALLIPOLI"), ("9/8", "NARDÒ"), ("16/8", "MAGLIE"), ("23/8", "LECCE"), ("30/8", "GALATINA")):
        y += 270
        for t, x, a in ((g, 560, "ls"), (p, 1050, "ls")):
            ImageDraw.Draw(s.im).text((x, y), t, font=ImageFont.truetype(os.path.join(QUI, "caratteri", "BebasNeue.ttf"), 260), fill=BIANCO + (255,), anchor=a)
    return s.finita()


def souvenir():
    """Bancarella sul lungomare: il nome ripetuto in quattro colori."""
    s = Stampa(); cols = ((222, 92, 58), (232, 158, 58), (40, 138, 142), (30, 74, 118))
    for i, c in enumerate(cols):
        b, k = 500 + i * 400, dict(car="Righteous", larga=2400)
        m = np.asarray(s.maschera("OTRANTO", b, 500, grasso=9, **k), np.float32) / 255
        s.tinta(m, c)
    s.riga("SALENTO - ITALIA", 1950, 200, cols[3], car="Poppins-Medium", grasso=7, spazio=14)
    return s.finita()


# --- la linea nuova (negozio normale): oggi si vendono tinte unite, loghi piccoli, blocchi di colore, righe marinare, tessuti lavati.
def scritta(testo, colore, car="Poppins-Medium", spazio=0, grasso=0, alta=1.):
    s = Stampa(); s.riga(testo, 1400, 500, colore, car=car, spazio=spazio, grasso=grasso, alta=alta, larga=2300); return s.finita()


def controra():
    """La schiena: una parola grande, l'orario sotto e il paese. Le ore in cui al Salento non si chiama nessuno."""
    s = Stampa(); c = (38, 64, 52)
    s.riga("controra", 800, 600, c, car="PaytoneOne", larga=2500)
    s.barra(150, 960, 2650, 976, c)
    d = ImageDraw.Draw(s.im); f = ImageFont.truetype(os.path.join(QUI, "caratteri", "Poppins-Medium.ttf"), 190)
    d.text((150, 1210), "14:00 - 17:00", font=f, fill=c + (255,), anchor="ls"); d.text((2650, 1210), "Galatina", font=f, fill=c + (255,), anchor="rs")
    return s.finita()


def forma(fbx):
    """Da modello in piedi, a braccia giu', a forma.npz: lato e altezza (decimi di millimetro) per ogni punto del busto, 1 ogni 4 pixel."""
    import fbx_corpo as F
    c = F.Corpo(fbx); v = c.posa(*F.Clip("Gesto_Fermo_Loop").a(0)); q = N // 4
    uv = c.uvc[c.c] * [q, -q] + [0, q]; p = np.stack([-v[:, 0], v[:, 1], v[:, 2]], 1)[c.t]
    m = uv.mean(1); corpo = np.array(["body" in c.mat[k].lower() for k in c.m])
    M = np.full((q, q, 3), np.nan)
    for t, w in zip(uv[corpo & (m[:, 0] > 166) & (m[:, 0] < 346) & (m[:, 1] > 15) & (m[:, 1] < 442)], p[corpo & (m[:, 0] > 166) & (m[:, 0] < 346) & (m[:, 1] > 15) & (m[:, 1] < 442)]):
        a, b = np.floor(t.min(0) - 1).astype(int), np.ceil(t.max(0) + 1).astype(int)
        gx, gy = np.meshgrid(np.arange(max(a[0], 0), min(b[0], q)), np.arange(max(a[1], 0), min(b[1], q)))
        A = np.array([t[1] - t[0], t[2] - t[0]]).T
        if abs(np.linalg.det(A)) < 1e-9: continue
        k = np.linalg.solve(A, np.stack([gx.ravel() + .5 - t[0, 0], gy.ravel() + .5 - t[0, 1]]))
        d = (k[0] > -.02) & (k[1] > -.02) & (k.sum(0) < 1.02)
        M[gy.ravel()[d], gx.ravel()[d]] = w[0] + k[:, d].T @ np.array([w[1] - w[0], w[2] - w[0]])
    vuoti = np.isnan(M[..., 0]); i = nd.distance_transform_edt(vuoti, return_distances=False, return_indices=True); M = M[i[0], i[1]]
    S = M[:, ::-1]; X, Z, P = (M[..., 0] - S[..., 0]) / 2, (M[..., 1] + S[..., 1]) / 2, (M[..., 2] + S[..., 2]) / 2   # tolta la torsione della posa
    lato = np.empty_like(X); riga = np.arange(q) > 235
    for davanti in (True, False):                       # la curva del petto (o della schiena) svolta in piano: le lettere di lato non si stringono
        z = (riga == davanti)[:, None] & ~vuoti & (Z > 1.18) & (Z < 1.38); bordi = np.arange(0, .24, .01)
        prof = np.array([np.median(P[z & (np.abs(X) >= a) & (np.abs(X) < a + .01)]) if (z & (np.abs(X) >= a) & (np.abs(X) < a + .01)).any() else np.nan for a in bordi])
        ok = ~np.isnan(prof); prof = nd.gaussian_filter1d(np.interp(bordi, bordi[ok], prof[ok]), 1.5)
        arco = np.r_[0, np.cumsum(np.hypot(.01, np.diff(prof)))]
        l = np.sign(X) * np.interp(np.abs(X), bordi, arco); lato[riga == davanti] = l[riga == davanti]
    lato[~riga] *= -1
    np.savez_compressed(FORMA, lato=(lato * 1e4).astype(np.int16), alto=(Z * 1e4).astype(np.int16))
    print("forma", FORMA, "lato", lato[~vuoti].min(), lato[~vuoti].max(), "alto", Z[~vuoti].min(), Z[~vuoti].max())


def piombo():
    """Lato e altezza in pixel di stampa (11 al centimetro), a piena grandezza."""
    f = np.load(FORMA); g = (np.mgrid[0:N, 0:N] + .5) / 4 - .5
    return [nd.map_coordinates(f[k].astype(np.float32) * .11, g, order=1, mode="nearest") for k in ("lato", "alto")]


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


RIGHE = ((0, 44, (206, 84, 44)), (50, 88, (232, 160, 62)), (94, 122, (240, 208, 128)), (128, 150, (66, 142, 146)), (156, 170, (30, 62, 84)))


def veste(pieghe, orlo, xx, base, bordo=None, melange=0., davanti=None, dietro=None, raglan=None, righe=None,
          marinare=None, sotto=None, fianchi=None, lavata=0., taschino=False):
    """davanti / dietro: (stampa, larga, quanto sotto il collo[, spostata verso il cuore]), in pixel: circa 11 per centimetro."""
    yy = np.mgrid[0:N, 0:N][0]; torso = (xx > 640) & (xx < 1400)
    caso = np.random.default_rng(7); rum = lambda s: nd.gaussian_filter(caso.normal(0, 1, (N, N)).astype(np.float32), s)
    fino, fili = rum(.8), rum((.9, 4.5)) + .7 * rum((4, 1.)); fino /= fino.std(); fili /= fili.std()
    lato, alto = piombo()
    alb = np.broadcast_to(np.array(base, np.float32), (N, N, 3)).copy()
    if raglan:                                          # la manica colorata arriva al collo, tagliata in diagonale
        t = np.where(yy > 965, (yy - 965) / 185., (965 - yy) / 250.)
        alb[(~torso & (yy < 1300)) | (torso & (t < 1) & (np.abs(xx - 1024) > 92 + 180 * t))] = raglan
    for a, b, c in righe or ():                         # girano attorno al petto: davanti e dietro alla stessa distanza dall'ascella
        d = alto[1165, 1024] - alto                     # la stessa altezza tutto attorno
        alb[torso & (d >= a) & (d < b)] = np.array(c) / 255.
    giu_ = alto[1165, 1024] - alto                          # pixel di stampa sotto l'ascella
    ombra = np.ones((N, N), np.float32)
    if marinare:                                        # righe da 1 cm ogni 2,6, dal petto in giu'; sulle maniche seguono il braccio
        m = (torso & (giu_ > -45) & (np.mod(giu_ + 45, 29) < 11)) | (~torso & (yy > 985) & (yy < 1112) & (np.mod(yy - 985, 29) < 11))
        alb[m] = marinare
    if sotto:                                           # due colori a blocchi, con la cucitura
        alb[torso & (giu_ > 40)] = sotto; ombra *= 1 - .35 * (torso & (np.abs(giu_ - 40) < 1.6))
    if fianchi:                                         # maglia tecnica: pannelli ai lati e cucitura piatta
        bordo_ = 214 + 14 * np.cos(giu_ / 90.) + .9 * np.clip(20 - giu_, 0, 60); alb[torso & (np.abs(lato) > bordo_) & (giu_ > -20)] = fianchi
        ombra *= 1 - .3 * (torso & (np.abs(np.abs(lato) - bordo_) < 1.5) & (giu_ > -20))
    if lavata:                                          # tinta in capo: chiazze larghe e creste scolorite
        g = rum(26) ; g2 = rum(7); g = g / g.std() + .5 * g2 / g2.std()
        alb *= (1 + lavata * g + 1.6 * lavata * np.clip(pieghe - 1, -.3, .3) / .15)[..., None]
    if taschino:                                        # 10 x 11,5 cm, sul cuore, punta bassa; cuciture e ombra, niente colore diverso
        u, w = lato - 92, alto[1042, 1024] - 92 - alto
        fuori = np.maximum(np.maximum(np.abs(u) - 54, -w), w - 118 + np.abs(u) * .28) * np.where(yy >= 940, 1, np.nan)
        fuori = np.where(torso & np.isfinite(fuori), fuori, 99.)
        ombra *= 1 - .30 * np.exp(-(fuori / 1.6) ** 2) - .16 * np.exp(-((fuori - 3) / 4.) ** 2) * (w > 4)
        ombra *= 1 - .22 * ((fuori < -5) & (fuori > -7)) - .22 * ((np.abs(w - 20) < 1.1) & (fuori < 0))
    alb *= (1 + .018 * fino + melange * fili)[..., None]
    for st, giu in ((davanti, False), (dietro, True)):
        if not st: continue
        (im, larga, y), x0 = st[:3], (st[3:] or (0,))[0]; h = larga * im.height / im.width; su = alto[905 if giu else 1042, 1024] - y
        im = im.resize((larga * 3, round(h * 3)), Image.LANCZOS)
        p = np.pad(np.asarray(im, np.float32) / 255, ((9, 9), (9, 9), (0, 0))); p[..., :3] *= p[..., 3:]
        p = nd.gaussian_filter(p, (1, 1, 0))
        z = torso & ((yy < 940) if giu else (yy >= 940)) & (np.abs(lato - x0) < larga / 2 + 2) & (alto < su + 2) & (alto > su - h - 2)
        q = np.stack([(su - alto[z]) * 3 + 8.5, (lato[z] - x0 + larga / 2) * 3 + 8.5])
        p = np.stack([nd.map_coordinates(p[..., k], q, order=1) for k in range(4)], 1)
        usura = .97 * (1 - .10 * np.clip(np.abs(fino[z]) - 1.3, 0, 1))[:, None]     # lavata qualche volta
        alb[z] = alb[z] * (1 - p[:, 3:] * usura) + p[:, :3] * usura
    b = np.array(bordo or [x * .93 for x in base], np.float32) * (1 + .1 * np.sin(xx * 1.05))[..., None]
    return np.clip((alb * (1 - orlo) + b * orlo) * ombra[..., None] * (np.clip(pieghe, .25, 1.25) ** 1.15)[..., None], 0, 1)


GIALLO = (.80, .80, .06)      # un bianco sopra .80 al sole si brucia e perde le pieghe
# per il negozio dell'usato
USATE = {
    "uccio_maglietta": lambda: dict(base=(.66, .665, .675), bordo=(.11, .17, .29), melange=.05, davanti=(college(), 372, 78)),
    "uccio_maglietta_palestra": lambda: dict(base=(.79, .79, .775), davanti=(palestra(), 305, 85)),
    "uccio_maglietta_festa": lambda: dict(base=GIALLO, davanti=(festa(), 290, 88), dietro=(staff(), 350, 185)),
    "uccio_maglietta_surf": lambda: dict(base=(.80, .75, .645), righe=RIGHE, davanti=(surf(), 330, 310)),
    "uccio_maglietta_baseball": lambda: dict(base=(.79, .78, .755), bordo=(.11, .17, .29), raglan=(.11, .17, .29), davanti=(baseball(), 370, 95)),
    "uccio_maglietta_torneo": lambda: dict(base=(.07, .33, .19), davanti=(torneo(), 285, 90), dietro=(dieci(), 280, 175)),
    "uccio_maglietta_officina": lambda: dict(base=(.10, .15, .27), davanti=(officina(False), 260, 100), dietro=(officina(True), 360, 180)),
    "uccio_maglietta_concerto": lambda: dict(base=(.075, .075, .08), davanti=(concerto(), 300, 88), dietro=(date(), 320, 165)),
    "uccio_maglietta_souvenir": lambda: dict(base=(.79, .79, .78), bordo=(.16, .50, .52), davanti=(souvenir(), 295, 88)),
}

# per il negozio normale. CIELO e' la catena di abbigliamento del gioco.
NUOVE = {
    "uccio_maglietta_taschino": lambda: dict(base=(.80, .80, .79), bordo=(.77, .77, .76), taschino=True),
    "uccio_maglietta_cielo": lambda: dict(base=(.07, .07, .075), davanti=(scritta("cielo", BIANCO, "Comfortaa-Bold"), 62, 85, 92)),
    "uccio_maglietta_righe": lambda: dict(base=(.80, .785, .74), marinare=(.09, .13, .24)),
    "uccio_maglietta_blocchi": lambda: dict(base=(.80, .77, .69), bordo=(.13, .26, .21), sotto=(.13, .26, .21)),
    "uccio_maglietta_controra": lambda: dict(base=(.79, .75, .66), davanti=(scritta("controra", (38, 64, 52), "PaytoneOne"), 92, 88, 88), dietro=(controra(), 330, 165)),
    "uccio_maglietta_lavata": lambda: dict(base=(.235, .24, .25), lavata=.045, davanti=(scritta("GALATINA", (150, 150, 148), "Montserrat", spazio=150, grasso=17), 170, 120)),
    "uccio_maglietta_coordinate": lambda: dict(base=(.46, .52, .43), davanti=(scritta("40\u00b010'N  18\u00b010'E", (240, 236, 222)), 190, 120)),
    "uccio_maglietta_tecnica": lambda: dict(base=(.10, .105, .115), fianchi=(.70, .80, .06), davanti=(scritta("cielo sport", (214, 236, 40), "Comfortaa-Bold"), 88, 85, 88)),
    "uccio_maglietta_scirocco": lambda: dict(base=(.62, .25, .15), davanti=(scritta("SCIROCCO", (240, 228, 204), "Antonio-Bold", alta=1.7), 290, 95)),
}
MAGLIETTE = {**USATE, **NUOVE}


def main():
    a, pos, fuori = sys.argv[1:], [], os.path.join(QUI, "..", "Assets/Salento/Resources/Salento/Personaggi")
    while a:
        x = a.pop(0)
        if x == "--fuori": fuori = a.pop(0)
        elif x == "--forma": return forma(a.pop(0))
        else: pos.append(x)
    if not pos: sys.exit(__doc__)
    c, r, st, pieghe, orlo, xx = stoffa_e_rilievo(pos[0])
    pelle = np.clip(c * np.array([.8213, .7625, .7717], np.float32), 0, 1)      # il colore delle mani di Uccio
    for k in pos[1:] or MAGLIETTE:
        v = pelle * (1 - st) + veste(pieghe, orlo, xx, **MAGLIETTE[k]()) * st
        d = os.path.join(fuori, k + "_tex"); os.makedirs(d, exist_ok=True)
        for q, im in (("color", v), ("normal", r)):
            Image.fromarray((im * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(os.path.join(d, "m019_body_%s.png" % q))
        print("fatta", d)


if __name__ == "__main__":
    main()
