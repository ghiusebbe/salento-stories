"""Le insegne di Tricase rifatte, quarta parte (ottantunesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_extlo")
def f():
    """Abbigliamento: l'interruttore dell'estro. Acceso. Ogni tanto però salta la corrente."""
    strada((3.2, 1.4))
    pl = liscio(col("crema"), .2, .8, .04)
    z = pannello(rett(2.94, 1.26, .12), pl, .040, .012, smusso=.016)
    for x in (-1.36, 1.36):
        sagomato([cerchio(.036, 24)], .008, metallo("ottone", .2), z - .002, .003, x, 0)
        sagomato([rett(.056, .010, .002)], .002, liscio((.05, .04, .03), .8, 0, 0), z + .0062, .0004, x, 0, 30)
    sagomato([rett(.640, .980, .06)], .014, liscio(tinta("#d8ccb0"), .3, .6, .04), z, .005, -.880, 0)
    sagomato([rett(.480, .420, .03)], .070, liscio(col("carminio"), .1, .9, .03), z + .010, .024, -.880, .200)
    sagomato([rett(.480, .400, .03)], .022, liscio(col("bordeaux"), .1, .9, .03), z + .010, .008, -.880, -.215)
    piatta("ON", ANTON, -.880, .200, z + .0805, .30, .190, pittura("crema", .02))
    piatta("OFF", ANTON, -.880, -.215, z + .0325, .30, .150, pittura("rosa", .05))
    borchia(-.400, .360, z, .030, acceso((.30, 1., .35), 2.4))
    piatta("Estro", LOBSTER, .480, .130, z, 1.50, .480, pittura("petrolio", .03))
    piatta("moda donna · uomo", JOSEFINO, .480, -.310, z, 1.56, .150, pittura("bordeaux", .03), peso=700)


@insegna("tricase_nuovo_point_diffusione_prezi")
def f():
    """Gioielleria: il segnaposto della mappa, d'oro e col brillante dentro. Siete qui, e pure il portafogli."""
    strada((3.2, 1.6))
    oro = metallo("oro", .1, .05, .08)
    cx, cy, q = -.980, .220, .500
    a = [(cx + q * math.cos(math.radians(-32 + 244 * k / 50)), cy + q * math.sin(math.radians(-32 + 244 * k / 50))) for k in range(51)] + [(cx - .17, -.34), (cx, -.700), (cx + .17, -.34)]
    sagomato([ovale(.340, .050, 50)], .020, liscio(col("bordeaux"), .2, .8, .03), .012, .006, cx, -.690)
    z = pannello(verso_su(a), oro, .140, .014, smusso=.055)
    zf = pannello([(x + cx, y + cy) for x, y in cerchio(.340, 70)], liscio(col("bordeaux"), .1, .9, .03), .006, z - .002, smusso=.002)
    C = ["#eafaff", "#bfe6f5", "#ffffff", "#9fd3ea"]
    p = [(-.150, .120), (.150, .120), (.250, .0), (0, -.240), (-.250, .0)]
    m = [(-.090, .0), (.090, .0)]
    for k, t in enumerate(((p[0], p[1], m[1], m[0]), (p[1], p[2], m[1]), (p[4], p[0], m[0]), (p[4], m[0], p[3]), (m[0], m[1], p[3]), (m[1], p[2], p[3]))):
        sagomato([verso_su([(x + cx, y + cy + .030) for x, y in t])], .030 + .004 * (k % 3), liscio(tinta(C[k % 4]), .02, 1., 0), zf, .003)
    scritta("NUOVO POINT", CINZEL, .560, .480, .012, 1.76, .220, liscio(col("bordeaux"), .2, .7, .04), d=.036, grasso=.006, smusso=.005)
    scritta("diffusione preziosi", LOBSTER, .560, .110, .012, 1.76, .270, liscio(col("petrolio"), .2, .7, .04), d=.036, smusso=.005)
    sul_muro("oro · argento", JOSEFINO, .560, -.290, 1.40, .180, pittura("bordeaux", .05), peso=700)


