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


@insegna("cutrofiano_dell_ignaro")
def f():
    """Drogheria: tre vasi di spezie, e sulle etichette c'è quello che ne sa lui."""
    strada((3.2, 1.75))
    for k, (c, t) in enumerate((("ocra", "boh"), ("carminio", "forse"), ("oliva", "???"))):
        x = -.900 + .900 * k
        pannello(rett(.620, .740, .09), liscio((.80, .88, .88), .05, 1., 0), .100, .012, x=x, y=.320, smusso=.040)
        pannello(rett(.520, .560, .06), granuloso(col(c), tuple(v * .7 for v in col(c)), 90, .004, .9), .006, .110, x=x, y=.260, smusso=.002)
        pannello(rett(.540, .110, .03), vero("oak_veneer_01", .5, tinge=(.78, .56, .34)), .120, .012, x=x, y=.730, smusso=.034)
        z = pannello(rett(.460, .260, .03), pittura("crema", .06, lucido=.1), .006, .117, x=x, y=.260, smusso=.002)
        piatta(t, CAVEAT, x, .260, z, None, .150, pittura("nero", 0), grasso=.004)
    targa(0, -.450, 2.86, .720, "marrone", "crema", (("Dell'Ignaro", YESEVA, .100, 1.80, .270, "crema"), ("spezie · legumi · detersivi", YESEVA, -.210, 1.90, .130, "giallo")), legno=True)


@insegna("cutrofiano_amatissimo")
def f():
    """Copisteria: lo stesso bigliettino d'amore, in quattro copie. Una per ciascuna."""
    strada((3.2, 1.6))
    for k in range(4):
        x, g = -1.060 + .150 * k, 12 - 8 * k
        z = pannello(spostata(rett(.800, 1.080, .01), x, .0 - .01 * k, g), pittura("bianco", .03, lucido=0), .008, .010 + .012 * k, smusso=.002)
        if k < 3:
            sagomato([gi(riga(spostata([(-.36, -.50), (-.36, .50)], x, -.01 * k, g), .010))], .001, pittura("rosa", 0), z, .0002)
    x, g = -.610, -12
    m = curva([(0, .130), (.130, .250), (.280, .190), (.270, .010), (0, -.260), (-.270, .010), (-.280, .190), (-.130, .250)])
    pannello(gi(spostata(m, x, .100, g)), pittura("carminio", .03, lucido=.7), .024, z, smusso=.010)
    for k in range(3):
        q = spostata([(-.24, -.25 - .07 * k), (.24 - .1 * (k == 2), -.25 - .07 * k)], x, -.03, g)
        sagomato([gi(riga(q, .018))], .001, pittura("ardesia", 0), z, .0002)
    targa(.720, -.030, 1.44, .900, "carminio", "crema", (("Amatissimo", LOBSTER, .110, 1.24, .300, "crema"), ("stampe · fotocopie", LOBSTER, -.240, 1.14, .125, "giallo")))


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


@insegna("cutrofiano_gatta_savia")
def f():
    """Cartoleria: la gatta con gli occhiali, seduta sui libri che ha letto. Gli altri li ha graffiati."""
    strada((3.2, 1.75))
    x = -.960
    for k, (c, w, dx) in enumerate((("petrolio", .96, .0), ("carminio", .86, .04), ("ocra", .92, -.03))):
        y = -.730 + .150 * k
        pannello(rett(w - .04, .100, .01), pittura("crema", .04), .070, .012, x=x + dx + .02, y=y, smusso=.004)
        for s in (-1, 1):
            pannello(rett(w, .026, .010), pittura(c, .06), .090, .012, x=x + dx, y=y + s * .060, smusso=.008)
        pannello(rett(.050, .146, .020), pittura(c, .06), .092, .012, x=x + dx - w / 2 + .02, y=y, smusso=.014)
    ne = pittura("ardesia", .06, lucido=.4)
    tubo([(x + .300, -.240, .050), (x + .480, -.180, .050), (x + .480, .100, .050), (x + .400, .220, .050)], .046, ne)
    pannello(gi(curva([(x - .180, .200), (x + .180, .200), (x + .330, -.140), (x + .300, -.330), (x - .300, -.330), (x - .330, -.140)])), ne, .100, .014, smusso=.046)
    for s in (-1, 1):
        pannello(gi([(x + s * .300, .440), (x + s * .290, .800), (x + s * .060, .620)]), ne, .060, .030, smusso=.018)
        pannello(ovale(.090, .050, 24), ne, .120, .030, x=x + s * .120, y=-.330, smusso=.024)
    z = pannello(ovale(.340, .280, 44), ne, .110, .050, x=x, y=.420, smusso=.048)
    for s in (-1, 1):
        sagomato([poligono(30, .105)], .006, pittura("giallo", 0), z, .001, x + s * .145, .440)
        sagomato([ovale(.024, .070, 20)], .004, pittura("nero", 0), z + .006, .001, x + s * .145, .440)
        sagomato(sposta(anello(.140, .140, .024, 40), x + s * .145, .440), .024, pittura("carminio", .02, lucido=.8), z + .004, .008)
        for d in (-12, 6):
            tubo([(x + s * .10, .300, z), (x + s * .400, .300 + .25 * math.tan(math.radians(d)), z)], .005, pittura("bianco", 0), morbido=False)
    sagomato([gi([(x - .034, .340), (x + .034, .340), (x, .300)])], .010, pittura("rosa", 0), z, .003)
    targa(.600, -.040, 1.68, .900, "viola", "crema", (("Gatta Savia", SANSITA, .120, 1.44, .270, "crema"), ("cartoleria · scuola", SANSITA, -.230, 1.24, .130, "giallo")))


