"""Le insegne di Galatone rifatte, seconda parte (settantaduesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("galatone_lu_furnaru")
def f():
    """Forno: la pala lunga del fornaio, e sopra la puccia che è appena uscita."""
    strada((3.2, 1.25))
    le = vero("oak_veneer_01", 1.0, forza=.5, luce=1.15)
    a = verso_su(raccorda([(-1.46, .055), (-.40, .060), (-.18, .46), (.10, .52), (1.30, .52), (1.46, .36), (1.46, -.36), (1.30, -.52), (.10, -.52), (-.18, -.46), (-.40, -.060), (-1.46, -.055), (-1.46, .055)], .05)[:-1])
    z = pannello(a, le, .050, .012, smusso=.016)
    pa = granuloso((.80, .50, .22), (.55, .29, .09), 10, .016, .8)
    b = verso_su(curva([(-.08, .0), (.02, .32), (.36, .44), (.84, .43), (1.22, .33), (1.36, .02), (1.24, -.32), (.84, -.43), (.34, -.44), (.0, -.30)], True, 8))
    zp = pannello(b, pa, .100, z - .002, smusso=.070)
    r = random.Random(2)
    for k in range(40):
        x, y = r.uniform(-.10, 1.34), r.uniform(-.42, .42)
        if abs(x - .64) < .58 and abs(y) < .22:
            continue
        borchia(x * .96 + .02, y * .86, zp - .030, r.uniform(.006, .014), liscio(col("crema"), .8, .1, 0))
    piatta("Lu Furnaru", OLEO, .640, .030, zp, 1.12, .290, pittura("cacao", .03), grasso=.004)
    sul_muro("pane", OLEO, -.960, .330, .50, .190, pittura("bordeaux", .05))
    sul_muro("friselle", OLEO, -.960, -.210, .66, .190, pittura("bordeaux", .05))
    sul_muro("pizzi", OLEO, -.960, -.460, .46, .180, pittura("bordeaux", .05))


@insegna("galatone_vamos_junior")
def f():
    """Scarpe: la campana disegnata per terra col gessetto. Si salta da una lettera all'altra."""
    strada((3.2, 1.35))
    z = pannello(rett(2.94, 1.24, .04), granuloso((.21, .22, .24), (.14, .145, .16), 60, .004, .95), .030, .010, smusso=.006)
    ge = [pittura(c, .30) for c in ("bianco", "giallo", "rosa", "celeste", "arancio")]
    def casa(x, y, w, h, t, m):
        a = spostata(rett(w, h, .006), x, y)
        sagomato([a, largo_(a, -.022)[::-1]], .0008, m, z, .0001)
        piatta(t, FREDOKA, x, y, z, w * .66, h * .62, m, peso=700)
    q = .322
    x = -1.215
    for k, t in enumerate(("V", "AM", "O", "S")):
        if len(t) == 1:
            casa(x, .200, q, q + .06, t, ge[k % 5])
        else:
            casa(x, .200 + .205, q, q + .05, t[0], ge[1]); casa(x, .200 - .205, q, q + .05, t[1], ge[3])
        x += q + .006
    x += .110
    for k, t in enumerate(("J", "UN", "I", "OR")):
        if len(t) == 1:
            casa(x, .200, q, q + .06, t, ge[(k + 2) % 5])
        else:
            casa(x, .200 + .205, q, q + .05, t[0], ge[4 if k == 1 else 1]); casa(x, .200 - .205, q, q + .05, t[1], ge[0 if k == 1 else 2])
        x += q + .006
    sagomato([verso_su(curva([(-.07, -.02), (-.02, .06), (.06, .04), (.08, -.03), (.0, -.06)], True, 5))], .030, liscio((.50, .48, .44), .7, .1, .1), z, .012, .085, .44)
    piatta("scarpe · borse", FREDOKA, 0, -.430, z, 1.80, .190, ge[0], peso=700)


@insegna("galatone_colibri")
def f():
    """Gioielleria: il braccialetto coi ciondoli, uno per lettera, e la piuma che pesa quanto un colibrì."""
    strada((3.2, 1.4))
    oro = metallo("oro", .15, .1, .2)
    y = lambda x: .30 + .22 * (x / 1.36) ** 2
    xs = [-1.36 + 2.72 * k / 24 for k in range(25)]
    for a, b in zip(xs, xs[1:]):
        catena((a, y(a), .050), (b, y(b), .050), oro, .062, .011)
    for s in (-1, 1):
        sagomato([cerchio(.060, 30), cerchio(.036, 30)[::-1]], .024, oro, .040, .008, s * 1.400, y(1.36) + .01)
    sm = ("carminio", "petrolio", "viola", "verde", "fucsia", "blu", "arancio")
    for k, t in enumerate("COLIBRÌ"):
        x = -1.170 + .390 * k
        v = y(x) - .060
        tubo([(x, v + .03, .060), (x, v - .06, .050)], .010, oro, morbido=False)
        z = pannello(cerchio(.182, 50), oro, .030, .020, x=x, y=v - .240, smusso=.008)
        z = pannello(cerchio(.158, 50), liscio(col(sm[k]), .08, .9, .02), .003, z, x=x, y=v - .240, smusso=.001)
        piatta(t, ABRIL, x, v - .240, z, .20, .215, pittura("crema", .02))
    for k in range(18):
        u = k / 17
        px, py = .96 + .42 * u, -.520 + .10 * u
        for s in (-1, 1):
            sagomato([goccia(px, py, .17 * (1 - .5 * u), .036, 14 + s * (48 - 20 * u))], .006, liscio(tuple(a + (b - a) * u for a, b in zip(col("petrolio"), col("fucsia"))), .15, .9, .02), .014 + .0012 * (17 - k), .002)
    sul_muro("gioielli · orologi", ABRIL, -.300, -.520, 1.80, .190, pittura("bordeaux", .05))


