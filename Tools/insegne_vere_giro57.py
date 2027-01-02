"""Le insegne di Otranto rifatte, seconda parte (cinquantasettesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("otranto_gammaliello")
def f():
    """Trattoria: un pezzo di casa, coi coppi di terracotta sopra e il nome dipinto sulla calce."""
    strada((3.2, 1.5))
    z = pannello(rotta(2.80, .980, .008, .07, 3), vero("plastered_wall", 1.3, tinge=(.86, .78, .62), forza=.6, luce=1.3), .030, .010, y=-.170, smusso=.004)
    cot = [granuloso(a, b, 20, .002) for a, b in (((.52, .21, .10), (.40, .15, .07)), ((.60, .28, .15), (.46, .19, .10)), ((.46, .18, .09), (.34, .12, .06)))]
    for j, (y, n, pr) in enumerate(((.600, 17, .012), (.440, 18, .050))):
        for k in range(n):
            x = (k - (n - 1) / 2) * .164
            sagomato([[(-.066, .11), (-.076, -.09), (-.05, -.118), (0, -.128), (.05, -.118), (.076, -.09), (.066, .11)]], .075, cot[(k * 7 + j) % 3], pr + .0004 * (k % 3), .034, x, y)
    roso = sbiadito(col("mattone"), (.80, .70, .54), .16, 12)
    piatta("Gammaliello", OLEO, 0, -.010, z, 2.30, .380, roso)
    piatta("CUCINA SALENTINA", JOSEFINO, 0, -.400, z, 1.60, .125, sbiadito(col("petrolio"), (.80, .70, .54), .14, 12))


@insegna("otranto_cobo_dei_mori")
def f():
    """Bar in grotta: l'imboccatura di roccia, il buio dentro e le lettere d'oro che si accendono."""
    strada((3.2, 1.5), sole=.8, alone=.35)
    roc = vero("sandstone_cracks", 1.0, tinge=(.50, .43, .33), forza=.75, luce=.95)
    a = rotta(2.90, 1.30, .035, .16, 5)
    b = curva([(-1.16, -.44), (-1.22, -.05), (-1.00, .30), (-.52, .46), (.10, .41), (.62, .48), (1.08, .26), (1.20, -.10), (1.12, -.46), (.40, -.50), (-.50, -.47)])
    b = b if area(b) > 0 else b[::-1]
    sagomato([a], .010, liscio((.012, .010, .012), .8, 0, 0), .006, .001)
    sagomato([a, largo_(b, .10)[::-1]], .110, roc, .012, .035)
    sagomato([largo_(b, .12), b[::-1]], .060, vero("sandstone_cracks", .8, 90, tinge=(.40, .33, .25), forza=.75, luce=.8), .012, .024)
    oro = metallo("oro", .25, .1, .2)
    lu = acceso((1, .58, .18), 1.7)
    retro("COVO", RYE, 0, .175, .018, 1.20, .270, oro, lu, d=.018, stacco=.022)
    retro("dei MORI", RYE, 0, -.125, .018, 1.72, .270, oro, lu, d=.018, stacco=.022)
    piatta("caffè · aperitivi", RYE, 0, -.365, .0172, 1.06, .095, pittura("ocra", .02))


@insegna("otranto_fotoglafia_bazar")
def f():
    """Fotografo: tre istantanee appese al filo con le mollette, e il nome sviluppato dentro."""
    strada((3.2, 1.5))
    tubo([(-1.47, .610, .030), (-.5, .545, .034), (.5, .545, .034), (1.47, .610, .030)], .007, corda_())
    for i, (t, font, x, g, sfondo, c, n) in enumerate((("Foto", PACIFICO, -.985, -4, "acqua", "bianco", "foto"), ("grafia", PACIFICO, 0, 2, "salmone", "bianco", "stampe"), ("& Bazar", PACIFICO, .985, 5, "ocra", "notte", "tutto il resto"))):
        y = -.030
        z = pannello(rett(.920, 1.080, .012), liscio(col("bianco"), .45, .3, .1), .008, .022, x=x, y=y, gradi=g, smusso=.002)
        p = spostata([(0, .090)], x, y, g)[0]
        zf = pannello(rett(.800, .740, .004), liscio(col(sfondo), .12, .9, .05), .002, z, x=p[0], y=p[1], gradi=g, smusso=.0005)
        piatta(t, font, *p, zf, .700, .330, pittura(c, .02), gradi=g)
        q = spostata([(0, -.405)], x, y, g)[0]
        piatta(n, CAVEAT, *q, z, .66, .125, pittura("notte", .02), gradi=g)
        for s in (-1, 1):
            m = spostata([(s * .28, .550)], x, y, g)[0]
            scatola(.045, .165, .030, vero("coated_pine_02", .4, 90, luce=1.3), *m, .026, .004, g)


@insegna("otranto_canal_d_otlanto")
def f():
    """Idee regalo: la carta nautica col mare stretto fra due coste, i fondali e la rotta tratteggiata."""
    strada((3.2, 1.4))
    a = rett(2.88, 1.16, .01)
    z = pannello(a, liscio((.62, .80, .84), .8, .05, .2), .022, .010)
    ter, rig = liscio(col("sabbia"), .8, .05, .1), pittura("azzurro", .05)
    ovest = curva([(-1.9, .9), (-1.06, .9), (-1.10, .34), (-.96, .10), (-1.08, -.18), (-1.00, -.42), (-1.16, -.9), (-1.9, -.9)])
    est = curva([(1.9, .9), (1.12, .9), (1.18, .40), (1.04, .22), (1.16, -.06), (1.02, -.30), (1.14, -.9), (1.9, -.9)])
    for q in (ovest, est):
        q = q if area(q) > 0 else q[::-1]
        for k, d in enumerate((.135, .075)):
            b = largo_(q, d)
            for v in margine([b, largo_(q, d - .007)[::-1]], 0, .0005, dentro=largo_(a, -.02)):
                sagomato([v], .0006, rig, z + .0001 * k, .0001)
        ritaglia([q], a, ter, z + .0006, bordo=-.020)
    filetto(a, .020, .008, pittura("notte", .03), z + .0016)
    for k in range(18):
        x = -.82 + .098 * k
        scatola(.052, .010, .0006, pittura("rosso", .03), x, -.300 + .05 * math.sin(k * .5), z + .001, 0, 14 * math.cos(k * .5))
    figura_("compass", 1.265, -.400, z + .0016, .230, pittura("notte", .03))
    piatta("Canal d'Otranto", PLAYFAIR, 0, .130, z + .002, 1.86, .290, pittura("notte", .03))
    piatta("idee regalo", PLAYFAIR, 0, -.455, z + .002, .78, .110, pittura("carminio", .03))


@insegna("otranto_la_carina_idrusa")
def f():
    """Trattoria: il cammeo della nonna, ovale di corallo col giro di perle."""
    strada((3.2, 1.5))
    sagomato([ovale(1.44, .690, 160)], .030, metallo("oro", .22, .1, .25), .010, .010)
    z = pannello(ovale(1.25, .530, 150), liscio((.62, .17, .11), .18, .8, .05), .050, .036, smusso=.034)
    perla = liscio((.90, .86, .78), .14, 1., 0)
    e = ovale(1.345, .610, 200)
    for x, y, _ in perle([e + [e[0]]], .098):
        borchia(x, y, .050, .043, perla)
    cre = liscio(col("panna"), .4, .3, 0)
    scritta("La Carina", PARISIENNE, 0, .195, z, 1.30, .270, cre, d=.007, grasso=.006, smusso=.002)
    scritta("Idrusa", PARISIENNE, 0, -.095, z, 1.36, .350, cre, d=.007, grasso=.006, smusso=.002)
    piatta("cucina salentina", CINZEL, 0, -.355, z, .96, .085, cre, peso=800)


@insegna("otranto_gelato_natulale")
def f():
    """Gelateria: la palettina di legno della coppetta, lunga tre metri, col nome a stampo verde."""
    strada((3.2, 1.2))
    a = coricato([(-1.47, .0), (-1.44, .25), (-1.20, .40), (-.80, .41), (-.30, .33), (.20, .30), (.80, .37), (1.20, .41), (1.43, .28), (1.47, .0)])
    a = a if area(a) > 0 else a[::-1]
    z = pannello(a, vero("oak_veneer_01", 1.6, tinge=(.82, .66, .44), forza=.6, luce=1.5), .034, .010, smusso=.012)
    ver = sbiadito(col("bosco"), (.74, .58, .36), .10, 16)
    piatta("Gelato Naturale", FREDOKA, 0, .055, z, 2.20, .300, ver)
    piatta("gelati · spumoni", FREDOKA, 0, -.190, z, 1.10, .110, sbiadito(col("mattone"), (.74, .58, .36), .08, 16))
    for s in (-1, 1):
        figura_("linden-leaf", s * 1.290, .0, z, .180, ver, gradi=-30 * s)


@insegna("otranto_junala")
def f():
    """Abbigliamento: un sipario di velluto blu notte, coi fiocchi dorati e il nome ricamato davanti."""
    strada((3.2, 1.45))
    tenda(2.86, 1.10, stoffa("notte", .3, .1), 0, -.040, .010, 27, .050)
    tornio_x([(0, -1.48), (.040, -1.46), (.040, -1.42), (.020, -1.40), (.020, 1.40), (.040, 1.42), (.040, 1.46), (0, 1.48)], metallo("ottone", .2, .1, .2), 0, .560, .060)
    oro = metallo("oro", .22, .1, .2)
    scritta("Junala", GREAT, -.02, .050, .104, 1.80, .600, oro, d=.014, grasso=.012, smusso=.004)
    zt = pannello(nastro(1.70, .190, .08), pittura("crema", .1), .010, .100, y=-.410, smusso=.002)
    piatta("moda donna · uomo", JOSEFINO, 0, -.410, zt, 1.24, .105, pittura("notte", .03))


@insegna("otranto_l_otrandina")
def f():
    """Abbigliamento: il corsivo al neon rosa su una lastra color prugna, coi fili in vista."""
    strada((3.2, 1.4), sole=.55, cielo=.6, alone=.75)
    a = ovale(1.44, .580, 160, .45)
    z = pannello(a, liscio((.075, .016, .050), .25, .7, .1), .030, .010, smusso=.008)
    scritta_neon("L'Otrantina", PACIFICO, 0, .090, z + .030, 2.30, "rosa", .0105, 3.)
    neon([[(-1.10, -.215), (-.3, -.245), (.5, -.215), (1.10, -.240)]], col("fucsia"), z + .026, .008, forza=3.)
    piatta("moda donna · uomo", MONT, 0, -.400, z, 1.26, .105, pittura("rosa", .02), peso=700)


@insegna("otranto_nirogi")
def f():
    """Idee regalo: una striscia di carta piegata a triangoli, ogni faccia prende la luce a modo suo."""
    strada((3.2, 1.35))
    r = random.Random(7)
    toni = [liscio(tuple(v * k for v in col("rosso")), .6, .15, .05) for k in (.62, .80, 1.0, 1.25, .9)]
    su = [(-1.45 + .2900 * k, .47 + r.uniform(-.06, .08)) for k in range(11)]
    giu = [(-1.45 + .2900 * k, -.47 + r.uniform(-.08, .06)) for k in range(11)]
    me = [(-1.305 + .2900 * k, r.uniform(-.14, .14)) for k in range(10)]
    for k in range(10):
        for i, t in enumerate(([su[k], me[k], su[k + 1]], [giu[k], giu[k + 1], me[k]], [su[k], giu[k], me[k]], [su[k + 1], me[k], giu[k + 1]])):
            sagomato([t if area(t) > 0 else t[::-1]], .016, toni[(k * 3 + i * 2 + k // 2) % 5], .010 + .0006 * i, .0008)
    scritta("NIROGI", BEBAS, 0, .060, .0295, 1.96, .470, pittura("bianco", .04), d=.012, stacco=.004, spazio=.05)
    piatta("idee regalo", BEBAS, 0, -.295, .0295, .96, .130, pittura("bianco", .03), spazio=.06)


@insegna("otranto_tower_o_clock_mininanie")
def f():
    """Idee regalo: lettere nere da orologiaio, e la O è un orologio vero fermo alle dieci e dieci."""
    strada((3.2, 1.5))
    ner, ott = pittura("nero", .1, lucido=.5), metallo("ottone", .22, .15, .25)
    scritta("TOWER", LIMELIGHT, -.440, .400, .010, 1.66, .330, ner, d=.030, stacco=.012)
    x, y, R = -1.030, -.200, .390
    sagomato([poligono(90, R), poligono(90, R - .050)[::-1]], .070, ott, .010, .014, x, y)
    sagomato([poligono(90, R - .02)], .020, liscio(col("panna"), .15, .8, .1), .010, .002, x, y)
    for k in range(12):
        a = math.radians(30 * k)
        scatola(.018 if k % 3 else .030, .050 if k % 3 else .075, .001, ner, x + .285 * math.sin(a), y + .285 * math.cos(a), .0304, 0, -30 * k)
    for g, l, w in ((-55, .165, .034), (60, .250, .022)):
        a = math.radians(-g)
        scatola(w, l, .006, ner, x + l / 2 * math.sin(a), y + l / 2 * math.cos(a), .034 + .004 * (g > 0), .001, g)
    borchia(x, y, .044, .024, ott)
    scritta("'CLOCK", LIMELIGHT, .440, -.200, .010, 1.96, .420, ner, d=.030, stacco=.012)
    zt = pannello(rett(1.06, .180, .01), ott, .012, .010, x=.960, y=.400)
    piatta("idee regalo", LIMELIGHT, .960, .400, zt, .86, .110, ner)


@insegna("otranto_oggetdistica")
def f():
    """Idee regalo: dodici lettere spaiate, prese una qua e una là, sistemate su due mensole."""
    strada((3.2, 1.6))
    leg = vero("wood_table", 1.2, tinge=(.50, .30, .15), forza=.5, luce=1.1)
    fonts = (ABRIL, BUNGEE, RYE, PAYTONE, CINZEL, ALFA, LIMELIGHT, ARCHIVO, SANCREEK, CHANGO, GRAVITAS, LILITA)
    colori = ("carminio", "ocra", "petrolio", "crema", "bosco", "arancio", "notte", "fucsia", "mattone", "acqua", "nero", "giallo")
    for y in (.130, -.460):
        scatola(2.86, .060, .170, leg, 0, y, .010, .006)
    for k, (l, m, c) in enumerate(zip("OGGETTISTICA", fonts, colori)):
        x, y = -1.120 + .448 * (k % 6), .162 if k < 6 else -.428
        h = (.42, .38, .46, .40, .44, .39, .45, .40, .46, .38, .44, .42)[k]
        b = lettere(testo=l, font=m, larg=.400, alt=h, tondo=.001, allarga=.004)
        alto = max(p[1] for q in b for p in q) - min(p[1] for q in b for p in q)
        sagomato(b, .070, pittura(c, .15, lucido=.5), .060 + .01 * (k % 3), .006, x, y + alto / 2)
    z = pannello(rett(1.16, .190, .01), pittura("crema", .2, legno=True), .018, .010, y=-.645)
    piatta("idee regalo", CAVEAT, 0, -.645, z, .90, .140, pittura("carminio", .03))


@insegna("otranto_maiolano")
def f():
    """Gioielleria: la lastra d'ottone incisa a bulino, montata sul velluto nero."""
    strada((3.2, 1.3))
    z = pannello(rett(2.88, 1.06, .01), stoffa((.020, .018, .020), .2, .05), .030, .010, orlo=metallo("ottone", .2, .1, .2), largo=.030)
    ott = metallo("oro", .22, .1, .3)
    inciso(smussata(2.50, .700, .14), [("Maiolano", YESEVA, 0, .070, 1.84, .300, None), ("oro · argento", YESEVA, 0, -.215, .92, .100, None)], ott, liscio((.030, .018, .010), .6, 0, 0), z=z + .001, d=.030, prof=.010)
    zb = z + .0312
    filetto(smussata(2.50, .700, .14), .035, .006, liscio((.030, .018, .010), .6, 0, 0), zb)