@insegna("cutrofiano_putea_salenta")
def f():
    """Ristorante: il capasone in piedi, smaltato a metà, col tappo di sughero e la spina del vino."""
    strada((3.2, 1.8))
    x = -.960
    te = granuloso((.78, .44, .26), (.66, .33, .17), 8, .004, .6)
    for s in (-1, 1):
        tubo([(x + s * .180, .540, .050), (x + s * .400, .560, .050), (x + s * .420, .360, .050), (x + s * .360, .260, .050)], .040, te)
    a = gi(curva([(x - .190, .620), (x - .200, .480), (x - .420, .200), (x - .440, -.200), (x - .270, -.740), (x, -.770), (x + .270, -.740), (x + .440, -.200), (x + .420, .200), (x + .200, .480), (x + .190, .620), (x, .620)]))
    z = pannello(a, te, .130, .014, smusso=.056)
    ritaglia([gi([(x - .6, .7), (x + .6, .7)] + [(x + .6 - .1 * k, -.060 + .070 * math.sin(k * 1.9)) for k in range(13)])], largo_(a, -.050), pittura("giallo", .07, lucido=.9), z - .0005, .002, 0)
    pannello(rett(.480, .070, .03), te, .150, .012, x=x, y=.630, smusso=.028)
    pannello(rett(.290, .130, .03), vero("oak_veneer_01", .6, tinge=(.74, .52, .32)), .090, .020, x=x, y=.730, smusso=.026)
    le = vero("oak_veneer_01", .5, tinge=(.60, .40, .22))
    tubo([(x, -.520, z - .01), (x, -.520, z + .060)], .040, le, morbido=False)
    pannello(rett(.180, .040, .016), le, .030, z + .060, x=x, y=-.480, smusso=.010)
    pannello(goccia(0, 0, .100, .060, 90), pittura("bordeaux", .02, lucido=.9), .020, z, x=x, y=-.640, smusso=.008)
    targa(.600, -.040, 1.68, .940, "bordeaux", "ocra", (("Putea", BERK, .230, None, .260, "crema"), ("Salenta", BERK, -.040, 1.16, .260, "crema"), ("cucina salentina", BERK, -.325, 1.16, .125, "giallo")), legno=True)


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


@insegna("cutrofiano_creisi")
def f():
    """Bar: la tazzina con la molla, che appena la tocchi parte."""
    strada((3.2, 1.75))
    x = -.960
    bi = pittura("bianco", .03, lucido=.9)
    pannello(rett(.880, .300, .04), pittura("viola", .08, lucido=.5), .100, .012, x=x, y=-.680, smusso=.030)
    for k in range(4):
        pannello(stella(x - .300 + .200 * k, -.680, 5, .070, .030), pittura("giallo", 0), .006, .112, smusso=.002)
    p = []
    for k in range(91):
        t = 2 * math.pi * k / 15
        p.append((x + .190 * math.cos(t) + .10 * math.sin(math.pi * k / 90), -.520 + .620 * k / 90, .080 + .050 * math.sin(t)))
    tubo(p, .020, metallo("acciaio", .1, .08, .08))
    m = lambda q: gi(spostata(q, x + .060, .400, 12))
    pannello(m(ovale(.420, .060, 40)), bi, .060, .040, x=.04, y=-.260, smusso=.026)
    sagomato([m(spostata(ovale(.150, .130, 30), .360, .060)), m(spostata(ovale(.100, .080, 30), .360, .060))[::-1]], .040, bi, .040, .016)
    z = pannello(m(curva([(-.330, .250), (.330, .250), (.300, -.060), (.160, -.220), (-.160, -.220), (-.300, -.060)])), bi, .110, .034, smusso=.046)
    q = spostata([(-.120, .060), (.110, .060)], x + .060, .400, 12)
    for (u, v), a in zip(q, (.080, .058)):
        sagomato([poligono(30, a)], .004, pittura("giallo", 0), z, .001, u, v)
        O.ricciolo(u, v, z + .006, a * .75, 1.6, pittura("nero", 0), .006, 1, 0)
    segno(spostata([(-.110, -.080), (0, -.120), (.120, -.070)], x + .060, .400, 12), .022, pittura("carminio", 0), z)
    targa(.620, -.060, 1.60, .900, "viola", "giallo", (("Creisi", BANGERS, .130, 1.20, .330, "giallo"), ("colazioni · aperitivi", BANGERS, -.240, 1.20, .135, "crema")))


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


@insegna("cutrofiano_centro_estetico_profumeria_n")
def f():
    """Profumeria: la boccetta pianeta, con l'anello attorno e le lune. La nuova era è cominciata."""
    strada((3.2, 1.75))
    x = -.880
    pannello(rett(.200, .140, .03), metallo("oro", .15, .1, .1), .090, .014, x=x, y=.540, smusso=.030)
    pannello(poligono(30, .100), pittura("viola", .02, lucido=.9), .090, .016, x=x, y=.680, smusso=.040)
    z = pannello(poligono(60, .470), liscio((.72, .62, .86), .06, 1., .02), .120, .014, x=x, y=.020, smusso=.056)
    sagomato([spostata(ovale(.090, .190, 24), x - .290, .170, -35)], .002, pittura("bianco", 0), z - .004, .0005)
    p = [(x + .610 * math.cos(math.radians(g)), .020 + .610 * .28 * math.sin(math.radians(g)) + .24 * .610 * math.cos(math.radians(g)), .070 - .100 * math.sin(math.radians(g))) for g in range(0, 360, 8)]
    tubo([(u, v, max(w, .024)) for u, v, w in p], .030, metallo("oro", .15, .1, .1), chiuso=True)
    for u, v, q in ((-1.440, .560, .050), (-.380, -.560, .070), (-1.400, -.520, .036)):
        pannello(poligono(24, q), pittura("rosa", .02, lucido=.9), .050, .014, x=u, y=v, smusso=.022)
    targa(.640, -.020, 1.64, 1.180, "blu", "ocra", (("centro estetico", JOSEFINO, .400, 1.10, .110, "ocra"), ("profumeria", JOSEFINO, .235, None, .125, "ocra"), ("Nuova Era", LIMELIGHT, -.030, 1.40, .290, "crema"), ("cosmesi · profumi", JOSEFINO, -.400, 1.24, .115, "crema")))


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