@insegna("galatone_l_angolo_umano")
def f():
    """Bomboniere: il goniometro della scuola, e sulle tacche ci sono i confetti."""
    strada((3.2, 1.6))
    cx, cy, Q = 0, -.52, 1.24
    M = lambda q, t: (cx + q * 1.14 * math.cos(t), cy + q * math.sin(t))
    a = verso_su([M(Q, math.pi * j / 70) for j in range(71)] + [(-Q * 1.14, -.70), (Q * 1.14, -.70)])
    z = pannello(a, liscio(tinta("#f3d98a"), .08, .9, .03), .030, .012, smusso=.010)
    ne = pittura("bordeaux", .02)
    for k in range(0, 181, 5):
        t = math.radians(k)
        q0 = Q - (.13 if k % 10 == 0 else .08)
        p0, p1 = M(q0, t), M(Q - .025, t)
        sagomato([riga([p0, p1], .010)], .0006, ne, z, .0001)
        if k % 30 == 0 and 0 < k < 180:
            piatta(str(k), OVERPASS, *M(Q - .185, t), z, .17, .068, ne, gradi=k - 90, peso=700)
    cf = ("bianco", "rosa", "celeste", "panna", "menta")
    for k in range(13):
        t = math.radians(12 + 13 * k)
        x, y = M(Q - .310, t)
        sagomato([ovale(.078, .046, 30)], .050, liscio(col(cf[k % 5]), .12, .9, .02), z, .030, x, y, 12 + 13 * k)
    piatta("L'Angolo", LOBSTER, 0, -.060, z, 1.14, .300, pittura("bordeaux", .03))
    piatta("Umano", LOBSTER, 0, -.350, z, .92, .270, pittura("bordeaux", .03))
    sagomato([rett(2.60, .010, .002)], .0006, ne, z, .0001, 0, -.515)
    piatta("bomboniere · confetti", JOSEFINO, 0, -.605, z, 1.50, .115, pittura("petrolio", .03), peso=700)


@insegna("galatone_mielino")
def f():
    """Abbigliamento: il cucchiaio di legno del miele, quello a righe, e il miele che scrive il nome da solo."""
    strada((3.2, 1.35))
    le = vero("oak_veneer_01", .6, forza=.4, luce=1.1)
    mi = liscio((.86, .40, .02), .04, 1., 0)
    b = verso_su(curva([(.26, .60), (.62, .62), (1.02, .60), (1.40, .58), (1.47, .30), (1.40, .10), (1.10, .08), (.60, .10), (.26, .12), (.18, .36)], True, 6))
    sagomato([rett(1.60, .100, .04)], .070, le, .030, .030, -.640, .360)
    sagomato([cerchio(.090, 30)], .080, le, .024, .034, -1.380, .360)
    for k in range(6):
        h = (.36, .46, .52, .52, .46, .34)[k]
        sagomato([rett(.110, h, .05)], .120, le, .020, .040, .270 + .165 * k, .360)
    sagomato([rett(.98, .24, .04)], .080, le, .020, .020, .680, .360)
    g = curva([(.24, .24), (.40, .16), (.60, .22), (.86, .14), (1.10, .24), (1.14, .06), (1.12, -.16), (1.02, -.18), (.98, .0), (.90, .04), (.84, -.06), (.78, -.06), (.72, .05), (.58, .06), (.50, -.10), (.44, -.10), (.38, .04), (.24, .10)], True, 7)
    sagomato([verso_su(g)], .050, mi, .120, .030)
    a = verso_su(curva([(-1.42, -.10), (-1.0, .10), (-.3, .08), (.3, .04), (.86, .02), (1.30, -.08), (1.44, -.30), (1.26, -.54), (.5, -.58), (-.4, -.56), (-1.1, -.60), (-1.44, -.42)], True, 9))
    z = pannello(a, mi, .050, .010, smusso=.036)
    piatta("Mielino", PACIFICO, -.060, -.190, z, 1.50, .360, pittura("crema", .02))
    piatta("moda donna · uomo", JOSEFINO, 0, -.455, z, 1.40, .120, pittura("cacao", .02), peso=700)


