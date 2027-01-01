"""Le insegne di Otranto rifatte, prima parte (cinquantaseiesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("otranto_artigianato_salentinu")
def f():
    """Ceramiche: il piatto grande dipinto a mano, coi puntini blu sull'orlo e il galletto."""
    strada((3.2, 1.5))
    cer = liscio(col("panna"), .15, .9, .1)
    sagomato([ovale(1.42, .680)], .060, cer, .010, .026)
    sagomato([ovale(1.17, .500), ovale(1.15, .482)[::-1]], .004, pittura("azzurro", .05), .070, .001)
    for k in range(44):
        a = 2 * math.pi * k / 44
        sagomato([goccia(0, 0, .105, .050, math.degrees(math.atan2(.590 * math.sin(a), 1.290 * math.cos(a))))], .0008, pittura("azzurro" if k % 2 else "ocra", .03), .0708, .0001, 1.225 * math.cos(a), .535 * math.sin(a))
    z = .0712
    figura_("rooster", 0, .330, z, .240, pittura("mattone", .03))
    piatta("Artigianato", OLEO, 0, .075, z, 1.62, .255, pittura("blu", .03))
    piatta("Salentino", OLEO, 0, -.190, z, 1.30, .235, pittura("blu", .03))
    piatta("idee regalo", CAVEAT, 0, -.375, z, .60, .110, pittura("mattone", .03))


@insegna("otranto_cheaky_pas")
def f():
    """Jeans: la patta della tasca in tela blu, doppia cucitura arancio e un bottone di rame."""
    strada((3.2, 1.45))
    a = raccorda([(0, .52), (-1.43, .52), (-1.40, -.28), (0, -.62), (1.40, -.28), (1.43, .52), (0, .52)], .07)[:-1]
    z = pannello(a[::-1] if area(a) < 0 else a, stoffa((.060, .105, .215), .30, .2), .030, .010, smusso=.010)
    for d in (.045, .078):
        cuciti(largo_(a[::-1] if area(a) < 0 else a, -d), pittura("arancio", .03), z + .001, .050, .0045)
    piatta("CHEAKY", KNEWAVE, 0, .250, z, 1.62, .330, pittura("crema", .06))
    piatta("PAS", KNEWAVE, 0, -.105, z, .74, .300, pittura("arancio", .06))
    for s in (-1, 1):
        piatta("moda donna" if s < 0 else "moda uomo", OSWALD, s * .860, -.110, z, .62, .110, pittura("crema", .05), gradi=s * 8)
    ram = metallo("rame", .25, .2, .3)
    borchia(0, -.420, z, .065, ram)
    sagomato(anello(.078, .078, .012), .008, ram, z, .003, 0, -.420)


@insegna("otranto_il_maniero")
def f():
    """Trattoria: un pezzo di mura merlate, blocchi veri, con le lettere di ferro battuto inchiodate."""
    strada((3.2, 1.45))
    r = random.Random(3)
    pie = [vero("sandstone_cracks", 1.1, g, tinge=t, forza=.75, luce=l) for g, t, l in ((0, (.66, .56, .42), 1.0), (90, (.72, .63, .48), 1.15), (0, (.60, .50, .38), .9))]
    for j in range(4):
        y, x = -.48 + .245 * j, -1.44
        while x < 1.40:
            w = min(r.uniform(.30, .52), 1.44 - x)
            if 1.44 - x - w < .14:
                w = 1.44 - x
            scatola(w - .008, .238, .060, r.choice(pie), x + w / 2, y, .010 + r.uniform(0, .004), .010)
            x += w
    for k in range(6):
        scatola(.290, .190, .060, pie[k % 3], -1.295 + .518 * k, .475, .010, .012)
    fer = metallo("ferro", .5, .2, .3)
    scritta("Il Maniero", GOTICO, 0, .010, .075, 2.30, .460, fer, d=.018, stacco=.010)
    zt = pannello(rett(1.30, .170, .01), fer, .012, .076, y=-.430, smusso=.003)
    piatta("cucina salentina", GOTICO, 0, -.430, zt, 1.04, .120, pittura("oro", .05))


@insegna("otranto_blupar")
def f():
    """Trattoria blu: tre tondi di smalto sempre più scuri per BLU, e BAR nel buco bianco sotto."""
    strada((3.2, 1.45))
    for i, (l, c) in enumerate(zip("BLU", ("celeste", "azzurro", "blu"))):
        x = -.900 + .900 * i
        z = pannello(ovale(.500, .500, 90), pittura(c, .18, lucido=.6), .026, .010 + .014 * i, x=x, y=.150, smusso=.008)
        piatta(l, ARCHIVO, x, .165, z, None, .470, pittura("notte" if i == 0 else "bianco", .04))
    zt = pannello(rett(2.60, .300, .15), pittura("bianco", .15, lucido=.5), .024, .066, y=-.425, smusso=.008)
    piatta("BAR", ARCHIVO, -.890, -.425, zt, None, .190, pittura("blu", .03))
    piatta("cucina salentina", MONT, .290, -.425, zt, 1.50, .130, pittura("azzurro", .03), peso=700)


@insegna("otranto_malinero")
def f():
    """Trattoria del porto: la maglia a righe del marinaio stesa per largo, e il nome sul fazzoletto rosso."""
    strada((3.2, 1.45))
    a = onda(2.84, 1.16, .030, 1.2)
    z = pannello(a, stoffa("panna", .4), .020, .010, smusso=.006)
    f_ = lambda x: .030 * math.sin(2 * math.pi * 1.2 * x / 2.84)
    xs = [-1.42 + 2.84 * k / 60 for k in range(61)]
    for k in range(6):
        y = -.480 + .192 * k
        ritaglia([[(x, y - .042 + f_(x)) for x in xs] + [(x, y + .042 + f_(x)) for x in xs[::-1]]], a, stoffa("blu", .4), z)
    zn = pannello(nastro(2.66, .440, .17, .0), stoffa("rosso", .4), .016, z + .001, smusso=.006, y=.050, gradi=-2)
    piatta("MARINERO", ALFA, 0, .050, zn, 1.94, .260, pittura("bianco", .05), gradi=-2)
    zt = pannello(rett(1.30, .165, .01), stoffa("blu", .4), .008, z + .001, y=-.385, smusso=.002)
    piatta("cucina salentina", OLEO, 0, -.385, zt, 1.02, .115, pittura("bianco", .04))