@insegna("cutrofiano_rossini")
def f():
    """Caseificio: il grammofono, e sul piatto invece del disco gira una forma di formaggio."""
    strada((3.2, 1.8))
    x = -.920
    ot = metallo("ottone", .2, .1, .1)
    le = vero("lacquered_cherry_wood", .5, tinge=(.46, .22, .09), lucido=.5)
    pannello(rett(1.060, .300, .03), le, .110, .012, x=x, y=-.680, smusso=.030)
    pannello(rett(1.140, .060, .02), le, .130, .012, x=x, y=-.520, smusso=.022)
    ca = granuloso((.95, .82, .48), (.88, .72, .38), 10, .003, .5)
    pannello(rett(.800, .170, .04), ca, .120, .014, x=x - .060, y=-.400, smusso=.034)
    tubo([(x + .420, -.480, .060), (x + .460, -.180, .060), (x + .300, -.060, .070), (x + .120, -.100, .070), (x + .040, -.300, .070)], .030, ot)
    n = 10
    for k in range(n):
        g0, g1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        R = lambda g: (x + .020 + .500 * math.cos(g), .330 + .460 * math.sin(g))
        m = (g0 + g1) / 2
        q = [(x + .020, .330), R(g0), (x + .020 + .560 * math.cos(m), .330 + .515 * math.sin(m)), R(g1)]
        pannello(gi(q), ot, .050, .030 + .0004 * k, smusso=.014)
    pannello(poligono(40, .110), pittura("nero", .0, lucido=.2), .010, .078, x=x + .020, y=.330, smusso=.004)
    targa(.640, -.040, 1.60, .920, "blu", "ocra", (("Rossini", BERK, .170, 1.24, .300, "crema"), ("ricotta · mozzarelle", BERK, -.140, 1.26, .125, "giallo"), ("giuncata", BERK, -.310, None, .120, "giallo")))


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


@insegna("cutrofiano_milo")
def f():
    """Caffè: la tazzina sul piedistallo, come una statua. I manici li ha persi, e vale di più."""
    strada((3.2, 1.8))
    x = -.940
    ma = liscio((.90, .88, .83), .35, .5, .03)
    pannello(rett(.800, .100, .01), ma, .130, .010, x=x, y=-.800, smusso=.016)
    pannello(rett(.700, .080, .03), ma, .120, .010, x=x, y=-.715, smusso=.028)
    z = pannello(rett(.560, .640, .01), ma, .080, .010, x=x, y=-.360, smusso=.010)
    for k in range(6):
        tubo([(x - .225 + .090 * k, -.660, z - .006), (x - .225 + .090 * k, -.060, z - .006)], .024, ma, morbido=False)
    pannello(rett(.680, .070, .03), ma, .120, .010, x=x, y=-.010, smusso=.026)
    pannello(rett(.780, .070, .01), ma, .130, .010, x=x, y=.060, smusso=.014)
    pannello(rett(.360, .060, .025), ma, .090, .020, x=x, y=.130, smusso=.022)
    z = pannello(gi(curva([(x - .360, .680), (x + .360, .680), (x + .330, .380), (x + .170, .180), (x - .170, .180), (x - .330, .380)])), ma, .120, .014, smusso=.050)
    for y in (.540, .340):
        for dx in (0, .012):
            pannello(spostata(ovale(.050, .036, 9), x + .345 - (.03 if y < .5 else 0), y), pittura("tortora", 0), .034, .070 + dx, smusso=.008)
    for k, u in enumerate((-.12, .08)):
        tubo([(x + u, .715, .050), (x + u + .03, .750, .050), (x + u - .02, .790, .050), (x + u + .02, .840, .050)], .013, pittura("marrone", 0))
    segno([(x - .20, .640), (x - .13, .520), (x - .17, .440), (x - .10, .350)], .008, pittura("tortora", 0), z, .001)
    targa(.620, -.020, 1.64, .940, "petrolio", "ocra", (("Milo", CINZEL, .190, None, .330, "crema"), ("caffè · cornetti", CINZEL, -.130, 1.24, .115, "ocra"), ("pasticciotti", CINZEL, -.305, 1.00, .115, "ocra")))