@insegna("galatone_pc_not")
def f():
    """Riparazione computer: la finestra d'errore. C'è un tasto solo, e non è quello giusto."""
    strada((3.2, 1.5))
    gr = plastica("grigio", .4, .3, .05)
    for k in range(3, 0, -1):
        pannello(rett(2.50, 1.10, .01), gr, .010, .010 + .012 * (3 - k), x=-.16 + .09 * (3 - k) - .0, y=.14 - .070 * (3 - k), smusso=.002)
        sagomato([rett(2.44, .150, .004)], .002, pittura("blu", .04), .0205 + .012 * (3 - k), .0005, -.16 + .09 * (3 - k), .14 - .070 * (3 - k) + .445)
    x, y = .110, -.070
    z = pannello(rett(2.56, 1.16, .01), liscio((.72, .72, .70), .5, .3, .05), .020, .048, x=x, y=y, smusso=.004)
    zb = pannello(rett(2.48, .190, .004), liscio(col("blu"), .3, .5, .04), .004, z, x=x, y=y + .460, smusso=.001)
    piatta("errore", PIXEL, x - .860, y + .458, zb, .56, .100, pittura("bianco", .02))
    for k, t in enumerate(("_", "□", "×")):
        zt = pannello(rett(.130, .130, .004), liscio((.72, .72, .70), .5, .3, .04), .010, zb, x=x + .860 + .150 * k, y=y + .460, smusso=.004)
        if k == 2:
            for g in (45, -45):
                sagomato([rett(.110, .020, .002)], .001 + .0004 * (g > 0), pittura("nero", 0), zt, .0002, x + 1.160, y + .460, g)
        elif k == 1:
            b = spostata(rett(.076, .070, .002), x + 1.010, y + .460)
            sagomato([b, largo_(b, -.012)[::-1]], .001, pittura("nero", 0), zt, .0002)
        else:
            sagomato([rett(.066, .014, .001)], .001, pittura("nero", 0), zt, .0002, x + .860, y + .425)
    sagomato([cerchio(.215, 60)], .030, liscio(col("carminio"), .2, .7, .03), z, .012, x - .920, y + .080)
    for g in (45, -45):
        sagomato([rett(.280, .060, .008)], .006 + .001 * (g > 0), liscio(col("bianco"), .3, .5, .02), z + .030, .002, x - .920, y + .080, g)
    piatta("PC NOT", PIXEL, x + .260, y + .130, z, 1.56, .300, pittura("notte", .03))
    piatta("computer · riparazioni", JOSEFINO, x + .260, y - .140, z, 1.54, .130, pittura("notte", .03), peso=700)
    zt = pannello(rett(.620, .190, .01), liscio((.78, .78, .76), .5, .3, .04), .024, z, x=x + .100, y=y - .420, smusso=.008)
    piatta("OK?", PIXEL, x + .100, y - .420, zt, .28, .100, pittura("nero", .02))


@insegna("galatone_biondo")
def f():
    """Casalinghi: lo scolapasta rovesciato a casco, e sotto una cascata di spaghetti biondi."""
    strada((3.2, 1.6))
    r = random.Random(8)
    sp = [liscio(tinta(c), .25, .7, .02) for c in ("#f0c24a", "#e2a92e", "#f7d777")]
    for k in range(74):
        u = k / 73
        x = -1.08 + 2.16 * u
        s = 1 if x > 0 else -1
        e = .06 + .30 * abs(x) / 1.08
        y1 = -.42 - .24 * abs(x) / 1.08 + r.uniform(-.05, .05)
        ph = r.uniform(0, .6)
        p = []
        for j in range(9):
            t = j / 8
            p.append((max(-1.45, min(1.45, x + s * e * t ** 1.5 + .030 * math.sin(7 * t + ph))), .04 + (y1 - .04) * t, .024 + .012 * (k % 4)))
        tubo(p, .017, sp[k % 3])
    al = metallo("alluminio", .13, .15, .25)
    a = verso_su([(1.16 * math.cos(math.pi * j / 50), .02 + .66 * math.sin(math.pi * j / 50)) for j in range(51)])
    z = pannello(a, al, .110, .020, smusso=.070)
    sagomato([rett(2.50, .100, .05)], .130, al, .018, .036, 0, .020)
    for s in (-1, 1):
        tubo([(s * 1.20, .06, .070), (s * 1.40, .10, .070), (s * 1.42, -.02, .070), (s * 1.22, -.02, .070)], .022, al)
    bu = liscio((.03, .03, .035), .8, 0, 0)
    for j, (yy, n, w) in enumerate(((.560, 7, .50), (.480, 9, .74))):
        for k in range(n):
            sagomato([cerchio(.018, 16)], .004, bu, z - .003, .001, -w + 2 * w * k / (n - 1), yy)
    for s in (-1, 1):
        for x, yy in ((.94, .16), (.94, .26), (.86, .34), (.86, .20), (1.02, .18)):
            sagomato([cerchio(.018, 16)], .004, bu, z - .003, .001, s * x, yy)
    piatta("Biondo", LOBSTER, 0, .290, z, 1.24, .320, pittura("bordeaux", .03))
    zt = pannello(nastro(2.10, .200, .10, .0), liscio(col("bordeaux"), .3, .5, .05), .014, .100, y=-.290, smusso=.004)
    piatta("pentole · piatti · regali", JOSEFINO, 0, -.290, zt, 1.66, .125, pittura("crema", .03), peso=700)