@insegna("tricase_de_calbu")
def f():
    """Ristorante: la pentola a pressione, con la valvola che fischia. Quando smette, si apparecchia."""
    strada((3.2, 1.6))
    al = metallo("alluminio", .18, .2, .35)
    ne = liscio((.05, .048, .05), .4, .5, .04)
    sagomato([rett(2.30, .140, .06)], .130, al, .012, .040, 0, .180)
    sagomato([verso_su([(-1.06, .22)] + [(1.06 * math.cos(math.radians(180 - 6 * k)), .22 + .24 * math.sin(math.radians(6 * k))) for k in range(1, 30)] + [(1.06, .22)])], .110, al, .014, .040)
    z = pannello(verso_su(raccorda([(-1.08, .12), (-1.04, -.70), (1.04, -.70), (1.08, .12), (-1.08, .12)], .10)[:-1]), al, .120, .012, smusso=.045)
    for s in (-1, 1):
        sagomato([rett(.420, .120, .05)], .090, ne, .030, .034, s * 1.260, .180)
    sagomato([rett(.110, .120, .03)], .070, ne, .040, .024, 0, .500)
    tornito([(0, 0), (.060, 0), (.050, .05), (0, .06)], liscio(col("carminio"), .1, .9, .02), 0, .570, .060, "Z", 30)
    bi = liscio(col("bianco"), .8, .2, 0)
    for s in (-1, 1):
        tubo([(s * (.10 + .020 * k), .580 + .006 * k + .024 * math.sin(k * .9), .070) for k in range(16)], .016, bi)
    zt = pannello(rett(1.84, .600, .05), liscio(col("carminio"), .2, .7, .04), .010, z, y=-.300, smusso=.003)
    piatta("de Calbu", LOBSTER, 0, -.220, zt, 1.50, .320, pittura("crema", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.480, zt, 1.50, .130, pittura("giallo", .03), peso=700)


@insegna("tricase_kashnir_kebab")
def f():
    """Rosticceria: la goccia ricamata degli scialli del Kashmir. Dentro la piega ci è rimasta la salsa."""
    strada((3.2, 1.6))
    oro = metallo("oro", .2, .1, .15)
    b = curva([(-1.40, -.06), (-1.18, .40), (-.50, .62), (.36, .56), (.94, .40), (1.20, .46), (1.28, .64), (1.44, .56), (1.44, .26), (1.20, -.16), (.60, -.54), (-.30, -.70), (-1.12, -.54)], True, 9)
    a = verso_su(b)
    z = pannello(a, stoffa("carminio", .08, .03), .050, .012, smusso=.016)
    sagomato([largo_(a, -.045), largo_(a, -.062)[::-1]], .004, oro, z, .001)
    sagomato([largo_(a, -.120), largo_(a, -.130)[::-1]], .004, oro, z, .001)
    p = fitto(largo_(a, -.090), .100)
    for k, (x, y) in enumerate(p):
        borchia(x, y, z, .020 if k % 2 else .013, oro if k % 2 else liscio(col("azzurro"), .1, .9, 0))
    piatta("Kashmir", OLEO, -.200, .140, z, 1.66, .380, pittura("giallo", .03))
    piatta("KEBAB", ALFA, -.240, -.160, z, 1.00, .200, pittura("crema", .03))
    piatta("pizze · rustici", JOSEFINO, -.280, -.370, z, 1.10, .125, pittura("crema", .03), peso=700)


@insegna("tricase_vandaggiato")
def f():
    """Bevande: la cassa di plastica coi vuoti a rendere. Quelle pesanti si portano in due."""
    strada((3.2, 1.5))
    pl = liscio(col("carminio"), .3, .6, .06)
    C = ("verde", "marrone", "azzurro", "verde", "marrone", "verde", "azzurro", "marrone", "verde")
    for k, c in enumerate(C):
        x = -1.200 + .300 * k
        ve = liscio(tuple(v * .8 for v in col(c)), .05, 1., .02)
        sagomato([verso_su(raccorda([(x - .115, .0), (x + .115, .0), (x + .115, .26), (x + .050, .42), (x + .048, .64), (x - .048, .64), (x - .050, .42), (x - .115, .26), (x - .115, .0)], .04)[:-1])], .100, ve, .020, .040)
        sagomato([rett(.116, .060, .014)], .110, metallo("oro" if k % 2 else "alluminio", .2), .018, .012, x, .655)
    z = pannello(verso_su([(-1.46, .20), (1.46, .20), (1.40, -.68), (-1.40, -.68)]), pl, .140, .012, smusso=.024)
    sagomato([rett(2.94, .110, .03)], .170, pl, .011, .024, 0, .170)
    for s in (-1, 1):
        sagomato([rett(.130, .320, .03)], .003, liscio((.28, .02, .03), .6, .2, 0), z - .002, .0008, s * 1.290, -.460)
    piatta("Vandaggiato", PAYTONE, 0, -.160, z, 2.20, .330, pittura("crema", .05))
    piatta("bevande · vini", JOSEFINO, 0, -.500, z, 1.60, .170, pittura("giallo", .05), peso=700)


@insegna("tricase_vittolia")
def f():
    """Caffè: la bandiera a scacchi. Primo al banco, primo servito, e giro d'onore col cornetto."""
    strada((3.2, 1.6))
    w, h = 2.56, 1.10
    fx = lambda x, y: (x - .060, y + .070 * math.sin(2.4 * x + .6) + .040)
    st = (stoffa("bianco", .07, .03), liscio((.045, .042, .045), .75, .2, .03))
    nx, ny = 14, 6
    for i in range(nx):
        for j in range(ny):
            x0, y0 = -w / 2 + w * i / nx, -h / 2 + h * j / ny
            p = [(x0 + w / nx * t / 4, y0) for t in range(5)] + [(x0 + w / nx * t / 4, y0 + h / ny) for t in range(4, -1, -1)]
            sagomato([[fx(*q) for q in p]], .024 + .0004 * ((i + j) % 2), st[(i + j) % 2], .030, .0006)
    tubo([(-1.40, .740, .050), (-1.44, -.740, .050)], .034, vero("oak_veneer_01", .5, forza=.4, luce=1.1), morbido=False)
    borchia(-1.40, .740, .050, .046, metallo("oro", .14))
    b = [fx(-1.06 + 2.12 * k / 30, -.360) for k in range(31)] + [fx(1.06 - 2.12 * k / 30, .300) for k in range(31)]
    z = pannello(verso_su(b), liscio(col("carminio"), .4, .5, .04), .010, .056, smusso=.003)
    piatta("Vittoria", LOBSTER, -.060, .100, z, 1.60, .320, pittura("crema", .03), gradi=0)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, -.060, -.175, z, 1.60, .105, pittura("giallo", .03), peso=700)


