"""Le insegne di Cutrofiano, seconda parte (quarantesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def gi(p):
    """Il contorno sempre nel verso giusto, antiorario."""
    return p if area(p) > 0 else p[::-1]


def targa(x, y, w, h, fondo, filo, righe, legno=False, r=.05, z=.010, d=.034):
    """La targa col filo dipinto e le sue righe: (testo, carattere, quanto sta su, larghezza, altezza, colore)."""
    zt = pannello(rett(w, h, r), pittura(fondo, .13, lucido=.35, legno=legno), d, z, x=x, y=y, filo=pittura(filo, .05), dentro=.030, spesso=.012, smusso=.008)
    for t, c, dy, larg, alt, colore in righe:
        piatta(t, c, x, y + dy, zt, larg, alt, pittura(colore, .04))
    return zt


def stella(x, y, punte, r1, r2, gira=90):
    """Una stella a punte: r1 fuori, r2 nelle rientranze."""
    return [(x + (r1 if j % 2 == 0 else r2) * math.cos(math.radians(gira + 180 * j / punte)), y + (r1 if j % 2 == 0 else r2) * math.sin(math.radians(gira + 180 * j / punte))) for j in range(2 * punte)]


def occhi(x, y, passo, q, z, guarda=(0, 0)):
    """Due occhi tondi: q il raggio, passo la mezza distanza, guarda dove stanno le pupille."""
    for s in (-1, 1):
        sagomato([poligono(28, q)], .006, pittura("bianco", 0), z, .001, x + s * passo, y)
        sagomato([poligono(20, q * .5)], .004, pittura("nero", 0), z + .006, .001, x + s * passo + guarda[0], y + guarda[1])


def segno(punti, largo, mat, z, d=.004):
    """Una riga dipinta, morbida, che passa per i punti."""
    sagomato([gi(riga(curva(punti, False, 6), largo))], d, mat, z, .0008)


@insegna("cutrofiano_mediterraneino")
def f():
    """Alimentari: il Mediterraneo intero, ma piccolo: una bacinella con la barca e l'isola."""
    strada((3.2, 1.65))
    ma = [pittura(c, .05, lucido=.7) for c in ("celeste", "azzurro", "blu")]
    vela = stoffa("bianco")
    le = vero("wood_table_worn", 1., tinge=(.58, .34, .18), luce=1.3)
    pannello(gi(curva([(-.920, .320), (-.240, .320), (-.340, .120), (-.820, .120)])), le, .060, .040, smusso=.022)
    tubo([(-.580, .300, .060), (-.580, .800, .060)], .014, le, morbido=False)
    pannello(gi([(-.550, .380), (-.550, .780), (-.200, .400)]), vela, .020, .050, smusso=.008)
    pannello(gi([(-.610, .400), (-.610, .700), (-.840, .400)]), pittura("carminio", .05), .020, .050, smusso=.008)
    pannello(gi(curva([(.260, .100), (.420, .360), (.700, .420), (1.000, .320), (1.120, .100)])), pittura("sabbia", .1), .050, .014, smusso=.020)
    figura_("olive", .700, .600, .030, .420, pittura("bosco", .04), d=.030)
    for k, (y, c) in enumerate(((.260, 0), (.170, 1))):
        o = [(-1.300, -.300)] + [(-1.300 + 2.60 * j / 60, y + .035 * math.sin(j * .9 + k * 1.6)) for j in range(61)] + [(1.300, -.300)]
        pannello(gi(o), ma[c], .040, .064 + .018 * k, smusso=.010)
    z = pannello(gi(raccorda([(0, .100), (1.420, .100), (1.180, -.760), (-1.180, -.760), (-1.420, .100), (0, .100)], .12)), pittura("panna", .06, lucido=.9), .060, .110, smusso=.032)
    pannello(rett(2.88, .080, .035), pittura("blu", .05, lucido=.9), .080, .110, y=.100, smusso=.030)
    piatta("Mediterraneino", SANSITA, 0, -.230, z, 2.20, .250, pittura("blu", .05))
    piatta("salumi · formaggi · pane", SANSITA, 0, -.540, z, 1.70, .125, pittura("carminio", .03))