@insegna("otranto_remix_bijoox")
def f():
    """Bigiotteria: le colonnine dell'equalizzatore accese a colori, e il nome che ci salta davanti."""
    strada((3.2, 1.45), sole=.7, cielo=.75, alone=.35)
    z = pannello(rett(2.90, 1.22, .03), liscio((.016, .016, .022), .3, .6, .1), .030, .010)
    alte = (3, 5, 8, 6, 4, 7, 9, 7, 5, 6, 8, 9, 6, 4, 6, 8, 5, 7, 4, 3)
    mat = [acceso(col(c), 1.0) for c in ("menta", "acqua", "azzurro", "viola", "fucsia", "fucsia")]
    spe = liscio((.045, .045, .060), .4, .2, 0)
    for i, h in enumerate(alte):
        for j in range(10):
            o = scatola(.112, .072, .006, mat[min(5, j // 2)] if j < h else spe, -1.330 + .140 * i, -.455 + .100 * j, z, .002)
            if j < h:
                LUCI.append(o)
    nero = liscio((.016, .016, .022), .3, .6, .1)
    zb = pannello(rett(2.90, .470, .02), nero, .030, z + .008, y=.030)
    scritta("REMIX BIJOUX", AUDIO, 0, .085, zb, 2.56, .225, pittura("bianco", .03), d=.014)
    piatta("oro · argento", AUDIO, 0, -.120, zb, .96, .090, pittura("menta", .02))


@insegna("otranto_sofush")
def f():
    """Friggitoria: la prima pagina del giornale in cui si incarta il fritto, col nome nel titolone."""
    strada((3.2, 1.45))
    a = spostata(rotta(2.80, 1.18, .010, .05, 15), 0, 0, -1.5)
    z = pannello(a, vero("rough_linen", 1.6, tinge=(.86, .82, .72), forza=.6, luce=1.9, sporco=.25), .006, .012, smusso=.001)
    ner = sbiadito((.030, .028, .028), (.66, .62, .53), .16, 18)
    gr = lambda t, font, x, y, w, h, m=ner: piatta(t, font, *spostata([(x, y)], 0, 0, -1.5)[0], z, w, h, m, gradi=-1.5)
    gr("PIZZE · RUSTICI · PANZEROTTI", OSWALD, 0, .475, 1.90, .100)
    for y in (.535, .400):
        p = spostata([(0, y)], 0, 0, -1.5)[0]
        scatola(2.62, .010, .0006, ner, *p, z, 0, -1.5)
    gr("SO FISH", ABRIL, 0, .130, 2.44, .430)
    gr("edizione fritta", PLAYFAIR, 0, -.185, .96, .110, sbiadito(col("rosso"), (.66, .62, .53), .1, 18))
    for c in range(5):
        for k in range(6):
            p = spostata([(-1.10 + .55 * c - (.06 if k == 5 else 0), -.290 - .042 * k)], 0, 0, -1.5)[0]
            scatola(.46 - (.12 if k == 5 else 0), .014, .0006, ner, *p, z, 0, -1.5)
    unto = liscio((.50, .36, .14), .25, .4, 0)
    for x, y, q in ((1.16, .30, .09), (1.27, .14, .04), (-1.22, .02, .055)):
        sagomato([curva([((q + .012 * math.sin(3 * t)) * math.cos(t), q * .8 * math.sin(t)) for t in (2 * math.pi * k / 12 for k in range(12))])], .0005, unto, z + .0002, .0001, x, y)


@insegna("otranto_sumner")
def f():
    """Borse da spiaggia: sei lettere tagliate a fasce, dal giallo del sole al blu dell'acqua."""
    strada((3.2, 1.35))
    fasce = (("giallo", .235, .60), ("arancio", .110, .222), ("rosso", -.010, .097), ("fucsia", -.120, -.023), ("viola", -.60, -.133))
    for l, x, al, _ in in_fila("SUMMER", TITAN, 2.84, .600, .040):
        b = lettere(testo=l, font=TITAN, larg=9, alt=al, tondo=.001)
        sagomato(margine(b, .022, .004), .040, pittura("crema", .1, lucido=.4), .010, .006, x, .090)
        for i, (c, y0, y1) in enumerate(fasce):
            k = al / .6
            pezzi = margine(b, 0, .0005, dentro=[(-.6, y0 * k), (.6, y0 * k), (.6, y1 * k), (-.6, y1 * k)])
            if pezzi:
                sagomato(pezzi, .010, pittura(c, .08, lucido=.5), .0515, .002, x, .090)
    sul_muro("borse · accessori", LILITA, 0, -.430, 1.66, .165, pittura("petrolio", .05))


@insegna("otranto_idlo")
def f():
    """Bar: quattro lettere piegate nel tubo dell'acqua, coi raccordi d'ottone ai giunti."""
    strada((3.2, 1.45))
    tub, ott = pittura("azzurro", .18, lucido=.6), metallo("ottone", .22, .15, .25)
    r, t, b = .048, .480, -.260
    linee = ([(-1.20, t), (-1.20, b)], [(.020, b), (.020, t), (.540, t), (.540, .100), (.020, .100)], [(.860, b), (.860, t), (1.400, t), (1.400, b), (.860, b)])
    for a in linee:
        chiuso = a[0] == a[-1]
        p = raccorda(a, .130) if not chiuso else raccorda([((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)] + a[1:] + [((a[0][0] + a[1][0]) / 2, (a[0][1] + a[1][1]) / 2)], .130)
        tubo([(x, y, .070) for x, y in p], r, tub, morbido=False)
    tubo([(.300, .100, .070), (.540, b, .070)], r, tub, morbido=False)
    tubo([(-.860, b, .070), (-.860, t, .070)], r, tub, morbido=False)
    tubo([(x, y, .070) for x, y in raccorda([(-.920, t), (-.290, t), (-.290, b), (-.920, b)], .300, 14)], r, tub, morbido=False)
    for x, y in ((-1.20, t), (-1.20, b), (.020, b), (.540, b), (.300, .100), (-.860, .110), (-.860, b), (.860, .110), (1.400, .110)):
        tornito([(.064, -.040), (.064, .040)], ott, x, y, .070, n=24)
    tubo([(-1.47, -.440, .060), (1.47, -.440, .060)], .030, metallo("rame", .25, .2, .3), morbido=False)
    zt = pannello(rett(2.40, .210, .03), pittura("bianco", .15, lucido=.5), .016, .092, y=-.440)
    piatta("caffè · cornetti · pasticciotti", FREDOKA, 0, -.440, zt, 2.08, .125, pittura("blu", .03))


@insegna("otranto_sdop_art")
def f():
    """Borse dipinte: lo stop allungato, coi colori schizzati sopra da qualcuno che non si è fermato."""
    strada((3.2, 1.45))
    a = smussata(2.88, 1.24, .36)
    z = pannello(a, pittura("rosso", .2, lucido=.5), .024, .010, filo=pittura("bianco", .05), dentro=.045, spesso=.034)
    r = random.Random(14)
    for i, (x, y, q, c) in enumerate(((-1.04, .24, .16, "giallo"), (1.02, -.22, .18, "azzurro"), (.96, .36, .10, "menta"), (-.90, -.36, .11, "fucsia"))):
        n = 26
        p = curva([((q * (1 + (.55 if k % 2 == 0 and r.random() < .6 else 0) + r.uniform(-.1, .1))) * math.cos(2 * math.pi * k / n), (q * (1 + (.45 if k % 2 == 0 and r.random() < .5 else 0))) * math.sin(2 * math.pi * k / n)) for k in range(n)])
        ritaglia([spostata(largo_(p, 0), x, y)], a, pittura(c, .03, lucido=.8), z + .001 + .0003 * i, d=.003, bordo=-.02)
        for _ in range(7):
            g, d = r.uniform(0, 6.28), r.uniform(1.7, 2.6) * q
            ritaglia([spostata(poligono(14, r.uniform(.010, .024)), x + d * math.cos(g), y + .8 * d * math.sin(g))], a, pittura(c, .03, lucido=.8), z + .003 + .0002 * i, d=.003, bordo=-.03)
    piatta("STOP", OVERPASS, -.440, .080, z + .0045, 1.20, .420, pittura("bianco", .06), peso=900)
    piatta("Art", KNEWAVE, .580, .090, z + .0045, .80, .420, pittura("giallo", .04), gradi=6)
    piatta("borse · accessori", OVERPASS, 0, -.345, z + .0045, 1.26, .125, pittura("bianco", .03), peso=800)


@insegna("otranto_da_selgio")
def f():
    """Trattoria: la lavagna del giorno col bordo di legno, scritta col gesso da Sergio in persona."""
    strada((3.2, 1.45))
    z = pannello(rett(2.90, 1.24, .02), sbiadito((.030, .040, .036), (.085, .100, .092), .45, 5), .020, .010, orlo=vero("wood_table", .9, tinge=(.48, .29, .14), forza=.5), largo=.085, alto=.034)
    ge = lambda c="bianco": sbiadito(col(c), (.05, .06, .055), .26, 26)
    piatta("oggi cucina", CAVEAT, -.72, .390, z, .84, .140, ge("giallo"), gradi=2)
    piatta("Da Selgio", CAVEAT, 0, .080, z, 2.20, .420, ge())
    sagomato([riga(curva([(-1.05, -.200), (-.3, -.180), (.4, -.205), (1.05, -.175)], False), .016)], .0006, ge("salmone"), z, .0001)
    piatta("cucina salentina", CAVEAT, .10, -.355, z, 1.44, .160, ge("menta"), gradi=-1)
    figura_("double-fish", -1.060, -.345, z, .300, ge())
    figura_("tomato", 1.130, .400, z, .190, ge("salmone"))
    for x, c in ((.62, "bianco"), (.78, "giallo")):
        tubo([(x, -.600, .060), (x + .12, -.600, .062)], .013, liscio(col(c), .9, 0, 0), morbido=False)


@insegna("otranto_o_di_otlanto")
def f():
    """Scarpe e borse: la cintura di cuoio allacciata, e la O è la fibbia tonda d'ottone."""
    strada((3.2, 1.35))
    a = raccorda([(-1.10, -.240), (1.22, -.240), (1.47, 0), (1.22, .240), (-1.10, .240)], .050)
    z = pannello(a, vero("brown_leather", .8, tinge=(.42, .17, .065), lucido=.4, luce=1.1), .030, .030, smusso=.008)
    cuciti(largo_(a, -.032), pittura("crema", .03), z, .045, .0036)
    ott = metallo("ottone", .18, .1, .2)
    sagomato([ovale(.430, .430, 100), ovale(.285, .285, 100)[::-1]], .060, ott, .074, .018, -1.030, 0)
    sagomato([rett(.640, .050, .020)], .024, ott, .090, .008, -.860, 0)
    scatola(.120, .560, .030, vero("brown_leather", .6, tinge=(.28, .10, .04), lucido=.4), -.420, 0, .048, .008)
    for k in range(2):
        sagomato([poligono(24, .024)], .0008, pittura("nero", 0), z + .0002, .0001, 1.180 + .125 * k, 0)
    piatta("di Otranto", OLEO, .370, .010, z + .0003, 1.34, .290, pittura("crema", .04))
    sul_muro("scarpe · borse", OLEO, .370, -.400, 1.10, .150, pittura("cacao", .05))


@insegna("otranto_raggiandi")
def f():
    """Abbigliamento: mezzo sole fatto di stecche di legno giallo e arancio a raggiera."""
    strada((3.2, 1.6))
    y0 = -.440
    for k in range(21):
        g = 180 * (k + .5) / 21
        a = math.radians(g)
        lungo = 1 / math.sqrt((math.cos(a) / (1.44 if k % 2 == 0 else 1.28)) ** 2 + (math.sin(a) / (1.10 if k % 2 == 0 else .96)) ** 2)
        q = [(.20, -.016), (lungo, -.085), (lungo, .085), (.20, .016)]
        sagomato([spostata(q, 0, y0, g)], .022, pittura("giallo" if k % 2 == 0 else "arancio", .28, legno=True), .010 + .004 * (k % 2), .004)
    z = pannello(rett(2.90, .440, .03), pittura("bordeaux", .2, legno=True), .030, .036, y=-.430)
    piatta("RAGGIANTI", RIGHTEOUS, 0, -.375, z, 2.30, .235, pittura("crema", .04))
    piatta("moda donna · uomo", RIGHTEOUS, 0, -.565, z, 1.20, .092, pittura("giallo", .03))


@insegna("otranto_fisoddi")
def f():
    """Gelateria: sette ghiaccioli in fila, uno per lettera, e a uno hanno dato già un morso."""
    strada((3.2, 1.55))
    leg = vero("oak_veneer_01", .5, 90, tinge=(.82, .66, .44), forza=.6, luce=1.5)
    for k, (l, c) in enumerate(zip("FISODDI", ("rosso", "arancio", "giallo", "verde", "acqua", "azzurro", "fucsia"))):
        x, y = -1.230 + .410 * k, .190 + (.035 if k % 2 else -.015)
        sagomato([rett(.095, .420, .045)], .022, leg, .030, .006, x, y - .540)
        a = [(-.172, -.420), (.172, -.420)] + [(.172 * math.cos(math.pi * j / 20), .240 + .172 * math.sin(math.pi * j / 20)) for j in range(21)]
        if k == 5:
            a = max(margine([a], 0, .004, meno=[spostata(poligono(20, .075), .165, .385), spostata(poligono(20, .070), .055, .440)]), key=len)
        sagomato([largo_(a, 0)], .085, liscio(col(c), .10, 1., 0), .010, .038, x, y)
        scritta(l, TITAN, x, y - .030, .0952, None, .330, pittura("bianco", .02), d=.006, smusso=.002)
    z = pannello(rett(1.90, .190, .095), pittura("crema", .12, lucido=.4), .024, .058, y=-.560)
    piatta("gelati · spumoni", TITAN, 0, -.560, z, 1.46, .125, pittura("petrolio", .04))


@insegna("otranto_ai_basdioni")
def f():
    """Trattoria sulle mura: la pianta della fortezza vista dall'alto, coi quattro bastioni a punta."""
    strada((3.2, 1.55))
    a = [(-1.46, -.68), (-.98, -.60), (-.92, -.44), (-.30, -.44), (0, -.66), (.30, -.44), (.92, -.44), (.98, -.60), (1.46, -.68), (1.38, -.26), (1.22, -.20), (1.22, .20), (1.38, .26), (1.46, .68), (.98, .60), (.92, .44), (.30, .44), (0, .66), (-.30, .44), (-.92, .44), (-.98, .60), (-1.46, .68), (-1.38, .26), (-1.22, .20), (-1.22, -.20), (-1.38, -.26)]
    sagomato([a], .030, vero("sandstone_cracks", 1.0, tinge=(.58, .48, .34), forza=.75, luce=1.0), .010, .004)
    b = largo_(a, -.055)
    z = pannello(b, vero("sandstone_cracks", 1.5, tinge=(.82, .72, .54), forza=.75, luce=1.45), .030, .040, smusso=.006)
    ros = pittura("carminio", .15)
    piatta("AI BASTIONI", CINZEL, 0, .070, z, 2.12, .290, ros, peso=900)
    piatta("cucina salentina", CINZEL, 0, -.210, z, 1.34, .115, pittura("cacao", .1), peso=800)


@insegna("otranto_la_guglia")
def f():
    """Bar: la vetrata a tre punte, piombo nero e vetri colorati con la luce dietro."""
    strada((3.2, 1.6), sole=.7, cielo=.8, alone=.22)
    pio = liscio((.030, .030, .034), .5, .3, .1)
    def ogiva(w, b, h, x):
        R = w * .60
        p = [(x + w / 2 - R + R * math.cos(t), h + R * math.sin(t)) for t in (math.acos((R - w / 2) / R) * k / 14 for k in range(15))]
        return [(x - w / 2, b), (x + w / 2, b)] + p + [(2 * x - px, py) for px, py in p[-2::-1]]
    col_ = [acceso(tinta(c), .55) for c in ("#3f6fb5", "#8d3f9c", "#c9413d", "#e0a02f", "#4f9a6a", "#5fb3c4")]
    r = random.Random(6)
    forme = [ogiva(.960, -.700, .080, -.980), ogiva(1.000, -.700, .170, 0), ogiva(.960, -.700, .080, .980)]
    for i, a in enumerate(forme):
        sagomato([a], .030, pio, .010 + .0002 * i, .004)
        b = largo_(a, -.040)
        x0 = (i - 1) * .98
        for j in range(5):
            for k in range(3):
                x, y = x0 - .300 + .300 * k, -.560 + .300 * j
                cel = [(x - .141, y - .141), (x + .141, y - .141), (x + .141, y + .141), (x - .141, y + .141)]
                for v in dentro([cel], b):
                    LUCI.append(sagomato([v], .006, r.choice(col_), .0395, .002))
    z = pannello(rett(2.94, .440, .02), liscio(col("notte"), .25, .7, .05), .030, .050, y=-.250)
    scritta("La Guglia", GOTICO, 0, -.210, z, 1.86, .310, pittura("crema", .03), d=.010, smusso=.003)
    zt = pannello(rett(1.36, .160, .01), liscio(col("notte"), .25, .7, .05), .020, .050, y=-.580)
    piatta("caffè · aperitivi", META, 0, -.580, zt, 1.10, .100, pittura("oro", .02))


@insegna("otranto_gio_beachweer")
def f():
    """Costumi: la stoffa della camicia hawaiana, fiori grandi e foglie, tesa sul telaio."""
    strada((3.2, 1.45))
    a = rett(2.88, 1.22, .04)
    z = pannello(a, stoffa("acqua", .35, .1), .034, .010, smusso=.010)
    r = random.Random(5)
    for k, (x, y) in enumerate(((-1.20, .36), (-1.28, -.34), (1.22, .30), (1.14, -.40), (-.66, .52), (.62, -.56), (.60, .56), (-.70, -.56))):
        for g in range(0, 360, 60):
            ritaglia([goccia(x, y, .34, .085, g + 20 * k)], a, stoffa("bosco" if g % 120 else "petrolio", .2, .1), z + .0002 * (k % 3) + .0004 * (g % 120 > 0))
        if k < 7:
            for j, g in enumerate(range(0, 360, 72)):
                ritaglia([goccia(x, y, .200, .170, g + 31 * k)], a, stoffa(("salmone", "fucsia", "giallo")[k % 3], .2, .1), z + .0016 + .0002 * j)
            ritaglia([spostata(poligono(16, .030), x, y)], a, stoffa("crema", .2, .1), z + .0030)
    piatta("Giò", KAUSHAN, -.02, .250, z + .004, None, .340, pittura("bianco", .03), grasso=.012)
    piatta("Beachwear", KAUSHAN, 0, -.080, z + .004, 1.76, .340, pittura("bianco", .03), grasso=.010)
    piatta("scarpe · borse", FREDOKA, 0, -.375, z + .004, 1.00, .130, pittura("notte", .03))


@insegna("otranto_santamalea")
def f():
    """Bar: le luminarie della festa patronale, archi bianchi e lampadine di tutti i colori."""
    strada((3.2, 1.6), sole=.62, cielo=.7, alone=.45)
    leg = pittura("bianco", .2, legno=True)
    bu = [acceso(tinta(c), 2.4) for c in ("#ff3b2f", "#ffb02e", "#3fbf5a", "#3f86ff", "#ff5fa8")]
    def arco_(x, y, r, k=1.):
        return [(x + r * math.cos(math.pi * j / 30), y + r * k * math.sin(math.pi * j / 30)) for j in range(31)]
    linee = [arco_(x, -.02, .470, 1.) for x in (-.950, 0, .950)] + [arco_(x, -.02, .300, 1.) for x in (-.950, 0, .950)]
    for i, a in enumerate(linee):
        sagomato([riga(a, .034)], .020, leg, .010 + .003 * i, .002)
        for j, (x, y, _) in enumerate(perle([a], .088)):
            LUCI.append(tornito([(.019, .0), (.021, .016), (.014, .030), (0, .034)], bu[(j + i) % 5], x, y, .030 + .003 * i, "Z", 14))
    for y in (-.060, -.640):
        scatola(2.90, .040, .024, leg, 0, y, .034, .002)
        for j in range(33):
            LUCI.append(tornito([(.019, .0), (.021, .016), (.014, .030), (0, .034)], bu[j % 5], -1.408 + .088 * j, y, .058, "Z", 14))
    z = pannello(rett(2.84, .510, .01), pittura("blu", .15, lucido=.5), .020, .012, y=-.350)
    piatta("Santa Marea", LOBSTER, 0, -.285, z, 1.96, .310, pittura("bianco", .03))
    piatta("caffè · aperitivi", LOBSTER, 0, -.520, z, .96, .105, pittura("giallo", .03))


@insegna("otranto_blu_oceano")
def f():
    """Gioielleria: fogli blu ritagliati uno dentro l'altro, sempre più in fondo, e sul fondo l'oro."""
    strada((3.2, 1.45))
    est = rett(2.92, 1.26, .06)
    toni = ("celeste", "#5aa0cf", "azzurro", "#24619f", "blu", "notte")
    mat = [liscio(tinta(c) if c[0] == "#" else col(c), .75, .05, .03) for c in toni]
    n = len(toni)
    sagomato([est], .006, mat[-1], .010, .001)
    for i in range(n - 1):
        k = i / (n - 2)
        a, b = 1.385 - .215 * k, .560 - .155 * k
        buco = curva([((a + .050 * math.sin(3 * t + i * 1.3) + .020 * math.sin(7 * t + i)) * math.copysign(abs(math.cos(t)) ** .62, math.cos(t)), (b + .040 * math.sin(4 * t + i * 2.1)) * math.copysign(abs(math.sin(t)) ** .62, math.sin(t))) for t in (2 * math.pi * j / 40 for j in range(40))], True, 4)
        sagomato([est, largo_(buco, 0)[::-1]], .012, mat[i], .017 + .0165 * (n - 2 - i), .001)
    oro = metallo("oro", .22, .1, .2)
    scritta("Blu Oceano", POIRET, 0, .070, .017, 1.90, .280, oro, d=.016, stacco=.010, grasso=.008)
    piatta("oro · argento", POIRET, 0, -.210, .0168, .90, .100, pittura("oro", .02), grasso=.003)


@insegna("otranto_bippo")
def f():
    """Trattoria: la fiancata cromata della tavola calda, coi quadretti rossi e le lettere a palloncino."""
    strada((3.2, 1.4))
    cro = metallo("cromo", macchie=.1)
    for k in range(5):
        for s in (-1, 1):
            tornio_x([(0, -1.45), (.024, -1.43), (.024, 1.43), (0, 1.45)], cro, 0, s * (.345 + .052 * k), .020)
    z = pannello(rett(2.90, .560, .02), pittura("crema", .12, lucido=.6), .024, .010)
    ros = pittura("rosso", .1, lucido=.6)
    for j in range(2):
        for k in range(24):
            if (k + j) % 2:
                for s in (-1, 1):
                    scatola(.118, .058, .0008, ros, -1.357 + .118 * k, s * (.248 - .058 * j), z, 0)
    scritta("BIPPÒ", CHANGO, 0, .050, z, 2.00, .560, pittura("notte", .05), d=.020, grasso=.036, smusso=.008)
    scritta("BIPPÒ", CHANGO, 0, .050, z + .021, 2.00, .560, liscio(col("rosso"), .12, 1., 0), d=.036, smusso=.016)
    zt = pannello(rett(1.50, .170, .085), pittura("notte", .1, lucido=.5), .024, .046, y=-.450)
    piatta("cucina salentina", RIGHTEOUS, 0, -.450, zt, 1.18, .110, pittura("crema", .03))


@insegna("otranto_stabire")
def f():
    """Abbigliamento: una trave da cantiere color minio, coi bulloni, e il nome a stampino. Più stabile di così."""
    strada((3.2, 1.3))
    mi = pittura((.44, .085, .040), .42, lucido=.15)
    scatola(2.92, .700, .030, mi, 0, .060, .010, .003)
    for y in (.450, -.330):
        scatola(2.94, .085, .150, mi, 0, y, .010, .008)
    fer = metallo("ferro", .5, .2, .3)
    for s in (-1, 1):
        zt = pannello(rett(.230, .580, .008), mi, .016, .041, x=s * 1.290, y=.060)
        for j in range(3):
            for i in (-1, 1):
                bullone(s * 1.290 + i * .060, .060 + .190 * (j - 1), zt, .022, fer)
    bia = pittura("crema", .22)
    piatta("STABILE", BLACKOPS, 0, .060, .0412, 2.06, .380, bia)
    sul_muro("moda donna · uomo", MONT, 0, -.500, 1.56, .115, pittura("nero", .05), peso=800)


@insegna("otranto_cosda")
def f():
    """Bar: la costa vista dall'aereo. Sabbia, schiuma e mare, in diagonale."""
    strada((3.2, 1.35))
    a = rett(2.90, 1.10, .05)
    sab = granuloso((.72, .56, .34), (.62, .47, .27), 60, .002)
    z = pannello(a, sab, .030, .010, smusso=.006)
    g = lambda y, k: .36 + .42 * y + .055 * math.sin(y * 9 + k) + .030 * math.sin(y * 19 + 2 * k)
    ys = [-.62 + 1.24 * j / 60 for j in range(61)]
    for i, (dx, c, k) in enumerate(((-.16, "#c9b184", 0), (-.08, "bianco", .4), (.0, "menta", .9), (.16, "acqua", 1.3), (.42, "azzurro", 1.9), (.74, "blu", 2.4))):
        ritaglia([[(1.6, -.62)] + [(1.6, .62)] + [(g(y, k) + dx, y) for y in ys[::-1]]], a, liscio(tinta(c) if c[0] == "#" else col(c), .25 if i > 1 else .8, .5 if i > 1 else 0, .03), z + .0005 * i, bordo=-.004)
    z += .0035
    piatta("COSTA", RIGHTEOUS, -.280, .110, z, 2.06, .440, pittura("bianco", .02), grasso=.022)
    piatta("COSTA", RIGHTEOUS, -.280, .110, z + .0012, 2.06, .440, pittura("notte", .03))
    piatta("caffè · cornetti · pasticciotti", MONT, -.520, -.350, z, 1.62, .095, pittura("notte", .03), peso=800)


@insegna("otranto_gualdieri_gioco_e_sport")
def f():
    """Articoli sportivi: il campo di calcio visto da sopra, con le righe di gesso e il nome a centrocampo."""
    strada((3.2, 1.4))
    a = rett(2.90, 1.18, .02)
    z = pannello(a, liscio(tinta("#2f7a3a"), .8, .05, .1), .024, .010)
    for k in range(0, 10, 2):
        scatola(.290, 1.17, .0005, liscio(tinta("#3d8f47"), .8, .05, .1), -1.305 + .290 * k, 0, z, 0)
    z += .0012
    bia = pittura("bianco", .2)
    lin = lambda w, h, x, y: sagomato([rett(w, h, .002), rett(w - .036, h - .036, .002)[::-1]], .0006, bia, z, .0001, x, y)
    lin(2.78, 1.06, 0, 0)
    for s in (-1, 1):
        lin(.380, .700, s * 1.2, 0)
        lin(.150, .340, s * 1.315, 0)
    sagomato(anello(.350, .350, .018, 80), .0006, bia, z + .0002, .0001)
    zb = pannello(rett(1.94, .560, .03), pittura("giallo", .12, lucido=.5), .020, z + .002, y=.010, gradi=-2)
    piatta("GUALDIERI", BANGERS, 0, .110, zb, 1.66, .260, pittura("nero", .03), gradi=-2, spazio=.03)
    piatta("GIOCO E SPORT", BANGERS, -.01, -.145, zb, 1.40, .160, pittura("rosso", .03), gradi=-2, spazio=.03)
    piatta("moda donna · uomo", MONT, 0, -.440, z, 1.10, .100, bia, peso=800)


@insegna("otranto_l_altelnativa_pizzeria")
def f():
    """Pizzeria: il coperchio del cartone della pizza, stampato a due colori, con l'unto che affiora."""
    strada((3.2, 1.5))
    car = vero("rough_linen", 1.5, tinge=(.70, .50, .30), forza=.75, luce=1.5)
    a = [(-1.36, -.64), (1.36, -.64), (1.36, .48), (1.28, .64), (.30, .64), (.24, .56), (-.24, .56), (-.30, .64), (-1.28, .64), (-1.36, .48)]
    z = pannello(a, car, .028, .010, smusso=.003)
    ros, ver = sbiadito(col("rosso"), (.60, .42, .24), .12, 20), sbiadito(col("bosco"), (.60, .42, .24), .12, 20)
    sagomato([rett(2.56, 1.06, .02), rett(2.52, 1.02, .02)[::-1]], .0006, ver, z, .0001, 0, -.060)
    sagomato([poligono(60, .225), poligono(60, .205)[::-1]], .0006, ros, z, .0001, -.995, -.060)
    for k in range(4):
        sagomato([riga([(-.190 * math.cos(math.pi * k / 4), -.190 * math.sin(math.pi * k / 4)), (.190 * math.cos(math.pi * k / 4), .190 * math.sin(math.pi * k / 4))], .012)], .0006, ros, z + .0001 * k, .0001, -.995, -.060)
    piatta("L'Alternativa", LOBSTER, .250, .215, z, 1.84, .300, ros)
    piatta("PIZZERIA", ALFA, .250, -.120, z, 1.80, .270, ver)
    piatta("cucina salentina", OSWALD, .250, -.410, z, 1.20, .120, ros, spazio=.05)


@insegna("otranto_giardino_bar")
def f():
    """Bar all'aperto: il graticcio verde dei rampicanti, e fra le foglie il nome."""
    strada((3.2, 1.55))
    ver = pittura("salvia", .3, legno=True)
    a = rett(2.84, 1.24, .01)
    for g in (45, -45):
        for k in range(-13, 14):
            for q in dentro([spostata(rett(3.2, .038, .002), .180 * k, 0, g)], a):
                sagomato([q], .012, ver, .010 if g > 0 else .0225, .002)
    sagomato([rett(2.94, 1.34, .02), rett(2.78, 1.18, .01)[::-1]], .036, ver, .010, .005)
    r = random.Random(9)
    fo = [pittura(c, .08, lucido=.4) for c in ("bosco", "verde", "oliva")]
    for k in range(130):
        t = r.uniform(0, 1)
        x = -1.40 + 2.80 * t
        y = .52 + .05 * math.sin(x * 5) if k % 3 else -.54 + .04 * math.sin(x * 4)
        if k % 7 == 0:
            x, y = r.choice((-1, 1)) * r.uniform(1.28, 1.38), r.uniform(-.5, .5)
        sagomato([goccia(0, 0, r.uniform(.09, .14), .070, r.uniform(0, 360))], .004, fo[k % 3], .047 + .0011 * (k % 23), .0015, max(-1.33, min(1.33, x)), y + r.uniform(-.045, .045))
    for k in range(13):
        x, y = -1.20 + .20 * k + r.uniform(-.04, .04), r.choice((.52, -.53)) + r.uniform(-.03, .03)
        for g in range(0, 360, 72):
            sagomato([goccia(0, 0, .045, .036, g)], .004, pittura("bianco", .02), .074 + .0002 * (g // 72), .001, x, y)
        borchia(x, y, .079, .012, pittura("giallo", 0))
    z = pannello(ovale(1.08, .360, 110, .75), pittura("crema", .15, lucido=.4), .020, .054)
    piatta("Giardino Bar", SANSITA, 0, .060, z, 1.74, .250, pittura("bosco", .03))
    piatta("caffè · cornetti · pasticciotti", FREDOKA, 0, -.170, z, 1.46, .092, pittura("mattone", .03))


@insegna("otranto_vige")
def f():
    """Ottica: quattro lettere viste doppie, rosse e azzurre. Con gli occhiali giusti tornano a posto."""
    strada((3.2, 1.35))
    z = pannello(rett(2.90, 1.10, .04), liscio(col("bianco"), .25, .6, .05), .026, .010)
    b = lettere(testo="VIGÈ", font=ARCHIVO, larg=2.06, alt=.600, tondo=.001)
    ros, acq = liscio(tinta("#e2483d"), .4, .3, 0), liscio(tinta("#39b6c4"), .4, .3, 0)
    sagomato(b, .0006, ros, z, .0001, -.040, .070)
    sagomato(b, .0006, acq, z + .0008, .0001, .040, .050)
    uno, due = [spostata(v, -.040, .070) for v in b], [spostata(v, .040, .050) for v in b]
    sagomato(margine(uno, 0, .0004, meno=margine(uno, 0, .0004, meno=due)), .0006, liscio(col("notte"), .4, .3, 0), z + .0016, .0001)
    piatta("occhiali · lenti", ARCHIVO, 0, -.400, z, 1.30, .115, pittura("notte", .02))


@insegna("otranto_41_parallelo")
def f():
    """Pizzeria: il mappamondo schiacciato, coi meridiani, e il quarantunesimo in rosso che passa dal nome."""
    strada((3.2, 1.55))
    A, B = 1.44, .700
    e = ovale(A, B, 160)
    z = pannello(e, pittura("petrolio", .15, lucido=.55), .050, .010, smusso=.026)
    lin = pittura("acqua", .03)
    for k in (.22, .50, .78):
        sagomato([ovale(A * k, B - .030, 120), ovale(A * k - .010, B - .034, 120)[::-1]], .0006, lin, z + .0001 * int(k * 10), .0001)
    for y in (-.45, -.22, 0, .45):
        x = (A - .03) * math.sqrt(1 - (y / B) ** 2)
        scatola(2 * x, .010, .0006, lin, 0, y, z + .0010, 0)
    zb = pannello([(x, y) for x, y in rett(2.94, .340, .01)], pittura("rosso", .12, lucido=.5), .018, z + .002, y=.190)
    piatta("41° PARALLELO", RIGHTEOUS, 0, .190, zb, 2.34, .210, pittura("crema", .03))
    piatta("pizze · rustici", RIGHTEOUS, 0, -.130, z + .002, 1.24, .150, pittura("giallo", .03))
    piatta("panzerotti", RIGHTEOUS, 0, -.335, z + .002, .90, .130, pittura("giallo", .03))


@insegna("otranto_del_figo")
def f():
    """Gelateria: un fico tagliato per lungo, buccia viola e polpa rosa piena di semini."""
    strada((3.2, 1.45))
    a = coricato([(-1.47, .050), (-1.36, .070), (-1.12, .170), (-.60, .460), (0, .600), (.60, .610), (1.10, .480), (1.38, .220), (1.43, .0)])
    a = a if area(a) > 0 else a[::-1]
    z = pannello(a, liscio(tinta("#4a2350"), .35, .4, .1), .060, .010, smusso=.030)
    b = largo_(a, -.055)
    ritaglia([[(-1.14, -1), (2, -1), (2, 1), (-1.14, 1)]], b, liscio(tinta("#e9dfb8"), .6, .2, 0), z + .0004)
    c = largo_(a, -.120)
    ritaglia([[(-.98, -1), (2, -1), (2, 1), (-.98, 1)]], c, liscio(tinta("#c65a68"), .25, .8, 0), z + .0012)
    r = random.Random(3)
    sem = liscio(tinta("#f0d9a0"), .4, .4, 0)
    for _ in range(150):
        t, q = r.uniform(0, 6.283), r.uniform(.78, .95)
        x, y = .16 + 1.02 * q * math.cos(t), .440 * q * math.sin(t)
        ritaglia([spostata(goccia(0, 0, .030, .015, math.degrees(t)), x, y)], largo_(c, -.01), sem, z + .0022, d=.002)
    piatta("Del Fico", PACIFICO, .160, .075, z + .0026, 1.46, .420, pittura("bianco", .02), grasso=.004)
    piatta("gelati · spumoni", FREDOKA, .160, -.225, z + .0026, .98, .115, pittura("bianco", .02))


@insegna("otranto_cometa_martano")
def f():
    """Dolci: una tavoletta di cioccolato mezza scartata, una lettera per quadretto e la stagnola d'oro."""
    strada((3.2, 1.4))
    cio = liscio((.110, .042, .018), .22, .7, .03)
    sagomato([rett(2.10, .830, .02)], .040, cio, .010, .006, -.380, .010)
    for k, l in enumerate("COMETA"):
        x = -1.250 + .300 * k
        zq = pannello(rett(.284, .440, .012), cio, .034, .048, x=x, y=.190, smusso=.014)
        scritta(l, ALFA, x, .190, zq - .001, .225, .270, liscio(col("crema"), .4, .3, 0), d=.007, smusso=.002)
    zq = pannello(rett(2.050, .340, .012), cio, .034, .048, x=-.3775, y=-.218, smusso=.014)
    piatta("MARTANO", ALFA, -.500, -.218, zq, 1.50, .200, liscio(col("giallo"), .4, .3, 0), spazio=.05)
    r = random.Random(10)
    oro = metallo("oro", .18, .05, .15)
    den = [(.560 + (.09 if k % 2 else 0) + r.uniform(-.03, .03), -.470 + .0979 * k) for k in range(11)]
    for i, (dx, w) in enumerate(((0, 0), (.13, .010))):
        p = [(x + dx, y) for x, y in den]
        b = [(1.44, -.470), (1.44, .510)] + p[::-1]
        sagomato([largo_(b, -.002)], .012, oro if i == 0 else liscio(col("viola"), .4, .5, .05), .086 + .013 * i, .003)
    piatta("dolci", LOBSTER, 1.100, .130, .1122, .56, .230, pittura("giallo", .02))
    piatta("confetti", LOBSTER, 1.100, -.140, .1122, .60, .200, pittura("giallo", .02))


@insegna("otranto_malika_co")
def f():
    """Idee regalo: una fascia di piastrelle a stella, bianche, blu e verdi, e il nome in mezzo."""
    strada((3.2, 1.4))
    a = rett(2.90, 1.20, .004)
    sagomato([a], .020, liscio(col("panna"), .5, .2, .15), .010, .002)
    sma = [liscio(col(c), .12, .9, .05) for c in ("blu", "petrolio", "bosco", "ocra")]
    p = .300
    for i in range(10):
        for j in range(4):
            x, y = -1.350 + p * i, -.450 + p * j
            s = [(.140 * (1 if k % 2 == 0 else .76) * math.cos(math.pi * k / 8), .140 * (1 if k % 2 == 0 else .76) * math.sin(math.pi * k / 8)) for k in range(16)]
            sagomato([s], .007, sma[(i + 2 * j) % 2 if (i + j) % 3 else 3], .0305, .002, x, y)
            sagomato([poligono(8, .060, 22.5)], .003, liscio(col("panna"), .12, .9, .05), .0378, .001, x, y)
            if i < 9 and j < 3:
                sagomato([poligono(4, .070)], .006, sma[2], .0305, .002, x + p / 2, y + p / 2)
    z = pannello(smussata(2.20, .590, .16), liscio(col("blu"), .15, .9, .05), .016, .042, filo=pittura("oro", .03), dentro=.030, spesso=.012)
    piatta("Malika & Co", BERK, 0, .060, z, 1.74, .270, pittura("bianco", .02))
    piatta("idee regalo", BERK, 0, -.185, z, .74, .105, pittura("oro", .02))


@insegna("otranto_ahmed_pascie")
def f():
    """Trattoria: il tappeto steso per lungo, col bordo a rombi e le frange ai due capi."""
    strada((3.2, 1.4))
    for s in (-1, 1):
        for k in range(46):
            y = -.520 + .0231 * k
            tubo([(s * 1.300, y, .018), (s * 1.400, y - .004, .020), (s * (1.455 + .012 * math.sin(k * 2.3)), y - .012, .014)], .0055, stoffa("crema", .2))
    a = rett(2.64, 1.10, .004)
    z = pannello(a, stoffa("carminio", .22), .020, .010, smusso=.005)
    for i, (d, s_, c) in enumerate(((.022, .020, "ocra"), (.050, .130, "notte"), (.188, .018, "ocra"))):
        sagomato([rett(2.64 - 2 * d, 1.10 - 2 * d, .002), rett(2.64 - 2 * (d + s_), 1.10 - 2 * (d + s_), .002)[::-1]], .0008, stoffa(c, .2), z + .0001 * i, .0001)
    c = ("ocra", "crema", "salmone")
    for y in (.435, -.435):
        for k in range(18):
            sagomato([poligono(4, .050, 0, 1.15)], .0008, stoffa(c[k % 3], .2), z + .0012, .0001, -1.190 + .140 * k, y)
    for x in (-1.205, 1.205):
        for k in range(5):
            sagomato([poligono(4, .050, 0, 1.15)], .0008, stoffa(c[k % 3], .2), z + .0014, .0001, x, -.290 + .145 * k)
    piatta("Ahmed Pascià", BERK, 0, .065, z, 1.90, .330, stoffa("crema", .15, .05))
    piatta("cucina salentina", BERK, 0, -.215, z, 1.12, .125, stoffa("ocra", .15, .05))


@insegna("otranto_plimo_trattoria")
def f():
    """Trattoria: il menù aperto sul tavolo, a sinistra il nome e a destra i piatti coi prezzi."""
    strada((3.2, 1.45))
    cu = vero("brown_leather", .9, tinge=(.30, .050, .045), lucido=.4)
    sagomato([rett(2.92, 1.28, .03)], .018, cu, .008, .005)
    car = liscio(col("panna"), .8, .05, .2)
    for s in (-1, 1):
        sagomato([[(0, -.580), (s * 1.38, -.560), (s * 1.38, .580), (0, .560)][::s]], .010, car, .027, .002)
    scatola(.014, 1.14, .001, liscio((.35, .30, .24), .8, 0, 0), 0, -.008, .0374, 0)
    z = .0376
    ros, ner = pittura("carminio", .03), pittura("cacao", .03)
    sagomato([rett(1.22, .980, .01), rett(1.20, .960, .01)[::-1]], .0006, ros, z, .0001, -.690, .0)
    piatta("Primo", PLAYBALL, -.700, .130, z, 1.06, .400, ros)
    piatta("TRATTORIA", CINZEL, -.690, -.235, z, .98, .135, ner, peso=900)
    piatta("cucina salentina", PLAYBALL, .700, .410, z, 1.04, .150, ros)
    for k, t in enumerate(("sagne 'ncannulate", "ciceri e tria", "fave e cicorie", "purpu alla pignata")):
        y = .190 - .165 * k
        piatta(t, PLAYBALL, .140, y, z, None, .100, ner, ancora="s")
        piatta(("9", "8", "7", "12")[k], PLAYBALL, 1.260, y, z, None, .095, ros)


@insegna("otranto_lo_sfiziu")
def f():
    """Trattoria: lo scoppio giallo e rosso dei fumetti, con le lettere storte che ci saltano fuori."""
    strada((3.2, 1.55))
    r = random.Random(21)
    sc = lambda a, b, q, n, g: [(((a if k % 2 else a - q) * (1 + .05 * math.sin(k * 2.7 + g))) * math.cos(math.pi * k / n), ((b if k % 2 else b - q * .75) * (1 + .05 * math.sin(k * 1.9 + g))) * math.sin(math.pi * k / n)) for k in range(2 * n)]
    sagomato([largo_(sc(1.38, .680, .26, 17, 0), .0)], .020, pittura("nero", .1), .010, .003)
    sagomato([largo_(sc(1.34, .645, .26, 17, 0), -.010)], .016, pittura("rosso", .12, lucido=.5), .031, .003)
    z = pannello(largo_(sc(1.14, .515, .22, 17, 0), 0), pittura("giallo", .12, lucido=.5), .016, .048, smusso=.003)
    piatta("LO", BANGERS, -.640, .250, z, None, .190, pittura("nero", .02), gradi=8)
    scritta("SFIZIO", BANGERS, .030, .030, z, 1.56, .370, pittura("nero", .02), d=.016, grasso=.022, gradi=5, spazio=.03)
    scritta("SFIZIO", BANGERS, .030, .030, z + .0165, 1.56, .370, pittura("bianco", .04, lucido=.5), d=.012, gradi=5, spazio=.03)
    zt = pannello(rett(1.40, .180, .01), pittura("nero", .05), .018, z + .004, y=-.300, gradi=-2)
    piatta("cucina salentina", BANGERS, 0, -.300, zt, 1.14, .115, pittura("giallo", .02), gradi=-2, spazio=.05)


@insegna("otranto_salentu_lu_sule_lu_oceano_lu")
def f():
    """Abbigliamento: tre assi ondulate inchiodate una sull'altra. Il sole, il mare e il vento."""
    strada((3.2, 1.6))
    fer = metallo("ferro")
    for i, (t, y, c, ct, g, am, fi) in enumerate((("Lu Sule", .460, "giallo", "carminio", 2, .012, "sun"), ("Lu Mare", .050, "blu", "bianco", -1.5, .040, ""), ("Lu Ientu", -.360, "bianco", "petrolio", 2.5, .020, ""))):
        w = (2.50, 2.80, 2.44)[i]
        a = onda(w, .370, am, (2, 3.5, 1.2)[i])
        x = (-.10, .0, .12)[i]
        z = pannello(a, pittura(c, .32, legno=True), .026, .010 + .010 * (i % 2), x=x, y=y, gradi=g)
        piatta(t, SANSITA, x, y, z, 1.56, .270, pittura(ct, .08), gradi=g)
        for s in (-1, 1):
            p = spostata([(s * (w / 2 - .09), 0)], x, y, g)[0]
            borchia(*p, z, .016, fer)
    zt = pannello(rett(1.40, .155, .01), pittura("cacao", .25, legno=True), .018, .010, y=-.655)
    piatta("moda donna · uomo", FREDOKA, 0, -.655, zt, 1.16, .100, pittura("crema", .03))


@insegna("otranto_netduno")
def f():
    """Trattoria di mare: il tridente di bronzo coricato, col nome appeso al manico per tre anelli."""
    strada((3.2, 1.55))
    bro = metallo("bronzo", .32, .2, .4)
    tornio_x([(0, -1.47), (.040, -1.44), (.040, -1.38), (.022, -1.34), (.022, .80), (.046, .82), (.046, .88), (.022, .90), (.022, 1.10)], bro, 0, .500, .060)
    for s in (-1, 0, 1):
        p = [(.84, .5), (.98, .5 + s * .170), (1.28, .5 + s * .170)] if s else [(1.05, .5), (1.28, .5)]
        tubo([(x, y, .060) for x, y in (raccorda(p, .08) if s else p)], .020, bro, morbido=False)
        b = [(1.26, .5 + s * .170 - .050), (1.46, .5 + s * .170), (1.26, .5 + s * .170 + .050), (1.30, .5 + s * .170)]
        sagomato([b], .030, bro, .045, .004)
    for x in (-1.10, -.20, .70):
        sagomato(anello(.075, .075, .016, 30), .014, bro, .052, .004, x, .430)
    z = pannello(scavata(2.50, .860, .12), marmo((.030, .105, .085), (.35, .48, .42)), .034, .030, x=-.180, y=-.060, smusso=.008, filo=pittura("oro", .05), dentro=.035, spesso=.010)
    scritta("Nettuno", CINZEL, -.180, .020, z, 1.86, .330, pittura("crema", .04), d=.012, smusso=.003, peso=900)
    piatta("cucina salentina", CINZEL, -.180, -.290, z, 1.26, .110, pittura("oro", .03), peso=800)


costruisci_tutte()