@insegna("cutrofiano_tarantolini")
def f():
    """Macelleria: la tarantola fatta di salumi: una soppressata e otto salsicce. Morde poco."""
    strada((3.2, 1.45))
    x = -.920
    sa = granuloso((.64, .24, .15), (.48, .14, .08), 20, .004, .35)
    for s in (-1, 1):
        for k, (y0, x1, y1, x2, y2) in enumerate(((.18, .36, .56, .58, .34), (.07, .44, .32, .64, .08), (-.06, .44, .02, .62, -.28), (-.18, .36, -.22, .52, -.58))):
            tubo([(x + s * .14, y0, .050), (x + s * x1, y1, .070), (x + s * x2, y2, .046)], .046, sa)
    so = granuloso((.60, .17, .13), (.84, .62, .55), 26, .005, .5)
    pannello(ovale(.270, .340, 50), so, .110, .040, x=x, y=-.160, smusso=.050)
    for y in (-.32, -.16, .0):
        w = .262 * math.sqrt(max(0, 1 - ((y + .16) / .340) ** 2))
        tubo([(x - w, y, .090), (x - w * .5, y, .154), (x + w * .5, y, .154), (x + w, y, .090)], .008, corda_())
    z = pannello(poligono(40, .190), so, .100, .050, x=x, y=.270, smusso=.046)
    occhi(x, .300, .078, .056, z, (0, -.012))
    targa(.640, -.010, 1.58, .860, "marrone", "crema", (("Tarantolini", OLEO, .110, 1.36, .270, "crema"), ("carni fresche", OLEO, -.220, 1.04, .135, "giallo")))


@insegna("cutrofiano_all_amicone")
def f():
    """Bar: due tazzine a braccetto, che di prendere il caffè da soli non se ne parla."""
    strada((3.2, 1.75))
    for s, c, d in ((-1, "carminio", 0), (1, "petrolio", 1)):
        x = s * .560
        m = pittura(c, .06, lucido=.9)
        pannello(ovale(.480, .070, 40), pittura("bianco", .03, lucido=.9), .080, .014, x=x, y=-.060, smusso=.030)
        sagomato([spostata(ovale(.210, .160, 40), s * .110, .300), spostata(ovale(.145, .100, 40), s * .110, .300)[::-1]], .036, m, .040 + .040 * d, .016)
        z = pannello(gi(curva([(x - .360, .620), (x + .360, .620), (x + .340, .240), (x + .170, -.030), (x - .170, -.030), (x - .340, .240)])), m, .110, .020, smusso=.050)
        occhi(x, .400, .100, .058, z, (-s * .016, 0))
        segno([(x - .120, .230), (x, .160), (x + .120, .230)], .026, pittura("bianco", 0), z)
        for u in (-.12, .10):
            tubo([(x + u, .670, .050), (x + u + .03, .720, .050), (x + u - .02, .770, .050), (x + u + .02, .830, .050)], .014, pittura("bianco", 0))
    targa(0, -.480, 2.86, .700, "marrone", "crema", (("All'Amicone", LOBSTER, .090, 1.84, .280, "crema"), ("caffè leccese · rustici", LOBSTER, -.215, 1.60, .130, "giallo")), legno=True, z=.030)


@insegna("cutrofiano_lirabar")
def f():
    """Bar: la lira, quella da suonare, con le corde tese sopra una tazza di caffè."""
    strada((3.2, 1.75))
    x = -.920
    oro_ = metallo("oro", .2, .1, .1)
    for s in (-1, 1):
        tubo([(x + s * .160, -.260, .050), (x + s * .420, .020, .060), (x + s * .300, .380, .060), (x + s * .400, .680, .060), (x + s * .540, .700, .050), (x + s * .540, .600, .050)], .046, oro_)
    tubo([(x - .400, .480, .080), (x + .400, .480, .080)], .030, oro_, morbido=False)
    for k in range(6):
        u = -.150 + .060 * k
        tubo([(x + u, .490, .104), (x + u * .7, -.300, .104)], .006, metallo("acciaio", .05), morbido=False)
        pannello(poligono(16, .020), oro_, .020, .106, x=x + u, y=.490, smusso=.008)
    bi = pittura("bianco", .03, lucido=.9)
    sagomato([spostata(ovale(.150, .130, 30), x + .340, -.420), spostata(ovale(.095, .078, 30), x + .340, -.420)[::-1]], .036, bi, .040, .014)
    pannello(gi(curva([(x - .340, -.250), (x + .340, -.250), (x + .310, -.500), (x + .160, -.680), (x - .160, -.680), (x - .310, -.500)])), bi, .110, .020, smusso=.050)
    pannello(ovale(.480, .060, 40), bi, .090, .014, x=x, y=-.720, smusso=.028)
    targa(.620, -.030, 1.64, .880, "bosco", "ocra", (("Lirabar", CINZEL, .120, 1.34, .290, "crema"), ("colazioni · aperitivi", CINZEL, -.230, 1.34, .110, "ocra")))


@insegna("cutrofiano_eulo_bar")
def f():
    """Bar: la monetona bicolore del caffè: una volta bastava questa."""
    strada((3.2, 1.6))
    x = -.860
    pannello(poligono(90, .690), metallo("oro", .2, .1, .1), .070, .012, x=x, smusso=.026)
    z = pannello(poligono(80, .480), metallo("acciaio", .2, .12, .1), .012, .078, x=x, smusso=.005)
    for k in range(12):
        g = math.radians(30 * k)
        pannello(stella(x + .585 * math.cos(g), .585 * math.sin(g), 5, .060, .025), pittura("bordeaux", .03), .010, .081, smusso=.003)
    figura_("coffee-cup", x, .030, z, .620, pittura("bordeaux", .03), d=.016)
    targa(.620, .0, 1.60, .880, "blu", "giallo", (("Euro Bar", ALFA, .120, 1.34, .260, "giallo"), ("caffè · aperitivi", ALFA, -.220, 1.24, .125, "crema")))