@insegna("tricase_le_cust")
def f():
    """Abbigliamento: la custodia del vestito buono, con la cerniera. Si apre ai matrimoni, e ogni volta stringe."""
    strada((3.2, 1.6))
    al = metallo("alluminio", .1)
    tubo([(-1.18, .0, .060), (-1.34, .0, .060), (-1.46, .08, .060), (-1.44, .20, .060), (-1.32, .24, .060)], .020, al)
    a = verso_su(raccorda([(-1.22, .0), (-.96, .60), (1.40, .66), (1.40, -.66), (-.96, -.60), (-1.22, .0)], .09)[:-1])
    z = pannello(a, liscio(col("blu"), .5, .5, .05), .080, .012, smusso=.030)
    sagomato([rett(2.46, .080, .01)], .004, liscio((.03, .035, .08), .8, .1, 0), z - .001, .001, .150, 0)
    for k in range(58):
        x = -1.04 + .0415 * k
        sagomato([rett(.022, .034, .003)], .010, al, z + .002, .002, x, .012 if k % 2 else -.012)
    sagomato([rett(.120, .090, .02)], .024, al, z + .008, .006, .900, 0)
    sagomato([etichetta(.260, .090, .05)], .012, al, z + .024, .004, 1.060, -.050, -18)
    piatta("Le Cust", OLEO, .100, .330, z, 1.30, .310, pittura("crema", .03))
    piatta("moda donna · uomo", JOSEFINO, .100, -.290, z, 1.70, .155, pittura("crema", .03), peso=700)


@insegna("tricase_tarandino")
def f():
    """Ottica: il periscopio. Da sotto si vede chi entra, e soprattutto chi non saluta."""
    strada((3.2, 1.6))
    gi = liscio(col("giallo"), .2, .7, .05)
    ne = liscio((.05, .05, .055), .3, .6, .04)
    sagomato([verso_su(raccorda([(-1.28, -.36), (-.98, -.36), (-.98, .22), (-.56, .22), (-.56, .68), (-1.28, .68), (-1.28, -.36)], .12)[:-1])], .130, gi, .012, .050)
    sagomato([rett(.110, .540, .04)], .160, ne, .010, .024, -.540, .450)
    sagomato([rett(.060, .420, .02)], .120, liscio(tinta("#7fd0e4"), .03, 1., 0), .036, .024, -.480, .450)
    sagomato([rett(.400, .080, .02)], .150, ne, .010, .024, -1.130, -.200)
    ac = [liscio(tinta(c), .06, 1., 0) for c in ("#2c7fa8", "#4aa6c8")]
    for j, y in enumerate((-.300, -.420)):
        s = [(-1.47 + 2.94 * k / 80, y + .045 * math.sin(k * .62 + j * 1.7)) for k in range(81)]
        z = pannello(verso_su(s + [(1.47, -.74), (-1.47, -.74)]), ac[1 - j], .040, .100 + .044 * j, smusso=.014)
    piatta("occhiali · lenti", JOSEFINO, .160, -.605, z, 1.60, .150, pittura("crema", .02), peso=700)
    scritta("Tarandino", LOBSTER, .560, .210, .012, 1.62, .420, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.007)