@insegna("galatone_lalla")
def f():
    """Parrucchiera: l'elastico con le due palline, quello delle codine, largo tre metri."""
    strada((3.2, 1.35))
    el = stoffa("fucsia", .04, .03)
    for d in (-.05, .05):
        tubo([(-1.00, .12 + d, .070), (-.5, .40 + d, .070), (0, .47 + d, .070), (.5, .40 + d, .070), (1.00, .12 + d, .070)], .030, el)
        tubo([(-1.00, -.02 + d, .070), (-.5, -.28 + d, .070), (0, -.36 + d, .070), (.5, -.28 + d, .070), (1.00, -.02 + d, .070)], .030, el)
    for s, c in ((-1, "giallo"), (1, "celeste")):
        tornito([(0, 0), (.25, .02), (.345, .10), (.345, .20), (.25, .29), (0, .33)], liscio(col(c), .05, 1., .02), s * 1.100, .050, .010, "Z", 60)
        sagomato([rett(.110, .190, .03)], .100, metallo("ottone", .2), .030, .020, s * .750, .050)
    scritta("Lalla", PACIFICO, 0, .070, .012, 1.00, .400, liscio(col("viola"), .25, .6, .05), d=.040, smusso=.006)
    sul_muro("taglio · piega", JOSEFINO, 0, -.540, 1.50, .170, pittura("bordeaux", .05), peso=700)


@insegna("galatone_tecnocellula")
def f():
    """Telefonia: la sim gigante, con l'angolo tagliato e il chip d'oro. Il nano, per entrarci, ha rinunciato."""
    strada((3.2, 1.45))
    z = pannello(verso_su(raccorda([(-1.44, -.66), (1.44, -.66), (1.44, .34), (1.12, .66), (-1.44, .66), (-1.44, -.66)], .07)[:-1]), liscio(col("petrolio"), .25, .6, .04), .036, .012, smusso=.010)
    oro = metallo("oro", .2, .1, .2)
    x, y = -.900, .060
    zc = pannello(rett(.780, .700, .12), oro, .008, z, x=x, y=y, smusso=.003)
    so = liscio((.12, .07, .01), .6, .2, 0)
    c = spostata(rett(.260, .300, .05), x, y)
    sagomato([c, largo_(c, -.014)[::-1]], .001, so, zc, .0002)
    for s in (-1, 1):
        for p in ([(s * .130, .10), (s * .39, .10)], [(s * .130, -.10), (s * .39, -.10)], [(s * .06, .150), (s * .06, .24), (s * .20, .35)], [(s * .06, -.150), (s * .06, -.24), (s * .20, -.35)]):
            for a, b in zip(p, p[1:]):
                sagomato([spostata(riga([a, b], .014), x, y)], .001, so, zc, .0002)
    piatta("TECNO", AUDIO, .480, .250, z, 1.40, .270, pittura("crema", .03))
    piatta("CELLULA", AUDIO, .480, -.080, z, 1.56, .270, pittura("giallo", .03))
    piatta("smartphone · ricariche", JOSEFINO, .220, -.490, z, 1.90, .140, pittura("crema", .03), peso=700)


@insegna("galatone_vale_la_pena")
def f():
    """Parrucchiere: la palla al piede, con la catena. È la piega che dura di più in assoluto."""
    strada((3.2, 1.5))
    fe = metallo("ferro", .25, .25, .35)
    tornito([(0, 0), (.38, .02), (.50, .14), (.50, .26), (.38, .40), (0, .48)], fe, -.920, -.080, .006, "Z", 70)
    sagomato([cerchio(.090, 30), cerchio(.050, 30)[::-1]], .040, fe, .120, .014, -.620, .380)
    p = curva([(-.58, .42), (-.20, .60), (.30, .50), (.80, .56), (1.18, .42)], False, 5)
    for a, b in zip(p, p[1:]):
        catena((*a, .060), (*b, .050), fe, .100, .018)
    q = [(1.28 + .17 * math.cos(math.radians(t)), .30 + .17 * math.sin(math.radians(t)), .060) for t in range(-60, 241, 20)]
    tubo(q, .034, fe)
    scritta("Vale la Pena", LOBSTER, .540, .020, .012, 1.66, .370, liscio(col("arancio"), .25, .6, .05), d=.036, smusso=.005)
    sul_muro("taglio · colore · piega", JOSEFINO, .500, -.350, 1.80, .150, pittura("petrolio", .05), peso=700)
    for k in range(6):
        sagomato([rett(.030, .120, .004)], .010, liscio(col("bordeaux"), .4, .4, .03), .012, .003, .10 + .080 * k if k < 4 else .10 + .080 * (k + .6), -.620)
    sagomato([rett(.360, .024, .004)], .012, liscio(col("bordeaux"), .4, .4, .03), .014, .003, .220, -.620, 18)


