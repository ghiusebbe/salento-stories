"""Le insegne di Otranto rifatte perché erano tutte uguali (cinquantacinquesimo giro, gennaio 2027): una funzione per insegna, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("otranto_idlusa")
def f():
    """Vini: l'etichetta della bottiglia, con la cima ad arco, la fascia di cera rossa e il medaglione d'oro."""
    strada((3.2, 1.45))
    vetro = liscio((.016, .050, .026), .10, 1., .1)
    zv = pannello(rett(2.90, .98, .06), vetro, .040, .010, smusso=.018, y=-.10)
    a = arcata(2.30, .96, .22)
    z = pannello(a, liscio(col("panna"), .75, .05, .3), .004, zv, filo=pittura("oro", .1), dentro=.045, spesso=.012, smusso=.001, y=-.04)
    filetto(spostata(a, 0, -.04), .070, .005, pittura("oro", .1), z)
    figura_("grapes", 0, .455, z, .190, pittura("bordeaux", .05))
    piatta("Idrusa", PLAYBALL, 0, .130, z, 1.66, .440, pittura("bordeaux", .05), grasso=.004)
    zb = pannello(rett(2.30, .185, .004), pittura("bordeaux", .12, lucido=.5), .004, z, y=-.345, smusso=.001)
    piatta("vini del Salento", CINZEL, 0, -.345, zb, 1.46, .105, pittura("oro", .03))


@insegna("otranto_spinmaker")
def f():
    """Bar: la vela di prua gonfia, a spicchi colorati, col nome sulla fascia bianca."""
    strada((3.2, 1.55))
    a = curva([(-1.42, -.50), (-1.30, -.02), (-.86, .44), (0, .70), (.86, .44), (1.30, -.02), (1.42, -.50), (.72, -.33), (0, -.27), (-.72, -.33)])
    z = pannello(a, stoffa("bianco", .5), .030, .010, smusso=.012)
    colori = ("carminio", "arancio", "giallo", "bianco", "azzurro", "blu", "notte")
    n = len(colori)
    for k, c in enumerate(colori):
        x0, x1 = (-1.5 + 3. * j / n for j in (k, k + 1))
        q = lambda x: [(x * (.16 + .84 * t ** .62), .74 - 1.36 * t) for t in (i / 20 for i in range(21))]
        ritaglia([q(x0) + q(x1)[::-1]], a, stoffa(c, .5), z + .0001 * k)
    for k in range(1, n):
        x = -1.5 + 3. * k / n
        for s in dentro([riga([(x * (.16 + .84 * t ** .62), .74 - 1.36 * t) for t in (i / 20 for i in range(21))], .008)], largo_(a, -.004)):
            sagomato([s], .0008, pittura("nero", .1), z + .0012, .0001)
    arco_ = lambda x: -.10 * (x / 1.4) ** 2
    fa = [(x, -.115 + arco_(x)) for x in (-1.5 + 3. * i / 60 for i in range(61))] + [(x, .285 + arco_(x)) for x in (1.5 - 3. * i / 60 for i in range(61))]
    ritaglia([fa], a, stoffa("bianco", .5), z + .0024)
    piatta("SPINNAKER", OVERPASS, 0, .085, z + .0034, 2.02, .270, pittura("notte", .04), peso=900, piega=lambda x, y: (x, y + arco_(x)))
    zt = pannello(rett(1.16, .170, .085), pittura("notte", .12, lucido=.4), .018, .010, y=-.530)
    piatta("caffè · aperitivi", MONT, 0, -.530, zt, .92, .092, pittura("bianco", .03), peso=700)


@insegna("otranto_i_perasgi")
def f():
    """Rosticceria: una lastra di pietra spaccata con le lettere scavate e la greca, come trovata nel campo."""
    strada((3.2, 1.25))
    pie = vero("sandstone_cracks", 1.4, tinge=(.80, .70, .52), forza=.75, luce=1.45)
    ros = pittura("mattone", .25)
    a = rotta(2.84, 1.02, .016, .07, 4)
    a = [p for p in a if not (p[0] > 1.14 and p[1] > .26)]
    inciso(a, [("I PELASGI", CINZEL, 0, .115, 2.14, .330, 900)], pie, ros, z=.010, d=.075, prof=.016)
    z = .0846
    u, x0 = .0300, -1.20
    for k in range(13):                                                # la greca, un uncino alla volta
        x = x0 + k * u * 6.2
        p = [(0, 0), (0, 4 * u), (4.4 * u, 4 * u), (4.4 * u, 1.3 * u), (1.9 * u, 1.3 * u), (1.9 * u, 2.5 * u)]
        for q, w in zip(p, p[1:]):
            cx, cy = (q[0] + w[0]) / 2, (q[1] + w[1]) / 2
            scatola(abs(w[0] - q[0]) + u * .62, abs(w[1] - q[1]) + u * .62, .0008, ros, x + cx, -.245 + cy, z + .0001 * (k % 3), 0)
    piatta("pizze · rustici · panzerotti", CINZEL, 0, -.375, z, 1.90, .105, pittura("cacao", .15), peso=800)


@insegna("otranto_nord_est")
def f():
    """Bar: il palo dei cartelli all'incrocio. Uno punta a nord est, l'altro dice dove fare colazione."""
    strada((3.2, 1.45))
    fer = metallo("alluminio", .35, .3, .4)
    scatola(.085, 1.34, .030, fer, -.62, 0, .010, .012)
    zf = pannello(freccia(2.72, .600, .34, 1.), pittura("azzurro", .25, lucido=.5), .020, .045, filo=pittura("bianco", .08), dentro=.032, spesso=.020, x=.02, y=.185, gradi=7)
    piatta("NORD EST", OVERPASS, -.10, .170, zf, 1.98, .320, pittura("bianco", .08), peso=900, gradi=7)
    for s in (-1, 1):
        bullone(-.64 - s * .02, .105 + s * .225, zf, .018, fer)
    b = [(-x, y) for x, y in freccia(2.06, .250, .17, 1.)][::-1]
    zb = pannello(b, pittura("bianco", .22, lucido=.4), .018, .045, filo=pittura("nero", .1), dentro=.018, spesso=.010, x=-.22, y=-.430, gradi=-2.5)
    piatta("caffè · cornetti · pasticciotti", OVERPASS, -.14, -.433, zb, 1.66, .105, pittura("nero", .08), peso=700, gradi=-2.5)


@insegna("otranto_antica_otranto")
def f():
    """Trattoria: un pezzo di pavimento a tessere, nere e rosse su calce chiara, col bordo come nelle chiese."""
    strada((3.2, 1.35))
    a = rett(2.92, 1.18, .01)
    sagomato([a], .030, liscio((.50, .45, .36), .9, 0, .2), .008, .004)
    sposta_ = lambda t, font, larg, alt, y: [spostata(q, 0, y) for q in lettere(testo=t, font=font, larg=larg, alt=alt, peso=900)]
    ner = [liscio(c, .5, .2, .1) for c in ((.040, .034, .032), (.075, .060, .052), (.055, .050, .055))]
    ros = [liscio(c, .5, .2, .1) for c in ((.36, .085, .045), (.44, .13, .06), (.30, .06, .04))]
    oc = [liscio(c, .5, .2, .1) for c in ((.58, .36, .11), (.66, .44, .17))]
    cal = [liscio(c, .6, .1, .1) for c in ((.74, .68, .55), (.80, .75, .63), (.68, .61, .47), (.77, .70, .56))]
    bordo = lambda d, s: [rett(2.90 - 2 * d, 1.16 - 2 * d, .002), rett(2.90 - 2 * d - 2 * s, 1.16 - 2 * d - 2 * s, .002)]
    onda_ = []
    for y in (.455, -.455):
        for k in range(21):
            onda_.append(spostata(poligono(4, .046, 0), -1.25 + .125 * k, y))
    mosaico(2.90, 1.16, 0, .034, [(bordo(.0, .038), ner), (bordo(.056, .022), ros), (onda_, oc), (sposta_("ANTICA", CINZEL, 1.50, .250, .265), ros),
                                  (sposta_("OTRANTO", CINZEL, 2.16, .290, -.035), ner)], cal, .0165, 5)
    z = pannello(rett(1.50, .170, .004), marmo(), .014, .036, y=-.310, smusso=.002)
    piatta("cucina salentina", CINZEL, 0, -.310, z, 1.22, .105, pittura("carminio", .05), peso=900)


@insegna("otranto_milamare")
def f():
    """Trattoria sul mare: otto lettere azzurre anni Sessanta che ballano sopra l'onda di lamiera."""
    strada((3.2, 1.35))
    onda_ = lambda x: .052 * math.sin(x * 4.6)
    xs = [-1.42 + 2.84 * k / 90 for k in range(91)]
    bia = metallo("alluminio", .3, .2, .3)
    for i, (c, b, h) in enumerate((("blu", -.400, .250), ("acqua", -.315, .120), ("panna", -.245, .050))):
        an = [(x, b - h / 2 + onda_(x) * (0 if i == 0 else 1)) for x in xs] + [(x, b + h / 2 + onda_(x)) for x in xs[::-1]]
        z = pannello(an, pittura(c, .2, lucido=.5), .022, .010 + .012 * (2 - i), smusso=.004)
    piatta("cucina salentina", LOBSTER, 0, -.435, .0578, 1.10, .130, pittura("crema", .05))
    for l, x in zip("MIRAMARE", (-1.235, -.905, -.645, -.285, .115, .500, .845, 1.180)):
        y, g = .215 + onda_(x) * 1.1, 6 * math.cos(x * 4.6)
        scritta(l, PAYTONE, x, y, .010, None, .315, pittura("azzurro", .15, lucido=.5), d=.060, stacco=.020, gradi=g, smusso=.008)