@insegna("tricase_genius_corner")
def f():
    """Cartoleria: il cappello della laurea. Basta comprare il quaderno, al resto si pensa dopo."""
    strada((3.2, 1.6))
    ne = stoffa("notte", .07, .03)
    sagomato([verso_su(curva([(-.72, .16), (.72, .16), (.70, -.10), (0, -.20), (-.70, -.10)], True, 7))], .080, ne, .012, .030)
    z = pannello([(-1.46, .33), (0, -.06), (1.46, .33), (0, .72)], ne, .060, .070, smusso=.014)
    sagomato([cerchio(.046, 24)], .024, metallo("oro", .15), z, .010, 0, .330)
    gi = corda_((.95, .70, .15))
    tubo([(0, .330, z + .016), (.60, .310, z + .016), (1.16, .300, z + .014), (1.26, .14, .110), (1.27, -.02, .100)], .014, gi)
    sagomato([rett(.090, .080, .02)], .060, metallo("oro", .2), .070, .020, 1.27, -.040)
    for k in range(13):
        tubo([(1.235 + .006 * k, -.070, .100), (1.195 + .0125 * k, -.300 - .012 * (k % 3), .090 + .004 * (k % 4))], .009, gi, morbido=False)
    scritta("Genius Corner", ALFA, -.100, -.400, .012, 2.30, .280, liscio(col("carminio"), .2, .7, .04), d=.036, smusso=.006)
    sul_muro("cartoleria · scuola", JOSEFINO, -.100, -.670, 1.80, .135, pittura("petrolio", .05), peso=700)


@insegna("tricase_euronix")
def f():
    """Elettronica: la ciabatta con tutte le prese occupate. Una lettera per spina, e manca sempre quella del telefono."""
    strada((3.2, 1.3))
    pl = liscio(col("bianco"), .2, .8, .04)
    z = pannello(rett(2.72, .640, .14), pl, .080, .012, x=-.100, y=.110, smusso=.030)
    C = ("carminio", "arancio", "giallo", "verde", "petrolio", "blu", "viola")
    for k, t in enumerate("EURONIX"):
        x = -1.190 + .312 * k
        sagomato([cerchio(.142, 50)], .006, liscio(tinta("#d5d3cc"), .4, .5, .02), z - .002, .002, x, .110)
        zt = pannello([(x + px, .110 + py) for px, py in cerchio(.124, 50)], liscio(col(C[k]), .15, .8, .03), .060, z + .002, smusso=.020)
        piatta(t, TITAN, x, .110, zt, .17, .165, pittura("crema" if C[k] != "giallo" else "bordeaux", .02))
    sagomato([rett(.150, .250, .03)], .030, acceso((1., .16, .08), 1.5), z - .002, .010, 1.090, .110)
    tubo([(1.24, .110, .060), (1.38, .110, .060), (1.45, .0, .050), (1.44, -.36, .050), (1.30, -.50, .050), (1.05, -.50, .050)], .030, liscio((.06, .06, .065), .5, .4, .03))
    sul_muro("elettronica · casa", JOSEFINO, -.240, -.440, 2.10, .200, pittura("notte", .05), peso=700)