@insegna("otranto_rhjs")
def f():
    """Abbigliamento: quattro lastre di alluminio a quote diverse, una lettera tagliata in ognuna."""
    strada((3.2, 1.45))
    for i, (l, y, c) in enumerate(zip("RHJS", (.10, .20, .04, .15), ("nero", "rosso", "nero", "nero"))):
        x = -1.08 + .720 * i
        a = rett(.690, .860, .006)
        b = [spostata(q, 0, 0) for q in lettere(testo=l, font=ANTON, larg=.50, alt=.620)]
        sagomato([a], .010, plastica(c, .4, .3), .010, .002, x, y)
        sagomato([a] + b, .016, metallo("alluminio", .32, .2, .3), .030, .002, x, y)
    sul_muro("moda donna · uomo", MONT, 0, -.505, 1.66, .125, pittura("nero", .05), peso=700)


@insegna("otranto_risrey")
def f():
    """Abbigliamento: una corona di lamiera d'oro larga quanto la vetrina, col nome sulla fascia viola."""
    strada((3.2, 1.55))
    punte = [(-1.36, -.20), (-1.46, .42), (-1.02, .10), (-.72, .58), (-.38, .14), (0, .70), (.38, .14), (.72, .58), (1.02, .10), (1.46, .42), (1.36, -.20)]
    oro = metallo("oro", .22, .15, .35)
    z = pannello([(-1.30, -.56), (1.30, -.56)] + punte[::-1], oro, .024, .010, smusso=.006)
    for (x, y), c in zip(punte[1:-1:2], ("carminio", "bosco", "carminio", "bosco", "carminio")):
        borchia(x * .985, y - .02, z + .004, .044, liscio(col(c), .08, 1., 0))
    a = [(-1.335, -.43), (1.335, -.43), (1.38, .02), (-1.38, .02)]
    zf = pannello(a, stoffa("viola", .3), .012, z, smusso=.004)
    piatta("RISREY", YESEVA, 0, -.150, zf, 1.72, .270, pittura("oro", .03))
    piatta("moda donna · uomo", YESEVA, 0, -.365, zf, 1.20, .090, pittura("crema", .03))


@insegna("otranto_mamala")
def f():
    """Abbigliamento: l'arcobaleno marrone e arancio degli anni Settanta, e il nome cicciotto che ci esce da sotto."""
    strada((3.2, 1.55))
    for i, (r, c) in enumerate(((1.36, "cacao"), (1.20, "mattone"), (1.04, "arancio"), (.88, "giallo"), (.72, "crema"))):
        sagomato([lunetta(2 * r, r * .86)], .016 + .007 * i, pittura(c, .15, lucido=.5), .010, .004, 0, -.460 + r * .43)
    z = .0565
    scritta("Mamala", CHANGO, 0, -.240, z, 2.20, .470, pittura("cacao", .05), d=.020, grasso=.030, smusso=.006)
    scritta("Mamala", CHANGO, 0, -.240, z + .021, 2.20, .470, pittura("crema", .08, lucido=.5), d=.014, smusso=.005)
    zt = pannello(rett(1.60, .165, .08), pittura("cacao", .1, lucido=.4), .018, .012, y=-.635, smusso=.004)
    piatta("moda donna · uomo", FREDOKA, 0, -.635, zt, 1.24, .105, pittura("giallo", .03))


@insegna("otranto_il_colsaro")
def f():
    """Trattoria: la bandiera nera strappata dal vento, con teschio e ossa, legata al pennone coricato."""
    strada((3.2, 1.55))
    r = random.Random(8)
    f_ = lambda x: .030 * math.sin(x * 4.2)
    su = [(x, .480 + f_(x)) for x in (-1.36 + 2.72 * k / 50 for k in range(51))]
    giu = [(x, -.560 + f_(x) + (r.uniform(-.06, .07) if 0 < k < 60 else 0) + (.10 if k % 11 == 5 else 0)) for k, x in enumerate(-1.36 + 2.72 * k / 60 for k in range(61))]
    z = pannello(giu + su[::-1], stoffa((.030, .030, .034), .35), .012, .030, smusso=.003)
    tubo([(-1.46, .560, .050), (1.46, .560, .050)], .030, vero("dark_wood", .5), morbido=False)
    for k in range(9):
        x = -1.24 + .310 * k
        tubo([(x - .02, .480 + f_(x), .044), (x, .600, .070), (x + .03, .590, .030), (x + .02, .470 + f_(x), .046)], .009, corda_())
    figura_("skull-crossed-bones", 0, .270, z, .400, pittura("crema", .08))
    piatta("IL", SANCREEK, -.620, .270, z, None, .190, pittura("crema", .08))
    piatta("CORSARO", SANCREEK, 0, -.130, z, 2.10, .310, pittura("crema", .08))
    piatta("cucina salentina", SANCREEK, 0, -.380, z, 1.20, .115, pittura("ocra", .03))


@insegna("otranto_la_madlegada")
def f():
    """Abbigliamento: il cielo prima dell'alba in sette strisce, dalla notte al giallo."""
    strada((3.2, 1.4))
    a = ovale(1.45, .620, 160, .55)
    z = pannello(a, pittura("notte", .12, lucido=.4), .030, .010, smusso=.010)
    for i, (y, c) in enumerate(((.28, "viola"), (.12, "#8f3a78"), (-.03, "#c94f6d"), (-.17, "salmone"), (-.30, "#f0a24a"), (-.42, "giallo"))):
        ritaglia([[(-1.5, -.7), (1.5, -.7), (1.5, y), (-1.5, y)]], a, pittura(tinta(c) if c[0] == "#" else c, .08, lucido=.4), z + .0004 * i, bordo=-.010)
    z += .0030
    sagomato([largo_(curva([(1.10, .50), (.99, .39), (1.08, .25), (1.22, .26), (1.12, .33), (1.10, .42)]), 0)], .0008, pittura("crema", .03), z, .0001)
    for x, y, q in ((-1.15, .40, .035), (-.90, .49, .022), (.70, .47, .025), (-.35, .51, .018), (.25, .42, .020), (-1.30, .22, .018)):
        sagomato([poligono(4, q)], .0008, pittura("crema", .03), z, .0001, x, y)
    piatta("La Madrugada", PACIFICO, 0, .050, z, 2.36, .430, pittura("bianco", .03))
    piatta("moda donna · uomo", COMFORTAA, 0, -.440, z, 1.24, .105, pittura("viola", .03))


