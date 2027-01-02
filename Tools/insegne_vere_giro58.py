"""Le insegne di Otranto rifatte, terza parte (cinquantottesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("otranto_del_molo")
def f():
    """Bar: le assi del molo viste da sopra, due bitte di ghisa e la cima che le lega facendo da cornice."""
    strada((3.2, 1.4))
    leg = vero("wood_planks_dirt", 1.0, 90, tinge=(.50, .42, .33), forza=.6, luce=1.25)
    for k in range(14):
        scatola(.196, 1.14 + .03 * (k % 3), .026, leg, -1.332 + .205 * k, .01 * (k % 2), .010 + .001 * (k % 2), .005)
    fer = metallo("ferro", .45, .2, .3)
    for s in (-1, 1):
        sagomato([poligono(40, .130)], .030, fer, .038, .008, s * 1.230, .0)
        tornito([(.070, 0), (.060, .060), (.110, .090), (.110, .120), (.060, .140), (0, .142)], fer, s * 1.230, 0, .066, "Z", 30)
    for s in (-1, 1):
        tubo([(-1.15, s * .06, .110), (-1.02, s * .36, .060), (-.60, s * .455, .052), (.60, s * .455, .052), (1.02, s * .36, .060), (1.15, s * .06, .110)], .020, corda_())
    z = .0375
    bia = pittura("bianco", .2)
    piatta("DEL MOLO", STAAT, 0, .085, z, 1.90, .360, bia, spazio=.03)
    piatta("caffè · cornetti · pasticciotti", MONT, 0, -.255, z, 1.66, .105, bia, peso=800)


@insegna("otranto_la_polpelia")
def f():
    """Friggitoria di mare: un tentacolo solo, lungo tre metri, con le ventose, che fa il ricciolo in fondo."""
    strada((3.2, 1.5))
    cen = [(-1.46, -.42), (-1.0, -.50), (-.4, -.44), (.3, -.50), (.9, -.46), (1.30, -.22), (1.34, .18), (1.08, .40), (.84, .24), (.92, .04), (1.08, .08)]
    p = curva(cen, False, 10)
    n = len(p)
    su, giu = [], []
    for i, (x, y) in enumerate(p):
        (x0, y0), (x1, y1) = p[max(0, i - 1)], p[min(n - 1, i + 1)]
        d, w = math.hypot(x1 - x0, y1 - y0), .165 * (1 - i / (n - 1)) ** .8 + .022
        su.append((x - (y1 - y0) / d * w, y + (x1 - x0) / d * w))
        giu.append((x + (y1 - y0) / d * w, y - (x1 - x0) / d * w))
    a = giu + su[::-1]
    sagomato([a if area(a) > 0 else a[::-1]], .070, pittura("fucsia", .12, lucido=.6), .010, .020)
    ven = pittura("cipria", .05, lucido=.5)
    for i in range(6, n - 6, 5):
        (x0, y0), (x1, y1) = p[i - 1], p[i + 1]
        d, w = math.hypot(x1 - x0, y1 - y0), .165 * (1 - i / (n - 1)) ** .8 + .022
        q = w * .36
        sagomato(anello(q, q, q * .45, 24), .012, ven, .078, .003, p[i][0] - (y1 - y0) / d * w * .45, p[i][1] + (x1 - x0) / d * w * .45)
    scritta("La Polperia", LILITA, -.36, .190, .010, 1.96, .440, pittura("viola", .1, lucido=.5), d=.040, stacco=.010, smusso=.006)
    piatta("pizze · rustici · panzerotti", FREDOKA, -.40, -.555, .0806, 1.36, .088, pittura("bianco", .02))


@insegna("otranto_c_era_una_vorta")
def f():
    """Trattoria: la prima pagina del libro di favole, col capolettera dorato e l'angolo consumato."""
    strada((3.2, 1.45))
    cu = vero("brown_leather", .9, tinge=(.10, .18, .12), lucido=.4)
    sagomato([rett(2.94, 1.26, .03)], .016, cu, .008, .005)
    for s in (-1, 1):
        for k in range(4):
            sagomato([spostata(rotta(1.385 - .012 * k, 1.14, .003, .08, 3 + k), s * (.705 - .004 * k), 0)], .004, vero("rough_linen", 1.5, tinge=(.84, .74, .55), forza=.7, luce=1.75), .025 + .0042 * k, .0008)
    z = .0424
    ner, ros, oro = pittura("cacao", .05), pittura("carminio", .05), pittura("oro", .05)
    zc = pannello(rett(.560, .700, .01), ros, .002, z, x=-1.000, y=.090, filo=oro, dentro=.026, spesso=.012, smusso=.0005)
    piatta("C'", GOTICO, -1.000, .090, zc, .42, .460, oro)
    piatta("era", GOTICO, -.390, .060, z, .50, .300, ner)
    for k in range(4):
        scatola(1.10 if k < 3 else .7, .012, .0005, sbiadito(col("cacao"), (.70, .60, .44), .3), -.720 if k < 3 else -.92, -.345 - .050 * k, z, 0)
    piatta("una Volta", GOTICO, .720, .200, z, 1.18, .300, ner)
    sagomato([riga([(.20 + .104 * k, -.020 + .018 * math.sin(k * 2.1)) for k in range(11)], .012)], .0005, ros, z, .0001)
    piatta("cucina salentina", GOTICO, .720, -.200, z, .96, .130, ros)
    figura_("castle", .720, -.420, z, .220, ner)


@insegna("otranto_alessandlo_merola")
def f():
    """Panettiere: il filone intero coricato, con la crosta tagliata, e il nome infarinato a stampino."""
    strada((3.2, 1.35))
    a = coricato([(-1.46, .02), (-1.38, .24), (-1.05, .42), (-.4, .50), (.4, .50), (1.05, .42), (1.38, .24), (1.46, .02)])
    a = a if area(a) > 0 else a[::-1]
    cro = granuloso((.50, .24, .085), (.34, .14, .045), 9, .004, .6)
    z = pannello(a, cro, .150, .008, smusso=.072)
    chi = granuloso((.80, .58, .32), (.66, .43, .20), 24, .004)
    for s in (-1, 1):
        ritaglia([curva([(s * 1.10, .36), (s * 1.03, .05), (s * 1.13, -.34), (s * 1.19, -.02)])], a, chi, z + .0004, d=.004, bordo=-.075)
    far = sbiadito(col("bianco"), (.50, .26, .10), .28, 30)
    piatta("Alessandlo", OLEO, 0, .175, z + .001, 1.60, .230, far)
    piatta("MEROLA", ALFA, 0, -.085, z + .001, 1.66, .250, far)
    piatta("pane · friselle · pizzi", OLEO, 0, -.305, z + .001, 1.10, .105, far)