@insegna("tricase_milanda")
def f():
    """Abbigliamento: la bustina coi bottoni di scorta. Si conserva tutta la vita, e quando serve non si trova."""
    strada((3.2, 1.5))
    pl = liscio(tinta("#cfe0e2"), .05, 1., 0)
    z = pannello(rett(2.90, 1.36, .05), pl, .040, .012, smusso=.016)
    sagomato([rett(2.90, .060, .01)], .020, liscio(col("carminio"), .2, .8, .02), z - .004, .008, 0, .560)
    sagomato([rett(2.90, .030, .01)], .020, liscio(col("bianco"), .2, .8, .02), z - .004, .008, 0, .500)
    zt = pannello(rett(2.00, .600, .02), liscio(col("crema"), .6, .3, .03), .006, z, y=.120, smusso=.002)
    piatta("Milanda", PLAYFAIR, 0, .190, zt, 1.60, .290, pittura("bordeaux", .03), peso=900)
    piatta("moda donna · uomo", JOSEFINO, 0, -.075, zt, 1.50, .130, pittura("petrolio", .03), peso=700)
    nr = liscio((.02, .02, .02), .8, 0, 0)
    for x, y, q, c in ((-.98, -.420, .165, "petrolio"), (-.52, -.450, .140, "bordeaux"), (-.10, -.410, .170, "giallo"), (.40, -.450, .135, "panna"), (.82, -.420, .160, "viola"), (1.22, -.440, .140, "carminio")):
        zb = pannello([(x + a, y + b) for a, b in cerchio(q, 50)], liscio(col(c), .1, .9, .02), .034, z + .001, smusso=.014)
        sagomato([cerchio(q * .78, 50), cerchio(q * .72, 50)[::-1]], .003, liscio(tuple(v * .7 for v in col(c)), .2, .8, .02), zb - .001, .0006, x, y)
        for dx, dy in ((-.2, -.2), (.2, -.2), (-.2, .2), (.2, .2)):
            sagomato([cerchio(q * .11, 16)], .002, nr, zb, .0004, x + dx * q, y + dy * q)


@insegna("tricase_karin_tour")
def f():
    """Viaggi: l'aeroplanino di carta, che il bagaglio a mano non lo fa pagare. Il ritardo c'è pure qua."""
    strada((3.2, 1.6))
    bi = [liscio(tinta(c), .7, .2, .02) for c in ("#fbf7ec", "#ddd6c6", "#c9c1af")]
    sagomato([verso_su([(1.44, .66), (-.10, .28), (.34, .06)])], .016, bi[0], .060, .003)
    sagomato([verso_su([(1.44, .66), (.34, .06), (.44, -.30)])], .018, bi[2], .040, .003)
    sagomato([verso_su([(1.44, .66), (.44, -.30), (.62, -.04)])], .018, bi[1], .050, .003)
    sagomato([verso_su([(1.44, .66), (.60, -.02), (1.16, -.22)])], .016, bi[0], .064, .003)
    c = curva([(.10, .06), (-.30, -.04), (-.66, .16), (-.70, .48), (-.44, .62), (-.24, .44), (-.44, .16), (-.90, .06), (-1.44, .20)], False, 14)
    for k in range(0, len(c) - 1, 3):
        if k + 1 < len(c):
            (a0, b0), (a1, b1) = c[k], c[min(len(c) - 1, k + 2)]
            sagomato([spostata(rett(max(.03, math.dist((a0, b0), (a1, b1))), .024, .008), (a0 + a1) / 2, (b0 + b1) / 2, math.degrees(math.atan2(b1 - b0, a1 - a0)))], .010, liscio(col("carminio"), .4, .5, .03), .012, .002)
    scritta("Karin", LOBSTER, -.680, -.290, .012, 1.20, .420, liscio(col("petrolio"), .2, .7, .04), d=.040, smusso=.007)
    scritta("TOUR", ALFA, .700, -.480, .012, 1.10, .260, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.007)
    sul_muro("viaggi · vacanze", JOSEFINO, -.560, -.640, 1.50, .140, pittura("bordeaux", .05), peso=700)


@insegna("tricase_nicorardi_daniele")
def f():
    """Ferramenta: il tassello con la sua vite. Il buco nel muro è sempre un po' più grande."""
    strada((3.2, 1.3))
    gr = liscio(tinta("#c9cdd0"), .4, .5, .05)
    su = [(.90, .36), (.60, .36), (.52, .30), (.46, .36), (.06, .36), (-.02, .30), (-.08, .36), (-.48, .36), (-.56, .30), (-.62, .36), (-1.04, .36), (-1.40, .22), (-1.46, .10)]
    a = su + [(x, -y) for x, y in su[::-1]]
    z = pannello(verso_su(a), gr, .140, .012, smusso=.030)
    sagomato([rett(.110, .880, .03)], .160, gr, .010, .024, .910, 0)
    sagomato([rett(.420, .030, .01)], .003, liscio((.05, .05, .05), .8, 0, 0), z - .002, .0006, -1.250, 0)
    vi = metallo("ottone", .15, .15, .25)
    tubo([(.94, 0, .080), (1.24, 0, .080)], .070, vi, morbido=False)
    for k in range(4):
        sagomato([spostata(rett(.026, .230, .010), 1.02 + .064 * k, 0, 12)], .140, vi, .020, .010)
    sagomato([verso_su([(1.24, -.10), (1.42, -.30), (1.47, -.28), (1.47, .28), (1.42, .30), (1.24, .10)])], .130, vi, .016, .020)
    zt = pannello(rett(1.86, .500, .03), liscio(col("carminio"), .25, .6, .04), .012, z, x=-.130, smusso=.003)
    piatta("NICORARDI", ALFA, -.130, .100, zt, 1.60, .210, pittura("crema", .03))
    piatta("Daniele", LOBSTER, -.130, -.120, zt, .90, .190, pittura("giallo", .03))
    sul_muro("ferramenta · casalinghi", JOSEFINO, -.100, -.530, 2.30, .165, pittura("bordeaux", .05), peso=700)