@insegna("galatone_la_moda_di_ieri")
def f():
    """Abbigliamento: il maglione di ieri, steso a braccia aperte. Le tarme hanno gradito."""
    strada((3.2, 1.45))
    la = stoffa("verde", .05, .05)
    a = verso_su(raccorda([(-.24, .60), (-.80, .62), (-1.46, .30), (-1.34, -.06), (-.94, .10), (-.92, -.64), (.92, -.64), (.94, .10), (1.34, -.06), (1.46, .30), (.80, .62), (.24, .60), (.12, .50), (-.12, .50), (-.24, .60)], .05)[:-1])
    z = pannello(a, la, .050, .014, smusso=.026)
    co = stoffa("crema", .05, .04)
    ritaglia([[(-2, -.545), (2, -.545), (2, -1), (-2, -1)]], a, co, z - .001, d=.003, bordo=-.016)
    for s in (-1, 1):
        ritaglia([spostata(rett(.090, .60, .001), s * 1.345, .12, s * 18)], a, co, z - .001, d=.003, bordo=-.016)
    tubo([(-.25, .59, .060), (-.13, .47, .066), (0, .44, .068), (.13, .47, .066), (.25, .59, .060)], .030, co)
    bu = liscio((.50, .43, .30), .9, 0, 0)
    for x, y, q in ((-1.10, .26, .050), (1.06, .30, .060), (.76, -.20, .045), (-.76, .42, .036), (1.20, .14, .030)):
        b = curva([(q * (1 + .3 * math.sin(k * 2.3)) * math.cos(k * 1.0472), q * (1 + .3 * math.sin(k * 2.3)) * math.sin(k * 1.0472)) for k in range(6)], True, 4)
        sagomato([spostata(largo_(verso_su(b), .012), x, y)], .003, la, z - .001, .001)
        sagomato([spostata(verso_su(b), x, y)], .002, bu, z + .0025, .0004)
    piatta("La Moda", LOBSTER, 0, .220, z, 1.20, .300, pittura("crema", .03))
    piatta("di Ieri", LOBSTER, 0, -.110, z, .90, .280, pittura("giallo", .03))
    piatta("moda donna · uomo", JOSEFINO, 0, -.400, z, 1.26, .120, pittura("crema", .03), peso=700)


@insegna("galatone_franco_e_sincero")
def f():
    """Gioielleria: la macchina della verità. La riga è piatta: l'oro è vero, e pure il prezzo."""
    strada((3.2, 1.4))
    sc = liscio(col("bosco"), .3, .6, .05)
    c = [(-1.46, .46)] + [(-1.44 + .02 * (k % 2), .46 - .046 * k) for k in range(1, 20)] + [(-1.46, -.44), (.90, -.44), (.90, .46)]
    z = pannello(verso_su(c), pittura("crema", .05), .012, .014, y=.060, smusso=.002)
    for k in range(13):
        sagomato([rett(.004, .880, .001)], .0004, pittura((.75, .48, .38), 0), z, .0001, -1.26 + .165 * k, .070)
    for y in (.44, .25, -.16, -.34):
        sagomato([rett(2.28, .004, .001)], .0005, pittura((.75, .48, .38), 0), z, .0001, -.28, y)
    piatta("Franco", PLAYFAIR, -.950, .235, z + .0005, .86, .290, pittura("bordeaux", .03), peso=900)
    piatta("e Sincero", PLAYFAIR, .220, .235, z + .0005, 1.04, .290, pittura("bordeaux", .03), peso=900)
    p = [(-1.42, -.120), (-.90, -.120), (-.87, -.05), (-.84, -.20), (-.81, -.120), (.90, -.120)]
    for a, e in zip(p, p[1:]):
        sagomato([riga([a, e], .014)], .0007, pittura("carminio", 0), z, .0001)
    piatta("oro · argento", JOSEFINO, -.260, -.265, z + .0005, .96, .120, pittura("petrolio", .03), peso=700)
    sagomato([rett(.560, 1.26, .05)], .120, sc, .012, .024, 1.170, 0)
    oro = metallo("oro", .18, .1, .2)
    sagomato([cerchio(.170, 50)], .012, oro, .1325, .004, 1.170, .380)
    sagomato([cerchio(.140, 50)], .002, pittura("crema", .03), .1447, .0005, 1.170, .380)
    sagomato([verso_su([(-.008, -.05), (.008, -.05), (0, .12)])], .003, pittura("carminio", 0), .147, .0005, 1.170, .350, 24)
    for y in (.06, -.12):
        for x in (1.05, 1.29):
            tornito([(0, 0), (.060, 0), (.054, .03), (0, .034)], oro, x, y, .1325, "Z", 24)
    tubo([(1.10, -.33, .135), (.92, -.20, .120), (.66, -.120, .040)], .012, oro, morbido=False)
    sagomato([verso_su([(.02, 0), (-.06, .018), (-.06, -.018)])], .010, oro, .034, .003, .70, -.132, 200)