@insegna("otranto_clean_flesh")
def f():
    """Lavanderia: la saponetta celeste col nome stampato in mezzo, e le bolle che scappano."""
    strada((3.2, 1.35))
    a = ovale(1.30, .500, 160, .62)
    sap = liscio((.46, .74, .86), .28, .6, .05)
    sagomato([a], .120, sap, .010, .050, -.06, -.02)
    b = ovale(1.12, .355, 160, .62)
    sagomato([b, largo_(b, -.020)[::-1]], .010, sap, .126, .004, -.06, -.02)
    blu = pittura("blu", .04)
    scritta("Clean & Fresh", PAYTONE, -.06, .055, .1302, 1.84, .255, blu, d=.008, smusso=.002)
    piatta("lavanderia · stireria", MONT, -.06, -.215, .1302, 1.16, .090, blu, peso=700)
    bolla = liscio((.90, .96, 1.), .08, 1., 0)
    luc = liscio((1, 1, 1), .2, .5, 0)
    for x, y, q in ((1.13, .40, .155), (1.35, .20, .075), (.90, .55, .070), (1.36, -.34, .095), (-1.36, -.40, .085), (-1.27, .46, .115), (-1.42, .27, .045), (1.18, -.52, .050)):
        sagomato([poligono(48, q)], .060, bolla, .100 + .004 * (q * 10 % 1), q * .3 if q < .1 else .029, x, y)
        sagomato([goccia(0, 0, q * .55, q * .18, 30)], .001, luc, .1650, .0002, x - q * .55, y + q * .30)