@insegna("tricase_gusti")
def f():
    """Ristorante: il vassoio a scomparti della mensa, un gusto per casella. L'amaro lo offre la casa."""
    strada((3.2, 1.3))
    al = metallo("alluminio", .2, .2, .4)
    z = pannello(rett(2.94, 1.16, .16), al, .050, .012, smusso=.022)
    for k, (t, c, n) in enumerate(zip("GUSTI", ("fucsia", "limone", "azzurro", "bosco", "carminio"), ("dolce", "aspro", "salato", "amaro", "piccante"))):
        x = -1.120 + .560 * k
        zc = pannello(rett(.500, .640, .09), liscio(col(c), .12, .9, .03), .008, z - .001, x=x, y=.160, smusso=.003)
        piatta(t, CHANGO, x, .225, zc, .40, .340, pittura("bordeaux" if c == "limone" else "crema", .02))
        piatta(n, JOSEFINO, x, -.075, zc, .40, .100, pittura("bordeaux" if c == "limone" else "crema", .02), peso=700)
    zc = pannello(rett(2.740, .260, .08), liscio(col("crema"), .2, .7, .03), .008, z - .001, y=-.370, smusso=.003)
    piatta("cucina salentina", JOSEFINO, 0, -.370, zc, 1.90, .175, pittura("bordeaux", .03), peso=700)


@insegna("tricase_glam_accessolies")
def f():
    """Regali: il pompon da appendere alla borsa. Pesa più lui di tutto quello che c'è dentro."""
    strada((3.2, 1.6))
    r = random.Random(19)
    pe = [liscio(tinta(c), .8, .2, .02) for c in ("#e0559a", "#c93c82", "#f07db4")]
    cx, cy = -.900, -.160
    k = 0
    for giro in range(7):
        q = .46 - .066 * giro
        n = 34 - 4 * giro
        for j in range(n):
            t = 2 * math.pi * (j + r.random() * .6) / n
            k += 1
            sagomato([goccia(cx + q * .45 * math.cos(t), cy + q * .45 * math.sin(t), q * .62 + r.uniform(0, .07), .070, math.degrees(t) + r.uniform(-14, 14))], .020, pe[k % 3], .012 + .018 * giro + .0008 * (j % 9), .007)
    borchia(cx, cy, .120, .070, pe[1])
    ot = metallo("oro", .1, .05, .1)
    catena((cx, cy + .44, .070), (cx, .480, .070), ot, .070, .010)
    sagomato([cerchio(.190, 60), cerchio(.155, 60)[::-1]], .030, ot, .050, .012, cx, .560)
    sagomato([rett(.130, .070, .02)], .050, ot, .040, .016, cx, cy + .43)
    scritta("Glam", PLAYBALL, .580, .270, .012, 1.50, .560, liscio(tinta("#c93c82"), .12, .9, .02), d=.040, grasso=.010, smusso=.006)
    sul_muro("ACCESSORIES", JOSEFINO, .580, -.230, 1.60, .190, pittura("notte", .05), peso=700)
    sul_muro("idee regalo", JOSEFINO, .580, -.540, 1.20, .160, pittura("bordeaux", .05), peso=700)