@insegna("cutrofiano_fascion_3_0")
def f():
    """Abbigliamento: la maglietta disegnata a quadratini, come nei videogiochi di una volta."""
    strada((3.2, 1.7))
    M = ("..XX....XX..", ".XXXX..XXXX.", "XXXXXXXXXXXX", "XXXXXXXXXXXX", "XX.XXXXXX.XX", "...XXXXXX...", "...XXXXXX...", "...XXXXXX...", "...XXXXXX...", "...XXXXXX...")
    C = {(4, 5): "giallo", (4, 6): "giallo", (5, 4): "giallo", (5, 7): "giallo", (6, 4): "giallo", (6, 5): "giallo", (6, 6): "giallo", (6, 7): "giallo", (7, 4): "giallo", (7, 7): "giallo"}
    q = .112
    for j, riga_ in enumerate(M):
        for k, c in enumerate(riga_):
            if c == "X":
                b = C.get((j, k)) or ("petrolio" if (k in (0, 11) or j == 0 or j == 9) else "verde")
                pannello(rett(q - .010, q - .010, .010), plastica(b, .12, .9), .070, .012, x=-.900 + (k - 5.5) * q, y=.500 - j * q, smusso=.016)
    targa(.660, .0, 1.56, .880, "nero", "verde", (("Fascion", PIXEL, .190, 1.30, .200, "crema"), ("3.0", PIXEL, -.060, None, .190, "giallo"), ("moda · accessori", AUDIO, -.300, 1.24, .105, "crema")))


@insegna("cutrofiano_lia_bella")
def f():
    """Intimo: le ciabattine da camera coi pompon, lasciate ai piedi del letto."""
    strada((3.2, 1.4))
    ra = stoffa("rosa")
    for s in (-1, 1):
        x = -.980 + s * .220
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        pannello(m(curva([(-.120, -.620), (.120, -.620), (.170, -.300), (.140, .0), (.200, .380), (.100, .600), (-.080, .600), (-.170, .360), (-.130, .0), (-.160, -.300)])), pittura("bordeaux", .05), .030, .012, smusso=.010)
        pannello(m(curva([(-.090, -.580), (.090, -.580), (.130, -.300), (.110, .0), (.160, .360), (.060, .560), (-.050, .560), (-.130, .340), (-.100, .0), (-.120, -.300)])), pittura("crema", .03, lucido=.1), .012, .042, smusso=.004)
        pannello(m(curva([(-.180, .080), (.0, .030), (.190, .080), (.230, .380), (.110, .620), (-.090, .620), (-.200, .360)])), ra, .080, .040, smusso=.036)
        for k in range(22):
            a, b = 2.4 * k, .100 * math.sqrt(k / 22)
            pannello(poligono(14, .042), pittura("panna", .02, lucido=.1), .050, .100 + .0012 * (22 - k), x=x + b * math.cos(a), y=.330 + b * math.sin(a), smusso=.020)
    targa(.600, .060, 1.72, .820, "bordeaux", "rosa", (("Lia Bella", DAFOE, .110, 1.40, .310, "crema"), ("intimo · pigiami · casa", YESEVA, -.240, 1.44, .115, "rosa")))


@insegna("cutrofiano_il_miraggio")
def f():
    """Animali: il cammello, la palma, e quell'acqua là in fondo che non c'è."""
    strada((3.2, 1.7))
    pannello(poligono(50, .280), pittura("arancio", .05, lucido=.5), .020, .010, x=.380, y=.460, smusso=.007)
    figura_("palm-tree", 1.020, .300, .020, .860, pittura("bosco", .05, lucido=.4), d=.040)
    o = [(-1.430, -.300)] + curva([(-1.430, -.060), (-.900, .060), (-.300, -.060), (.300, -.100), (.900, .0), (1.430, -.080)], False, 8) + [(1.430, -.300)]
    pannello(gi(o), granuloso((.94, .76, .44), (.86, .66, .34), 60, .003, .9), .040, .034, smusso=.014)
    figura_("camel", -.700, .330, .076, .820, pittura("marrone", .05, lucido=.4), d=.040)
    pannello(ovale(.420, .060, 40), pittura("celeste", .02, lucido=.9), .012, .074, x=.560, y=-.140, smusso=.004)
    for w, y in ((.24, -.120), (.34, -.155)):
        scatola(w, .008, .002, pittura("bianco", 0), .560, y, .086, 0)
    targa(0, -.510, 2.86, .620, "mattone", "crema", (("Il Miraggio", LECKERLI, .085, 1.60, .240, "crema"), ("crocchette · toelettatura", LECKERLI, -.165, 1.56, .110, "giallo")), z=.056)


@insegna("cutrofiano_arnords")
def f():
    """Rosticceria: il rustico coi muscoli e gli occhiali neri. Ha detto che torna."""
    strada((3.2, 1.6))
    x = -.880
    pa = granuloso((.84, .58, .28), (.64, .38, .14), 7, .007, .6)
    for s in (-1, 1):
        tubo([(x + s * .380, -.120, .050), (x + s * .600, -.060, .060), (x + s * .560, .300, .060), (x + s * .420, .400, .060)], .062, pa)
        pannello(ovale(.120, .150, 30), pa, .110, .030, x=x + s * .590, y=.100, smusso=.046)
        pannello(poligono(24, .085), pa, .100, .034, x=x + s * .400, y=.420, smusso=.040)
    pannello(poligono(60, .480), pa, .100, .014, x=x, y=-.140, smusso=.046)
    z = pannello(poligono(60, .370), pa, .060, .100, x=x, y=-.140, smusso=.030)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .020, .040), (x + s * .260, .050), (x + s * .250, -.100), (x + s * .130, -.150), (x + s * .030, -.080)])), plastica("nero", .05, 1.), .030, z, smusso=.011)
    scatola(.560, .036, .030, plastica("nero", .05, 1.), x, .030, z - .002, .008)
    sagomato([gi(riga([(x - .110, -.290), (x + .110, -.290)], .024))], .004, pittura("cacao", 0), z, .001)
    targa(.640, -.020, 1.50, .880, "nero", "carminio", (("Arnords", BOWLBY, .120, 1.24, .260, "crema"), ("caffè · aperitivi", OSWALD, -.220, 1.16, .130, "giallo")))