@insegna("galatone_giardiniera")
def f():
    """Bar: la paletta da giardino, col manico di legno, che zucchera il caffè a vangate."""
    strada((3.2, 1.25))
    ac = metallo("alluminio", .16, .25, .4)
    a = verso_su(curva([(-.42, .30), (-.20, .43), (.40, .46), (.92, .38), (1.28, .16), (1.47, 0), (1.28, -.16), (.92, -.38), (.40, -.46), (-.20, -.43), (-.42, -.30), (-.47, 0)], True, 8))
    z = pannello(a, ac, .070, .014, smusso=.040)
    tubo([(-.44, 0, .070), (-.60, 0, .080), (-.74, -.02, .070)], .050, ac)
    m = verso_su(curva([(-.70, .085), (-.90, .125), (-1.14, .100), (-1.34, .120), (-1.46, .05), (-1.46, -.05), (-1.34, -.120), (-1.14, -.100), (-.90, -.125), (-.70, -.085)], True, 7))
    zm = pannello(m, liscio(col("carminio"), .2, .7, .05), .120, .012, smusso=.050)
    sagomato([rett(.050, .210, .01)], .136, metallo("ottone", .2), .010, .016, -.720, 0)
    sagomato([cerchio(.030, 20)], .003, liscio((.02, .02, .02), .8, 0, 0), zm - .004, .001, -1.380, 0)
    zt = pannello(largo_(a, -.100), liscio(col("bosco"), .25, .6, .05), .008, z - .004, smusso=.003)
    piatta("Giardiniera", SANSITA, .440, .070, zt, 1.34, .310, pittura("crema", .03))
    piatta("caffè leccese · rustici", JOSEFINO, .410, -.185, zt, 1.16, .110, pittura("giallo", .03), peso=700)
    r = random.Random(5)
    ch = liscio((.14, .055, .02), .25, .7, .03)
    for k in range(34):
        x = r.uniform(-.30, 1.30)
        y = -.522 + r.uniform(-.018, .018)
        sagomato([ovale(.044, .030, 16)], .030, ch, .010 + .0008 * k, .014, x, y, r.uniform(0, 180))


@insegna("galatone_la_pizzeria_mia")
def f():
    """Pizzeria: la pizza conquistata: bandierina piantata, orme tutt'intorno. È mia, l'ho vista prima io."""
    strada((3.2, 1.6))
    cx, cy = 0, -.70
    A = lambda q, h: verso_su([(cx + q * math.cos(math.pi * j / 60), cy + h * math.sin(math.pi * j / 60)) for j in range(61)])
    cr = granuloso((.82, .52, .22), (.55, .28, .08), 9, .018, .7)
    z = pannello(A(1.46, .98), cr, .090, .012, smusso=.060)
    z = pannello(A(1.32, .85), liscio(col("carminio"), .2, .7, .03), .008, z - .010, smusso=.003)
    r = random.Random(4)
    mo = granuloso((.96, .90, .74), (.86, .74, .50), 12, .006, .4)
    b = [(cx + (1.24 + r.uniform(-.05, .05)) * math.cos(math.pi * j / 22), cy + .02 + (.77 + r.uniform(-.04, .04)) * math.sin(math.pi * j / 22)) for j in range(23)]
    z = pannello(verso_su(b), mo, .008, z, smusso=.004)
    for x, y in ((-.86, -.36), (.88, -.36), (-.52, -.04), (.56, .0), (-1.04, -.58), (1.06, -.58)):
        sagomato([cerchio(.080, 30)], .008, liscio(col("mattone"), .3, .6, .04), z, .003, x, y)
    for x, y, g in ((-.72, -.18, 40), (.30, -.00, 140), (.98, -.22, 70)):
        sagomato([goccia(x, y, .16, .08, g)], .006, liscio((.06, .26, .06), .4, .4, .03), z + .003, .002)
    tubo([(.0, .06, .080), (.0, .74, .090)], .018, metallo("alluminio", .2), morbido=False)
    f_ = verso_su(curva([(.01, .72), (.30, .75), (.60, .69), (.92, .73), (.91, .40), (.60, .36), (.30, .42), (.01, .39)], False, 6))
    zf = pannello(f_, stoffa("bosco", .08, .03), .012, .086, smusso=.003)
    piatta("MIA", ALFA, .470, .555, zf, .66, .220, pittura("crema", .03), gradi=-2)
    piatta("La Pizzerìa", LOBSTER, 0, -.290, z + .0005, 1.40, .300, pittura("bordeaux", .03))
    piatta("pizze · calzoni", JOSEFINO, 0, -.560, z + .0005, 1.20, .130, pittura("bosco", .03), peso=700)