@insegna("otranto_gilo_di_boa")
def f():
    """Trattoria sul mare: il salvagente bianco e rosso mezzo a mollo, e il nome scritto sull'onda."""
    strada((3.2, 1.55))
    bia, ros = pittura("bianco", .15, lucido=.5), pittura("rosso", .15, lucido=.5)
    R, r, y0 = .640, .135, -.130
    for k in range(5):
        a0, a1 = math.radians(45 * k - 8), math.radians(45 * k + 37)
        tubo([(R * math.cos(a0 + (a1 - a0) * j / 12), y0 + R * math.sin(a0 + (a1 - a0) * j / 12), .115) for j in range(13)], r, ros if k % 2 else bia, morbido=False)
    xs = [-1.46 + 2.92 * k / 90 for k in range(91)]
    f_ = lambda x, k: .070 * math.sin(x * 4.3 + k)
    for c, y, k, z in (("acqua", .100, 1.2, .010), ("azzurro", .020, 2.9, .250)):
        sagomato([[(x, -.640) for x in xs[::90]] + [(x, y + f_(x, k)) for x in xs[::-1]]], .024, pittura(c, .15, lucido=.5), z, .006)
    z = .2745
    piatta("Giro di Boa", LOBSTER, 0, -.245, z, 2.30, .330, pittura("bianco", .04))
    piatta("cucina salentina", LOBSTER, 0, -.520, z, 1.16, .120, pittura("notte", .03))


@insegna("otranto_moemia")
def f():
    """Trattoria: lettere di pietra alte come mura, coi blocchi e i merli in cima, piantate in fila."""
    strada((3.2, 1.45))
    pie = vero("sandstone_cracks", 1.0, tinge=(.76, .65, .47), forza=.75, luce=1.3)
    sol = liscio((.30, .23, .15), .9, 0, 0)
    for l, x, al, m in in_fila("MOENIA", ALFA, 2.72, .560, .060):
        b = lettere(testo=l, font=ALFA, larg=9, alt=al, tondo=.001)
        y = .060
        cima = max(p[1] for q in b for p in q)
        n = 3 if m > .15 else 2
        corpo = [max(b, key=lambda v: abs(area(v)))]
        sagomato(b, .090, pie, .010, .008, x, y)
        for k in range(n):
            xx = x - m + .050 + (2 * m - .100) * (k / (n - 1))
            if l in "MEIN" or k != 1:
                if l == "O" or l == "A":
                    continue
                scatola(.085, .080, .090, pie, xx, y + cima + .036, .010, .008)
        for k, yy in enumerate((-.14, .0, .14)):
            for q in dentro([rett(1.2, .008, .0005)], [(px, py - yy) for px, py in corpo[0]]):
                sagomato([q], .0006, sol, .1002, .0001, x, y + yy)
    zt = pannello(rett(2.80, .230, .004), pie, .070, .010, y=-.440, smusso=.006)
    piatta("cucina salentina", CINZEL, 0, -.440, zt, 1.50, .130, pittura("cacao", .1), peso=900)


@insegna("otranto_bolghese")
def f():
    """Bar signorile: vetro nero, filetto d'oro a greche anni Trenta e una tazzina dorata in cima."""
    strada((3.2, 1.05))
    a = smussata(2.90, .980, .14)
    z = pannello(a, liscio((.012, .012, .014), .08, 1., .05), .030, .010, smusso=.006)
    oro = pittura("oro", .05)
    for d, s in ((.030, .012), (.056, .004)):
        filetto(a, d, s, oro, z)
    for s in (-1, 1):
        for k in range(5):
            scatola(.010, .46 - .09 * k, .0006, oro, s * (1.310 - .036 * k), 0, z, 0)
    piatta("Borghese", LIMELIGHT, 0, .070, z, 1.84, .330, oro)
    piatta("caffè · cornetti · pasticciotti", LIMELIGHT, 0, -.245, z, 1.60, .100, pittura("crema", .02))


@insegna("otranto_amare_pesce_food")
def f():
    """Pesce: il foglio azzurro della pescheria tagliato a forma di onda, con la schiuma in cima e la lisca in fondo."""
    strada((3.2, 1.4))
    f_ = lambda x: .060 * math.sin(x * 3.3 + .5)
    xs = [-1.45 + 2.90 * k / 70 for k in range(71)]
    a = [(x, -.520 + .4 * f_(x + 1)) for x in xs] + [(x, .440 + f_(x)) for x in xs[::-1]]
    z = pannello(a, pittura("acqua", .2, lucido=.5), .026, .010, smusso=.008)
    cre = [(x, .440 + f_(x) - .060 - .030 * abs(math.sin(x * 11))) for x in xs] + [(x, .46 + f_(x)) for x in xs[::-1]]
    ritaglia([cre], a, pittura("bianco", .1, lucido=.4), z + .0004)
    piatta("Amarè", LOBSTER, -.700, .070, z + .001, 1.18, .400, pittura("notte", .04))
    piatta("PESCE", ALFA, .700, .060, z + .001, 1.24, .310, pittura("bianco", .04))
    figura_("fishbone", 1.040, -.330, z + .001, .260, pittura("bianco", .04))
    piatta("cucina salentina", LOBSTER, 0, -.325, z + .001, 1.26, .140, pittura("notte", .04))


@insegna("otranto_la_colnacchia_e_il_mosto")
def f():
    """Trattoria: due vecchie assi da vendemmia; sulla prima La Gazza, sulla seconda Il Mosto, che ha già macchiato tutto."""
    strada((3.2, 1.5))
    leg = vero("rough_wood", 1.2, tinge=(.74, .66, .54), forza=.7, luce=1.7)
    for y, g, x, w, s in ((.330, 1.5, -.05, 2.70, 3), (-.250, -1., .06, 2.76, 8)):
        sagomato([rotta(w, .540, .008, .09, s)], .034, leg, .010, .006, x, y, g)
    for x in (-1.16, 1.18):
        tubo([(x, .140, .050), (x + .01, .050, .062), (x, -.060, .050)], .014, corda_())
    r = random.Random(5)
    mos = liscio((.20, .022, .085), .45, .3, .05)
    b2 = spostata(rotta(2.76, .540, .008, .09, 8), .06, -.250, -1.)
    for x, y, q in ((1.12, -.20, .17), (.92, -.40, .08), (-1.08, -.38, .09), (1.27, -.42, .05), (-.93, -.46, .04)):
        m = curva([((q * r.uniform(.8, 1.2)) * math.cos(2 * math.pi * k / 11), q * r.uniform(.75, 1.1) * math.sin(2 * math.pi * k / 11)) for k in range(11)])
        ritaglia([spostata(m, x, y)], b2, mos, .0448 + .0003 * q * 10)
    ner = pittura("nero", .1)
    figura_("seagull", 1.040, .345, .0446, .420, ner)
    piatta("La Gazza", RYE, -.250, .330, .0446, 1.80, .300, ner, gradi=1.5)
    piatta("e il Mosto", RYE, -.020, -.190, .0475, 1.80, .280, pittura("bordeaux", .05), gradi=-1)
    piatta("cucina salentina", RYE, -.02, -.430, .0475, 1.20, .105, pittura("crema", .03), gradi=-1)