@insegna("otranto_borghi_d_otlanto")
def f():
    """Bar: il profilo del paese vecchio ritagliato nella lamiera arrugginita, con le finestre accese."""
    strada((3.2, 1.55), sole=.85, alone=.25)
    cima = [(-1.44, -.02), (-1.44, .18), (-1.22, .18), (-1.22, .30), (-1.14, .30), (-1.14, .24), (-1.06, .24), (-1.06, .30), (-.98, .30), (-.98, .24), (-.90, .24), (-.90, .30), (-.82, .30), (-.82, .12),
            (-.66, .12), (-.66, .26), (-.49, .36), (-.32, .26), (-.32, .14), (-.20, .14), (-.20, .50), (-.10, .50), (0, .68), (.10, .50), (.20, .50), (.20, .16), (.34, .16)]
    cima += [(.56 + .22 * math.cos(math.pi * (1 - k / 14)), .22 + .22 * math.sin(math.pi * k / 14)) for k in range(15)] + [(.78, .10), (.94, .10), (.94, .32), (1.16, .32), (1.16, .20), (1.44, .20), (1.44, -.02)]
    a = [(-1.44, -.56), (1.44, -.56)] + cima[::-1]
    buchi = [spostata(arcata(.055, .070, .026, 10), x, y)[::-1] for x, y in ((-1.33, .09), (-.49, .20), (-.05, .37), (.05, .37), (1.05, .22), (.56, .28), (1.30, .11), (-.95, .14), (-1.09, .14))]
    for b in buchi:
        x, y = sum(p[0] for p in b) / len(b), sum(p[1] for p in b) / len(b)
        LUCI.append(scatola(.085, .125, .004, acceso((1, .60, .20), 2.4), x, y, .012, 0))
    sagomato([a] + buchi, .020, metallo("corten"), .022, .002)
    cre = pittura("crema", .12)
    scritta("BORGHI D'OTRANTO", STAAT, 0, -.185, .0424, 2.56, .290, cre, d=.014, stacco=.008)
    piatta("caffè · aperitivi", STAAT, 0, -.445, .0428, 1.16, .115, cre, spazio=.06)