@insegna("otranto_peccato_di_mosto")
def f():
    """Trattoria: la foglia di fico, quella del peccato, dipinta su lamiera coi nervi in rilievo."""
    strada((3.2, 1.5))
    a = curva([(-1.46, .02), (-1.18, .16), (-1.06, .46), (-.72, .36), (-.44, .66), (-.02, .42), (.40, .62), (.66, .34), (1.06, .40), (1.22, .18), (1.46, .00), (1.20, -.18), (1.02, -.42), (.64, -.36), (.38, -.64), (-.04, -.44), (-.46, -.66), (-.74, -.38), (-1.06, -.46), (-1.18, -.14)])
    a = a if area(a) > 0 else a[::-1]
    z = pannello(a, pittura("bosco", .22, lucido=.45), .030, .010, smusso=.010)
    ver = pittura("verde", .1)
    for x0, x1, y1 in ((-1.0, -.92, .33), (-.62, -.42, .52), (.16, .36, .48), (.80, .98, .28)):
        for s in (-1, 1):
            ritaglia([riga([(x0, 0), ((x0 + x1) / 2 + .02, s * y1 * .55), (x1, s * y1)], .016)], a, ver, z)
    ritaglia([riga([(-1.42, .02), (1.42, 0)], .020)], a, ver, z + .0008)
    piatta("Peccato", LOBSTER, -.16, .190, z + .002, 1.62, .370, pittura("crema", .05))
    piatta("di Mosto", LOBSTER, .16, -.160, z + .002, 1.62, .320, pittura("lilla", .03))
    piatta("cucina salentina", LOBSTER, 0, -.395, z + .002, .72, .090, pittura("crema", .03))


@insegna("otranto_l_altlo_baffo")
def f():
    """Trattoria: un paio di baffi neri larghi come la vetrina, e il nome pettinato sopra."""
    strada((3.2, 1.4))
    m = [(0, .34), (.28, .47), (.66, .40), (1.00, .12), (1.26, .08), (1.34, .26), (1.47, .24), (1.45, -.08), (1.20, -.34), (.78, -.47), (.36, -.44), (0, -.26)]
    a = curva(m + [(-x, y) for x, y in m[-2:0:-1]])
    a = a if area(a) > 0 else a[::-1]
    z = pannello(a, pittura("nero", .18, lucido=.6), .050, .010, smusso=.020)
    piatta("L'Altro Baffo", SHRIK, 0, .070, z, 2.06, .320, pittura("crema", .05))
    piatta("cucina salentina", OSWALD, 0, -.205, z, 1.20, .115, pittura("ocra", .03), spazio=.04)


@insegna("otranto_sosda_e_gusta")
def f():
    """Rosticceria da mangiare in macchina: un pezzo d'asfalto con le strisce blu e il cartello del parcheggio."""
    strada((3.2, 1.4))
    asf = granuloso((.085, .085, .090), (.040, .040, .044), 40, .004)
    sagomato([rotta(2.90, 1.02, .008, .06, 6)], .030, asf, .010, .006, 0, -.050)
    z = .0408
    for x in (-.690, 1.300):
        scatola(.045, .92, .0008, pittura("azzurro", .35), x, -.050, z, 0)
    scatola(2.035, .045, .0008, pittura("azzurro", .35), .305, -.490, z + .0002, 0)
    zp = pannello(rett(.620, .620, .05), pittura("blu", .15, lucido=.5), .016, z + .010, x=-1.090, y=.180, filo=pittura("bianco", .05), dentro=.022, spesso=.014)
    piatta("P", OVERPASS, -1.085, .180, zp, None, .400, pittura("bianco", .05), peso=900)
    piatta("SOSTA", OVERPASS, .300, .215, z, 1.50, .300, pittura("bianco", .28), peso=900)
    piatta("E GUSTA", OVERPASS, .300, -.125, z, 1.70, .290, pittura("giallo", .28), peso=900)
    piatta("pizze · rustici · panzerotti", OVERPASS, .300, -.370, z, 1.64, .098, pittura("bianco", .1), peso=700)