@insegna("otranto_scalo_risdopub")
def f():
    """Pub: la lamiera del container, con le ondine verticali, il codice e le barre della porta."""
    strada((3.2, 1.45))
    ros = pittura("mattone", .32, lucido=.2)
    scatola(2.92, 1.24, .020, ros, 0, 0, .010, .003)
    for k in range(20):
        sagomato([[(-.045, -.56), (.045, -.56), (.045, .56), (-.045, .56)]], .026, ros, .028, .010, -1.330 + .140 * k, 0)
    for y in (.600, -.600):
        scatola(2.94, .070, .070, ros, 0, y, .010, .006)
    bia = sbiadito(col("bianco"), (.42, .13, .07), .18, 12)
    zb = pannello(rett(2.34, .620, .004), ros, .006, .0545, x=-.160, y=.060, smusso=.001)
    piatta("SCALO", BLACKOPS, -.160, .145, zb, 1.90, .360, bia)
    piatta("RISTOPUB", BLACKOPS, -.160, -.155, zb, 1.50, .160, bia, spazio=.06)
    zt = pannello(rett(1.20, .190, .004), pittura("giallo", .2), .004, .0545, x=-.160, y=-.420, smusso=.001)
    piatta("caffè · aperitivi", BLACKOPS, -.160, -.420, zt, .98, .110, pittura("nero", .03))
    for x in (1.190, 1.350):
        tubo([(x, -.560, .085), (x, .560, .085)], .016, metallo("alluminio", .35, .3, .4), morbido=False)
        for y in (-.40, 0, .40):
            scatola(.075, .060, .030, metallo("ferro"), x, y, .060, .004)


@insegna("otranto_frondemare_ristorante")
def f():
    """Ristorante: tre oblò d'ottone in fila col mare dietro, e sotto il nome sulla fascia della nave."""
    strada((3.2, 1.55))
    z = pannello(rett(2.92, 1.36, .10), pittura("bianco", .2, lucido=.5), .024, .010, smusso=.008)
    ott = metallo("ottone", .2, .15, .25)
    R = .270
    for i, x in enumerate((-.950, 0, .950)):
        y = .310
        sagomato([poligono(60, R)], .004, liscio(col("celeste"), .1, .9, 0), z, .0005, x, y)
        o = lambda u, b: b + .020 * math.sin((u + x) * 14)
        for c, b, dz in (("azzurro", .0, .0044), ("blu", -.090, .0050)):
            us = [-R + 2 * R * k / 30 for k in range(31)]
            for q in dentro([[(u, -R) for u in us] + [(u, o(u, b)) for u in us[::-1]]], poligono(60, R - .004)):
                sagomato([q], .0005, liscio(col(c), .1, .9, 0), z + dz, .0001, x, y)
        sagomato([poligono(60, R + .055), poligono(60, R - .010)[::-1]], .040, ott, z, .014, x, y)
        for k in range(8):
            a = math.radians(45 * k + 22)
            borchia(x + (R + .024) * math.cos(a), y + (R + .024) * math.sin(a), z + .041, .012, ott)
    figura_("sailboat", 0, .350, z + .006, .230, pittura("bianco", .02))
    zb = pannello(rett(2.90, .540, .02), pittura("blu", .18, lucido=.5), .016, z, y=-.360)
    piatta("FRONTEMARE", JOSEFINO, 0, -.275, zb, 2.20, .230, pittura("bianco", .03), spazio=.04)
    piatta("ristorante · cucina salentina", JOSEFINO, 0, -.505, zb, 1.66, .100, pittura("giallo", .03))


@insegna("otranto_lu_tada_n_zinu")
def f():
    """Trattoria di paese: un vecchio vassoio di latta smaltata, bianco col bordo blu, sbeccato sugli orli."""
    strada((3.2, 1.4))
    a = ovale(1.45, .620, 160, .70)
    sma = pittura("bianco", .30, lucido=.8)
    sagomato([a], .020, sma, .010, .006)
    sagomato([a, largo_(a, -.150)[::-1]], .034, sma, .012, .016)
    sagomato([a, largo_(a, -.045)[::-1]], .012, pittura("blu", .35, lucido=.8), .038, .005)
    z = .0310
    blu = pittura("blu", .06)
    piatta("Lu Tata N'Zinu", YESTER, 0, .070, z, 2.20, .400, blu)
    piatta("cucina salentina", YESTER, 0, -.240, z, 1.10, .140, pittura("rosso", .06))


@insegna("otranto_edu")
def f():
    """Abbigliamento: tre lettere color pastello di legno laccato, spesse come giocattoli, e l'accento che rotola via."""
    strada((3.2, 1.4))
    for l, x, c, fo in (("E", -1.130, "salmone", RIGHTEOUS), ("D", -.550, "menta", RIGHTEOUS), ("U", .050, "lilla", RIGHTEOUS)):
        scritta(l, fo, x, .0, .010, None, .720, pittura(c, .10, lucido=.6), d=.110, grasso=.020, smusso=.022)
    sagomato([rett(.330, .110, .05)], .110, pittura("giallo", .1, lucido=.6), .010, .022, .470, .470, -32)
    for k, q in enumerate((.050, .035, .022)):
        sagomato([poligono(24, q)], .030, pittura("giallo", .1, lucido=.6), .010, .010, .69 + .13 * k, .36 - .07 * k)
    sul_muro("moda donna", JOSEFINO, .950, -.120, .84, .150, pittura("cacao", .05))
    sul_muro("uomo", JOSEFINO, .950, -.310, .44, .130, pittura("cacao", .05))


@insegna("otranto_al_tardufo")
def f():
    """Trattoria: la terra del bosco in spaccato, l'erba sopra e il tartufo sotto, tagliato, col suo disegno di vene."""
    strada((3.2, 1.55))
    ter = granuloso((.17, .095, .050), (.10, .052, .026), 16, .006)
    a = rotta(2.88, 1.08, .010, .07, 11)
    z = pannello(a, ter, .036, .010, y=-.120, smusso=.006)
    r = random.Random(13)
    for k in range(120):
        x = -1.41 + 2.82 * k / 119
        sagomato([goccia(0, 0, r.uniform(.09, .20), .026, 90 + r.uniform(-26, 26))], .004, pittura(("bosco", "verde", "oliva")[k % 3], .1), .020 + .0014 * (k % 17), .001, x, .395)
    tar = granuloso((.090, .055, .040), (.040, .025, .020), 60, .010)
    for i, (x, y, q) in enumerate(((1.060, -.060, .310),)):
        b = curva([(q * (1 + .06 * math.sin(5 * t) + .05 * math.sin(3 * t + 1)) * math.cos(t), q * .95 * (1 + .06 * math.sin(4 * t)) * math.sin(t)) for t in (2 * math.pi * k / 18 for k in range(18))])
        sagomato([spostata(b, x, y)], .060, tar, z - .010, .018)
        c = largo_(spostata(b, x, y), -.035)
        sagomato([c], .003, liscio((.36, .24, .15), .6, .15, 0), z + .050, .001)
        for k in range(11):
            p = [(x + r.uniform(-.2, .2), y + r.uniform(-.2, .2))]
            g = r.uniform(0, 6.3)
            for _ in range(5):
                g += r.uniform(-.8, .8)
                p.append((p[-1][0] + .065 * math.cos(g), p[-1][1] + .065 * math.sin(g)))
            ritaglia([riga(curva(p, False, 4), .009)], c, liscio((.80, .68, .50), .6, .1, 0), z + .0534 + .0001 * k)
    piatta("Al Tartufo", BERK, -.370, .040, z + .003, 1.84, .380, pittura("crema", .05))
    piatta("cucina salentina", BERK, -.370, -.320, z + .003, 1.24, .145, pittura("ocra", .05))