@insegna("cutrofiano_l_antica_credenza")
def f():
    """Ristorante: la credenza della nonna, coi piatti buoni dietro al vetro. Quelli non si toccano."""
    strada((3.2, 1.8))
    le = vero("lacquered_cherry_wood", .6, tinge=(.44, .21, .09), lucido=.4)
    for s in (-1, 1):
        pannello(rett(.130, .120, .03), le, .080, .012, x=s * 1.240, y=-.810, smusso=.022)
    pannello(rett(2.70, .760, .02), le, .060, .010, y=.400, smusso=.012)
    zv = pannello(rett(2.52, .600, .01), pittura("petrolio", .08, lucido=.2), .004, .070, y=.400, smusso=.001)
    for k in range(6):
        x = -1.050 + .420 * k
        z = pannello(poligono(50, .185), pittura("bianco", .03, lucido=.9), .020, zv + .004, x=x, y=.400, smusso=.010)
        sagomato([spostata(poligono(50, .160), x, .400), spostata(poligono(50, .145), x, .400)[::-1]], .002, pittura("blu" if k % 2 else "bosco", 0), z, .0005)
        figura_("rooster" if k % 2 else "daisy", x, .400, z, .170, pittura("blu" if k % 2 else "bosco", 0), d=.002)
    for x in (-.840, 0, .840):
        pannello(rett(.040, .620, .01), le, .050, .070, x=x, y=.400, smusso=.008)
    pannello(rett(2.86, .080, .02), le, .120, .010, y=.800, smusso=.022)
    pannello(rett(2.86, .080, .02), le, .130, .010, y=.010, smusso=.022)
    pannello(rett(2.74, .740, .02), le, .090, .010, y=-.400, smusso=.016)
    zp = pannello(rett(2.20, .580, .03), pittura("crema", .10, lucido=.2), .012, .100, y=-.400, filo=pittura("bordeaux", .04), dentro=.028, spesso=.010, smusso=.004)
    piatta("L'Antica Credenza", BERK, 0, -.330, zp, 1.94, .230, pittura("bordeaux", .04))
    piatta("ciceri e tria · orecchiette", BERK, 0, -.560, zp, 1.60, .110, pittura("petrolio", .03))
    for s in (-1, 1):
        pannello(poligono(24, .045), metallo("ottone", .2, .1, .1), .040, .100, x=s * 1.220, y=-.400, smusso=.018)


@insegna("cutrofiano_san_luigino")
def f():
    """Panificio: lo stendardo della processione, e il santo portato a spalla è una puccia."""
    strada((3.2, 1.75))
    oro_ = metallo("oro", .2, .1, .1)
    tubo([(-1.400, .720, .050), (1.400, .720, .050)], .030, oro_, morbido=False)
    for s in (-1, 1):
        pannello(poligono(30, .070), oro_, .090, .014, x=s * 1.420, y=.720, smusso=.034)
    o = [(-1.300, .700), (1.300, .700), (1.300, -.420), (.870, -.700), (.440, -.420), (0, -.760), (-.440, -.420), (-.870, -.700), (-1.300, -.420)]
    a = gi(o)
    z = pannello(a, stoffa("bordeaux"), .030, .012, smusso=.008)
    b = largo_(a, -.050)
    sagomato([b, largo_(a, -.070)[::-1]], .004, oro_, z, .001)
    for x, y in ((-.870, -.730), (0, -.785), (.870, -.730)):
        pannello(goccia(0, 0, .110, .060, 90), oro_, .030, .020, x=x, y=y + .010, smusso=.012)
    x = -.800
    for k in range(16):
        g = 22.5 * k
        pannello(gi(spostata([(.330, -.026), (.330, .026), (.470 - .05 * (k % 2), 0)], x, .220, g)), oro_, .012, z, smusso=.004)
    pannello(poligono(50, .310), granuloso((.84, .60, .32), (.64, .40, .16), 7, .008, .8), .070, z, x=x, y=.220, smusso=.032)
    for dy in (-.09, .03, .15):
        tubo([(x - .17, .190 + dy - .03, z + .066), (x, .190 + dy, z + .074), (x + .17, .190 + dy - .03, z + .066)], .010, pittura("crema", 0))
    piatta("San Luigino", OLEO, .400, .260, z, 1.50, .260, pittura("crema", .04, lucido=0))
    piatta("puccia · pizzi · friselle", OLEO, .400, -.060, z, 1.40, .120, pittura("giallo", .02, lucido=0))