@insegna("cutrofiano_da_giusina")
def f():
    """Parrucchiere: il casco della messa in piega, quello sotto cui si sa tutto di tutti."""
    strada((3.2, 1.75))
    x = -.900
    ac = metallo("acciaio", .15, .1, .1)
    tubo([(x + .440, .300, .050), (x + .600, .200, .050), (x + .600, -.740, .040)], .034, ac)
    pannello(rett(.420, .060, .025), ac, .080, .012, x=x + .440, y=-.770, smusso=.022)
    z = pannello(gi(curva([(x - .500, .060), (x - .480, .480), (x - .240, .760), (x, .810), (x + .240, .760), (x + .480, .480), (x + .500, .060)], False, 8)), pittura("menta", .07, lucido=.9), .120, .014, smusso=.054)
    pannello(rett(1.060, .090, .04), ac, .140, .012, x=x, y=.060, smusso=.036)
    for k in range(5):
        g = math.radians(50 + 20 * k)
        scatola(.014, .100, .004, pittura("petrolio", 0), x + .300 * math.cos(g), .400 + .300 * math.sin(g) * .9, z, 0)
    co = [pittura(c, .03) for c in ("rosa", "lilla")]
    for j in range(2):
        for k in range(5 - j):
            pannello(rett(.140, .100, .045), co[(j + k) % 2], .080, .020 + .002 * k, x=x - .300 + .150 * k + .075 * j, y=-.050 - .115 * j, smusso=.032)
    pannello(gi(curva([(x - .300, -.130), (x + .300, -.130), (x + .270, -.440), (x, -.680), (x - .270, -.440)])), pittura("salmone", .03, lucido=.2), .060, .010, smusso=.026)
    for s in (-1, 1):
        segno([(x + s * .190, -.330), (x + s * .120, -.360), (x + s * .050, -.330)], .018, pittura("nero", 0), .070)
    pannello(gi(curva([(x - .100, -.490), (x - .040, -.465), (x, -.478), (x + .040, -.465), (x + .100, -.490), (x, -.545)])), pittura("carminio", 0), .010, .070, smusso=.003)
    targa(.660, -.020, 1.52, .860, "fucsia", "crema", (("Da Giusina", OLEO, .120, 1.26, .270, "crema"), ("taglio · piega", OLEO, -.220, 1.00, .130, "giallo")))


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


@insegna("cutrofiano_snooby")
def f():
    """Bar: la tazzina col cilindro, il monocolo e il papillon. Il decaffeinato qui non si nomina."""
    strada((3.2, 1.75))
    x = -.920
    ne = stoffa("nero")
    bi = pittura("bianco", .02, lucido=.9)
    sagomato([spostata(ovale(.190, .180, 36), x + .400, -.140), spostata(ovale(.125, .115, 36), x + .400, -.140)[::-1]], .040, bi, .040, .018)
    z = pannello(gi(curva([(x - .400, .200), (x + .400, .200), (x + .370, -.240), (x + .190, -.500), (x - .190, -.500), (x - .370, -.240)])), bi, .120, .016, smusso=.052)
    pannello(ovale(.520, .070, 40), bi, .090, .012, x=x, y=-.720, smusso=.030)
    pannello(rett(.600, .440, .02), ne, .110, .020, x=x, y=.560, smusso=.036)
    pannello(rett(.604, .080, .01), stoffa("carminio"), .116, .020, x=x, y=.390, smusso=.020)
    pannello(ovale(.480, .060, 40), ne, .150, .018, x=x, y=.300, smusso=.026)
    sagomato([poligono(24, .040)], .005, pittura("nero", 0), z, .001, x - .140, .010)
    sagomato([poligono(24, .040)], .005, pittura("nero", 0), z, .001, x + .150, .010)
    sagomato(sposta(anello(.115, .115, .018, 40), x + .150, .010), .016, metallo("oro", .1, .1, .1), z, .006)
    tubo([(x + .255, -.030, z), (x + .320, -.180, z - .02), (x + .300, -.330, z - .03)], .006, metallo("oro", .1, .1, .1))
    segno([(x - .240, .120), (x - .140, .150), (x - .060, .110)], .018, pittura("nero", 0), z)
    segno([(x - .080, -.170), (x + .020, -.190), (x + .100, -.150)], .018, pittura("nero", 0), z)
    for s in (-1, 1):
        pannello(gi(curva([(x, -.510), (x + s * .120, -.410), (x + s * .260, -.400), (x + s * .260, -.620), (x + s * .120, -.610)])), stoffa("carminio"), .030, .130 + (.002 if s > 0 else 0), smusso=.012)
    pannello(rett(.080, .100, .03), stoffa("carminio"), .050, .130, x=x, y=-.510, smusso=.018)
    targa(.640, -.030, 1.60, .880, "viola", "ocra", (("Snooby", LIMELIGHT, .120, 1.30, .280, "crema"), ("caffè · aperitivi", LIMELIGHT, -.230, 1.24, .115, "ocra")))