@insegna("otranto_i_soubenir_di_otranto")
def f():
    """Idee regalo: la cartolina coi saluti, lettere grosse riempite di mare, e il francobollo nell'angolo."""
    strada((3.2, 1.45))
    a = spostata(rett(2.84, 1.16, .02), 0, 0, 1.5)
    sagomato([a], .010, liscio(col("bianco"), .6, .2, .15), .012, .002)
    b = spostata(rett(2.72, 1.04, .01), 0, 0, 1.5)
    z = .0226
    for i, (y, c) in enumerate(((.6, "#f4b860"), (.28, "#ef8f6b"), (.02, "#3fa7b8"), (-.18, "#2b7fa8"), (-.36, "#e0c48a"))):
        ritaglia([spostata([(-1.5, -.7), (1.5, -.7), (1.5, y), (-1.5, y)], 0, 0, 1.5)], b, liscio(tinta(c), .35, .5, .05), z + .0003 * i)
    z += .0022
    sagomato([poligono(40, .120)], .0005, liscio(tinta("#fff0c0"), .4, .3, 0), z - .0016, .0001, -.02, .340)
    piatta("Souvenir", PACIFICO, -.220, .130, z + .0006, 1.80, .400, pittura("bianco", .02), grasso=.022)
    piatta("Souvenir", PACIFICO, -.220, .130, z + .0016, 1.80, .400, pittura("carminio", .03))
    piatta("I", PACIFICO, -1.240, .330, z + .0016, None, .220, pittura("bianco", .02))
    piatta("di Otranto", PACIFICO, .290, -.235, z + .0016, 1.20, .250, pittura("bianco", .02))
    zf = pannello(smerlata(.400, .460, .022), liscio(col("crema"), .7, .1, .1), .003, z + .002, x=1.080, y=.240, gradi=5, smusso=.0005)
    sagomato([rett(.320, .380, .004)], .0005, pittura("azzurro", .05), zf, .0001, 1.080, .240, 5)
    figura_("lighthouse", 1.080, .240, zf + .001, .190, pittura("bianco", .02), gradi=5)
    piatta("idee regalo", CAVEAT, -.840, -.415, z + .001, .74, .130, pittura("notte", .03), gradi=1.5)


@insegna("otranto_tesori_del_nord")
def f():
    """Gioielleria: una pietra runica grigia, col nastro inciso tutto attorno e le lettere chiare come il ghiaccio."""
    strada((3.2, 1.45))
    pie = granuloso((.24, .25, .26), (.15, .16, .17), 10, .008, .8)
    a = curva([(-1.44, -.50), (-1.46, .05), (-1.30, .46), (-.80, .58), (0, .62), (.85, .56), (1.34, .42), (1.46, 0), (1.42, -.50), (.6, -.60), (-.6, -.59)])
    a = a if area(a) > 0 else a[::-1]
    z = pannello(a, pie, .080, .010, smusso=.030)
    scu, arg = liscio((.045, .050, .055), .8, 0, 0), pittura("bianco", .04, lucido=.5)
    for d in (.055, .160):
        filetto(a, d, .010, scu, z)
    r = random.Random(17)
    m = largo_(a, -.112)
    for k, (x, y, g) in enumerate(perle([m + [m[0]]], .088)):
        t = [[(0, -.032), (0, .032)]] + [[[(0, .032), (.026, .012)]], [[(0, .010), (.026, .030)], [(0, -.010), (.026, .010)]], [[(-.022, .020), (.022, -.020)]], [[(0, .032), (.022, .012), (0, -.008)]], [[(0, .032), (-.022, .010)], [(0, .032), (.022, .010)]]][r.randrange(5)]
        for j, q in enumerate(t):
            sagomato([spostata(riga(q, .009), x, y, g)], .0006, scu, z + .0001 * j, .0001)
    scritta("TESORI", META, 0, .175, z, 1.40, .240, arg, d=.012, grasso=.006, smusso=.003)
    scritta("DEL NORD", META, 0, -.085, z, 1.90, .230, arg, d=.012, grasso=.004, smusso=.003)
    piatta("oro · argento", META, 0, -.315, z, .96, .100, pittura("crema", .03))


@insegna("otranto_baguedderia")
def f():
    """Panineria: il sacchetto lungo della baguette, a righine blu, e dal capo spunta la punta di pane."""
    strada((3.2, 1.2))
    cro = granuloso((.62, .34, .13), (.46, .22, .07), 9, .004, .6)
    b = coricato([(.70, .24), (1.20, .25), (1.40, .17), (1.47, .02)])
    sagomato([b if area(b) > 0 else b[::-1]], .130, cro, .010, .060)
    for x in (1.14, 1.29):
        sagomato([goccia(x - .05, -.10, .24, .060, 70)], .004, granuloso((.84, .64, .38), (.72, .50, .25), 30, .003), .138, .001)
    r = random.Random(8)
    a = [(-1.46, -.42), (1.02, -.44)] + [(1.02 + (.045 if k % 2 else 0), -.44 + .88 * k / 16) for k in range(1, 16)] + [(1.02, .44), (-1.46, .42)]
    car = liscio(col("panna"), .75, .05, .2)
    sagomato([largo_(a, -.001)], .135, car, .012, .030)
    z = .1476
    for k in range(3):
        for s in (-1, 1):
            scatola(2.40, .014 if k else .030, .0006, pittura("blu", .03), -.220, s * (.370 - .038 * k), z, 0)
    piatta("Baguetteria", PARISIENNE, -.220, .050, z, 2.06, .340, pittura("blu", .03), grasso=.006)
    piatta("pizze · rustici · panzerotti", JOSEFINO, -.220, -.210, z, 1.50, .095, pittura("rosso", .03))


@insegna("otranto_dinedde")
def f():
    """Trattoria: la scatola del servizio da tavola dei bambini: cartone rosa, oblò di plastica, piattini veri dietro."""
    strada((3.2, 1.45))
    a = rett(2.90, 1.22, .03)
    z = pannello(a, liscio(col("salmone"), .5, .3, .1), .040, .010)
    piatta("DINETTE", LILITA, 0, .330, z, 2.10, .330, pittura("bianco", .03), spazio=.03)
    c = rett(2.56, .560, .10)
    sagomato([c], .002, liscio(col("petrolio"), .6, .1, .05), z, .0005, 0, -.140)
    zz = z + .0026
    cer = liscio(col("panna"), .12, .9, 0)
    for x, q in ((-1.00, .210), (-.30, .210), (.40, .210)):
        sagomato([poligono(60, q)], .016, cer, zz, .007, x, -.140)
        sagomato(anello(q * .80, q * .80, .012, 60), .0008, pittura("rosso", .02), zz + .0162, .0001, x, -.140)
        sagomato([curva([(q * .5 * (1 + .1 * math.sin(4 * t + x)) * math.cos(t), q * .5 * math.sin(t)) for t in (2 * math.pi * k / 12 for k in range(12))])], .010, liscio(col({-1.: "giallo", -.3: "rosso", .4: "verde"}[x]), .3, .6, 0), zz + .0165, .004, x, -.140)
    ros = plastica("giallo", .2, .8)
    for x, g in ((.820, "f"), (1.000, "c")):
        if g == "f":
            b = fusa(spostata(rett(.030, .400, .012), x, -.180), spostata(rett(.090, .060, .02), x, .010), *[spostata(rett(.018, .120, .006), x + d, .060) for d in (-.036, 0, .036)], tondo=.003)
        else:
            b = fusa(spostata(rett(.030, .380, .012), x, -.190), spostata(ovale(.048, .075, 30), x, .050), tondo=.006)
        sagomato([b], .012, ros, zz, .004)
    sagomato([[(1.11, -.28), (1.19, -.28), (1.22, 0), (1.08, 0)]], .020, plastica("azzurro", .2, .8), zz, .006)
    piatta("cucina salentina", FREDOKA, 0, -.515, z, 1.20, .110, pittura("bordeaux", .03))