@insegna("cutrofiano_valter_er")
def f():
    """Parrucchiere: la valigetta del pronto soccorso, per i tagli fatti in casa."""
    strada((3.2, 1.75))
    tubo([(-.360, .560, .050), (-.340, .760, .050), (.340, .760, .050), (.360, .560, .050)], .040, plastica("nero", .3, .7))
    z = pannello(rett(2.80, 1.240, .14), plastica("bianco", .12, .9), .110, .012, y=-.040, smusso=.048)
    scatola(2.70, .012, .004, pittura("grigio", 0), 0, .360, z, 0)
    for x in (-.900, .900):
        pannello(rett(.220, .160, .03), metallo("acciaio", .2, .1, .1), .034, z - .002, x=x, y=.360, smusso=.013)
    x = -.880
    zc = pannello(poligono(60, .360), pittura("carminio", .05, lucido=.5), .014, z, x=x, y=-.190, smusso=.005)
    ac = metallo("acciaio", .1, .08, .08)
    for s in (-1, 1):
        pannello(gi(spostata([(-.024, -.06), (.024, -.06), (.030, .10), (.0, .290), (-.030, .10)], x, -.200, s * 20)), ac, .012, zc + .002 + (.013 if s > 0 else 0), smusso=.004)
        sagomato(sposta(anello(.070, .082, .024, 30), x + s * .085, -.370), .018, plastica("nero", .1, .9), zc + .002, .006)
        tubo([(x, -.220, zc + .016), (x + s * .060, -.300, zc + .014)], .014, plastica("nero", .1, .9), morbido=False)
    piatta("Valter ER", PAYTONE, .420, -.110, z, 1.50, .290, pittura("carminio", .05))
    piatta("taglio · colore · piega", PAYTONE, .420, -.420, z, 1.50, .125, pittura("blu", .03))


@insegna("cutrofiano_rosso_di_sera")
def f():
    """Bar: il sole rosso che va a dormire nel mare. Domani bel tempo."""
    strada((3.2, 1.7))
    for k, (q, c) in enumerate(((1.420, "bordeaux"), (1.140, "carminio"), (.860, "arancio"), (.580, "giallo"))):
        pannello(gi([(q * math.cos(math.radians(g)), -.120 + q * .640 * math.sin(math.radians(g))) for g in range(0, 181, 4)]), pittura(c, .08, lucido=.4), .016, .010 + .010 * k, smusso=.006)
    pannello(gi([(.400 * math.cos(math.radians(g)), -.120 + .400 * math.sin(math.radians(g))) for g in range(0, 181, 5)]), pittura("rosso", .04, lucido=.6), .050, .046, smusso=.022)
    for x, y in ((-.700, .330), (-.520, .420), (.660, .360)):
        segno([(x - .10, y + .04), (x - .04, y + .06), (x, y), (x + .04, y + .06), (x + .10, y + .04)], .016, pittura("nero", 0), .046)
    o = [(-1.430, -.740)] + [(-1.430 + 2.86 * k / 72, -.100 + .030 * math.sin(k * .8)) for k in range(73)] + [(1.430, -.740)]
    z = pannello(gi(o), pittura("notte", .10, lucido=.6), .040, .072, smusso=.010)
    for x, y, w in ((0, -.180, .46), (-.90, -.200, .24), (.96, -.190, .30)):
        pannello(rett(w, .020, .009), pittura("arancio", 0), .004, z, x=x, y=y, smusso=.001)
    piatta("Rosso di Sera", LOBSTER, 0, -.390, z, 1.90, .260, pittura("crema", .05))
    piatta("caffè leccese · rustici", LOBSTER, 0, -.640, z, 1.44, .120, pittura("giallo", .03))