@insegna("cutrofiano_la_pipa")
def f():
    """Tabacchi: la pipa della pace, lunga, con le penne e le perline. Si litiga fuori."""
    strada((3.2, 1.8))
    le = vero("lacquered_cherry_wood", .5, tinge=(.52, .27, .12), lucido=.3)
    y = .450
    tornio_x([(0, -1.42), (.040, -1.42), (.044, -1.20), (.056, -1.10), (.056, 1.00), (0, 1.00)], le, 0, y, .060, .9)
    te = granuloso((.70, .26, .16), (.58, .18, .10), 12, .003, .5)
    tornio_x([(0, .96), (.080, .96), (.080, 1.40), (.050, 1.44), (0, 1.44)], te, 0, y, .060, .9)
    pannello(gi([(1.120, y), (1.320, y), (1.360, y + .290), (1.080, y + .290)]), te, .110, .014, smusso=.040)
    for k, x in enumerate((-.700, -.620, -.540, .460, .540, .620)):
        tornio_x([(0, x - .034), (.064, x - .034), (.072, x), (.064, x + .034), (0, x + .034)], pittura(("carminio", "celeste", "giallo")[k % 3], .03, lucido=.5), 0, y, .060, .9)
    for k, (x, g) in enumerate(((-.420, -100), (-.240, -90), (-.060, -80))):
        p = curva([(0, .016), (.16, .070), (.40, .060), (.54, 0), (.40, -.060), (.16, -.070), (0, -.016)])
        zz = .100 + .006 * k
        pannello(gi(spostata(p, x + .32, y - .020, g)), pittura("panna", .06, lucido=.1), .014, zz, smusso=.005)
        pannello(gi(spostata(curva([(.38, .058), (.54, 0), (.38, -.058)], True, 6), x + .32, y - .020, g)), pittura("nero", .03), .004, zz + .0135, smusso=.001)
    for x, v, q in ((1.220, .800, .034), (1.170, .740 + .010, .022)):
        pannello(poligono(24, q), pittura("bianco", .02, lucido=.1), .030, .020, x=x, y=v - .020, smusso=.013)
    targa(0, -.420, 2.70, .600, "marrone", "ocra", (("La Pipa", SANCREEK, .070, 1.40, .270, "crema"), ("tabacchi · giochi · ricariche", SANCREEK, -.190, 1.80, .125, "giallo")), legno=True, z=.014)


@insegna("cutrofiano_tark_line")
def f():
    """Telefonia: due barattoli e uno spago. Copertura ottima, finché non passa un'Ape."""
    strada((3.2, 1.6))
    for s, c in ((-1, "carminio"), (1, "petrolio")):
        x = s * 1.060
        g = s * 12
        m = lambda p: gi(spostata(p, x, .360, g))
        z = pannello(m(rett(.560, .620, .03)), metallo("acciaio", .25, .15, .1), .110, .014, smusso=.046)
        for v in (-.290, .290):
            pannello(m(spostata(rett(.600, .050, .02), 0, v)), metallo("acciaio", .15, .1, .1), .120, .014, smusso=.022)
        pannello(m(rett(.564, .420, .01)), pittura(c, .08, lucido=.4), .114, .012, smusso=.046)
    figura_("tomato", -1.060, .360, .1262, .300, pittura("crema", 0), d=.004)
    figura_("wheat", 1.060, .360, .1262, .300, pittura("crema", 0), d=.004)
    tubo([(-.800, .400, .070), (-.400, .330, .050), (0, .300, .050), (.400, .330, .050), (.800, .400, .070)], .016, corda_())
    for k, (t, x) in enumerate((("pronto?", -.330), ("chi è?", .330))):
        pannello(gi([(x - .270, .470), (x - .270, .720), (x + .270, .720), (x + .270, .470)] + ([(x - .120, .470), (x - .230, .400), (x - .200, .470)] if k == 0 else [(x + .200, .470), (x + .230, .400), (x + .120, .470)])), pittura("bianco", .03), .016, .020, smusso=.005)
        piatta(t, FREDOKA, x, .595, .036, None, .110, pittura("nero", 0))
    targa(0, -.420, 2.86, .640, "bosco", "crema", (("Talk Line", FREDOKA, .080, 1.50, .250, "crema"), ("smartphone · ricariche", FREDOKA, -.190, 1.50, .125, "giallo")), z=.030)