@insegna("otranto_ebt")
def f():
    """Abbigliamento: tre cubi di plexiglas accesi, giallo rosso e blu, uno un po' girato."""
    strada((3.2, 1.05), alone=.06)
    for x, l, c, g, w in ((-1.060, "E", "giallo", 0, .760), (-.270, "B", "rosso", 4, .760), (.520, "T", "azzurro", 0, .760)):
        z = luminosa(rett(w, .760, .03), c, metallo("alluminio"), .110, .75, x=x, y=.040, gradi=g)
        piatta(l, ARCHIVO, x, .040, z, None, .540, pittura("nero" if c == "giallo" else "bianco", .02), gradi=g)
    for k, t in enumerate(("moda", "donna", "uomo")):
        sul_muro(t, ARCHIVO, 1.215, .245 - .200 * k, .44, .130, pittura("nero", .05))


@insegna("otranto_cala_dei_nolmanni")
def f():
    """Trattoria: la vela a righe della nave normanna, gonfia, appesa al pennone coi cordini."""
    strada((3.2, 1.6))
    xs = [-1 + 2 * k / 40 for k in range(41)]
    su = lambda t: (1.30 * t, .520 - .030 * (1 - t * t))
    giu = lambda t: (1.42 * t, -.560 - .100 * (1 - t * t))
    a = [giu(t) for t in xs] + [su(t) for t in xs[::-1]]
    z = pannello(a, stoffa("crema", .45), .040, .014, smusso=.016)
    for k in range(11):
        if k % 2 == 0:
            t0, t1 = -1 + 2 * k / 11, -1 + 2 * (k + 1) / 11
            ritaglia([[giu(t0), giu(t1), su(t1), su(t0)]], a, stoffa("carminio", .45), z)
    tornio_x([(0, -1.47), (.022, -1.46), (.040, 0), (.022, 1.46), (0, 1.47)], vero("dark_wood", .6), 0, .600, .050)
    for k in range(9):
        x = -1.16 + .29 * k
        tubo([(x, .500, .060), (x + .02, .600, .096), (x + .04, .655, .050)], .009, corda_())
    zb = pannello(nastro(2.76, .480, .0, 0), stoffa("notte", .4), .006, z + .001, y=-.010, smusso=.002)
    piatta("CALA DEI NORMANNI", META, 0, .050, zb, 2.44, .190, stoffa("crema", .15, .05), grasso=.003)
    piatta("cucina salentina", META, 0, -.150, zb, 1.20, .110, stoffa("oro", .15, .05))


@insegna("otranto_il_salaceno")
def f():
    """Abbigliamento: la maiolica a stelle e croci, con un arco per finestra e il nome sul fondo turchese."""
    strada((3.2, 1.05))
    a = rett(2.90, .980, .01)
    z = pannello(a, liscio(tinta("#15707c"), .15, .9, .1), .026, .010)
    cre, oro = liscio(col("crema"), .15, .8, .05), pittura("oro", .03)
    for s in (-1, 1):
        for i in range(2):
            for j in range(4):
                x, y = s * (1.335 - .222 * i), -.333 + .222 * j
                st = fusa(spostata(rett(.130, .130, .001), 0, 0), spostata(rett(.130, .130, .001), 0, 0, 45), tondo=.001)
                sagomato([st], .004, cre if (i + j) % 2 else liscio(col("blu"), .15, .9, .05), z, .001, x, y)
                sagomato([poligono(8, .034, 22.5)], .003, liscio(col("blu"), .15, .9, .05) if (i + j) % 2 else cre, z + .0042, .0005, x, y)
        scatola(.014, .960, .0008, oro, s * .985, 0, z, 0)
    piatta("Il Saraceno", META, 0, .080, z, 1.70, .300, cre, grasso=.005)
    piatta("moda donna · uomo", META, 0, -.230, z, 1.24, .110, cre)


@insegna("otranto_da_nomma_tina")
def f():
    """Trattoria: il canovaccio ricamato a punto croce, col bordo di pizzo."""
    strada((3.2, 1.05))
    a = smerlata(2.86, .930, .030)
    sagomato([a], .006, stoffa("bianco", .15, .05), .010, .001)
    b = rett(2.68, .780, .01)
    z = pannello(b, stoffa("panna", .22, .1), .006, .0165, smusso=.001)
    for x, y, _ in perle([rett(2.765, .850, .01) + [rett(2.765, .850, .01)[0]]], .063):
        sagomato([poligono(12, .012)], .0005, stoffa("tortora", .2), .0164, .0001, x, y)
    ros, ver = pittura("rosso", .02), pittura("bosco", .02)
    def croce(x, y, c, q=.0115):
        for k, g in enumerate((45, -45)):
            scatola(.0300, .0062, .0008, c, x, y, z + .0003 * k, 0, g)
    p = .0235
    for k in range(55):
        x = (k - 27) * p * 2
        if abs(x) < 1.29:
            h = (0, 1, 2, 1)[k % 4]
            for s in (-1, 1):
                croce(x, s * (.355 - h * p), ros)
                croce(x + p, s * (.355 - p * .5 - h * p * .5), ver) if k % 4 == 2 else None
    cu = ("0110110", "1111111", "1111111", "0111110", "0011100", "0001000")
    for s in (-1, 1):
        for j, riga_ in enumerate(cu):
            for i, v in enumerate(riga_):
                if v == "1":
                    croce(s * 1.155 + (i - 3) * p, .080 - (j - 2.5) * p, ros)
    piatta("Da Nonna Tina", GREAT, 0, .060, z, 1.86, .380, ros, grasso=.007)
    piatta("cucina salentina", OLEO, 0, -.215, z, 1.02, .110, ver)


@insegna("otranto_santi_brigandi")
def f():
    """Bar: metà muro di chiesa e metà avviso di taglia. A sinistra i Santi in oro, a destra i Briganti bruciacchiati."""
    strada((3.2, 1.45))
    z1 = pannello([(-1.46, -.60), (-.02, -.60), (-.02, .60), (-1.46, .60)], liscio(tinta("#1c3a78"), .5, .3, .1), .026, .010)
    oro = metallo("oro", .22, .1, .2)
    r = random.Random(4)
    for k in range(34):
        x, y = r.uniform(-1.40, -.10), r.choice((r.uniform(.34, .54), r.uniform(-.54, -.34)))
        sagomato([[(.022 * (1 if j % 2 == 0 else .4) * math.cos(math.pi * j / 5 + 1.57), .022 * (1 if j % 2 == 0 else .4) * math.sin(math.pi * j / 5 + 1.57)) for j in range(10)]], .0008, pittura("oro", .02), z1 + .0001 * (k % 5), .0001, x, y)
    sagomato(anello(.300, .070, .016, 50), .010, oro, z1, .003, -.740, .330)
    scritta("Santi", GOTICO, -.740, .020, z1, 1.06, .360, oro, d=.010, smusso=.003)
    a = spostata(rotta(1.420, 1.200, .016, .05, 31), .745, 0, -1)
    sagomato([largo_(a, .004)], .004, liscio((.10, .045, .018), .9, 0, 0), .018, .001)
    z2 = pannello(largo_(a, -.014), vero("rough_linen", 1.2, tinge=(.74, .56, .32), forza=.8, luce=1.55), .004, .0225, smusso=.001)
    cac = sbiadito(col("cacao"), (.60, .44, .24), .15, 16)
    piatta("RICERCATI", RYE, .745, .400, z2, 1.06, .140, cac, gradi=-1)
    piatta("& Briganti", RYE, .740, .030, z2, 1.24, .270, cac, gradi=-1)
    zt = pannello(rett(2.30, .190, .01), pittura("bordeaux", .15, legno=True), .020, .030, y=-.430)
    piatta("caffè · cornetti · pasticciotti", RYE, 0, -.430, zt, 2.00, .105, pittura("crema", .03))