@insegna("cutrofiano_flauer")
def f():
    """Fiori: una corolla di petali larga quanto la porta, col nome nel bottone."""
    strada((3.2, 1.35))
    cc = [pittura(c, .05, lucido=.5) for c in ("fucsia", "rosa")]
    for j, n in enumerate((26, 26)):
        for k in range(n):
            t = 2 * math.pi * (k + .5 * j) / n
            u, v = 1.020 * math.copysign(abs(math.cos(t)) ** .9, math.cos(t)), .210 * math.sin(t)
            g = math.degrees(math.atan2(math.sin(t) * 1.6, math.cos(t)))
            l = .360 - .060 * j
            pannello(gi(spostata(curva([(0, .030), (l * .6, .088), (l, 0), (l * .6, -.088), (0, -.030)]), u, v, g)), cc[j], .024, .012 + .022 * j + .0004 * k, smusso=.008)
    z = pannello(ovale(1.120, .330, 70, .9), pittura("giallo", .07, lucido=.4), .050, .064, smusso=.020)
    piatta("Flauer", LECKERLI, 0, .070, z, 1.30, .270, pittura("bordeaux", .05))
    piatta("fiori · piante", LECKERLI, 0, -.170, z, .90, .110, pittura("bosco", .03))


@insegna("cutrofiano_lo_slargo_dei_sapori")
def f():
    """Alimentari: il salame, il caciocavallo e il prosciutto appesi alla stanga, che prendono aria sullo slargo."""
    strada((3.2, 1.8))
    le = vero("wood_table_worn", 1., tinge=(.50, .32, .18), luce=1.2)
    tornio_x([(0, -1.42), (.040, -1.42), (.040, 1.42), (0, 1.42)], le, 0, .800, .050, .9)
    sa = granuloso((.56, .18, .13), (.80, .56, .50), 34, .005, .5)
    ca = granuloso((.94, .80, .46), (.86, .68, .34), 12, .003, .5)
    for x, t in ((-1.200, 0), (-.700, 1), (-.160, 2), (.340, 1), (.860, 0), (1.260, 0)):
        u = x + (.185 if t == 2 else 0)
        tubo([(u, .840, .096), (u, .640 - .120 * (t == 2), .070)], .009, corda_(), morbido=False)
        if t == 0:
            pannello(rett(.170, .640, .080), sa, .100, .020, x=x, y=.330, smusso=.040)
            for y in (.16, .33, .50):
                tubo([(x - .086, y, .070), (x, y, .124), (x + .086, y, .070)], .007, corda_())
        elif t == 1:
            pannello(poligono(30, .090), ca, .090, .020, x=x, y=.580, smusso=.036)
            pannello(gi(curva([(x - .060, .500), (x + .060, .500), (x + .190, .260), (x + .130, .060), (x - .130, .060), (x - .190, .260)])), ca, .110, .018, smusso=.046)
            tubo([(x - .070, .510, .070), (x, .510, .112), (x + .070, .510, .070)], .010, corda_())
        else:
            figura_("ham-shank", x, .340, .030, .520, pittura("mattone", .06, lucido=.5), d=.060)
    targa(0, -.420, 2.86, .760, "crema", "marrone", (("Lo Slargo dei Sapori", SANSITA, .100, 2.40, .240, "bordeaux"), ("salumi · formaggi · pane", SANSITA, -.215, 1.70, .130, "petrolio")), legno=True)


@insegna("cutrofiano_nadir")
def f():
    """Parrucchiere: la chioma che scende sotto l'insegna, giù giù, fino al punto più basso."""
    strada((3.2, 1.75))
    r = random.Random(41)
    co = [pittura(c, .03, lucido=.6) for c in ("cacao", "marrone", "mattone")]
    n = 64
    for k in range(n):
        x = -1.340 + 2.68 * k / (n - 1)
        l = -.300 - .470 * (1 - (x / 1.40) ** 2) ** .8 + r.uniform(-.03, .03)
        d = .035 * math.sin(k * .45)
        tubo([(x, .340, .030), (x + d, .0, .030 + .010 * (k % 3)), (x * .97 - d, (l + .0) / 2, .036 + .010 * (k % 3)), (x * .90 + d, l, .028)], .026, co[r.randrange(3)])
    targa(0, .480, 2.86, .680, "crema", "marrone", (("Nadir", LIMELIGHT, .080, 1.40, .300, "marrone"), ("taglio · piega", LIMELIGHT, -.215, 1.14, .125, "carminio")), z=.070)


