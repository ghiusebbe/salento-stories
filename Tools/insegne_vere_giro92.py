"""Le insegne di Nardò, settima parte (novantaduesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def cerchio(r, n=40):
    return poligono(n, r)


def verso_su(a):
    """La sagoma girata dalla parte giusta."""
    return a if area(a) > 0 else a[::-1]


@insegna("nardo_fritto_e_rifritto")
def f():
    """Rosticceria: il simbolo del riciclo, impanato. Fritto, rifritto e all'occorrenza fritto un'altra volta."""
    strada((3.2, 1.6))
    cx, cy = -.920, -.060
    pa = [granuloso((.90, .60, .22), (.66, .36, .09), 12, .020, .8), granuloso((.84, .52, .18), (.58, .30, .07), 12, .020, .8)]
    for k in range(3):
        g = 120 * k
        # freccia che gira lo spigolo: un tratto lungo il lato e la punta
        p = raccorda([(-.44, -.40), (.20, -.40), (.20, -.56), (.50, -.28), (.20, .0), (.20, -.15), (-.30, -.15), (-.44, -.40)], .03)[:-1]
        sagomato([verso_su(spostata(p, cx, cy, g))], .090, pa[k % 2], .014 + .006 * k, .032)
    for x, y, q in ((-1.44, .60, .026), (-.40, .62, .030), (-.36, -.62, .024), (-1.42, -.50, .028)):
        borchia(x, y, .016, q, pa[0])
    scritta("Fritto", LILITA, .580, .410, .012, 1.30, .360, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("e Rifritto", LILITA, .580, .030, .012, 1.66, .330, liscio(col("arancio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("fritti · pesce · pittule", JOSEFINO, .580, -.420, 1.76, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_plesir")
def f():
    """Pasticceria: la millefoglie. Le foglie sono ottantadue, ma a contarle è finita la crema."""
    strada((3.2, 1.5))
    r = random.Random(4)
    sf = [liscio(tinta(c), .6, .3, .04) for c in ("#d99a4a", "#c07a30", "#e8b566")]
    for y0 in (-.540, .0, .490):
        for k in range(7):
            y = y0 - .090 + .030 * k
            s = [(-1.44 + .144 * j + r.uniform(-.01, .01), y + r.uniform(-.008, .008)) for j in range(21)]
            sagomato([verso_su([(a, b - .014) for a, b in s] + [(a, b + .014) for a, b in s][::-1])], .120 + r.uniform(-.02, .02), sf[r.randrange(3)], .012 + .0007 * k, .005)
    cr = liscio(tinta("#fff0bd"), .25, .75, .01)
    z = pannello(rett(2.78, .330, .09), cr, .110, .012, y=.235, smusso=.050)
    z2 = pannello(rett(2.78, .330, .09), cr, .110, .012, y=-.280, smusso=.050)
    sagomato([rett(2.84, .060, .024)], .140, liscio(col("bianco"), .5, .4, .01), .012, .020, 0, .620)
    for k in range(40):
        borchia(r.uniform(-1.38, 1.38), .65 + r.uniform(-.01, .01), .100, r.uniform(.008, .016), liscio(col("bianco"), .8, .1, 0))
    piatta("Plesir", PLAYBALL, 0, .240, z + .002, 1.40, .235, pittura("carminio", .02), grasso=.008)
    piatta("torte · pasta di mandorla", JOSEFINO, 0, -.280, z2 + .002, 2.20, .175, pittura("bordeaux", .02), peso=700)


@insegna("nardo_pizza_cra_cra")
def f():
    """Pizzeria: la pizza ai capperi con le zampe da rana. Al primo taglio salta, al secondo bisogna inseguirla."""
    strada((3.2, 1.6))
    ve = liscio(tinta("#62a744"), .2, .8, .03)
    for s in (-1, 1):
        for y, g0, l in ((-.40, -20, .46), (.34, 22, .40)):
            x0, y0 = s * .86, y * .9
            x1, y1 = s * 1.18, y * 1.12
            tubo([(s * .60, y * .6, .050), (x0, y0, .050), (x1, y1, .046)], .050, ve)
            for d in (-34, 0, 34):
                g = (g0 if s > 0 else 180 - g0) + d
                t = math.radians(g)
                x2, y2 = x1 + .20 * math.cos(t), y1 + .17 * math.sin(t)
                tubo([(x1, y1, .046), (x2, y2, .040)], .024, ve, morbido=False)
                borchia(x2, y2, .030, .052, ve)
    e = [(.960 * math.cos(t) * (1 + .010 * math.sin(7 * t)), .700 * math.sin(t) * (1 + .012 * math.cos(6 * t))) for t in [2 * math.pi * k / 100 for k in range(100)]]
    z = pannello(verso_su(e), granuloso((.88, .62, .30), (.66, .40, .14), 14, .012, .8), .110, .020, smusso=.045)
    zs = pannello(verso_su(largo_(e, -.095)), liscio(tinta("#f6edc0"), .35, .6, .02), .008, z - .004, smusso=.003)
    r = random.Random(9)
    for k in range(26):
        t = 2 * math.pi * k / 26
        q = r.uniform(.80, .96)
        borchia(.840 * q * math.cos(t), .580 * q * math.sin(t), zs, r.uniform(.022, .032), liscio(tinta("#55752b"), .3, .6, .01))
    piatta("Pizza", LOBSTER, 0, .240, zs + .001, .80, .270, pittura("carminio", .02))
    piatta("Cra Cra", LOBSTER, 0, -.050, zs + .001, 1.16, .280, pittura("bosco", .02))
    piatta("pizze · calzoni", JOSEFINO, 0, -.310, zs + .001, .96, .115, pittura("bordeaux", .02), peso=700)


@insegna("nardo_stefanino")
def f():
    """Parrucchiere: il palo del barbiere, coricato perché Stefanino è basso e così ci arriva a spolverarlo."""
    strada((3.2, 1.2))
    cr = metallo("alluminio", .10, .05, .1)
    a = rett(2.20, .560, .02)
    z = pannello(a, liscio(col("bianco"), .1, .95, .02), .150, .012, smusso=.050)
    for k in range(-2, 12):
        x = -1.20 + .230 * k
        ritaglia([verso_su([(x, -.30), (x + .075, -.30), (x + .315, .30), (x + .240, .30)])], a, pittura("carminio" if k % 2 else "blu", .03), z, .0006, -.030)
    for s in (-1, 1):
        sagomato([rett(.150, .700, .05)], .180, cr, .012, .034, s * 1.130, 0)
        sagomato([rett(.100, .560, .04)], .160, cr, .012, .030, s * 1.245, 0)
        borchia(s * 1.360, 0, .070, .120, cr)
    zt = pannello(rett(1.56, .360, .17), liscio(col("crema"), .2, .8, .02), .012, z, smusso=.004)
    sagomato([largo_(rett(1.56, .360, .17), -.018), largo_(rett(1.56, .360, .17), -.030)[::-1]], .001, pittura("notte", .03), zt, .0002)
    piatta("Stefanino", LOBSTER, 0, .0, zt + .001, 1.26, .270, pittura("notte", .03))
    sul_muro("taglio · colore · piega", JOSEFINO, 0, -.480, 2.00, .160, pittura("bordeaux", .05), peso=700)


@insegna("nardo_katiuscia")
def f():
    """Arredamento: l'abat-jour col colbacco al posto del paralume. Viene dalla Siberia, o dal mercatino della domenica."""
    strada((3.2, 1.6))
    cx = -.980
    ot, pe = metallo("ottone", .15, .2, .2), [granuloso(a, b, 70, .012, .98) for a, b in (((.38, .24, .15), (.26, .15, .09)), ((.30, .18, .11), (.20, .11, .06)))]
    sagomato([ovale(.330, .060, 50)], .100, ot, .012, .024, cx, -.700)
    for y, w, h in ((-.60, .10, .10), (-.47, .20, .17), (-.33, .09, .10), (-.20, .15, .15)):
        sagomato([ovale(w, h * .62, 40)], .090, ot, .016, .034, cx, y)
    sagomato([rett(.84, .060, .03)], .060, acceso((1., .78, .40), 1.2), .020, .010, cx, -.060)
    sagomato([verso_su(curva([(cx - .44, .16), (cx - .38, .56), (cx - .16, .72), (cx + .16, .72), (cx + .38, .56), (cx + .44, .16)], False, 8))], .110, liscio(tinta("#5a1f22"), .8, .2, .03), .014, .050)
    r = random.Random(5)
    for k in range(20):
        x = cx - .47 + .0495 * k
        sagomato([ovale(.070, .150, 24)], .130, pe[k % 2], .020 + .002 * (k % 3), .050, x, .160 + .02 * (k % 2))
    for s in (-1, 1):
        for j in range(5):
            sagomato([ovale(.085, .100, 24)], .100, pe[j % 2], .020 + .003 * j, .040, cx + s * (.470 + .012 * j), .09 - .085 * j)
    sagomato([cerchio(.060, 30)], .020, ot, .150, .008, cx, .190)
    scritta("Katiuscia", LOBSTER, .560, .220, .012, 1.72, .500, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("mobili · arredo", JOSEFINO, .560, -.330, 1.60, .230, pittura("petrolio", .05), peso=700)


@insegna("nardo_il_gabpiano")
def f():
    """Pasticceria: il gabbiano col cornetto nel becco. Era di un turista, seduto fuori, che guardava il telefono."""
    strada((3.2, 1.6))
    bi, gr = liscio(tinta("#fbfaf5"), .6, .3, .02), liscio(tinta("#8f9aa6"), .6, .3, .03)
    for s in (-1, 1):
        a = curva([(s * .10, .20), (s * .44, .60), (s * .90, .72), (s * 1.44, .50), (s * 1.02, .46), (s * .66, .30), (s * .34, .02)], True, 8)
        sagomato([verso_su(a)], .050, gr, .030, .016)
        b = curva([(s * 1.10, .655), (s * 1.44, .50), (s * 1.16, .475), (s * 1.06, .56)], True, 6)
        sagomato([verso_su(b)], .010, liscio((.06, .06, .07), .6, .3, 0), .078, .003)
        for k in range(4):
            tubo([(s * (.46 + .13 * k), .60 + .02 * k - .01 * k * k, .078), (s * (.50 + .14 * k), .34 + .04 * k, .078)], .007, liscio(tinta("#717c88"), .6, .3, 0), morbido=False)
    sagomato([verso_su(curva([(-.16, .30), (.0, .44), (.18, .34), (.22, .10), (.10, -.14), (-.10, -.14), (-.22, .10)], True, 8))], .090, bi, .036, .045)
    pannello(ovale(.145, .150, 40), bi, .110, .050, x=0, y=.420, smusso=.060)
    for s in (-1, 1):
        borchia(s * .062, .450, .152, .020, liscio((.02, .02, .02), .05, 1., 0))
    sagomato([goccia(0, .385, .150, .080, 270)], .060, liscio(col("arancio"), .3, .7, .01), .150, .014)
    co = [liscio(tinta(c), .35, .6, .03) for c in ("#d28a35", "#b96f22")]
    c = verso_su(curva([(-.40, .03), (-.30, .20), (.0, .300), (.30, .20), (.40, .03), (.26, .05), (.0, .100), (-.26, .05)], True, 9))
    zc = pannello(c, co[0], .070, .150, smusso=.034)
    for x in (-.25, -.13, .0, .13, .25):
        tubo([(x * .96, .245 - 1.6 * x * x, zc - .012), (x * .90 + .01, .17 - 1.3 * x * x, zc + .001), (x * .80, .115 - .9 * x * x, zc - .012)], .009, co[1])
    scritta("Il Gabbiano", LOBSTER, 0, -.370, .012, 2.30, .430, liscio(col("blu"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("caffè · aperitivi", JOSEFINO, 0, -.690, 1.56, .160, pittura("carminio", .05), peso=700)


@insegna("nardo_l_esteta")
def f():
    """Estetica: la giacca col garofano verde all'occhiello. L'esteta si fa la ceretta, ma la chiama disciplina."""
    strada((3.2, 1.6))
    a = rett(2.94, 1.52, .03)
    ve = stoffa("viola", .05, .03)
    z = pannello(a, ve, .040, .012, smusso=.012)
    bi = liscio(col("bianco"), .8, .2, .02)
    sagomato([verso_su([(-1.44, .73), (-.50, .73), (-.92, -.42)])], .006, bi, z, .001)
    for k in range(3):
        borchia(-.935 + .008 * k, .22 - .23 * k, z + .006, .020, liscio(col("crema"), .3, .7, 0))
    sagomato([verso_su(raccorda([(-1.20, .72), (-.74, .72), (-.90, .52), (-.74, .30), (-1.14, .34), (-1.02, .52), (-1.20, .72)], .02)[:-1])], .030, liscio((.04, .035, .045), .5, .5, .01), z + .006, .010)
    rv = liscio(tinta("#4a2568"), .25, .7, .03)
    sagomato([verso_su(raccorda([(-.50, .74), (-.06, .74), (.10, .36), (-.14, .30), (-.06, .16), (-.90, -.60), (-.50, .74)], .015)[:-1])], .026, rv, z, .008)
    sagomato([verso_su(raccorda([(-1.44, .74), (-1.47, .70), (-1.47, -.20), (-.98, -.60), (-1.44, .74)], .010)[:-1])], .026, rv, z, .008)
    gx, gy = -.330, .300
    for j, (n, q) in enumerate(((13, .200), (11, .150), (8, .100))):
        for k in range(n):
            g = 360 / n * k + 17 * j
            t = math.radians(g)
            p = [(0, -.012), (q * .8, -q * .26), (q, -q * .16), (q * .9, -q * .06), (q * 1.02, q * .04), (q * .9, q * .12), (q * .98, q * .22), (q * .8, q * .28), (0, .012)]
            sagomato([verso_su(spostata(p, gx, gy, g))], .014, liscio(tinta(("#7cc08a", "#93d09c", "#aee0b2")[j]), .6, .3, .01), z + .030 + .012 * j + .0008 * (k % 3), .003)
    tubo([(gx, gy - .1, z + .03), (gx + .03, gy - .36, z + .036)], .014, liscio(col("bosco"), .4, .5, 0), morbido=False)
    piatta("L'Esteta", PLAYBALL, .690, .170, z + .001, 1.36, .420, pittura("giallo", .03), grasso=.008)
    piatta("bellezza", JOSEFINO, .690, -.220, z + .001, .96, .190, pittura("crema", .03), peso=700)
    piatta("benessere", JOSEFINO, .690, -.480, z + .001, 1.06, .180, pittura("crema", .03), peso=700)


@insegna("nardo_toni_alti")
def f():
    """Parrucchiere: la cartella colori con le ciocche, che salgono come il volume della radio. Più in alto, più rosso."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, .700, .03), liscio(col("bianco"), .5, .4, .04), .060, .012, y=-.400, smusso=.008)
    C = ("#1a1210", "#3a2115", "#5c3219", "#8a4f22", "#b87a34", "#d9a848", "#ecce7c", "#e8894a", "#d8522c", "#b3202a", "#a01a52")
    H = (.20, .34, .46, .38, .56, .44, .62, .52, .70, .58, .74)
    for k, (c, h) in enumerate(zip(C, H)):
        x = -1.300 + .260 * k
        m = [liscio(tinta(c), .3, .7, .02), liscio(tuple(v * .75 for v in tinta(c)), .3, .7, .02)]
        for j in range(6):
            dx = -.075 + .030 * j
            tubo([(x + dx * .7, -.14, z + .014), (x + dx * 1.15, -.10 + h * .45, .075), (x + dx * 1.0, -.10 + h * .95 + .02 * math.cos(j * 2), .065)], .024, m[j % 2])
        sagomato([rett(.190, .060, .02)], .050, metallo("ottone", .15), z, .010, x, -.130)
    piatta("TONI ALTI", RIGHTEOUS, 0, -.350, z + .001, 2.10, .290, pittura("viola", .03))
    piatta("taglio · piega", JOSEFINO, 0, -.620, z + .001, 1.30, .140, pittura("carminio", .03), peso=700)


@insegna("nardo_civico_62")
def f():
    """Bar: la corriera azzurra della linea 62. Ogni finestrino è un bicchiere, e l'autista, tranquilli, beve acqua."""
    strada((3.2, 1.5))
    ro, ne = liscio(tinta("#2c7f9e"), .2, .8, .04), liscio((.05, .05, .055), .7, .2, .03)
    a = raccorda([(-1.46, -.50), (-1.46, .56), (-1.36, .68), (1.26, .68), (1.42, .40), (1.47, -.04), (1.47, -.50), (-1.46, -.50)], .07)[:-1]
    z = pannello(verso_su(a), ro, .110, .030, smusso=.030)
    for x in (-.90, .92):
        sagomato([cerchio(.215, 50)], .100, ne, .060, .024, x, -.510)
        sagomato([cerchio(.110, 40)], .030, metallo("alluminio", .2), .150, .010, x, -.510)
    ve = liscio(tinta("#cfeaf0"), .04, 1., 0)
    B = ("arancio", "verde", "fucsia", "giallo", "azzurro")
    for k in range(5):
        x = -1.220 + .440 * k
        sagomato([rett(.380, .330, .05)], .006, ve, z - .002, .002, x, .440)
        sagomato([verso_su([(x - .088, .50), (x + .088, .50), (x + .058, .31), (x - .058, .31)])], .010, liscio(col(B[k]), .05, .95, 0), z + .004, .003)
        tubo([(x + .01, .36, z + .018), (x + .09, .58, z + .018)], .008, liscio(col("carminio"), .3, .6, 0), morbido=False)
    sagomato([verso_su(raccorda([(.98, .605), (1.22, .605), (1.36, .36), (1.38, .20), (.98, .20), (.98, .605)], .03)[:-1])], .006, ve, z - .002, .002)
    zt = pannello(rett(2.20, .420, .05), liscio(col("crema"), .3, .6, .03), .006, z - .002, x=-.270, y=.010, smusso=.002)
    piatta("Civico", LOBSTER, -.680, .010, zt + .001, 1.10, .320, pittura("carminio", .03))
    piatta("62", ALFA, .420, .010, zt + .001, .60, .320, pittura("notte", .03))
    piatta("cocktail · stuzzichini", JOSEFINO, 0, -.330, z + .001, 1.20, .110, pittura("crema", .03), peso=700)
    borchia(1.34, -.28, z - .010, .060, liscio(col("giallo"), .1, .9, 0))


@insegna("nardo_petrocuore")
def f():
    """Ristorante: il cuore di pietra, e dalla crepa è spuntato un fiore di cappero. Basta un piatto di ciceri e tria."""
    strada((3.2, 1.6))
    pi = vero("plastered_wall", .9, luce=.62)
    h = [(.0450 * (16 * math.sin(t) ** 3) * 1.86, .0450 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * .98 + .085) for t in [2 * math.pi * k / 120 for k in range(120)]]
    z = pannello(verso_su(h), pi, .140, .012, smusso=.050)
    sagomato([verso_su([(-.06, .37), (.04, .37), (.035, .30), (.075, .255), (.03, .225), (.0, .27), (-.02, .30)])], .003, liscio((.03, .03, .03), .9, 0, 0), z - .020, .0008)
    for x, y, l, g in ((.05, .36, .20, 150), (.05, .38, .22, 40), (.0, .42, .16, 96)):
        sagomato([goccia(x, y, l, .120, g)], .012, liscio(col("salvia" if g == 96 else "verde"), .5, .4, .01), z + .004 + .0001 * g, .003)
    fx, fy = .05, .60
    tubo([(.02, .32, z), (.04, .48, z + .02), (fx, fy, z + .03)], .010, liscio(col("bosco"), .4, .5, 0))
    for k in range(4):
        sagomato([goccia(fx, fy, .150, .140, 45 + 90 * k)], .010, liscio(col("bianco"), .6, .3, .01), z + .030 + .002 * (k % 2), .003)
    for k in range(12):
        t = math.radians(30 * k + 10)
        tubo([(fx, fy, z + .05), (fx + .075 * math.cos(t), fy + .075 * math.sin(t), z + .075)], .003, liscio(col("viola"), .4, .5, 0), morbido=False)
    piatta("Petrocuore", LOBSTER, 0, .030, z + .002, 1.74, .360, pittura("carminio", .05))
    piatta("ciceri e tria · orecchiette", JOSEFINO, 0, -.215, z + .002, 1.24, .105, pittura("nero", .05), peso=700)


@insegna("nardo_vizi_virtu")
def f():
    """Tabacchi: la bilancia, col sigaro da una parte e la mela dall'altra. Pende da quella parte, e si sapeva."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .12, .15, .15)
    tubo([(-1.06, .42, .090), (0, .60, .090), (1.06, .70, .090)], .034, ot)
    sagomato([rett(.080, .42, .02)], .080, ot, .020, .020, 0, .480)
    borchia(0, .620, .100, .070, ot)
    for x, y, yp in ((-1.06, .42, -.020), (1.06, .70, .260)):
        borchia(x, y, .090, .036, ot)
        for d in (-.34, .34):
            tubo([(x, y, .090), (x + d, yp, .080)], .008, ot, morbido=False)
        a = [(x + .400 * math.cos(t), yp + .150 * math.sin(t)) for t in [math.pi + math.pi * k / 30 for k in range(31)]]
        sagomato([verso_su(a)], .110, ot, .020, .030)
    sagomato([rett(.480, .110, .045)], .080, vero("brown_leather", .3, luce=.9), .030, .036, -1.040, .050)
    sagomato([rett(.060, .116, .01)], .084, liscio(col("carminio"), .3, .6, .02), .030, .008, -1.140, .050)
    borchia(-.810, .050, .060, .050, acceso((1., .30, .05), 1.2))
    sagomato([verso_su(curva([(1.06, .44), (1.16, .47), (1.24, .38), (1.20, .28), (1.06, .26), (.92, .28), (.88, .38), (.96, .47)], True, 6))], .090, liscio(tinta("#c8202c"), .08, .95, .01), .030, .045)
    sagomato([goccia(1.07, .470, .120, .060, 40)], .014, liscio(col("verde"), .4, .5, 0), .080, .004)
    scritta("Vizi & Virtù", LOBSTER, .060, -.385, .012, 2.30, .370, liscio(col("viola"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("tabacchi · giochi · ricariche", JOSEFINO, 0, -.700, 2.20, .140, pittura("bosco", .05), peso=700)


@insegna("nardo_bottega_del_cartone")
def f():
    """Cartoleria: il cartone ondulato, strappato da un lato per far vedere le onde. Dentro c'era un pacco, ormai è un'insegna."""
    strada((3.2, 1.6))
    ca, sc = liscio(tinta("#c89a63"), .95, .05, .06), liscio(tinta("#a87b47"), .95, .05, .05)
    sagomato([rett(2.94, 1.52, .01)], .020, sc, .012, .003)
    for k in range(62):
        x = -1.450 + .0475 * k
        sagomato([rett(.028, 1.50, .012)], .030, ca if k % 2 else liscio(tinta("#d8ae78"), .95, .05, .04), .030, .012, x, 0)
    r = random.Random(7)
    bordo = [(1.06 + .10 * math.sin(k * 1.1) + r.uniform(-.05, .05), .76 - .076 * k) for k in range(21)]
    so = [(-1.47, .76)] + bordo + [(-1.47, -.76)]
    z = pannello(verso_su([(x, max(-.755, min(.755, y))) for x, y in so]), ca, .012, .062, smusso=.003)
    st = [(x, max(-.755, min(.755, y))) for x, y in bordo]
    sagomato([verso_su(st + [(x - .035 - .02 * (k % 2), y) for k, (x, y) in enumerate(st)][::-1])], .0015, liscio(tinta("#e9d3ae"), .98, 0, 0), z, .0003)
    piatta("Bottega", STAAT, -.240, .420, z + .002, 1.50, .290, pittura("nero", .14))
    piatta("DEL CARTONE", STAAT, -.240, .060, z + .002, 2.10, .310, pittura("carminio", .14))
    piatta("cartoleria · scuola", JOSEFINO, -.240, -.270, z + .002, 1.60, .170, pittura("nero", .12), peso=700)
    for k in range(2):
        x = -1.10 + .24 * k
        sagomato([verso_su([(x - .030, -.640), (x + .030, -.640), (x + .030, -.50), (x + .075, -.50), (x, -.42), (x - .075, -.50), (x - .030, -.50)])], .001, pittura("nero", .14), z, .0002)
    sagomato([rett(.34, .022, .002)], .001, pittura("nero", .14), z, .0002, -.98, -.680)
    piatta("fragile, come me", CAVEAT, .10, -.560, z + .002, 1.20, .170, pittura("blu", .10), peso=700, gradi=3)


@insegna("nardo_pizza_con_calma")
def f():
    """Pizzeria: la pizza a letto, con la coperta tirata su. Sta lievitando: si prega di parlare piano."""
    strada((3.2, 1.6))
    le = vero("oak_veneer_01", .8, luce=.95)
    for s in (-1, 1):
        sagomato([rett(.110, 1.30, .03)], .100, le, .012, .020, s * 1.400, -.090)
        borchia(s * 1.400, .590, .060, .080, le)
    sagomato([verso_su(curva([(-1.38, .10), (-1.38, .46), (-.70, .62), (0, .68), (.70, .62), (1.38, .46), (1.38, .10)], False, 8))], .060, le, .012, .016)
    pannello(rett(1.90, .400, .16), liscio(col("bianco"), .85, .2, .02), .090, .060, y=.300, smusso=.050)
    e = [(.620 * math.cos(t), .100 + .420 * math.sin(t)) for t in [2 * math.pi * k / 80 for k in range(80)]]
    zp = pannello(verso_su(e), granuloso((.88, .62, .30), (.66, .40, .14), 14, .010, .8), .060, .130, smusso=.030)
    zs = pannello(verso_su([(x * .86, .100 + (y - .1) * .84) for x, y in e]), liscio(col("carminio"), .3, .6, .02), .006, zp - .003, smusso=.002)
    for x, y, q in ((-.30, .26, .080), (.10, .34, .085), (.34, .20, .070), (-.06, .14, .060)):
        sagomato([ovale(q, q * .8, 24)], .008, liscio(tinta("#fff6e0"), .4, .5, .01), zs - .001, .003, x, y)
    for x, y, g in ((-.10, .24, 30), (.26, .33, 140)):
        sagomato([goccia(x, y, .13, .070, g)], .006, liscio(col("verde"), .4, .5, 0), zs + .006, .002)
    st = stoffa("petrolio", .06, .03)
    z = pannello(rett(2.64, .700, .05), st, .220, .014, y=-.370, smusso=.045)
    pannello(rett(2.68, .150, .05), liscio(col("crema"), .8, .2, .02), .236, .014, y=-.010, smusso=.035)
    piatta("Pizza con Calma", LOBSTER, 0, -.270, z + .002, 2.10, .310, pittura("crema", .03))
    piatta("forno a legna", JOSEFINO, 0, -.560, z + .002, 1.20, .150, pittura("giallo", .03), peso=700)
    sul_muro("z z z", CAVEAT, .96, .690, .44, .150, pittura("bordeaux", .05), peso=700, gradi=10)


@insegna("nardo_vogrie")
def f():
    """Bar: l'ossicino della fortuna, quello del pollo della domenica. Si tira in due, e a chi vince l'altro paga il caffè."""
    strada((3.2, 1.6))
    os_ = liscio(tinta("#f4ead0"), .35, .6, .04)
    tubo([(-1.38, -.70, .070), (-1.34, -.30, .075), (-1.10, .16, .080), (-.60, .46, .085), (0, .56, .090), (.60, .46, .085), (1.10, .16, .080), (1.34, -.30, .075), (1.38, -.70, .070)], .062, os_)
    for s in (-1, 1):
        borchia(s * 1.38, -.66, .050, .088, os_)
    pannello(rett(.170, .280, .07), os_, .140, .014, x=0, y=.620, smusso=.060)
    sagomato([verso_su(raccorda([(-.34, .56), (0, .74), (.34, .56), (0, .46), (-.34, .56)], .05)[:-1])], .110, os_, .020, .050)
    for s, c in ((-1, "carminio"), (1, "blu")):
        sagomato([rett(.160, .050, .012)], .150, liscio(col(c), .6, .3, .02), .012, .010, s * 1.345, -.420, s * -6)
        for d in (-26, 26):
            sagomato([goccia(s * 1.345, -.420, .190, .090, (200 if s > 0 else -20) + d)], .020, liscio(col(c), .6, .3, .02), .150 + .002 * (d > 0), .006)
    scritta("Voglie", LOBSTER, 0, .020, .012, 1.66, .520, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("caffè · aperitivi", JOSEFINO, 0, -.500, 1.90, .240, pittura("bosco", .05), peso=700)


@insegna("nardo_will_bee")
def f():
    """Abbigliamento: il maglione a righe gialle e nere, con le ali e il pungiglione. Punge solo sul collo, come tutta la lana."""
    strada((3.2, 1.5))
    gi, ne = [granuloso(a, b, 110, .006, .97) for a, b in (((.95, .70, .12), (.84, .56, .07)), ((.055, .05, .05), (.03, .027, .027)))]
    for s in (-1, 1):
        for x, y, l, w, g in ((s * .16, .30, .96, .36, 15), (s * .30, .24, .80, .28, 2)):
            sagomato([goccia(x, y, l, w, g if s > 0 else 180 - g)], .012, liscio(tinta("#dcecf2"), .05, 1., 0), .020 + .006 * (g < 20), .004)
    a = raccorda([(-1.30, .10), (-1.12, .46), (-.70, .60), (.78, .60), (1.04, .42), (1.12, .0), (1.04, -.42), (.78, -.58), (-.70, -.58), (-1.12, -.44), (-1.30, -.10), (-1.30, .10)], .10)[:-1]
    sagomato([verso_su([(1.02, .02), (1.47, -.11), (1.02, -.24)])], .070, ne, .030, .014)
    a = [(x, y * .86 - .11) for x, y in verso_su(a)]
    z = pannello(a, gi, .130, .030, smusso=.050)
    for k in range(5):
        x = -.98 + .440 * k
        ritaglia([[(u + x, v) for u, v in rett(.190, 1.30, .004)]], a, ne, z, .0015, -.045)
    sagomato([ovale(.150, .230, 50), ovale(.090, .165, 50)[::-1]], .060, ne, .100, .020, -1.190, -.11)
    zt = pannello(rett(1.60, .580, .05), liscio(col("crema"), .8, .2, .03), .010, z + .002, x=-.020, y=-.110, smusso=.003)
    cuciti([(x - .02, y - .11) for x, y in largo_(rett(1.60, .580, .05), -.030)], liscio(col("nero"), .6, .3, 0), zt, .050, .005)
    piatta("Will Bee", LILITA, -.020, -.030, zt + .001, 1.34, .290, pittura("nero", .03))
    piatta("abiti · maglie · jeans", JOSEFINO, -.020, -.280, zt + .001, 1.34, .125, pittura("carminio", .03), peso=700)


@insegna("nardo_mirkone")
def f():
    """Parrucchiere: il ciuffo di Mirkone, grandezza naturale. La testa sotto c'era, ma non si vedeva più."""
    strada((3.2, 1.5))
    ne = liscio((.10, .055, .035), .22, .8, .02)
    ri = [liscio(tinta(c), .25, .8, .01) for c in ("#5a3420", "#7a4a2c")]
    a = curva([(-1.20, -.66), (-1.38, -.30), (-1.30, .16), (-.90, .50), (-.20, .70), (.60, .72), (1.20, .58), (1.46, .22), (1.34, -.10), (1.04, -.16), (.96, .04), (1.06, .16), (.80, .14), (.50, -.10), (.0, -.24), (-.40, -.30), (-.60, -.66)], True, 9)
    z = pannello(verso_su(a), ne, .140, .012, smusso=.070)
    for k in range(5):
        d = .07 * k
        p = [(-1.10 + d * 1.2, -.50 + d * .8), (-1.20 + d * 1.3, -.10 + d * .2), (-.80 + d, .30 - d * .3), (-.10 + d * .6, .55 - d * 1.15), (.60, .58 - d * 1.2), (1.10 - d * .5, .44 - d * .7)]
        tubo([(x, y, z - .004) for x, y in p], .010, ri[k % 2])
    piatta("Mirkone", LOBSTER, .060, .210, z + .010, 1.76, .400, pittura("giallo", .03))
    sul_muro("taglio · piega", JOSEFINO, .440, -.500, 1.60, .230, pittura("bordeaux", .05), peso=700)


@insegna("nardo_pozione_beauty")
def f():
    """Profumeria: il cappello della strega, appoggiato di lato. La pozione funziona: di cognome fa Strega, di età non si dice."""
    strada((3.2, 1.05))
    vi = granuloso((.24, .11, .36), (.16, .07, .26), 110, .005, .95)
    a = curva([(1.00, .36), (.20, .30), (-.50, .20), (-.96, .16), (-1.30, .30), (-1.46, .14), (-1.24, .0), (-.70, -.10), (.20, -.28), (1.00, -.36)], False, 9)
    z = pannello(verso_su(a), vi, .110, .012, smusso=.045)
    sagomato([rett(.200, .700, .03)], .124, liscio(col("fucsia"), .4, .5, .02), .012, .008, .900, 0)
    sagomato([rett(.230, .250, .03), rett(.130, .150, .02)[::-1]], .016, metallo("oro", .12), .134, .006, .900, 0)
    sagomato([ovale(.120, .510, 70)], .140, vi, .012, .040, 1.110, 0)
    piatta("Pozione Beauty", LOBSTER, .060, .010, z + .002, 1.28, .260, pittura("giallo", .03))
    sul_muro("cosmesi · profumi", JOSEFINO, -.500, -.400, 1.50, .160, pittura("bordeaux", .05), peso=700)
    for x, y, c in ((-.90, .40, "giallo"), (-.50, .42, "fucsia"), (-.10, .46, "giallo"), (-1.20, -.24, "fucsia")):
        sagomato([[(x + q * math.cos(t), y + q * math.sin(t)) for t, q in [(math.pi / 4 * k, .055 if k % 2 == 0 else .018) for k in range(8)]]], .012, liscio(col(c), .3, .6, 0), .012, .002)


@insegna("nardo_colazzi")
def f():
    """Panificio: sette taralli in fila, una lettera dentro ciascuno. Il settimo lo dovete immaginare, l'ha mangiato il garzone."""
    strada((3.2, 1.3))
    ta = granuloso((.82, .56, .26), (.60, .36, .13), 26, .012, .7)
    le = vero("dark_wood", .8, luce=1.3)
    for k, t in enumerate("COLAZZI"):
        x = -1.245 + .415 * k
        y = .180 + .030 * (-1) ** k
        tubo([(x + .162 * math.cos(q), y + .205 * math.sin(q), .070) for q in [2 * math.pi * j / 30 for j in range(30)]], .052, ta, True)
        scritta(t, ALFA, x, y, .012, .20, .250, liscio(col("bordeaux"), .2, .7, .04), d=.050, smusso=.004)
    pannello(rett(2.94, .070, .02), le, .120, .012, y=-.160, smusso=.010)
    sul_muro("pane di grano duro · taralli", JOSEFINO, 0, -.430, 2.70, .220, pittura("bosco", .05), peso=700)


@insegna("nardo_dieta_domani")
def f():
    """Erboristeria: la bilancia del bagno. Al posto dei chili c'è scritto: domani."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.52, .20), liscio(col("menta"), .25, .75, .04), .100, .012, smusso=.030)
    for s in (-1, 1):
        sagomato([rett(.840, 1.00, .10)], .008, liscio((.10, .11, .11), .85, .1, .03), z - .002, .003, s * .960, -.200)
        for k in range(7):
            sagomato([rett(.720, .018, .008)], .006, liscio((.17, .18, .18), .8, .1, 0), z + .005, .002, s * .960, -.56 + .12 * k)
    sagomato([rett(1.50, .360, .17)], .030, metallo("alluminio", .12), z - .002, .010, 0, .530)
    zv = pannello(rett(1.40, .280, .13), liscio(col("bianco"), .1, .9, .02), .004, z + .028, y=.530, smusso=.001)
    for k in range(29):
        x = -.60 + .043 * k
        h = .070 if k % 7 == 0 else .036
        sagomato([rett(.007, h, .001)], .0006, pittura("nero", .02), zv, .0002, x, .660 - h / 2)
    for x, t in ((-.44, "ieri"), (0, "oggi"), (.46, "domani")):
        piatta(t, OSWALD, x, .505, zv + .001, .34, .085, pittura("nero", .02), peso=700)
    sagomato([rett(.018, .250, .004)], .006, liscio(col("carminio"), .3, .6, 0), zv + .001, .002, .215, .530)
    piatta("DIETA", LILITA, 0, .140, z + .002, .92, .250, pittura("carminio", .03))
    piatta("DOMANI", LILITA, 0, -.150, z + .002, .96, .220, pittura("carminio", .03))
    for y, t in ((-.400, "tisane · erbe"), (-.580, "miele")):
        piatta(t, JOSEFINO, 0, y, z + .002, .90, .135, pittura("bosco", .03), peso=700)


@insegna("nardo_dello_sfizio")
def f():
    """Trattoria: la scarpetta. Il pane ha già lucidato mezzo piatto, e al lavapiatti non resta che salutare."""
    strada((3.2, 1.6))
    bi = liscio(col("bianco"), .1, .95, .02)
    cx = -.800
    sagomato([cerchio(.740, 100)], .050, bi, .012, .018, cx, 0)
    sagomato([cerchio(.700, 100), cerchio(.680, 100)[::-1]], .002, pittura("blu", .03), .060, .0004, cx, 0)
    sagomato([cerchio(.520, 90)], .006, liscio(tinta("#f3efe6"), .1, .95, .01), .060, .002, cx, 0)
    su = liscio(tinta("#c2321d"), .12, .92, .01)
    p = [(cx + q * math.cos(math.radians(g)), q * math.sin(math.radians(g))) for g, q in ((40, .30), (70, .46), (110, .48), (150, .46), (190, .48), (230, .46), (262, .44), (262, .20), (220, .12), (150, .10), (80, .12))]
    sagomato([verso_su(curva(p, True, 7))], .010, su, .066, .004)
    for k in range(4):
        q = .16 + .09 * k
        tubo([(cx + q * math.cos(math.radians(g)), q * math.sin(math.radians(g)), .069) for g in range(266, 330, 8)], .009, su)
    cr, mo = granuloso((.66, .38, .14), (.48, .25, .08), 16, .010, .7), granuloso((.97, .90, .72), (.88, .77, .54), 24, .010, .95)
    a = spostata(curva([(-.20, -.18), (-.26, .04), (-.16, .22), (.08, .28), (.28, .16), (.26, -.10), (.08, -.24)], True, 7), cx + .36, -.240, 20)
    z = pannello(verso_su(a), cr, .100, .074, smusso=.030)
    pannello(largo_(verso_su(a), -.040), mo, .006, z - .003, smusso=.002)
    sagomato([largo_(verso_su(spostata(curva([(-.20, -.18), (-.26, .04), (-.16, .22), (-.10, .06), (-.08, -.16)], True, 6), cx + .36, -.240, 20)), -.030)], .003, su, z + .003, .001)
    for x, y, q in ((-.86, .36, .030), (-1.18, .0, .026), (-1.0, -.34, .028)):
        sagomato([goccia(x, y, .12, .060, 1000 * q * 7 % 360)], .006, liscio(col("verde"), .4, .5, 0), .074, .002)
    scritta("Dello", LOBSTER, .760, .400, .012, .96, .360, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("Sfizio", LOBSTER, .760, -.010, .012, 1.30, .430, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("cucina di casa", JOSEFINO, .760, -.480, 1.36, .200, pittura("bosco", .05), peso=700)


costruisci_tutte()