@insegna("otranto_iabapa")
def f():
    """Abbigliamento: il pannello anni Ottanta tutto cerchi, scalette e righini, con le lettere nere."""
    strada((3.2, 1.35))
    a = rett(2.88, 1.10, .02)
    z = pannello(a, plastica("panna", .4, .3), .030, .010)
    metti_ = lambda b, c, k=0: ritaglia([b], a, plastica(c, .4, .3), z + .0006 * k)
    metti_(spostata(poligono(50, .42), -1.18, .30), "salmone")
    metti_([(.62, -.56), (1.46, -.56), (1.46, .22)], "menta")
    metti_(spostata(rett(.50, .50, .002), 1.05, .36, 20), "giallo")
    metti_([(-.72, -.56), (-.10, -.56), (-.41, -.26)], "azzurro")
    ner = plastica("nero", .4, .3)
    for k in range(5):
        metti_(spostata(rett(.36, .020, .001), -1.17, -.24 - .055 * k), "nero", 1)
    for k in range(18):
        metti_(spostata(poligono(10, .013), .16 + .07 * (k % 6), .48 - .07 * (k // 6)), "nero", 1)
    metti_(riga([(.86 + .07 * k, -.44 + (.05 if k % 2 else -.02)) for k in range(7)], .020), "rosso", 1)
    for l, x, al, g in zip("IABAPÀ", (-1.02, -.68, -.22, .24, .68, 1.10), (.42, .46, .42, .48, .42, .56), (-4, 3, -3, 4, -2, 5)):
        scritta(l, BUNGEE, x, .030 + (.05 if l == "À" else 0), z + .003, None, al, ner, d=.014, smusso=.003, gradi=g)
    piatta("moda donna · uomo", MONT, 0, -.335, z + .0035, 1.28, .100, ner, peso=800)


@insegna("otranto_l_ortare")
def f():
    """Trattoria con l'orto: il fianco della cassetta di legno, col nome a stampino verde."""
    strada((3.2, 1.4))
    leg = [vero("coated_pine_02", 1.3, tinge=(.72, .54, .33), forza=.6, luce=1.35), vero("oak_veneer_01", 1.5, tinge=(.76, .60, .40), forza=.6, luce=1.4)]
    for i, (y, h) in enumerate(((.385, .30), (0, .42), (-.395, .30))):
        scatola(2.86, h, .020, leg[i % 2], .01 * (-1) ** i, y, .030, .003)
    for s in (-1, 1):
        scatola(.17, 1.16, .026, leg[1], s * 1.30, 0, .0515, .004)
        for y in (.46, .31, .12, -.12, -.32, -.47):
            borchia(s * 1.30, y, .078, .012, metallo("ferro"))
    z = .0506
    ver = sbiadito((.012, .060, .028), (.62, .46, .28), .12, 14)
    piatta("PRODOTTO DI CASA", BLACKOPS, 0, .385, z, 1.50, .115, ver)
    piatta("L'ORTALE", BLACKOPS, 0, 0, z, 2.20, .300, ver)
    piatta("cucina salentina", BLACKOPS, 0, -.395, z, 1.62, .125, sbiadito(col("bordeaux"), (.62, .46, .28), .1, 14))


@insegna("otranto_la_botte_del_barone")
def f():
    """Vini sfusi: il fondo di una botte vera, cerchiato di ferro, col nastro bordeaux del casato."""
    strada((3.2, 1.6))
    leg = vero("rough_wood", 1.0, 90, tinge=(.38, .22, .11), forza=.6)
    c = ovale(.680, .680, 100)
    for k in range(6):
        for q in dentro([[(-.68 + .228 * k, -.7), (-.68 + .228 * (k + 1) - .006, -.7), (-.68 + .228 * (k + 1) - .006, .7), (-.68 + .228 * k, .7)]], largo_(c, -.02)):
            sagomato([q], .030, leg, .010 + .001 * (k % 2), .004)
    sagomato([ovale(.705, .705, 100), ovale(.640, .640, 100)[::-1]], .060, metallo("ferro", .5, .2, .3), .010, .006)
    for k in range(12):
        borchia(.672 * math.cos(k * math.pi / 6), .672 * math.sin(k * math.pi / 6), .070, .014, metallo("ottone"))
    figura_("crown", 0, .440, .0412, .300, pittura("oro", .05))
    z = pannello(nastro(2.92, .540, .20), pittura("bordeaux", .15, lucido=.5), .024, .074, filo=pittura("oro", .05), dentro=.026, spesso=.010, y=.010)
    piatta("La Botte del Barone", CINZEL, 0, .090, z, 2.24, .225, pittura("crema", .04), peso=900)
    piatta("bevande · vini", CINZEL, 0, -.140, z, 1.00, .110, pittura("oro", .03), peso=800)


@insegna("otranto_vicoro_matto")
def f():
    """Trattoria nel vicolo: la targa di marmo della via montata storta, col numero civico che non c'entra niente."""
    strada((3.2, 1.5))
    z = pannello(rett(2.16, .860, .006), marmo(), .026, .010, x=-.300, y=.060, gradi=-6, smusso=.004)
    fer = metallo("ottone", .3, .3, .5)
    for sx, sy in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        p = spostata([(sx * .99, sy * .35)], -.300, .060, -6)[0]
        borchia(*p, z, .022, fer)
    ner = pittura("nero", .15)
    piatta("VICOLO", CINZEL, -.265, .375, z, .96, .150, ner, peso=800, gradi=-6)
    for l, dx, dy, g in zip("MATTO", (-.72, -.33, .02, .34, .72), (-.01, .03, -.03, .03, -.01), (8, -14, 10, -8, 190)):
        p = spostata([(dx, -.040 + dy)], -.300, .060, -6)[0]
        piatta(l, CINZEL, *p, z, None, .300, ner, peso=900, gradi=g - 6)
    piatta("cucina salentina", CINZEL, -.335, -.268, z, 1.20, .100, ner, peso=800, gradi=-6)
    zc = pannello(rett(.500, .420, .02), liscio(col("panna"), .15, .8, .1), .018, .010, x=1.130, y=.280, gradi=5, filo=pittura("blu", .05), dentro=.022, spesso=.012)
    piatta("7½", DMSERIF, 1.130, .280, zc, .33, .220, pittura("blu", .05), gradi=5)


@insegna("otranto_la_dimora_di_idrusa")
def f():
    """Abbigliamento elegante: niente fondo, solo ferro battuto. Il nome in mezzo ai riccioli del cancello."""
    strada((3.2, 1.5))
    fer = metallo("ferro", .45, .15, .3)
    for y in (.560, -.430):
        tubo([(-1.40, y, .030), (1.40, y, .030)], .012, fer, morbido=False)
    for s in (-1, 1):
        tubo([(s * 1.40, .560, .030), (s * 1.40, -.430, .030)], .012, fer, morbido=False)
        for y, v in ((.400, 1), (-.270, -1)):
            ricciolo(s * 1.225, y, .030, .130, 1.6, fer, .009, s * v)
        ricciolo(s * .36, .640, .030, .075, 1.5, fer, .008, s)
        borchia(s * 1.40, .560, .034, .032, metallo("ottone", .2, .1, .2))
    nero = pittura("nero", .12, lucido=.3)
    scritta("La Dimora", PARISIENNE, -.02, .300, .010, 1.70, .340, nero, d=.014, stacco=.014, grasso=.006)
    scritta("di Idrusa", PARISIENNE, -.02, -.115, .010, 1.86, .400, nero, d=.014, stacco=.014, grasso=.006)
    zt = pannello(nastro(1.50, .165, .07), metallo("ottone", .25, .2, .3), .012, .036, y=-.430, smusso=.003)
    piatta("moda donna · uomo", CINZEL, 0, -.430, zt, 1.06, .090, nero, peso=800)


@insegna("otranto_maie")
def f():
    """Borse: un pannello di paglia intrecciata, orlato di corda, con le lettere corallo cucite sopra."""
    strada((3.2, 1.45))
    pag = [granuloso(a, b, 60, .003) for a, b in (((.60, .38, .15), (.50, .30, .11)), ((.50, .31, .11), (.40, .23, .08)))]
    for i in range(23):
        for j in range(8):
            scatola(.126, .126, .012, pag[(i + j) % 2], -1.375 + .125 * i, -.480 + .125 * j, .012 + .003 * ((i + j) % 2), .005)
    a = spostata(rett(2.88, 1.01, .06), 0, -.0425)
    tubo([(x, y, .030) for x, y in a], .022, corda_((.55, .36, .18)), True, False)
    for s in (-1, 1):
        tubo([(s * .62 + .24 * math.cos(math.pi * k / 16), .470 + .235 * math.sin(math.pi * k / 16), .028) for k in range(17)], .018, vero("brown_leather", .3))
    cor = stoffa("panna", .3, .1)
    scritta("MAIE", LILITA, 0, .045, .0285, 1.96, .520, cor, d=.018, smusso=.007)
    zt = pannello(rett(1.20, .180, .02), vero("brown_leather", .6), .010, .0285, y=-.365)
    piatta("borse · accessori", FREDOKA, 0, -.365, zt, .98, .110, pittura("crema", .03))


@insegna("otranto_il_cicrope")
def f():
    """Abbigliamento: lettere grosse sul muro, e la O è l'occhio solo che ti segue."""
    strada((3.2, 1.35))
    ner = pittura("nero", .12, lucido=.5)
    scritta("IL", ARCHIVO, -1.300, .470, .010, None, .170, ner, d=.030, stacco=.012)
    for l, x in zip("CICLPE", (-1.235, -.905, -.590, -.215, .845, 1.245)):
        scritta(l, ARCHIVO, x, .070, .010, None, .430, ner, d=.040, stacco=.012, smusso=.005)
    x, y = .300, .070
    sagomato([ovale(.335, .335, 80)], .040, ner, .022, .008, x, y)
    tornito([(.300, 0), (.290, .035), (.220, .075), (.120, .098), (0, .105)], liscio((.92, .90, .86), .08, 1., 0), x, y, .060, "Z", 60)
    for q, c, z in ((.150, "azzurro", .1620), (.078, "nero", .1660)):
        sagomato([poligono(50, q)], .004, liscio(col(c), .08, 1., 0), z, .0015, x - .020, y)
    sagomato([poligono(24, .028)], .001, liscio((1, 1, 1), .2, .4, 0), .1704, .0003, x + .030, y + .050)
    zt = pannello(rett(1.90, .190, .095), ner, .020, .010, y=-.430)
    piatta("moda donna · uomo", MONT, 0, -.430, zt, 1.48, .112, pittura("bianco", .03), peso=800)


@insegna("otranto_ontine")
def f():
    """Abbigliamento: cinque nastri di lamiera che ondeggiano uno sull'altro, dal blu all'acqua."""
    strada((3.2, 1.45))
    for i, (c, y, am, fa) in enumerate((("notte", .300, .070, 0), ("blu", .120, .066, .7), ("azzurro", -.060, .060, 1.4), ("acqua", -.240, .054, 2.1), ("menta", -.410, .048, 2.8))):
        g = lambda x: am * math.sin(x * 3.1 + fa)
        xs = [-1.45 + 2.90 * k / 70 for k in range(71)]
        sagomato([[(x, y - .150 + .6 * g(x)) for x in xs] + [(x, y + .220 + g(x)) for x in xs[::-1]]], .018, pittura(c, .15, lucido=.5), .010 + .016 * i, .006)
    z = .0935
    scritta("Ondine", GREAT, 0, .080, z, 2.00, .560, pittura("bianco", .05, lucido=.5), d=.012, grasso=.010, smusso=.003, piega=lambda x, y: (x, y + .050 * math.sin(x * 3.1 + 1.4)))
    piatta("moda donna · uomo", JOSEFINO, 0, -.420, z, 1.40, .115, pittura("notte", .03))


@insegna("otranto_the_cole")
def f():
    """Abbigliamento minimale: una lastra di plexiglas sui distanziali, lettere nere e un torsolo rosso per la O."""
    strada((3.2, 1.3))
    sagomato([rett(2.86, .98, .01)], .012, plexi((.95, .98, 1.), .42), .060, .002)
    for sx in (-1, 1):
        for sy in (-1, 1):
            tornito([(.020, 0), (.020, .068), (.026, .068), (.026, .078), (0, .078)], metallo("cromo", macchie=.1), sx * 1.34, sy * .40, .002, "Z", 20)
    z, ner = .0728, pittura("nero", .03)
    piatta("THE", JOSEFINO, -.930, .095, z, None, .270, ner)
    for l, x in zip("CRE", (-.330, .660, 1.040)):
        piatta(l, JOSEFINO, x, .095, z, None, .380, ner)
    m = [(.155, .190), (.100, .120), (.060, .0), (.100, -.120), (.145, -.185), (0, -.200)]
    b = curva([(0, .165)] + m + [(-x, y) for x, y in m[-2::-1]])
    sagomato([b if area(b) > 0 else b[::-1]], .0008, pittura("rosso", .03), z, .0001, .150, .085)
    sagomato([goccia(.145, .270, .130, .060, 40)], .0008, pittura("verde", .03), z + .0002, .0001)
    for s in (-1, 1):
        sagomato([goccia(.150 + s * .016, .060, .060, .024, 90)], .0008, pittura("cacao", .03), z + .001, .0001)
    piatta("moda donna · uomo", JOSEFINO, 0, -.300, z, 1.50, .105, ner, spazio=.06)


@insegna("otranto_impelo")
def f():
    """Abbigliamento classico: l'architrave di un tempio, con le lettere di bronzo e i dentelli sotto la cornice."""
    strada((3.2, 1.45))
    pie = vero("plastered_wall", 1.6, tinge=(.80, .76, .68), forza=.6, luce=1.25)
    scatola(2.92, .100, .130, pie, 0, .510, .010, .010)
    scatola(2.80, .060, .100, pie, 0, .430, .010, .008)
    for k in range(23):
        scatola(.075, .075, .075, pie, -1.320 + .120 * k, .362, .010, .003)
    scatola(2.76, .560, .050, pie, 0, .040, .010, .006)
    scatola(2.84, .060, .080, pie, 0, -.270, .010, .008)
    scatola(2.70, .220, .040, pie, 0, -.410, .010, .005)
    bro = metallo("bronzo", .32, .2, .4)
    scritta("IMPERO", CINZEL, 0, .050, .0605, 2.06, .350, bro, d=.022, stacco=.006, peso=900)
    for s in (-1, 1):
        figura_("laurels", s * 1.215, .050, .0605, .260, bro, d=.006)
    piatta("MODA DONNA · UOMO", CINZEL, 0, -.410, .0505, 1.50, .100, pittura("cacao", .1), peso=800)


@insegna("otranto_napabijri")
def f():
    """Giacconi: il piumino arancione visto da vicino, a salsicciotti cuciti, con l'etichetta di stoffa."""
    strada((3.2, 1.45))
    ny = liscio(col("arancio"), .34, .5, .08)
    for k in range(5):
        y = -.490 + .245 * k
        n = 46
        g = lambda x: .010 * math.sin(x * 19 + k * 2) + .006 * math.sin(x * 41 + k)
        xs = [-1.42 + 2.84 * i / n for i in range(n + 1)]
        q = [(x, y - .118 + g(x)) for x in xs] + [(1.455, y)] + [(x, y + .118 - g(x + .3)) for x in xs[::-1]] + [(-1.455, y)]
        sagomato([q], .130, ny, .006, .062)
    nott = stoffa("notte", .25, .1)
    zt = pannello(rett(2.16, .660, .02), nott, .012, .1365, y=.010, smusso=.003)
    cuciti(spostata(rett(2.10, .600, .015), 0, .010), pittura("crema", .03), zt, .040, .0030)
    piatta("NAPABIJRI", ARCHIVO, 0, .090, zt, 1.86, .250, pittura("bianco", .04))
    piatta("moda donna · uomo", MONT, 0, -.165, zt, 1.30, .100, pittura("arancio", .03), peso=700)


@insegna("otranto_friggitoria_guglia_matta")
def f():
    """Friggitoria: la scatola di cartone a righe bianche e rosse del fritto, con l'orlo a onde."""
    strada((3.2, 1.55))
    n = 13
    su = lambda x: .500 + .045 * abs(math.sin((x + 1.45) * math.pi / (2.90 / n)))
    xs = [-1.45 + 2.90 * k / 130 for k in range(131)]
    a = [(-1.22, -.64), (1.22, -.64)] + [(x, su(x)) for x in xs[::-1]]
    z = pannello(a, liscio(col("bianco"), .7, .1, .2), .020, .010, smusso=.002)
    for k in range(0, n, 2):
        x0, x1 = -1.45 + 2.90 * k / n, -1.45 + 2.90 * (k + 1) / n
        ritaglia([[(x0 * 1.22 / 1.45, -.64), (x1 * 1.22 / 1.45, -.64), (x1, .60), (x0, .60)]], a, liscio(col("rosso"), .7, .1, .2), z)
    b = ovale(1.10, .440, 110, .8)
    zt = pannello(b, liscio(col("giallo"), .6, .15, .15), .006, z + .001, y=-.050, filo=pittura("rosso", .03), dentro=.030, spesso=.014, smusso=.001)
    piatta("FRIGGITORIA", BANGERS, 0, .170, zt, 1.42, .180, pittura("rosso", .03), spazio=.04)
    piatta("GUGLIA MATTA", BANGERS, 0, -.070, zt, 1.80, .245, pittura("nero", .03), spazio=.03)
    piatta("cucina salentina", BANGERS, 0, -.295, zt, .98, .110, pittura("rosso", .03), spazio=.04)


@insegna("otranto_l_ora_di_mezzu")
def f():
    """Trattoria: la sveglia a palette ferma su mezzogiorno, l'ora di mangiare."""
    strada((3.2, 1.45))
    z = pannello(rett(2.90, 1.24, .12), plastica("arancio", .3, .6), .050, .010, smusso=.020)
    sagomato([rett(2.66, .740, .05)], .004, plastica("nero", .4, .3), z, .001, 0, .150)
    z += .0046
    pal = plastica((.050, .050, .054), .5, .2)
    for x, w, t, al, c in ((-.985, .610, "L'ORA", .215, "crema"), (-.455, .380, "DI", .215, "crema"), (.300, 1.050, "MEZZO", .330, "bianco"), (1.085, .440, "12:00", .150, "giallo")):
        for s in (-1, 1):
            sagomato([rett(w, .298, .025)], .012, pal, z, .003, x, .150 + s * .1515)
        piatta(t, OSWALD, x, .150, z + .0126, w - .10, al, pittura(c, .03), peso=600)
        scatola(w, .007, .0008, pittura("nero", 0), x, .150, z + .0140, 0)
    piatta("cucina salentina", RIGHTEOUS, 0, -.415, .0610, 1.66, .150, pittura("cacao", .03))


@insegna("otranto_ice_damy")
def f():
    """Gelateria: una cialda a quadretti su cui cola la fragola, con gli zuccherini."""
    strada((3.2, 1.5))
    cia = pittura("ocra", .10, lucido=.15)
    a = rett(2.84, 1.24, .10)
    z = pannello(a, cia, .026, .010, smusso=.008, y=-.010)
    scu = pittura("mattone", .1)
    for k in range(-9, 10):
        for g in (52, -52):
            ritaglia([spostata(rett(2.4, .014, .001), .30 * k, 0, g)], spostata(a, 0, -.010), scu, z + (.0006 if g > 0 else 0), bordo=-.020)
    r = random.Random(2)
    p = [(-1.46, .66), (-1.46, .10)]
    for k in range(10):
        x0 = -1.46 + .292 * k
        gi_ = r.choice((.20, .34, .28, .42)) if k not in (4, 5) else .22
        p += [(x0 + .05, -.02 - gi_), (x0 + .146, -.10 - gi_), (x0 + .242, -.02 - gi_), (x0 + .292, .02 - .12)]
    p += [(1.46, .10), (1.46, .66)]
    b = curva(p)
    b = largo_([(max(-1.47, min(1.47, x)), min(.67, y)) for x, y in b], -.002)
    fra = liscio(col("rosa"), .12, .9, .03)
    sagomato([b], .050, fra, z - .001, .020)
    z += .0495
    for _ in range(46):
        x, y = r.uniform(-1.36, 1.36), r.uniform(.45, .60)
        sagomato([rett(.050, .014, .007)], .005, plastica(r.choice(("rosso", "giallo", "azzurro", "bianco", "menta")), .2, .6), z, .002, x, y, r.uniform(0, 180))
    piatta("Ice Damy", PAYTONE, 0, .190, z + .001, 2.10, .380, pittura("bianco", .02))
    zt = pannello(rett(1.44, .185, .09), liscio(col("bordeaux"), .3, .5, .05), .020, .0375, y=-.475)
    piatta("gelati · spumoni", FREDOKA, 0, -.475, zt, 1.14, .125, pittura("crema", .02))


@insegna("otranto_berledibi")
def f():
    """Scarpe e borse: il cuoio coi forellini della scarpa inglese, il bordo a festoni e le cuciture doppie."""
    strada((3.2, 1.35))
    a = smerlata(2.86, 1.08, .075)
    cu = vero("brown_leather", .8, tinge=(.20, .075, .030), lucido=.4)
    z = pannello(a, cu, .020, .010, smusso=.006)
    b = smerlata(2.58, .820, .060)
    z2 = pannello(b, vero("brown_leather", .7, tinge=(.50, .26, .11), lucido=.4, luce=1.2), .014, z, smusso=.005)
    ner = pittura("cacao", 0)
    for x, y, _ in perle([largo_(rett(2.70, .940, .02), 0) + [largo_(rett(2.70, .940, .02), 0)[0]]], .075):
        sagomato([poligono(14, .015)], .0008, ner, z + .0002, .0001, x, y)
    for d in (.060, .080):
        cuciti(rett(2.58 - 2 * d, .820 - 2 * d, .03), pittura("crema", .03), z2, .040, .0028)
    piatta("Berledibi", DMSERIF, 0, .075, z2, 1.80, .340, pittura("crema", .04))
    piatta("scarpe · borse", DMSERIF, 0, -.220, z2, .96, .115, pittura("ocra", .02))


@insegna("otranto_di_borina")
def f():
    """Bar del porto: le bandierine del gran pavese appese alla sagola, una per lettera."""
    strada((3.2, 1.35))
    arco_ = lambda x: -.150 * (1 - (x / 1.45) ** 2)
    tubo([(x, .480 + arco_(x), .030) for x in (-1.47 + 2.94 * k / 24 for k in range(25))], .011, corda_())
    col_ = ("blu", "giallo", None, "rosso", "bianco", "blu", "giallo", "rosso", "bianco")
    for k, (l, c) in enumerate(zip("DI BOLINA", col_)):
        if not c:
            continue
        x = (-1.29, -1.00, 0, -.640, -.320, 0, .320, .640, .960)[k] + (.06 if k > 2 else 0)
        y = .480 + arco_(x)
        z = pannello([(-.148, 0), (-.148, -.560), (0, -.430), (.148, -.560), (.148, 0)], stoffa(c, .3, .15), .010, .022, x=x, y=y, gradi=math.degrees(math.atan(.30 * x / 2.1)), smusso=.003)
        chiara = c in ("giallo", "bianco")
        piatta(l, ARCHIVO, x, y - .225, z, None, .230, pittura("blu" if chiara else "bianco", .03))
    zt = pannello(rett(2.30, .200, .02), pittura("notte", .2, legno=True), .020, .010, y=-.480)
    piatta("caffè · cornetti · pasticciotti", MONT, 0, -.480, zt, 2.00, .115, pittura("bianco", .03), peso=700)


@insegna("otranto_contlovento")
def f():
    """Abbigliamento: le lettere che il vento piega e si porta via, una dopo l'altra."""
    strada((3.2, 1.45))
    pet = pittura("petrolio", .12, lucido=.5)
    for l, x, al, _ in in_fila("CONTROVENTO", RACING, 2.72, .330, .018):
        t = (x + 1.36) / 2.72
        scritta(l, RACING, x, -.060 + .330 * t ** 2.2, .010, None, al, pittura("petrolio", .12, lucido=.5) if t < .62 else pittura("acqua", .12, lucido=.5), d=.026, stacco=.014, smusso=.004, gradi=16 * t ** 2)
    for y, x0, x1, c in ((.420, -1.40, -.10, "celeste"), (.300, -1.20, .30, "acqua"), (-.300, -1.42, .70, "celeste"), (-.400, -1.05, 1.10, "acqua")):
        p = [(x0 + (x1 - x0) * k / 30, y + .030 * math.sin(k / 30 * 5) + .07 * (k / 30) ** 2) for k in range(31)]
        sagomato([striscia(p, .034)[0]], .008, pittura(c, .1), .010, .002)
    zt = pannello(rett(1.60, .175, .03), pet, .018, .010, x=.20, y=-.550, gradi=0)
    piatta("moda donna · uomo", MONT, .20, -.550, zt, 1.32, .105, pittura("bianco", .03), peso=700)


@insegna("otranto_terlazza_san_pietro")
def f():
    """Trattoria con terrazza: la balaustra di pietra a colonnine, col nome inciso sul corrimano alto."""
    strada((3.2, 1.55))
    pie = vero("sandstone_cracks", 1.3, tinge=(.78, .69, .53), forza=.75, luce=1.35)
    scatola(2.94, .500, .100, pie, 0, .340, .010, .012)
    scatola(2.98, .050, .130, pie, 0, .610, .010, .010)
    scatola(2.98, .040, .120, pie, 0, .075, .010, .010)
    for k in range(13):
        x = -1.260 + .210 * k
        tornito([(.050, 0), (.050, .030), (.026, .050), (.060, .140), (.064, .190), (.030, .320), (.026, .370), (.050, .395), (.050, .420)], pie, x, -.365, .060, n=24)
    scatola(2.94, .220, .120, pie, 0, -.490, .010, .010)
    cot = pittura("cacao", .15)
    piatta("Terrazza San Pietro", BERK, 0, .340, .1108, 2.50, .290, cot)
    piatta("cucina salentina", BERK, 0, -.490, .1308, 1.32, .140, cot)


@insegna("otranto_teodola")
def f():
    """Idee regalo: il pacco viola col nastro d'oro e il fiocco, e il nome sul biglietto."""
    strada((3.2, 1.55))
    z = pannello(rett(2.88, 1.10, .02), liscio(col("viola"), .35, .5, .05), .050, .010, y=-.100, smusso=.012)
    oro = metallo("oro", .25, .1, .2)
    scatola(.150, 1.11, .006, oro, -.930, -.100, z - .001, .002)
    scatola(2.89, .130, .006, oro, 0, .250, z - .0005, .002)
    for s in (-1, 1):
        b = curva([(0, 0), (s * .16, .17), (s * .40, .24), (s * .46, .06), (s * .30, -.08)])
        sagomato([b if area(b) > 0 else b[::-1]], .050, oro, z + .004, .020, -.930, .290)
        c = [(0, 0), (s * .22, -.34), (s * .31, -.26), (s * .36, -.36), (s * .12, .0)]
        sagomato([c if area(c) > 0 else c[::-1]], .012, oro, z + .008, .004, -.930, .270)
    sagomato([ovale(.085, .075)], .070, oro, z + .004, .026, -.930, .290)
    zt = pannello(etichetta(2.06, .560, .17), liscio(col("crema"), .8, .05, .2), .006, z + .008, x=.330, y=-.210, gradi=-2, filo=pittura("viola", .03), dentro=.030, spesso=.007, smusso=.001)
    piatta("Teodola", PLAYFAIR, .390, -.150, zt, 1.50, .270, pittura("viola", .03), gradi=-2)
    piatta("idee regalo", PLAYFAIR, .380, -.365, zt, .74, .105, pittura("mattone", .03), gradi=-2)


@insegna("otranto_il_orto_del_re")
def f():
    """Idee regalo: una ghirlanda di foglie verdi attorno a una lastra di smalto color crema."""
    strada((3.2, 1.55))
    r = random.Random(12)
    foglie = [pittura(c, .1, lucido=.4) for c in ("bosco", "verde", "oliva", "salvia")]
    for k in range(112):
        a = 2 * math.pi * k / 56 + (0 if k < 56 else .05)
        x, y = (1.12 if k < 56 else 1.04) * math.cos(a), (.455 if k < 56 else .420) * math.sin(a)
        g = math.degrees(math.atan2(y * 4.5, x)) + r.uniform(-32, 32)
        sagomato([goccia(0, 0, r.uniform(.20, .27), .105, g)], .008, foglie[k % 4], .012 + .0012 * (k % 17) + (.022 if k >= 56 else 0), .003, x, y)
    z = pannello(ovale(1.14, .470, 120), pittura("crema", .15, lucido=.5), .020, .062, filo=pittura("oro", .05), dentro=.030, spesso=.012)
    figura_("crown", 0, .320, z, .190, pittura("oro", .05))
    piatta("L'Orto del Re", SANSITA, 0, .040, z, 1.80, .270, pittura("bosco", .03))
    piatta("idee regalo", SANSITA, 0, -.245, z, .80, .125, pittura("mattone", .03))


@insegna("otranto_erledue")
def f():
    """Abbigliamento: una R rossa enorme col due piccolo in alto, come un conto di scuola, e il nome in chiaro accanto."""
    strada((3.2, 1.45))
    ros, ner = pittura("rosso", .10, lucido=.6), pittura("nero", .10, lucido=.5)
    scritta("R", GRAVITAS, -.985, .020, .010, .96, 1.10, ros, d=.060, stacco=.010, smusso=.008)
    scritta("2", GRAVITAS, -.300, .400, .010, None, .360, ner, d=.060, stacco=.010, smusso=.006)
    scritta("ERRE DUE", JOSEFINO, .520, -.060, .010, 1.70, .260, ner, d=.022, stacco=.012)
    scatola(1.70, .018, .014, ros, .520, -.260, .012, .003)
    sul_muro("moda donna · uomo", JOSEFINO, .520, -.380, 1.50, .115, ner)


@insegna("otranto_i_vilrani_d_aragona")
def f():
    """Trattoria: il gonfalone giallo e rosso a code, appeso all'asta di traverso, col nome sulla pergamena."""
    strada((3.2, 1.6))
    n = 9
    w = 2.70 / n
    for k in range(n):
        x = -1.35 + w * (k + .5)
        giu = -.640 if k % 2 == 0 else -.500
        q = [(-w / 2, giu + .10), (0, giu - (.03 if k % 2 == 0 else 0)), (w / 2, giu + .10), (w / 2, .560), (-w / 2, .560)]
        sagomato([q], .012, stoffa("rosso" if k % 2 else "giallo", .35), .020 + .002 * (k % 2), .003, x, 0)
    tornio_x([(0, -1.47), (.050, -1.44), (.050, -1.40), (.024, -1.37), (.024, 1.37), (.050, 1.40), (.050, 1.44), (0, 1.47)], vero("dark_wood", .6), 0, .600, .040)
    z = pannello(rotta(2.46, .640, .010, .06, 9), vero("rough_linen", 1.1, tinge=(.84, .70, .46), forza=.7, luce=1.7), .006, .036, y=.060, smusso=.001)
    piatta("I Villani", GOTICO, 0, .225, z, 1.50, .260, pittura("cacao", .05))
    piatta("d'Aragona", GOTICO, 0, -.065, z, 1.90, .300, pittura("carminio", .05))
    zt = pannello(rett(1.40, .150, .004), stoffa("cacao", .3), .004, .036, y=-.375, smusso=.001)
    piatta("cucina salentina", META, 0, -.375, zt, 1.18, .100, pittura("crema", .03))


@insegna("otranto_sungrasses_brands")
def f():
    """Ottica: una mascherina da sole lunga tre metri, lente sfumata dal viola all'arancio."""
    strada((3.2, 1.35))
    m = [(0, .40), (.70, .44), (1.24, .38), (1.45, .16), (1.38, -.16), (1.06, -.44), (.52, -.46), (.20, -.30), (0, -.14)]
    a = curva(m + [(-x, y) for x, y in m[-2:0:-1]])
    a = a if area(a) > 0 else a[::-1]
    z = pannello(a, plastica("bianco", .2, .8), .050, .010, smusso=.016)
    b = largo_(a, -.060)
    for i, (y, c) in enumerate(((.60, "notte"), (.30, "viola"), (.16, "#8f3a78"), (.02, "carminio"), (-.12, "rosso"), (-.27, "arancio"))):
        ritaglia([[(-1.5, -.6), (1.5, -.6), (1.5, y), (-1.5, y)]], b, liscio(tinta(c) if c[0] == "#" else col(c), .08, 1., 0), z + .0004 * i)
    z += .0032
    for x, w in ((-1.02, .09), (-.88, .035)):
        ritaglia([spostata(rett(w, 1.2, .001), x, 0, -28)], b, liscio(tinta("#8a5a86"), .1, 1., 0), z - .0006)
    piatta("SUNGLASSES", MONOTON, 0, .165, z + .001, 2.10, .250, pittura("bianco", .02), grasso=.002)
    for s, t in ((-1, "BRANDS"), (1, "occhiali · lenti")):
        piatta(t, RIGHTEOUS, s * .760, -.215, z + .001, .86, .170 if s < 0 else .115, pittura("bianco" if s < 0 else "giallo", .02))


@insegna("otranto_la_pignada")
def f():
    """Trattoria: la pignata dei legumi, coccio grezzo sotto e smalto marrone che cola di sopra."""
    strada((3.2, 1.55))
    a = curva([(-.92, .56), (0, .60), (.92, .56), (1.00, .46), (.96, .36), (1.22, .10), (1.18, -.28), (.84, -.60), (0, -.66), (-.84, -.60), (-1.18, -.28), (-1.22, .10), (-.96, .36), (-1.00, .46)])
    a = a if area(a) > 0 else a[::-1]
    cot = granuloso((.56, .24, .12), (.42, .16, .08), 22, .003)
    for s in (-1, 1):
        tubo([(s * 1.02, .300, .045), (s * 1.34, .340, .060), (s * 1.44, .120, .060), (s * 1.36, -.100, .055), (s * 1.14, -.100, .045)], .052, cot)
    z = pannello(a, cot, .100, .010, smusso=.045)
    r = random.Random(4)
    b = curva([(-1.4, .8), (-1.4, -.10)] + [(-1.20 + .24 * k, -.20 + (-.10 if k % 2 else .08) + r.uniform(-.04, .04)) for k in range(11)] + [(1.4, -.10), (1.4, .8)])
    sma = liscio((.090, .030, .012), .10, 1., .05)
    ritaglia([b], a, sma, z + .0004, d=.004, bordo=-.045)
    piatta("La Pignata", OLEO, 0, .130, z + .006, 1.72, .360, pittura("crema", .04))
    piatta("cucina salentina", OLEO, 0, -.430, z + .002, 1.22, .140, pittura("crema", .04))


@insegna("otranto_moro")
def f():
    """Bar: mezza arancia sanguigna, a spicchi, e il nome sulla scorza."""
    strada((3.2, 1.6))
    R, y0 = 1.32, -.300
    mezza = lambda r, k=.72: [(r * math.cos(math.pi * j / 60), y0 + r * k * math.sin(math.pi * j / 60)) for j in range(61)]
    sagomato([mezza(R)], .050, liscio(col("arancio"), .5, .3, .1), .010, .014)
    sagomato([mezza(R - .07)], .008, liscio(col("crema"), .7, .1, .1), .056, .002)
    for k in range(7):
        a0, a1 = math.pi * k / 7 + .040, math.pi * (k + 1) / 7 - .040
        q = [(.14 * math.cos((a0 + a1) / 2), y0 + .035 + .11 * math.sin((a0 + a1) / 2))] + [((R - .13) * math.cos(a0 + (a1 - a0) * j / 10), y0 + .012 + (R - .13) * .72 * math.sin(a0 + (a1 - a0) * j / 10)) for j in range(11)]
        sagomato([largo_(q, -.012)], .016, liscio((.42, .030, .045) if k % 2 else (.30, .016, .038), .15, .9, .05), .062, .005)
    z = pannello(rett(2.90, .400, .04), pittura("bordeaux", .12, lucido=.5), .040, .070, y=-.440, smusso=.010)
    piatta("MORO", LIMELIGHT, -.640, -.440, z, 1.30, .270, pittura("crema", .03))
    piatta("caffè · aperitivi", LIMELIGHT, .730, -.440, z, 1.14, .125, pittura("arancio", .03))


costruisci_tutte()