@insegna("cutrofiano_antoniuccia")
def f():
    """Lavanderia: il ferro da stiro a carbone di Antoniuccia, col manico di legno e la brace dentro."""
    strada((3.2, 1.75))
    fe = pittura("ardesia", .15, lucido=.5)
    a = gi(curva([(-1.430, -.560), (-1.000, .0), (-.500, .180), (.300, .220), (1.200, .220)], False, 8) + [(1.300, .100), (1.300, -.560)])
    z = pannello(a, fe, .100, .014, smusso=.040)
    pannello(gi([(-1.430, -.580), (1.330, -.580), (1.330, -.700), (-1.380, -.700)]), metallo("acciaio", .2, .12, .1), .120, .012, smusso=.028)
    pannello(gi(raccorda([(.4, .260), (-.480, .220), (-.440, .310), (.0, .360), (1.240, .360), (1.240, .260), (.4, .260)], .02)), fe, .120, .012, smusso=.024)
    for x in (-.200, .900):
        tubo([(x, .340, .060), (x, .640, .060)], .034, fe, morbido=False)
    tornio_x([(0, -.42), (.060, -.42), (.084, -.10), (.084, .76), (.060, 1.16), (0, 1.16)], vero("lacquered_cherry_wood", .5, tinge=(.50, .24, .10), lucido=.5), 0, .680, .060, .9)
    for k in range(6):
        x = -.560 + .340 * k
        LUCI.append(sagomato([poligono(24, .046)], .004, acceso((1., .30, .06), 1.), z, .001, x, .080))
    piatta("Antoniuccia", LOBSTER, .060, -.170, z, 1.90, .300, pittura("crema", .05))
    piatta("lavaggio · stiro", LOBSTER, .060, -.440, z, 1.10, .125, pittura("giallo", .03))


@insegna("cutrofiano_valentina_concetta")
def f():
    """Borse: la borsetta buona, quella della domenica, con la patta, la catenella e la fibbia d'oro."""
    strada((3.2, 1.75))
    oro_ = metallo("oro", .15, .1, .1)
    for k in range(25):
        t = math.pi * k / 24
        u, v = -1.140 * math.cos(t), .380 + .420 * math.sin(t)
        g = math.degrees(math.atan2(.420 * math.cos(t), 1.140 * math.sin(t)))
        sagomato([spostata(ovale(.090, .048, 24), u, v, g), spostata(ovale(.060, .020, 24), u, v, g)[::-1]], .024, oro_, .030 + .016 * (k % 2), .009)
    cu = vero("lacquered_cherry_wood", .3, tinge=(.50, .07, .08), forza=.3, luce=1.3, lucido=.7)
    z0 = pannello(gi(raccorda([(0, .400), (1.240, .400), (1.400, -.780), (-1.400, -.780), (-1.240, .400), (0, .400)], .12)), cu, .080, .012, smusso=.038)
    f_ = gi(raccorda([(0, .430), (1.250, .430), (1.300, .100), (.700, -.420), (0, -.500), (-.700, -.420), (-1.300, .100), (-1.250, .430), (0, .430)], .10))
    z = pannello(f_, cu, .030, z0 - .002, smusso=.012)
    O.cuciti(largo_(f_, -.050), pittura("crema", 0), z)
    pannello(ovale(.130, .100, 40), oro_, .034, z, y=-.450, smusso=.014)
    sagomato([ovale(.018, .034, 16)], .003, pittura("nero", 0), z + .034, .0005, 0, -.450)
    piatta("Valentina", DAFOE, 0, .210, z, 1.50, .250, pittura("crema", .04))
    piatta("Concetta", DAFOE, 0, -.110, z, 1.20, .250, pittura("crema", .04))
    piatta("borse", YESEVA, -.800, -.650, z0, None, .120, pittura("giallo", .03))
    piatta("accessori", YESEVA, .800, -.650, z0, None, .120, pittura("giallo", .03))


costruisci_tutte()