@insegna("tricase_bodanic_cafe")
def f():
    """Caffè: il giardino in bottiglia, coricata e col tappo. Si annaffia una volta l'anno, col caffè lungo."""
    strada((3.2, 1.5))
    ve = liscio(tinta("#cfe6dd"), .04, 1., 0)
    a = verso_su(raccorda([(-1.44, .58), (.60, .58), (.92, .24), (1.24, .22), (1.24, -.22), (.92, -.24), (.60, -.58), (-1.44, -.58), (-1.44, .58)], .16)[:-1])
    z = pannello(a, ve, .120, .012, smusso=.050)
    sagomato([rett(.230, .400, .04)], .130, vero("coated_pine_02", .3, tinge=(.72, .52, .34), forza=.6, luce=1.2), .012, .036, 1.350, 0)
    te = granuloso((.20, .12, .07), (.10, .06, .03), 20, .006, .95)
    sagomato([verso_su(curva([(-1.26, -.49), (-1.30, -.30), (-.80, -.24), (-.20, -.31), (.30, -.25), (.54, -.32), (.46, -.49)], True, 7))], .006, te, z - .001, .002)
    fo = [liscio(tinta(c), .4, .5, .02) for c in ("#3c8a3f", "#5fab4e", "#2a6b3a", "#8cc26a")]
    r = random.Random(27)
    k = 0
    for x, n, l, w, da, b in ((-1.06, 9, .46, .100, 52, 76), (.36, 8, .42, .110, 46, 90), (-.72, 7, .22, .090, 30, 120), (.06, 7, .20, .090, 30, 120), (-.34, 5, .18, .070, 50, 80)):
        for j in range(n):
            k += 1
            sagomato([goccia(x, -.300, l * r.uniform(.8, 1.05), w, da + b * j / (n - 1))], .004, fo[k % 4], z + .004 + .0005 * (k % 9), .001)
    zt = pannello(rett(1.30, .480, .04), liscio(col("crema"), .5, .4, .03), .006, z + .010, x=-.330, y=.240, smusso=.002)
    piatta("Botanic Cafè", LOBSTER, -.330, .320, zt, 1.16, .240, pittura("bosco", .03))
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, -.330, .105, zt, 1.16, .084, pittura("bordeaux", .03), peso=700)


@insegna("tricase_il_confeddo")
def f():
    """Regali: un confetto solo, ma morso, con la mandorla che si vede. Il dentista è qui di fronte."""
    strada((3.2, 1.5))
    zu = liscio(tinta("#f6b9c8"), .12, .9, .02)
    a = [(1.44 * math.cos(t), .66 * math.sin(t) * (1 - .10 * math.cos(t))) for t in [2 * math.pi * k / 120 for k in range(120)]]
    def taglio(s, d):
        b = [(x * s, y * s) for x, y in a]
        su = [(x, y) for x, y in b if x < .84 + d and y >= 0]
        giu = [(x, y) for x, y in b if x < .84 + d and y < 0]
        su.sort(key=lambda p: p[0]); giu.sort(key=lambda p: -p[0])
        y1, y2 = su[-1][1], giu[0][1]
        m = [(.84 + d - .070 * abs(math.sin(3 * math.pi * k / 24)), y1 + (y2 - y1) * k / 24) for k in range(1, 24)]
        return verso_su(su + m + giu)
    sagomato([taglio(.90, .300)], .070, liscio(col("bianco"), .6, .3, .02), .012, .012)
    sagomato([ovale(.360, .230, 50)], .076, liscio(tinta("#b9733a"), .5, .4, .05), .012, .012, .800, 0)
    sagomato([ovale(.310, .180, 50)], .084, liscio(tinta("#f3e2bd"), .5, .4, .03), .012, .012, .800, 0)
    z = pannello(taglio(1., 0), zu, .140, .012, smusso=.055)
    piatta("Il Confetto", PLAYBALL, -.330, .100, z, 1.66, .370, pittura("bordeaux", .02), grasso=.010)
    piatta("idee regalo", JOSEFINO, -.330, -.240, z, 1.10, .150, pittura("petrolio", .02), peso=700)
    for x, y, q in ((1.30, -.50, .030), (1.40, -.60, .020), (1.22, -.62, .024)):
        sagomato([poligono(5, q, 20)], .020, zu, .012, .006, x, y)