@insegna("otranto_classe_81")
def f():
    """Trattoria: la targa nera della macchina del papà, coi numeri stampati in rilievo e i bulloni arrugginiti."""
    strada((3.2, 1.25))
    zp = pannello(rett(2.94, 1.02, .05), plastica("nero", .5, .2), .030, .010, smusso=.010)
    lam = liscio((.014, .014, .016), .30, .6, .25)
    bia = pittura("bianco", .18, lucido=.4)
    z = pannello(rett(2.80, .690, .045), lam, .010, zp, smusso=.004, y=.110)
    b = spostata(rett(2.72, .610, .040), 0, .110)
    sagomato([b, largo_(b, -.022)[::-1]], .008, bia, z - .001, .003)
    scritta("CLASSE", OVERPASS, -.380, .110, z, 1.50, .330, bia, d=.010, smusso=.003, peso=700)
    scritta("81", OVERPASS, .880, .110, z, .62, .440, pittura("arancio", .15, lucido=.4), d=.010, smusso=.003, peso=800)
    for s in (-1, 1):
        bullone(s * 1.27, .110, z, .020, metallo("corten"))
    piatta("cucina salentina", OVERPASS, 0, -.385, zp, 1.30, .110, pittura("bianco", .05), peso=700)


@insegna("otranto_bordelline")
def f():
    """Bar: una riga di neon fa il bordo, e il nome gli passa sopra ed esce dall'altra parte."""
    strada((3.2, 1.35), sole=.55, cielo=.6, alone=.7)
    z = pannello(rett(2.20, 1.10, .03), liscio((.018, .018, .024), .35, .5, .15), .030, .010, x=-.28, smusso=.006)
    x0, x1, y0, y1 = -1.28, .72, -.45, .45
    neon([[(x1, .245), (x1, y1), (x0, y1), (x0, y0), (x1, y0), (x1, -.140)]], col("fucsia"), z + .030, .012, forza=3.)
    scatolate("BORDERLINE", AUDIO, .060, .055, z, 2.44, .255, "bianco", d=.070, forza=1.1)
    piatta("caffè · aperitivi", AUDIO, -.28, -.270, z, 1.10, .100, pittura("rosa", .02))