@insegna("otranto_bianco")
def f():
    """Trattoria: tutto bianco. Le lettere bianche sulla lastra bianca si leggono solo per l'ombra che fanno."""
    strada((3.2, 1.1))
    bia = liscio((.84, .83, .80), .55, .2, .05)
    z = pannello(rett(2.88, .960, .004), bia, .030, .010, smusso=.003)
    scritta("bianco", COMFORTAA, 0, .070, z, 2.20, .480, bia, d=.075, grasso=.006, smusso=.006)
    piatta("cucina salentina", JOSEFINO, 0, -.350, z, 1.30, .100, pittura("grigio", .02), spazio=.06)


@insegna("otranto_condre")
def f():
    """Abbigliamento: bianco contro nero, tagliati di traverso, e le lettere che cambiano colore passando il confine."""
    strada((3.2, 1.3))
    a = rett(2.90, 1.06, .01)
    z = pannello(a, plastica("nero", .35, .5), .030, .010)
    meta = [(.30, -.7), (1.7, -.7), (1.7, .7), (-.30, .7)]
    ritaglia([meta], a, plastica("bianco", .35, .5), z + .0004, bordo=0)
    b = lettere(testo="CONTRE", font=ANTON, larg=2.50, alt=.620, tondo=.001)
    b = [spostata(v, 0, .060) for v in b]
    for lato, c in (([(.30, -.7), (-.30, .7), (-1.7, .7), (-1.7, -.7)], "bianco"), (meta, "nero")):
        sagomato(margine(b, 0, .0004, dentro=lato), .0008, plastica(c, .35, .5), z + .0014, .0001)
    piatta("moda donna", MONT, -.800, -.410, z, .84, .100, pittura("bianco", .02), peso=800)
    piatta("moda uomo", MONT, .850, -.410, z + .0014, .80, .100, pittura("nero", .02), peso=800)


@insegna("otranto_holus")
def f():
    """Trattoria: l'occhio egizio lungo tutta l'insegna, linea nera e palpebra blu, col nome dipinto sul papiro."""
    strada((3.2, 1.5))
    a = rotta(2.86, 1.26, .010, .05, 22)
    z = pannello(a, vero("rough_linen", .8, tinge=(.78, .58, .30), forza=.8, luce=1.6), .008, .012, smusso=.001)
    ner, blu, oc = pittura("nero", .1), pittura("petrolio", .1), pittura("mattone", .1)
    for y in (.520, -.560):
        scatola(2.60, .020, .0006, oc, 0, y, z, 0)
    x0 = -.800
    alm = curva([(-.480, .0), (-.20, .175), (.08, .200), (.36, .080), (.52, -.010), (.30, -.100), (.0, -.150), (-.26, -.110)])
    alm = alm if area(alm) > 0 else alm[::-1]
    sagomato([largo_(alm, .034)], .0006, ner, z, .0001, x0, .120)
    sagomato([alm], .0006, pittura("crema", .03), z + .0010, .0001, x0, .120)
    for q in dentro([poligono(50, .165)], [(px + .0, py - .020) for px, py in alm]):
        sagomato([q], .0006, blu, z + .0020, .0001, x0, .140)
    sagomato([poligono(40, .075)], .0006, ner, z + .0030, .0001, x0, .150)
    for p, w, c in (([(-.52, .18), (-.20, .33), (.12, .345), (.44, .22), (.60, .12)], .055, blu), ([(.0, -.170), (.02, -.34), (-.02, -.46)], .050, ner), ([(.12, -.17), (.28, -.36), (.50, -.44), (.62, -.34), (.54, -.24), (.44, -.30)], .036, ner)):
        sagomato([riga(curva(p, False, 6), w)], .0006, c, z + .0006, .0001, x0, .120)
    piatta("HORUS", CINZEL, .610, .110, z, 1.34, .360, ner, peso=900)
    piatta("cucina salentina", CINZEL, .610, -.240, z, 1.20, .110, oc, peso=800)


@insegna("otranto_il_panetdiere")
def f():
    """Panettiere: la madia infarinata, col mattarello coricato sopra e il nome scritto col dito nella farina."""
    strada((3.2, 1.5))
    leg = vero("wood_table", 1.3, tinge=(.50, .32, .17), forza=.5, luce=1.15)
    z = pannello(rett(2.90, 1.02, .02), leg, .034, .010, y=-.190, smusso=.006)
    r = random.Random(6)
    far = curva([((1.34 + r.uniform(-.06, .03)) * math.copysign(abs(math.cos(t)) ** .5, math.cos(t)), (.420 + r.uniform(-.04, .03)) * math.copysign(abs(math.sin(t)) ** .5, math.sin(t))) for t in (2 * math.pi * k / 40 for k in range(40))])
    ritaglia([spostata(far, 0, -.190)], spostata(rett(2.90, 1.02, .02), 0, -.190), granuloso((.86, .83, .76), (.78, .73, .64), 30, .003), z, d=.004, bordo=-.02)
    z += .0044
    scu = liscio((.075, .032, .014), .8, .05, 0)
    piatta("il Panettiere", PACIFICO, 0, -.120, z, 2.10, .400, scu)
    piatta("pane · friselle · pizzi", PACIFICO, 0, -.460, z, 1.20, .135, scu)
    tornio_x([(0, -1.34), (.040, -1.32), (.046, -1.12), (.030, -1.06), (.030, -1.02), (.105, -.98), (.110, 0), (.105, .98), (.030, 1.02), (.030, 1.06), (.046, 1.12), (.040, 1.32), (0, 1.34)], vero("oak_veneer_01", .8, tinge=(.70, .50, .28), forza=.6, luce=1.3), 0, .490, .110)