@insegna("galatone_smoc_art")
def f():
    """Tabacchi: l'accendino d'ottone aperto, coricato, e il fumo che si crede un pittore."""
    strada((3.2, 1.4))
    ot = metallo("ottone", .14, .15, .25)
    z = pannello(rett(1.50, .860, .05), ot, .110, .012, x=-.700, y=-.160, smusso=.024)
    sagomato([rett(.300, .600, .02)], .090, metallo("alluminio", .15), .016, .012, .180, -.160)
    for k in range(4):
        sagomato([cerchio(.024, 16)], .004, liscio((.02, .02, .02), .8, 0, 0), .1055, .001, .130 + .090 * (k % 2), -.240 + .160 * (k // 2))
    sagomato([cerchio(.085, 30)], .070, metallo("ferro", .3, .2, .2), .020, .012, .370, .060)
    sagomato([rett(.100, .050, .01)], .050, corda_((.90, .88, .80)), .040, .010, .370, -.160)
    b = [(-1.45, .30), (.05, .30), (.05, .64), (-1.45, .64)]
    sagomato([verso_su(raccorda(b + [b[0]], .05)[:-1])], .100, ot, .012, .024)
    for x in (-1.20, -.20):
        sagomato([rett(.200, .060, .02)], .120, ot, .014, .014, x, .285)
    sagomato([goccia(.440, -.160, .34, .20, 0)], .040, acceso((1., .42, .08), 2.6), .030, .014)
    sagomato([goccia(.450, -.160, .20, .11, 0)], .020, acceso((1., .86, .40), 3.), .072, .008)
    fu = ("viola", "fucsia", "arancio", "celeste")
    for k, c in enumerate(fu):
        d = -.10 + .066 * k
        tubo([(.86, -.12 + d * .4, .030), (1.10, .0 + d, .030), (.92, .24 + d * .8, .030), (1.24, .36 + d * .7, .030), (1.10, .54 + d * .4, .030), (1.44, .58 + d * .5, .030)], .030, liscio(col(c), .2, .8, .02))
    zt = pannello(rett(1.24, .580, .03), liscio(col("notte"), .2, .7, .04), .008, z, x=-.700, y=-.160, smusso=.003)
    piatta("Smoc Art", KAUSHAN, -.700, -.080, zt, 1.10, .290, pittura("crema", .03))
    piatta("sali e tabacchi", JOSEFINO, -.700, -.340, zt, .96, .110, pittura("giallo", .03), peso=700)


@insegna("galatone_la_martinica")
def f():
    """Salumeria: l'affettatrice rossa col volano, e la fetta sottile che viene giù."""
    strada((3.2, 1.55))
    ro, oro, al = liscio(col("carminio"), .12, .9, .04), metallo("ottone", .18, .1, .2), metallo("alluminio", .08, .1, .1)
    b = verso_su(raccorda([(-1.44, -.70), (1.20, -.70), (1.20, -.50), (1.02, -.38), (.92, .02), (-.90, .02), (-1.06, -.38), (-1.44, -.50), (-1.44, -.70)], .05)[:-1])
    z = pannello(b, ro, .100, .012, smusso=.024)
    i = largo_(b, -.050)
    sagomato([i, largo_(i, -.010)[::-1]], .0006, pittura("giallo", .03), z, .0001)
    piatta("La Martinica", OLEO, -.070, -.190, z, 1.60, .300, pittura("crema", .03))
    piatta("salumi · formaggi · pane", JOSEFINO, -.100, -.560, z, 1.90, .120, pittura("giallo", .03), peso=700)
    x, y = 1.100, -.060
    sagomato([cerchio(.350, 70), cerchio(.290, 70)[::-1]], .060, ro, .110, .018, x, y)
    for k in range(5):
        t = math.radians(72 * k + 18)
        sagomato([rett(.250, .050, .01)], .034, ro, .118, .010, x + .170 * math.cos(t), y + .170 * math.sin(t), 72 * k + 18)
    borchia(x, y, .150, .062, oro)
    tornito([(0, 0), (.040, .0), (.044, .05), (.03, .11), (0, .12)], liscio((.03, .025, .02), .3, .6, .03), x + .10, y + .300, .170, "Z", 24)
    sagomato([cerchio(.370, 90)], .024, al, .030, .006, -.720, .340)
    sagomato([cerchio(.140, 50)], .030, oro, .040, .008, -.720, .340)
    sa = granuloso((.56, .085, .075), (.84, .62, .55), 22, .003, .4)
    sagomato([verso_su(raccorda([(-.36, .50), (.78, .50), (.94, .32), (.78, .10), (-.36, .10), (-.36, .50)], .12)[:-1])], .120, liscio((.34, .10, .07), .6, .3, .08), .040, .054)
    sagomato([ovale(.060, .195, 30)], .130, sa, .040, .010, -.360, .300)
    sagomato([rett(1.40, .050, .01)], .120, al, .030, .008, .260, .060)
    for k in range(3):
        sagomato([ovale(.060 + .010 * k, .180, 30)], .012, sa, .050 + .010 * k, .004, -1.14 - .09 * k, .16 - .05 * k, 24 + 14 * k)


@insegna("galatone_gioli")
def f():
    """Estetica: il pennello da trucco coricato, e la nuvola di cipria che si è portata via il nome."""
    strada((3.2, 1.4))
    sp = [liscio(tinta(c), .6, .3, .02) for c in ("#3a211a", "#5a3328", "#2a1712")]
    r = random.Random(9)
    for k in range(120):
        u = r.uniform(-1, 1)
        l = .62 * (1 - .32 * u * u)
        y0 = .13 * u
        y1 = .34 * u
        tubo([(-.44, y0, .050 + .03 * r.random()), (-.44 + l * .5, y0 * .4 + y1 * .75, .060 + .03 * r.random()), (-.44 + l, y1 * .9, .050 + .03 * r.random())], .012, sp[k % 3])
    ne = liscio((.05, .04, .045), .12, .9, .03)
    sagomato([verso_su(raccorda([(-1.46, .040), (-.80, .125), (-.80, -.125), (-1.46, -.040), (-1.46, .040)], .03)[:-1])], .110, ne, .012, .040)
    sagomato([verso_su([(-.84, .120), (-.40, .165), (-.40, -.165), (-.84, -.120)])], .120, metallo("oro", .15, .1, .2), .012, .034)
    nu = curva([(.06, .10), (.16, .40), (.44, .42), (.62, .60), (.92, .48), (1.18, .52), (1.34, .28), (1.47, .06), (1.34, -.18), (1.30, -.42), (1.0, -.40), (.76, -.56), (.50, -.40), (.18, -.40), (.20, -.14)], True, 7)
    z = pannello(verso_su(nu), granuloso((.93, .55, .62), (.86, .44, .53), 24, .010, .95), .080, .012, smusso=.064)
    for k in range(40):
        t = r.uniform(0, 6.28)
        q = r.uniform(1.06, 1.22)
        x, y = .78 + .70 * q * math.cos(t), .02 + .54 * q * math.sin(t)
        if -1.46 < x < 1.46 and abs(y) < .64 and x > .10:
            borchia(x, y, .012, r.uniform(.008, .020), liscio(col("rosa"), .8, .1, 0))
    piatta("Giolì", MOLLE, .780, .070, z, .92, .400, pittura("bianco", .02))
    sul_muro("bellezza", JOSEFINO, -.900, -.380, .76, .140, pittura("bordeaux", .05), peso=700)
    sul_muro("benessere", JOSEFINO, -.860, -.590, .86, .130, pittura("bordeaux", .05), peso=700)


@insegna("galatone_ideale_o_quasi")
def f():
    """Bar: la livella del muratore, con la bolla fuori dai segni di un niente. Va bene così."""
    strada((3.2, 1.15))
    gi = liscio(col("giallo"), .3, .5, .07)
    z = pannello(rett(2.90, .900, .04), gi, .090, .012, smusso=.016)
    for s in (-1, 1):
        sagomato([rett(.110, .920, .03)], .100, liscio((.05, .05, .055), .5, .3, .05), .011, .018, s * 1.410, 0)
    for y in (-.41, .41):
        sagomato([rett(2.70, .030, .004)], .006, metallo("alluminio", .2, .2, .3), z - .002, .002, 0, y)
    sagomato([rett(1.10, .300, .10)], .006, liscio((.05, .05, .055), .5, .3, .05), z, .002, 0, .215)
    ve = liscio((.50, .84, .12), .03, 1., 0)
    sagomato([rett(.960, .200, .10)], .050, ve, z + .004, .040, 0, .215)
    for x in (-.160, .160):
        sagomato([rett(.016, .206, .002)], .004, pittura("nero", 0), z + .054, .001, x, .215)
    sagomato([ovale(.150, .066, 40)], .008, liscio((.86, .96, .62), .03, 1., 0), z + .0545, .004, .090, .222)
    for s, t in ((-1, "colazioni"), (1, "aperitivi")):
        piatta(t, JOSEFINO, s * .960, .215, z, .62, .140, pittura("bordeaux", .03), peso=700)
    piatta("Ideale o Quasi", ARCHIVO, 0, -.170, z, 2.30, .270, pittura("bordeaux", .03), gradi=-1.4)


costruisci_tutte()