@insegna("otranto_retro_sapore")
def f():
    """Trattoria: il boomerang verde acqua della tavola calda anni Cinquanta, le losanghe in fila e la stella che sfrizza."""
    strada((3.2, 1.55))
    a = curva([(-1.44, .28), (-1.20, .52), (-.40, .50), (.50, .42), (1.00, .30), (1.12, .12), (.90, -.02), (.10, .02), (-.70, .00), (-1.16, -.06), (-1.40, .06)])
    z = pannello(a, pittura("acqua", .22, lucido=.5), .034, .012, filo=pittura("crema", .1), dentro=.035, spesso=.014, smusso=.010)
    piatta("Retro", DAFOE, -.20, .255, z, 1.56, .440, pittura("crema", .06), grasso=.006, gradi=2)
    colori = ("rosso", "giallo", "crema", "rosso", "giallo", "crema")
    for i, (l, c) in enumerate(zip("SAPORE", colori)):
        x = -1.10 + .440 * i
        zl = pannello([(-.255, 0), (0, -.225), (.255, 0), (0, .225)], pittura(c, .18, lucido=.5), .030, .050 + .004 * (i % 2), x=x, y=-.225, smusso=.006)
        piatta(l, ALFA, x, -.225, zl, None, .190, pittura("crema" if c == "rosso" else "notte", .05))
    ott = metallo("oro", .2, .1, .2)
    for k in range(12):
        g, q = math.radians(30 * k + 8), (.245 if k % 2 == 0 else .150)
        tubo([(1.21, .44, .060), (1.21 + q * math.cos(g), .44 + q * math.sin(g), .066)], .0065, ott, morbido=False)
        borchia(1.21 + q * math.cos(g), .44 + q * math.sin(g), .066, .019, pittura("rosso", .05, lucido=.6))
    borchia(1.21, .44, .066, .045, pittura("giallo", .05, lucido=.6))
    zt = pannello(rett(1.42, .165, .082), pittura("petrolio", .15, lucido=.4), .020, .010, y=-.590)
    piatta("cucina salentina", LOBSTER, 0, -.590, zt, 1.08, .110, pittura("crema", .04))


@insegna("otranto_riva_22")
def f():
    """Trattoria sulla spiaggia: le assi di una cabina, bianche e azzurre, tagliate a punta e sbiadite dal sale."""
    strada((3.2, 1.55))
    n, w = 13, .218
    alte = [.50 + .20 * (1 - abs(i - 6) / 6) for i in range(n)]
    for i in range(n):
        x = (i - 6) * (w + .004)
        h = alte[i]
        p = [(-w / 2, -.60 - .015 * (i % 3)), (w / 2, -.60 - .015 * (i % 3)), (w / 2, h - .045 if i >= 6 else h - .012), (0, h + .0), (-w / 2, h - .045 if i <= 6 else h - .012)]
        sagomato([p], .030, pittura("bianco" if i % 2 else "celeste", .48, legno=True), .024 + .0015 * (i % 2), .004, x, 0)
    z = .0565
    zt = pannello(rotta(2.62, .560, .004, .2, 3), pittura("blu", .38, legno=True), .024, z, smusso=.004, y=.030)
    piatta("RIVA", STAAT, -.420, .030, zt, 1.34, .400, pittura("bianco", .15))
    piatta("22", STAAT, .800, .030, zt, .76, .400, pittura("giallo", .15))
    piatta("cucina salentina", KAUSHAN, 0, -.425, z, 1.36, .150, pittura("notte", .08))
    for s in (-1, 1):
        for y in (.20, -.14):
            borchia(s * 1.24, y, zt, .014, metallo("ferro"))


costruisci_tutte()