@insegna("otranto_panaleo_calzature")
def f():
    """Scarpe: tre scatole impilate male, ognuna con l'etichetta sul fianco: nome, mestiere e numero."""
    strada((3.2, 1.6))
    for i, (y, x, w, h, c, t, font, lw, lh, g) in enumerate(((-.500, .03, 2.84, .370, "petrolio", "CALZATURE", JOSEFINO, 1.70, .190, 0), (-.060, -.06, 2.70, .460, "arancio", "Panaleo", LOBSTER, 1.50, .310, 0), (.390, .10, 2.30, .340, "crema", "scarpe · borse", JOSEFINO, 1.20, .140, -1.5))):
        mat = liscio(col(c), .65, .15, .12)
        sagomato([rett(w, h, .008)], .070, mat, .010, .005, x, y, g)
        p = spostata([(0, h / 2 - .035)], x, y, g)[0]
        sagomato([rett(w + .050, .100, .006)], .016, liscio(tuple(.72 * v for v in col(c)), .65, .15, .12), .078, .004, *p, g)
        q = spostata([(-.14, -.045)], x, y, g)[0]
        zt = pannello(rett(w * .78, h - .140, .006), liscio(col("bianco"), .6, .1, .1), .002, .0812, x=q[0], y=q[1], gradi=g, smusso=.0005) if c != "arancio" else .0812
        piatta(t, font, *q, zt, lw, lh * (.86 if c != "arancio" else .92), pittura("nero" if c != "arancio" else "bianco", .03), gradi=g)
        n = spostata([(w / 2 - .150, -.045)], x, y, g)[0]
        sagomato([poligono(40, .085)], .002, liscio(col("nero"), .5, .2, 0), .0812, .0005, *n)
        piatta(("37", "42", "39")[i], OSWALD, *n, .0836, .100, None, pittura("bianco", .02), gradi=g)


@insegna("otranto_pundo_spesa")
def f():
    """Alimentari: il codice a barre lungo tutta la vetrina, e il nome al posto dei numeri."""
    strada((3.2, 1.4))
    z = pannello(rett(2.90, 1.20, .06), liscio(col("bianco"), .35, .5, .08), .026, .010)
    r = random.Random(23)
    x = -1.30
    ros, ner = pittura("rosso", .03), pittura("nero", .03)
    k = 0
    while x < 1.28:
        w = r.choice((.014, .022, .034, .050))
        lung = k in (0, 1) or x > 1.22
        scatola(w, .500 if not lung else .580, .0006, ner, x + w / 2, .250 if not lung else .210, z, 0)
        x += w + r.choice((.014, .020, .032))
        k += 1
    zb = pannello(rett(1.10, .230, .115), pittura("rosso", .08, lucido=.5), .012, z + .001, y=.250)
    piatta("spesa di tutti i giorni", FREDOKA, 0, .250, zb, .96, .096, pittura("bianco", .02))
    piatta("PUNTO", ARCHIVO, -.700, -.270, z, 1.20, .300, ros)
    piatta("SPESA", ARCHIVO, .680, -.270, z, 1.20, .300, ner)


@insegna("otranto_fodo_ottica_urso")
def f():
    """Ottica e fotografo: l'obiettivo visto di faccia, coi riflessi, e dentro l'impronta dell'orso."""
    strada((3.2, 1.5))
    z = pannello(rett(2.92, .860, .43), pittura("nero", .1, lucido=.4), .034, .010, y=-.040, smusso=.010)
    x, y = -.900, .0
    for R, c, zz, h in ((.660, metallo("alluminio", .3, .1, .2), .010, .070), (.600, liscio((.020, .020, .024), .4, .4, 0), .060, .030), (.470, metallo("alluminio", .25, .1, .2), .076, .024), (.440, liscio((.010, .010, .016), .2, .8, 0), .084, .020)):
        sagomato([poligono(100, R)], h, c, zz, .008, x, y)
    for k in range(60):
        a = math.radians(6 * k)
        scatola(.012, .040, .0008, pittura("bianco", .03), x + .545 * math.cos(a), y + .545 * math.sin(a), .0906, 0, 6 * k + 90) if k % 2 == 0 else None
    for R, c, d in ((.400, "#1d2a55", 0), (.320, "#3a2c6b", .0008), (.230, "#1b4f66", .0016)):
        sagomato([poligono(80, R)], .0006, liscio(tinta(c), .05, 1., 0), .1044 + d, .0001, x, y)
    figura_("paw", x, y - .005, .1070, .330, pittura("ocra", .03))
    sagomato([curva([(-.30, .12), (-.20, .27), (-.04, .335), (-.16, .22)])[::-1]], .0005, liscio((.75, .82, .95), .1, .8, 0), .1085, .0001, x, y)
    piatta("FOTO OTTICA", JOSEFINO, .560, .165, z, 1.40, .150, pittura("crema", .02), spazio=.03)
    piatta("ORSO", RIGHTEOUS, .560, -.085, z, 1.24, .270, pittura("ocra", .03))
    piatta("occhiali · lenti", JOSEFINO, .560, -.320, z, .96, .105, pittura("crema", .02))


@insegna("otranto_da_biagiu")
def f():
    """Pescheria: il banco di marmo col ghiaccio tritato e quattro pesci d'argento in fila sopra al nome."""
    strada((3.2, 1.5))
    mar = marmo()
    r = random.Random(2)
    ghi = [liscio(c, .08, 1., 0) for c in ((.80, .90, .95), (.90, .95, .97), (.68, .82, .90))]
    sagomato([rett(2.84, .480, .03)], .020, ghi[0], .010, .004, 0, .300)
    for k in range(260):
        a = [(.045 * r.uniform(.5, 1.1) * math.cos(t + r.uniform(-.3, .3)), .045 * r.uniform(.5, 1.1) * math.sin(t)) for t in (0, 1.3, 2.5, 3.8, 5.1)]
        sagomato([a], .014, ghi[k % 3], .020 + .0013 * (k % 19), .004, r.uniform(-1.37, 1.37), r.uniform(.090, .530))
    arg = [liscio(tinta(c), .15, .9, .05) for c in ("#6f8b9c", "#93a8b3", "#5d7a8c", "#9db0b9")]
    for k in range(4):
        x = -1.050 + .700 * k
        p = [(-.330, .115), (-.270, .0), (-.330, -.115), (-.215, -.035), (-.05, -.110), (.14, -.095), (.290, 0), (.14, .095), (-.05, .110), (-.215, .035)]
        q = curva(p, True, 6)
        sagomato([spostata(q if area(q) > 0 else q[::-1], x, .305, 8 if k % 2 else -6)], .050, arg[k], .046, .020)
        e = spostata([(.185, .030)], x, .305, 8 if k % 2 else -6)[0]
        sagomato([poligono(20, .026)], .004, liscio(col("bianco"), .1, .9, 0), .0955, .001, *e)
        sagomato([poligono(16, .013)], .003, liscio(col("nero"), .1, .9, 0), .0996, .001, *e)
    z = pannello(rett(2.92, .660, .010), mar, .080, .010, y=-.300, smusso=.010)
    piatta("Da Biagiu", OLEO, -.0, -.215, z, 1.80, .330, pittura("blu", .04))
    piatta("pesce fresco", OLEO, 0, -.490, z, .96, .130, pittura("rosso", .04))


@insegna("otranto_nalada")
def f():
    """Friggitoria: la fascia rotonda anni Settanta a strisce che girano l'angolo, giallo arancio e marrone."""
    strada((3.2, 1.45))
    z = pannello(rett(2.90, 1.20, .14), pittura("crema", .12, lucido=.5), .028, .010, smusso=.008)
    a = rett(2.90, 1.20, .14)
    for i, (c, k) in enumerate((("cacao", 0), ("mattone", 1), ("arancio", 2), ("giallo", 3))):
        d, w = .085 * k, .070
        p = raccorda([(-1.60, .480 - d), (1.30 - d, .480 - d), (1.30 - d, -.80)], .380 - d * .7, 14)
        ritaglia([riga(p, w)], a, pittura(c, .06, lucido=.5), z + .0003 * i, bordo=-.004)
    scritta("Nalada", CHANGO, -.300, -.120, z + .001, 1.86, .400, pittura("cacao", .05, lucido=.5), d=.022, smusso=.007)
    piatta("pizze · rustici · panzerotti", FREDOKA, -.300, -.450, z + .001, 1.66, .110, pittura("mattone", .03))