@insegna("tricase_vecchio_seams")
def f():
    """Abbigliamento: due pezze rammendate a punti grossi, con l'ago ancora lì. Chi finisce il lavoro ha lo sconto."""
    strada((3.2, 1.5))
    s1, s2 = stoffa("petrolio", .08, .05), stoffa("mattone", .08, .05)
    sagomato([rotta(1.60, 1.34, .014, .07, 3)], .030, s1, .012, .008, -.680, 0)
    z = pannello([(x + .640, y) for x, y in rotta(1.64, 1.34, .014, .07, 5)], s2, .030, .020, smusso=.008)
    fi = corda_((.95, .90, .74))
    for k in range(8):
        y = .580 - .143 * k
        tubo([(-.300, y + .020, .030), (-.170, y, z + .018), (-.020, y - .030, z - .002)], .015, fi)
    piatta("VECCHIE", RYE, -.850, .130, .0425, 1.00, .250, pittura("crema", .06))
    piatta("CUCITURE", RYE, .720, .130, z, 1.26, .250, pittura("crema", .06))
    piatta("moda donna", JOSEFINO, -.850, -.240, .0425, 1.00, .150, pittura("giallo", .05), peso=700)
    piatta("uomo", JOSEFINO, .720, -.240, z, .60, .150, pittura("giallo", .05), peso=700)
    al = metallo("alluminio", .08)
    tubo([(-.160, -.565, z + .016), (.20, -.48, z + .050), (.46, -.52, z + .030)], .012, fi)
    tubo([(.46, -.52, z + .026), (1.30, -.44, z + .026)], .015, al, morbido=False)
    tubo([(1.30, -.44, z + .026), (1.42, -.428, z + .026)], .007, al, morbido=False)


@insegna("tricase_l_albero_delle_caramerre")
def f():
    """Regali: l'albero che fa le caramelle. Si pota a Natale e a ottobre."""
    strada((3.2, 1.6))
    le = liscio(tinta("#7a4b28"), .7, .2, .05)
    sagomato([verso_su(curva([(-.13, .0), (.13, .0), (.14, -.48), (.30, -.72), (-.30, -.72), (-.14, -.48)], True, 6))], .060, le, .010, .024)
    ve = [liscio(tinta(c), .5, .4, .03) for c in ("#3f8a45", "#57a052")]
    for k, (x, y, a, b) in enumerate(((-1.00, .10, .46, .34), (1.00, .10, .46, .34), (-.60, .36, .50, .36), (.60, .36, .50, .36), (0, .40, .60, .36), (-.50, -.06, .60, .30), (.50, -.06, .60, .30))):
        sagomato([ovale(a, b, 60)], .060 + .004 * k, ve[k % 2], .012, .026, x, y)
    z = pannello(ovale(1.16, .360, 90), ve[1], .040, .066, y=.130, smusso=.016)
    piatta("L'Albero", LILITA, 0, .300, z, 1.20, .230, pittura("crema", .03))
    piatta("delle Caramelle", LILITA, 0, .050, z, 1.84, .220, pittura("giallo", .03))
    for k, (x, y, g, c) in enumerate(((-1.28, .22, 30, "carminio"), (-.98, .44, -20, "giallo"), (-.52, .66, 15, "fucsia"), (.06, .70, -10, "azzurro"), (.60, .64, 25, "arancio"), (1.06, .40, -30, "viola"), (1.30, .12, 20, "carminio"), (-1.20, -.14, -25, "azzurro"), (-.62, -.30, 20, "arancio"), (.66, -.30, -20, "fucsia"), (1.16, -.18, 35, "giallo"))):
        m = liscio(col(c), .08, .9, .02)
        for s in (-1, 1):
            sagomato([spostata([(s * .060, 0), (s * .150, .060), (s * .130, 0), (s * .150, -.060)], x, y, g)], .012, m, .124, .003)
        sagomato([ovale(.076, .060, 30)], .060, m, .112, .026, x, y, g)
    zt = pannello(rett(1.50, .190, .04), liscio(col("bordeaux"), .3, .6, .04), .020, .080, y=-.545, smusso=.005)
    piatta("idee regalo", JOSEFINO, 0, -.545, zt, 1.10, .140, pittura("crema", .03), peso=700)


@insegna("tricase_bis")
def f():
    """Tabacchi: tre tessere sul leggio, e il punteggio è triplo. Si chiede sempre il bis."""
    strada((3.2, 1.05))
    le = vero("oak_veneer_01", .5, forza=.4, luce=1.45)
    for k, (t, n, g) in enumerate((("B", "5", -2), ("I", "1", 1), ("S", "2", 3))):
        x = -.800 + .800 * k
        z = pannello(spostata(rett(.700, .680, .06), x, .120, g), le, .060, .040, smusso=.018)
        piatta(t, ALFA, x - .020, .130, z, .46, .440, pittura("bordeaux", .03), gradi=g)
        piatta(n, OSWALD, x + .260, -.120, z, None, .110, pittura("bordeaux", .03), gradi=g, peso=700)
    z = pannello(rett(2.90, .250, .03), vero("dark_wood", .6, luce=1.5), .130, .012, y=-.360, smusso=.024)
    piatta("sali e tabacchi", JOSEFINO, 0, -.360, z, 1.80, .165, pittura("crema", .03), peso=700)


costruisci_tutte()