@insegna("cutrofiano_l_ortolano_furbo")
def f():
    """Fruttivendolo: la volpe dietro la cassetta delle carote. Il conto lo fa lei."""
    strada((3.2, 1.8))
    x = -.920
    vo = pittura("arancio", .08, lucido=.3)
    for s in (-1, 1):
        pannello(gi([(x + s * .180, .520), (x + s * .420, .860), (x + s * .460, .340)]), vo, .060, .020, smusso=.020)
        pannello(gi([(x + s * .270, .540), (x + s * .390, .740), (x + s * .410, .430)]), pittura("cacao", .03), .010, .079, smusso=.003)
    z = pannello(gi(curva([(x, .600), (x + .300, .560), (x + .500, .300), (x + .330, .060), (x + .070, -.220), (x - .070, -.220), (x - .330, .060), (x - .500, .300), (x - .300, .560)])), vo, .110, .040, smusso=.046)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .450, .250), (x + s * .300, .060), (x + s * .070, -.190), (x + s * .030, -.120), (x + s * .140, .120), (x + s * .300, .200)])), pittura("crema", .04, lucido=.2), .008, z - .006, smusso=.003)
        sagomato([gi(curva([(x + s * .100, .250), (x + s * .200, .310), (x + s * .310, .300), (x + s * .200, .230)]))], .005, pittura("nero", 0), z + .001, .001)
    pannello(ovale(.066, .050, 24), pittura("nero", 0, lucido=.9), .040, z - .010, x=x, y=-.180, smusso=.018)
    ca = pittura("arancio", .05, lucido=.4)
    le = vero("oak_veneer_01", .6, tinge=(.82, .62, .38), luce=1.2)
    for k in range(5):
        u = x - .440 + .220 * k
        if k == 2:                                                        # in mezzo c'è il muso
            continue
        pannello(gi(curva([(u - .080, -.240), (u + .080, -.240), (u + .050, -.560), (u - .050, -.560)])), ca, .080, .060, smusso=.034)
        for g in (70, 92, 114):
            pannello(spostata(ovale(.085, .024, 18), u + .085 * math.cos(math.radians(g)), -.210 + .085 * math.sin(math.radians(g)), g), pittura("verde", .05), .018, .152 + .0002 * g, smusso=.005)
    for k in range(3):
        pannello(rett(1.180, .125, .010), le, .034, .130, x=x, y=-.480 - .140 * k, smusso=.006)
    for s in (-1, 1):
        pannello(rett(.090, .440, .008), le, .020, .164, x=x + s * .540, y=-.620, smusso=.005)
    targa(.660, -.040, 1.54, .960, "blu", "crema", (("L'Ortolano", SANSITA, .250, 1.26, .230, "crema"), ("Furbo", SANSITA, -.020, None, .230, "giallo"), ("verdure di stagione", SANSITA, -.320, 1.24, .120, "crema")), legno=True)


@insegna("cutrofiano_filo_di_cuore")
def f():
    """Ristorante: il cuore fatto di salsiccia, legato con lo spago, sulla griglia."""
    strada((3.2, 1.6))
    x = -.860
    fe = pittura("nero", .1, lucido=.5)
    for k in range(9):
        tubo([(x - .660, -.560 + .140 * k, .020), (x + .660, -.560 + .140 * k, .020)], .012, fe, morbido=False)
    tubo([(x - .660, -.640, .020), (x - .660, .640, .020), (x + .660, .640, .020), (x + .660, -.640, .020)], .020, fe, chiuso=True, morbido=False)
    sa = granuloso((.60, .20, .12), (.42, .10, .05), 14, .005, .3)
    h = [(0, -.540), (-.230, -.300), (-.500, .020), (-.520, .320), (-.280, .490), (-.040, .330), (0, .180), (.040, .330), (.280, .490), (.520, .320), (.500, .020), (.230, -.300)]
    tubo([(x + u, v, .090) for u, v in h[:6]] + [(x, .220, .096)], .070, sa)
    tubo([(x + u, v, .092) for u, v in h[:1]] + [(x + u, v, .092) for u, v in h[:6:-1]] + [(x, .220, .098)], .070, sa)
    for u, v, g in ((-.370, -.140, 40), (-.515, .180, 0), (-.290, .485, 90), (.370, -.140, -40), (.515, .180, 0), (.290, .485, 90)):
        c, d = .075 * math.cos(math.radians(g)), .075 * math.sin(math.radians(g))
        giro = [(math.cos(math.pi * k / 8), math.sin(math.pi * k / 8)) for k in range(9)]
        tubo([(x + u + c * p, v + d * p, .090 + .075 * q) for p, q in giro], .014, corda_())
    targa(.640, -.010, 1.50, .880, "marrone", "ocra", (("Filo di Cuore", LOBSTER, .110, 1.28, .300, "crema"), ("carne alla brace", LOBSTER, -.230, 1.12, .135, "giallo")), legno=True)


@insegna("cutrofiano_il_punto_rosa")
def f():
    """Fiori: il fiore ricamato a crocette, un punto rosa alla volta."""
    strada((3.2, 1.6))
    x = -.860
    z = pannello(poligono(80, .640), stoffa("crema"), .030, .014, x=x, smusso=.004)
    sagomato([spostata(poligono(80, .720), x, 0), spostata(poligono(80, .630), x, 0)[::-1]], .060, vero("oak_veneer_01", .6, tinge=(.82, .62, .38), luce=1.2), .012, .020)
    pannello(rett(.150, .090, .02), metallo("ottone", .2, .1, .1), .070, .012, x=x, y=.735, smusso=.022)
    M = ("...RR.RR...", "..RRRRRRR..", "..RRFGFRR..", ".RRFGGGFRR.", "..RRFGFRR..", "..RRRRRRR..", "...RR.RR...", ".....V.....", ".VV..V..VV.", "..VV.V.VV..", "...VVVVV...", ".....V.....")
    C = {k: pittura(v, 0, lucido=.1) for k, v in {"R": "rosa", "F": "fucsia", "G": "giallo", "V": "verde"}.items()}
    q = .088
    for j, r_ in enumerate(M):
        for k, c in enumerate(r_):
            if c != ".":
                u, v, e = x + (k - 5) * q, .480 - j * q, q * .42
                tubo([(u - e, v - e, z + .004), (u + e, v + e, z + .004)], .012, C[c], morbido=False)
                tubo([(u - e, v + e, z + .012), (u + e, v - e, z + .012)], .012, C[c], morbido=False)
    targa(.640, -.010, 1.56, .880, "marrone", "rosa", (("Il Punto Rosa", PLAYBALL, .110, 1.34, .290, "rosa"), ("fiori · piante", YESEVA, -.230, 1.04, .130, "crema")))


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