@insegna("otranto_otlanto_kids")
def f():
    """Bambini: il trenino di legno: la locomotiva e sette vagoncini, e sulle fiancate il nome."""
    strada((3.2, 1.5))
    col_ = ("rosso", "giallo", "verde", "azzurro", "arancio", "viola", "acqua")
    nero = pittura("cacao", .1, lucido=.4)
    def ruote(x0, x1, y):
        for x in (x0, x1):
            sagomato([poligono(30, .058)], .030, nero, .050, .008, x, y)
            sagomato([poligono(20, .022)], .006, pittura("crema", .05), .0800, .002, x, y)
    for k, (l, c) in enumerate(zip("OTRANTO", col_)):
        x = -1.270 + .340 * k
        sagomato([rett(.305, .360, .03)], .060, pittura(c, .12, lucido=.6), .010, .010, x, .250)
        piatta(l, FREDOKA, x, .255, .0706, None, .235, pittura("bianco", .02))
        ruote(x - .085, x + .085, .060)
    sagomato([[(.990, .070), (1.440, .070), (1.440, .300), (1.240, .300), (1.240, .560), (.990, .560)]], .060, pittura("blu", .12, lucido=.6), .010, .010)
    sagomato([rett(.130, .130, .01)], .004, pittura("giallo", .03), .0706, .001, 1.110, .440)
    sagomato([[(1.320, .300), (1.400, .300), (1.425, .430), (1.295, .430)]], .050, pittura("rosso", .12, lucido=.6), .010, .008)
    for dx, dy, q in ((0, .500, .045), (-.07, .580, .060)):
        sagomato([poligono(30, q)], .030, pittura("bianco", .05), .010, .012, 1.360 + dx, dy)
    ruote(1.080, 1.330, .060)
    scatola(2.90, .030, .030, vero("coated_pine_02", .9, luce=1.2), 0, -.020, .010, .004)
    for l, x, c in zip("KIDS", (-.480, -.170, .130, .450), ("fucsia", "arancio", "verde", "azzurro")):
        scritta(l, FREDOKA, x, -.225, .010, None, .270, pittura(c, .1, lucido=.6), d=.060, grasso=.010, smusso=.012)
    sul_muro("moda bimbo", FREDOKA, 0, -.560, 1.06, .140, pittura("blu", .05))


@insegna("otranto_telence")
def f():
    """Rosticceria: le tendine a fili di perline della porta, scostate, e il nome sul bastone che le regge."""
    strada((3.2, 1.6))
    mat = [liscio(col(c), .15, .8, .03) for c in ("arancio", "giallo", "verde", "bianco", "rosso")]
    for k in range(60):
        x = -1.400 + 2.800 * k / 59
        n = 7 if abs(x) < .55 else 9
        for j in range(n):
            y = .160 - .092 * j
            s = (1 if x > 0 else -1) * .10 * (j / 9) ** 1.5
            sagomato([rett(.020, .080, .009)], .016, mat[(k // 4 + j) % 5], .014 + .001 * (k % 2), .007, max(-1.45, min(1.45, x + s)), y, -6 * (1 if x > 0 else -1) * j / 9)
    z = pannello(rett(2.92, .560, .04), pittura("bordeaux", .18, legno=True), .050, .010, y=.440, filo=pittura("giallo", .05), dentro=.030, spesso=.012)
    piatta("Telence", LOBSTER, -.0, .500, z, 1.60, .320, pittura("crema", .04))
    piatta("pizze · rustici · panzerotti", FREDOKA, 0, .245, z, 1.56, .095, pittura("giallo", .03))


@insegna("otranto_frudda_piu")
def f():
    """Frutta: la mezza anguria coricata, coi semi, e una croce verde come quella delle farmacie, perché fa bene."""
    strada((3.2, 1.5))
    y0, A, B = .520, 1.44, 1.06
    m = lambda d: [((A - d) * math.cos(math.pi + math.pi * k / 70), y0 - .0 + (B - d) * math.sin(math.pi + math.pi * k / 70)) for k in range(71)]
    sagomato([m(0)], .060, pittura("bosco", .15, lucido=.6), .010, .018)
    sagomato([m(.070)], .006, liscio(tinta("#cfe3a0"), .4, .4, 0), .0702, .001)
    sagomato([m(.115)], .006, liscio(tinta("#c8323a"), .3, .6, .05), .0766, .001)
    z = .0830
    r = random.Random(3)
    for k in range(26):
        t = math.pi + math.pi * (k + .5) / 26
        d = .22 if k % 2 else .30
        x, y = (A - d) * math.cos(t), y0 + (B - d) * math.sin(t)
        if y < y0 - .16:
            sagomato([goccia(0, 0, .050, .028, math.degrees(t) + 180)], .004, liscio(col("cacao"), .2, .8, 0), z, .0015, x, y)
    piatta("FRUTTA", LILITA, -.230, .330, z, 1.54, .290, pittura("bianco", .02))
    cr = fusa(rett(.330, .110, .01), rett(.110, .330, .01), tondo=.008)
    LUCI.append(sagomato([cr], .030, acceso((.10, .85, .25), 1.1), z, .006, .800, .330))
    piatta("PIÙ", LILITA, 0, .030, z, .60, .230, pittura("giallo", .02))
    piatta("frutta · verdura", FREDOKA, 0, -.195, z, .86, .105, pittura("bianco", .02))


@insegna("otranto_il_ghioddone")
def f():
    """Trattoria: la bocca spalancata, due file di denti, e il nome è il boccone."""
    strada((3.2, 1.55))
    lab = curva([(-1.46, .04), (-1.02, .44), (-.42, .66), (0, .54), (.42, .66), (1.02, .44), (1.46, .04), (1.00, -.40), (.45, -.66), (0, -.69), (-.45, -.66), (-1.00, -.40)])
    lab = lab if area(lab) > 0 else lab[::-1]
    b = largo_(lab, -.125)
    sagomato([lab], .010, liscio((.055, .008, .012), .7, 0, 0), .008, .002)
    sagomato([lab, b[::-1]], .090, liscio(col("rosso"), .14, 1., .03), .010, .036)
    den = liscio((.90, .87, .78), .15, .8, .03)
    for s, n, h in ((1, 11, .190), (-1, 11, .160)):
        for k in range(n):
            x = (k - (n - 1) / 2) * .205
            lim = [p[1] for p in b if abs(p[0] - x) < .06 and p[1] * s > 0]
            if not lim:
                continue
            e = sum(lim) / len(lim)
            q = rett(.186, h + .10, .045)
            for v in dentro([spostata(q, x, e - s * (h - .10) / 2 )], largo_(b, .03)):
                sagomato([v], .050, den, .022, .016)
    z = pannello(rett(2.12, .360, .17), liscio(col("ocra"), .4, .3, .1), .030, .060, y=.015, smusso=.012)
    piatta("Il Ghiottone", SHRIK, 0, .060, z, 1.80, .190, pittura("bordeaux", .03))
    piatta("cucina salentina", OSWALD, 0, -.095, z, 1.10, .098, pittura("bordeaux", .03), spazio=.04)


costruisci_tutte()
