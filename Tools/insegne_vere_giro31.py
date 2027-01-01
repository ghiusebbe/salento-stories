"""Le insegne di Santa Maria al Bagno, prima parte (trentunesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("santamaria_larillo")
def f():
    """Ristorante: la fisarmonica tutta aperta, che "larillò" è un ritornello."""
    strada((3.2, 1.45))
    le = vero("lacquered_cherry_wood", .8, tinge=(.52, .09, .06), forza=.5, luce=1.3, lucido=.6)
    for k in range(23):
        x = -.880 + .080 * k
        pannello(rett(.074, 1.06 + .05 * (k % 2), .010), pittura("petrolio" if k % 2 else "crema", .06, lucido=.3), .050 + .014 * (k % 2), .010, x=x, smusso=.012)
    for s in (-1, 1):
        z = pannello(rett(.480, 1.28, .07), le, .110, .010, x=s * 1.190, smusso=.022)
        if s < 0:
            for j in range(8):
                y = -.490 + .140 * j
                pannello(rett(.250, .130, .014), plastica("bianco", .15, .8), .016, z, x=-1.290, y=y, smusso=.005)
                if j not in (2, 6, 7):
                    pannello(rett(.150, .066, .010), plastica("nero", .15, .8), .018, z + .016, x=-1.240, y=y + .070, smusso=.006)
        else:
            for j in range(6):
                for i in range(3):
                    sagomato([poligono(20, .032)], .016, plastica("bianco", .15, .8), z, .006, 1.080 + .100 * i, -.440 + .176 * j)
    zp = pannello(rett(1.72, .640, .05), pittura("crema", .12), .020, .078, filo=pittura("carminio", .04), dentro=.030, spesso=.012, smusso=.005)
    piatta("Larillò", LOBSTER, 0, .070, zp, None, .290, pittura("carminio", .05))
    piatta("cucina di casa", LOBSTER, 0, -.190, zp, 1.00, .120, pittura("petrolio", .03))


@insegna("santamaria_santa_feliciona")
def f():
    """Ristorante: le candele accese alla santa, e quella in mezzo ride."""
    strada((3.2, 1.7), alone=.10)
    for k, h in enumerate((.42, .54, .46, .62, .74, .60, .48, .56, .40)):
        x = -1.200 + .300 * k
        ce = pittura("crema" if k != 4 else "giallo", .05, lucido=.5)
        zc = pannello(rett(.190, h, .030), ce, .070, .012, x=x, y=-.200 + h / 2, smusso=.026)
        for j, l in enumerate((.10, .17, .08)):
            pannello(rett(.040, l, .019), ce, .014, zc - .003, x=x - .055 + .055 * j, y=-.215 + h - l / 2, smusso=.006)
        tubo([(x, -.20 + h, .045), (x, -.155 + h, .045)], .006, pittura("nero", 0))
        LUCI.append(sagomato([spostata(goccia(0, 0, .150, .072, 90), x, -.165 + h)], .020, acceso((1., .66, .18), .95), .036, .006))
        if k == 4:
            for s in (-1, 1):
                sagomato([poligono(16, .013)], .003, pittura("nero", 0), zc, .0005, x + s * .035, .310)
            sagomato([gi(riga(curva([(x - .050, .255), (x, .215), (x + .050, .255)], False, 6), .014))], .003, pittura("carminio", 0), zc, .0004)
    z = pannello(rett(2.86, .600, .04), pittura("bordeaux", .15, legno=True), .060, .030, y=-.480, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Santa Feliciona", BERK, 0, -.405, z, 2.20, .250, pittura("crema", .05))
    piatta("antipasti · primi · dolci", BERK, 0, -.650, z, 1.60, .110, pittura("giallo", .03))


@insegna("santamaria_pinsa_cri")
def f():
    """Ristorante: la pinsa intera, lunga come la porta, e il nome scritto in mezzo al condimento."""
    strada((3.2, 1.35))
    a = gi(curva([(-1.43, .020), (-1.28, .380), (-.80, .550), (-.20, .500), (.40, .570), (1.06, .480), (1.42, .160), (1.38, -.260), (.94, -.530), (.30, -.500), (-.40, -.560), (-1.10, -.440)]))
    pannello(a, granuloso((.84, .58, .28), (.62, .35, .12), 7, .006, .8), .080, .012, smusso=.036)
    b = largo_(a, -.110)
    z = pannello(b, granuloso((.94, .88, .74), (.90, .78, .56), 9, .003, .5), .010, .086, smusso=.004)
    r = random.Random(4)
    fatte = []
    for _ in range(900):
        x, y = r.uniform(-1.24, 1.24), r.uniform(-.42, .42)
        if not O.nel_pieno(x, y, [largo_(b, -.085)]) or (abs(x) < .98 and -.345 < y < .300) or any((x - u) ** 2 + (y - v) ** 2 < .026 for u, v in fatte):
            continue
        fatte.append((x, y))
        if len(fatte) % 3:
            pannello(poligono(22, .068), pittura("rosso", .04, lucido=.8), .028, z - .001, x=x, y=y, smusso=.012)
            sagomato([poligono(18, .044)], .0012, pittura((.86, .26, .16), .02, lucido=.8), z + .027, .0003, x, y)
        else:
            pannello(spostata(ovale(.090, .042, 24, .9), 0, 0, r.uniform(0, 180)), pittura("verde", .05, lucido=.4), .012, z - .001, x=x, y=y, smusso=.005)
    piatta("Pinsa Cri", PAYTONE, 0, .085, z, 1.72, .290, pittura("carminio", .05))
    piatta("cucina salentina", PAYTONE, 0, -.170, z, 1.10, .115, pittura("bosco", .03))


@insegna("santamaria_not_only_vino")
def f():
    """Caffè: il calice che sopra è una tazzina, col manico. Non solo vino, appunto."""
    strada((3.2, 1.6))
    bi = liscio((.90, .90, .88), .08, 1., .03)
    x = -.960
    sagomato([spostata(ovale(.150, .170, 40), x + .330, .330), spostata(ovale(.090, .110, 40), x + .330, .330)[::-1]], .040, bi, .030, .014)
    pannello(gi(curva([(x - .380, .600), (x - .370, .300), (x - .240, .060), (x, -.020), (x + .240, .060), (x + .370, .300), (x + .380, .600), (x, .620)])), bi, .080, .016, smusso=.036)
    sagomato([ovale(.350, .060, 50)], .006, liscio((.17, .065, .025), .15, .9, 0), .0955, .002, x, .575)
    pannello(gi([(x - .034, .02), (x + .034, .02), (x + .034, -.500), (x - .034, -.500)]), bi, .046, .020, smusso=.016)
    pannello(gi(curva([(x - .300, -.620), (x - .260, -.560), (x, -.470), (x + .260, -.560), (x + .300, -.620), (x, -.650)])), bi, .050, .018, smusso=.018)
    z = pannello(rett(1.90, .900, .05), pittura("bordeaux", .15, lucido=.4), .034, .010, x=.480, y=-.080, filo=pittura("rosa", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Not Only", YESEVA, .560, .170, z, 1.30, .230, pittura("crema", .05))
    piatta("Vino", YESEVA, .560, -.130, z, None, .230, pittura("rosa", .05))
    piatta("caffè · cornetti · pasticciotti", YESEVA, .560, -.375, z, 1.46, .088, pittura("crema", .02))


@insegna("santamaria_desidelia")
def f():
    """Gelateria: il soffione. Si esprime un desiderio, si soffia, e di solito è al pistacchio."""
    strada((3.2, 1.6))
    bi, ve = pittura("panna", .04, lucido=.2), pittura("bosco", .08, lucido=.3)
    x0, y0 = -1.020, .290
    tubo([(x0 + .22, -.740, .020), (x0 + .10, -.300, .022), (x0, y0, .026)], .018, ve)
    pannello(spostata(ovale(.260, .070, 30), x0 - .03, -.600, 34), ve, .016, .012, smusso=.006)
    pannello(poligono(30, .070), pittura("ocra", .05), .050, .020, x=x0, y=y0, smusso=.020)
    def seme(x, y, g, q=1.):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        tubo([(x, y, .030), (x + .20 * q * c, y + .20 * q * s, .034)], .0055, bi, morbido=False)
        for d in range(-60, 61, 24):
            u, v = math.cos(math.radians(g + d)), math.sin(math.radians(g + d))
            tubo([(x + .20 * q * c, y + .20 * q * s, .034), (x + .20 * q * c + .095 * q * u, y + .20 * q * s + .095 * q * v, .038)], .005, bi, morbido=False)
    for k in range(14):
        if k not in (0, 1):
            seme(x0 + .07 * math.cos(2 * math.pi * k / 14), y0 + .07 * math.sin(2 * math.pi * k / 14), 360 * k / 14)
    for x, y, g in ((-.480, .560, 12), (.02, .640, 24), (.560, .600, 4), (1.080, .640, 20)):
        seme(x, y, g, .8)
    sul_muro("Desideria", LOBSTER, .400, .180, 1.96, .400, pittura("carminio", .05))
    sul_muro("gelati · spumoni", LOBSTER, .440, -.270, 1.50, .170, pittura("bosco", .04))


@insegna("santamaria_holytay_s")
def f():
    """Bar: la valigia pronta, con gli adesivi dei posti dove si è andati a prendere il caffè."""
    strada((3.2, 1.6))
    cu = pittura("petrolio", .16, lucido=.4)
    sagomato([spostata(rett(.700, .260, .09), 0, .640), spostata(rett(.540, .150, .06), 0, .640)[::-1]], .050, pittura("marrone", .08, lucido=.5), .020, .016)
    z = pannello(rett(2.86, 1.28, .14), cu, .100, .010, y=-.100, smusso=.034)
    ott = metallo("ottone", .2, .14, .2)
    for s in (-1, 1):
        pannello(rett(.130, 1.27, .01), pittura("marrone", .12, lucido=.4), .010, z - .001, x=s * .980, y=-.100, smusso=.004)
        pannello(rett(.170, .120, .016), ott, .018, z + .009, x=s * .980, y=.390, smusso=.006)
    zc = pannello(rett(1.700, .620, .05), pittura("crema", .10), .0024, z, y=-.020, filo=pittura("carminio", .04), dentro=.030, spesso=.011, smusso=.0006)
    piatta("Holiday's", LOBSTER, 0, .050, zc, 1.44, .290, pittura("carminio", .05))
    piatta("caffè · cornetti · pasticciotti", LOBSTER, 0, -.230, zc, 1.40, .100, pittura("petrolio", .02))
    for x, y, c, t, g in ((-1.210, .200, "giallo", "Rio", 14), (1.215, .260, "fucsia", "Lido", -10), (-1.210, -.400, "arancio", "Bar", -12), (1.215, -.380, "menta", "Mare", 12)):
        zz = pannello(poligono(40, .165), pittura(c, .08), .0020, z, x=x, y=y, smusso=.0005)
        sagomato([poligono(40, .150), poligono(40, .138)[::-1]], .0006, pittura("panna", 0), zz, .0001, x, y)
        piatta(t, LILITA, x, y, zz, None if t == "Rio" else .22, .100 if t == "Rio" else .09, pittura("notte", 0), gradi=g)


@insegna("santamaria_le_balconate")
def f():
    """Ristorante: la balaustra di pietra leccese, coi suoi pilastrini panciuti."""
    strada((3.2, 1.7))
    pi = vero("sandstone_cracks", .9, tinge=(.84, .74, .55), forza=.5, luce=1.3)
    pannello(rett(2.90, .130, .02), pi, .120, .010, y=.700, smusso=.024)
    pannello(rett(2.80, .060, .01), pi, .080, .010, y=.610, smusso=.014)
    prof = [(.0, .070), (.030, .075), (.050, .050), (.100, .045), (.240, .100), (.330, .085), (.470, .040), (.520, .050), (.550, .078), (.580, .070)]
    for k in range(9):
        x = -1.000 + .250 * k
        d = [(x + r_, .580 - h) for h, r_ in prof] + [(x - r_, .580 - h) for h, r_ in prof[::-1]]
        pannello(gi(d), pi, .090, .012, smusso=.030)
    for s in (-1, 1):
        pannello(rett(.230, .600, .01), pi, .100, .010, x=s * 1.300, y=.290, smusso=.018)
        sagomato([poligono(4, .080), poligono(4, .058)[::-1]], .010, pi, .109, .003, s * 1.300, .290)
    z = pannello(rett(2.90, .740, .02), pi, .120, .010, y=-.390, smusso=.022)
    piatta("Le Balconate", CINZEL, 0, -.270, z, 2.30, .250, pittura("bordeaux", .05), peso=900)
    piatta("antipasti · primi · dolci", CINZEL, 0, -.550, z, 1.90, .120, pittura("notte", .03), peso=800)


@insegna("santamaria_maialpan")
def f():
    """Bar: il cappello verde con la piuma di chi non vuole crescere, e sotto il codino a ricciolo."""
    strada((3.2, 1.55))
    ve = stoffa("verde")
    pannello(gi(curva([(-1.060, .190), (-.960, .420), (-.560, .600), (-.06, .700), (.420, .560), (.860, .330), (1.180, .170), (.300, .140)])), ve, .070, .012, smusso=.034)
    pannello(gi(curva([(-1.200, .100), (-1.130, .250), (-.500, .270), (.400, .250), (1.43, .140), (1.000, .060), (0, .050), (-.900, .030)])), ve, .060, .060, smusso=.026)
    pannello(spostata(gi(coricato([(-.52, .004), (-.36, .050), (0, .080), (.34, .060), (.54, .006)])), -.680, .480, 148), pittura("carminio", .06), .018, .120, smusso=.008)
    tubo([(-.240, .210, .140), (-.680, .480, .142), (-1.120, .755, .136)], .009, pittura("panna", 0))
    z = pannello(rett(2.50, .720, .24), pittura("rosa", .10, lucido=.5), .050, .010, x=-.160, y=-.380, smusso=.020)
    tubo([(1.06, -.380, .040), (1.18, -.300, .050), (1.27, -.380, .070), (1.18, -.450, .050), (1.13, -.370, .030), (1.25, -.270, .040), (1.40, -.290, .060)], .022, pittura("rosa", .06, lucido=.5))
    piatta("Maialpan", PAYTONE, -.160, -.300, z, 1.80, .270, pittura("bordeaux", .05))
    piatta("cocktail · aperitivi", PAYTONE, -.160, -.580, z, 1.40, .120, pittura("bosco", .03))


@insegna("santamaria_ferie_finite")
def f():
    """Bar: il cartellino da timbrare. Le ferie sono segnate, e sono finite."""
    strada((3.2, 1.55))
    z = pannello(gi([(-1.43, -.690), (1.43, -.690), (1.43, .690), (-1.25, .690), (-1.43, .510)]), pittura("sabbia", .10, lucido=.05), .014, .010, smusso=.002)
    ne = pittura("bordeaux", .0, lucido=0)
    ca = pannello(rett(2.72, .370, .01), pittura("bordeaux", .08, lucido=.1), .0012, z, x=.030, y=.440, smusso=.0003)
    piatta("Ferie Finite", OSWALD, .030, .440, ca, 1.76, .240, pittura("crema", .04), peso=700)
    for j in range(5):
        scatola(2.72, .008, .0008, ne, .030, .200 - .180 * j, z, 0)
    for x in (-1.326, -.560, .410, 1.386):
        scatola(.008, .728, .0011, ne, x, -.160, z, 0)
    for j, (a, b, c) in enumerate((("lunedì", "mare", "7.58"), ("martedì", "mare", "8.01"), ("mercoledì", "mare", "9.40"), ("giovedì", "lavoro", "8.00"))):
        y = .110 - .180 * j
        rosso_ = j == 3
        for x, t in ((-.943, a), (-.075, b), (.898, c)):
            piatta(t, "CourierPrime.ttf", x, y, z + .0012, None, {"mare": .058, "giovedì": .098}.get(t, .078), pittura("rosso" if rosso_ else "notte", 0, lucido=0), peso=700)
    piatta("colazioni · aperitivi", OSWALD, .030, -.610, z, 1.30, .095, ne, peso=700)


@insegna("santamaria_un_attimo")
def f():
    """Caffè: il metronomo, che di attimi ne conta uno alla volta."""
    strada((3.2, 1.65))
    le = vero("lacquered_cherry_wood", .7, tinge=(.50, .20, .08), forza=.6, luce=1.3, lucido=.6)
    x = -.980
    pannello(gi(raccorda([(x, -.740), (x + .420, -.740), (x + .180, .700), (x - .180, .700), (x - .420, -.740), (x, -.740)], .04)), le, .090, .010, smusso=.024)
    z = pannello(gi([(x - .250, -.360), (x + .250, -.360), (x + .110, .560), (x - .110, .560)]), pittura("crema", .08), .006, .099, smusso=.002)
    for k in range(13):
        y = -.300 + .066 * k
        scatola(.050 if k % 3 else .110, .007, .0012, pittura("nero", 0), x, y, z, 0)
    ot = metallo("ottone", .15, .1, .1)
    tubo([(x - .02, -.380, z + .020), (x + .300, .640, z + .020)], .011, ot, morbido=False)
    pannello(spostata(gi([(-.070, -.060), (.070, -.060), (.050, .060), (-.050, .060)]), x + .190, .290, -17), ot, .030, z + .012, smusso=.010)
    pannello(rett(.760, .220, .02), le, .030, .098, x=x, y=-.560, smusso=.012)
    piatta("tac", CAVEAT, x, -.560, .128, None, .110, pittura("crema", .0))
    sul_muro("Un Attimo", PLAYBALL, .470, .160, 1.80, .420, pittura("bordeaux", .05), grasso=.006)
    sul_muro("colazioni", LILITA, .470, -.250, None, .150, pittura("petrolio", .04))
    sul_muro("centrifugati", LILITA, .470, -.490, None, .185, pittura("petrolio", .04))


@insegna("santamaria_oltremonte")
def f():
    """Arredamento: si aprono le ante dell'armadio, e oltre ci sono i monti."""
    strada((3.2, 1.7))
    le = vero("smoked_walnut_veneer", .9, tinge=(.48, .28, .14), forza=.6, luce=1.3, lucido=.4)
    q = rett(1.84, 1.20, .01)
    z = pannello(q, pittura("celeste", .06, lucido=.3), .006, .010, y=.0, smusso=.001)
    def b(p, c, k): ritaglia([gi(p)], q, pittura(c, .06, lucido=.2), z + .0014 * k, .0012, -.004)
    b(spostata(poligono(40, .150), .520, .330), "giallo", 0)
    b([(-1, -.7), (1, -.7), (1, .06), (.74, .25), (.42, -.02), (.10, .36), (-.22, .09), (-.46, .30), (-.80, .00), (-1, .16)], "azzurro", 1)
    b([(.10, .36), (.00, .275), (.06, .22), (.11, .255), (.16, .20), (.20, .241)], "bianco", 2)
    b([(-1, -.7), (1, -.7), (1, -.06), (.50, -.10), (-.10, -.03), (-.60, -.11), (-1, -.02)], "bosco", 3)
    for s in (-1, 1):
        pannello(gi([(s * .930, -.600), (s * 1.430, -.700), (s * 1.430, .700), (s * .930, .600)]), le, .060, .014, smusso=.012)
        pannello(gi([(s * 1.000, -.490), (s * 1.350, -.560), (s * 1.350, .560), (s * 1.000, .490)]), le, .010, .073, smusso=.008)
        sagomato([poligono(20, .034)], .030, metallo("ottone", .15, .1, .1), .082, .010, s * 1.385, 0)
    pannello(rett(1.90, .090, .01), le, .080, .014, y=.640, smusso=.014)
    pannello(rett(1.90, .090, .01), le, .080, .014, y=-.640, smusso=.014)
    piatta("Oltremonte", YESEVA, 0, -.245, z + .006, 1.56, .190, pittura("crema", .04))
    piatta("mobili · arredo", YESEVA, 0, -.470, z + .006, 1.10, .110, pittura("giallo", .02))


@insegna("santamaria_bemgio")
def f():
    """Caffè: sei lettere di legno sul leggio. Vale ventidue punti e un caffè."""
    strada((3.2, 1.35))
    le = vero("oak_veneer_01", .6, tinge=(.88, .70, .44), forza=.4, luce=1.35)
    sc = vero("smoked_walnut_veneer", 1., tinge=(.34, .17, .08), forza=.6, luce=1.2, lucido=.4)
    for k, (t, n) in enumerate(zip("BEMGIO", "514813")):
        x = -1.175 + .470 * k
        dy = (.010, -.006, .014, .0, -.010, .006)[k]
        z = pannello(rett(.446, .700, .05), le, .070, .030, x=x, y=.190 + dy, smusso=.020, gradi=(1, -1.5, .6, 1.4, -.8, .5)[k])
        piatta(t, ALFA, x - .010, .240 + dy, z, None, .270, pittura("notte", .03, lucido=.1))
        piatta(n, OSWALD, x + .150, -.060 + dy, z, None, .078, pittura("notte", .0, lucido=.1), peso=700)
    z = pannello(rett(2.90, .400, .03), sc, .130, .010, y=-.360, smusso=.026)
    piatta("caffè · cornetti · pasticciotti", ALFA, 0, -.360, z, 2.30, .140, pittura("bordeaux", .04))


@insegna("santamaria_acqua_e_vite")
def f():
    """Bar: la vite c'è, di ferro, lunga tre metri. L'acqua gocciola."""
    strada((3.2, 1.45))
    fe = metallo("acciaio", .22, .14, .2)
    pannello(gi(raccorda([(-1.25, .560), (-1.43, .300), (-1.43, -.300), (-1.25, -.560), (-1.120, -.560), (-1.120, .560), (-1.25, .560)], .04)), fe, .120, .010, smusso=.034)
    scatola(.014, .500, .006, pittura("nero", 0), -1.290, 0, .1285, .001)
    a = gi([(-1.14, -.290), (1.04, -.290), (1.43, 0), (1.04, .290), (-1.14, .290)])
    pannello(a, fe, .070, .012, smusso=.030)
    for k in range(13):
        x = -1.000 + .165 * k
        q = .400 if x < .90 else .400 - (x - .90) * .9
        pannello(gi([(x - .060, -q), (x + .010, -q), (x + .090, q), (x + .020, q)]), fe, .036, .060, smusso=.014)
    z = pannello(rett(1.70, .500, .05), pittura("crema", .12, lucido=.3), .020, .100, x=-.080, filo=pittura("petrolio", .04), dentro=.028, spesso=.011, smusso=.005)
    piatta("Acqua e Vite", YESEVA, -.080, .060, z, 1.44, .210, pittura("petrolio", .04))
    piatta("cocktail · aperitivi", YESEVA, -.080, -.145, z, 1.10, .095, pittura("bordeaux", .02))
    ac = liscio((.10, .36, .62), .04, 1., 0)
    for x, y, q in ((-.840, -.500, 1.), (.120, -.540, .8), (.900, -.440, 1.1)):
        pannello(spostata(goccia(0, 0, .170 * q, .100 * q, 90), x, y - .06), ac, .030, .012, smusso=.012)


@insegna("santamaria_mitt_burger")
def f():
    """Paninoteca: mitt è il guanto. Da forno, trapuntato, che i panini scottano."""
    strada((3.2, 1.6))
    st = stoffa("carminio")
    a = gi(curva([(-1.000, -.560), (-.20, -.580), (.60, -.580), (1.20, -.440), (1.43, -.080), (1.24, .260), (.72, .330), (.44, .360), (.40, .560), (.20, .740), (-.06, .680), (-.10, .440), (-.30, .320), (-.66, .300), (-1.000, .290)]))
    z = pannello(a, st, .070, .012, smusso=.032)
    pannello(rett(.420, .980, .05), stoffa("panna"), .084, .010, x=-1.200, y=-.135, smusso=.024)
    O.cuciti(largo_(a, -.060), pittura("panna", 0), z - .004)
    sagomato([rett(.200, .070, .034), rett(.160, .030, .014)[::-1]], .012, st, .060, .004, -1.200, .400)
    for y in (-.50, -.26, -.02, .22):
        scatola(.34, .034, .0012, pittura("carminio", .04, lucido=0), -1.200, y, .0935, 0)
    piatta("Mitt", LILITA, -.380, .090, z + .001, None, .250, pittura("panna", .05))
    piatta("& Burger", LILITA, .520, .090, z + .001, 1.04, .250, pittura("giallo", .05))
    piatta("panini · patatine", LILITA, .140, -.290, z + .001, 1.40, .150, pittura("panna", .03))


@insegna("santamaria_barracudo")
def f():
    """Ristorante: il barracuda, tutto muso e denti."""
    strada((3.2, 1.25))
    bl, ar = pittura("blu", .10, lucido=.6), liscio((.62, .72, .78), .14, 1., .04)
    pannello(gi([(1.060, .040), (1.43, .440), (1.300, 0), (1.43, -.440), (1.060, -.040)]), bl, .036, .010, smusso=.012)
    for x, s in ((.260, 1), (.560, -1), (-.460, -1)):
        pannello(gi([(x - .10, s * .240), (x + .20, s * .500), (x + .22, s * .210)]), bl, .030, .012, smusso=.008)
    a = gi([(-1.43, .080), (-1.06, .210), (-.60, .300), (.10, .310), (.70, .210), (1.16, .080), (1.16, -.080), (.70, -.230), (.10, -.330), (-.60, -.340), (-1.00, -.310), (-1.36, -.210), (-1.380, -.140), (-.860, -.060), (-1.37, .030)])
    a = gi(raccorda(a + a[:1], .02))
    z = pannello(a, ar, .080, .014, smusso=.026)
    ritaglia([gi([(-1.6, .6), (1.6, .6), (1.6, -.02), (.4, -.050), (-.3, -.030), (-.84, .060), (-1.6, .02)])], a, bl, z - .0006, .0020, -.022)
    for k in range(6):
        x = -1.320 + .078 * k
        y = .030 - .090 * k * .078 / .51
        sagomato([gi([(x - .028, y + .010), (x + .028, y + .004), (x, y - .085 + .005 * k)])], .016, pittura("panna", 0, lucido=.6), .060, .003)
        if k < 5:
            sagomato([gi([(x + .010, -.140 + .012 * k), (x + .064, -.132 + .012 * k), (x + .038, -.062 + .006 * k)])], .016, pittura("panna", 0, lucido=.6), .050, .003)
    sagomato([poligono(26, .050)], .004, pittura("giallo", 0, lucido=.6), z + .001, .001, -.940, .140)
    sagomato([poligono(20, .026)], .004, pittura("nero", 0), z + .005, .001, -.945, .140)
    piatta("Barracudo", BANGERS, -.020, .125, z + .0016, 1.20, .220, pittura("panna", .05))
    piatta("cucina di mare", BANGERS, -.020, -.190, z + .0004, 1.00, .130, pittura("carminio", .02))


@insegna("santamaria_susciro")
def f():
    """Ristorante: il nigiri col gambero sopra, coricato sul suo riso."""
    strada((3.2, 1.5))
    ri = granuloso((.94, .93, .88), (.82, .81, .76), 60, .006, .6)
    pannello(gi(curva([(-1.10, -.500), (-1.24, -.240), (-1.08, .040), (-.40, .100), (.40, .100), (1.08, .040), (1.24, -.240), (1.10, -.500), (0, -.540)])), ri, .070, .010, smusso=.036)
    sa = pittura((.90, .36, .20), .05, lucido=.7)
    for s, g in ((1, 24), (-1, -24)):
        pannello(spostata(ovale(.190, .085, 30, .9), 1.250, .200 + s * .110, g), sa, .030, .050, smusso=.012)
    a = gi(curva([(-1.36, .100), (-1.30, .380), (-.80, .560), (0, .600), (.80, .500), (1.16, .300), (1.18, .160), (.70, .060), (0, .020), (-.80, -.020)]))
    z = pannello(a, sa, .060, .050, smusso=.030)
    for k in range(6):
        x = -1.06 + .42 * k
        ritaglia([gi(riga(curva([(x - .05, -.2), (x + .03, .28), (x - .06, .7)], False, 8), .050))], a, pittura("panna", .04, lucido=.6), z - .002, .0016, -.040)
    pannello(rett(.560, 1.200, .01), pittura("nero", .10, lucido=.5), .012, .104, x=0, y=.0, smusso=.004)
    zp = pannello(rett(1.90, .560, .05), pittura("nero", .10, lucido=.5), .016, .118, y=-.060, filo=pittura("carminio", .04), dentro=.028, spesso=.011, smusso=.005)
    piatta("Suscirò", SHRIK, 0, .030, zp, 1.44, .260, pittura("panna", .05))
    piatta("sushi · cucina giapponese", SHRIK, 0, -.220, zp, 1.50, .105, pittura("arancio", .02))


@insegna("santamaria_mercato_scoperto")
def f():
    """Alimentari: la campana di vetro alzata, e sotto i formaggi, scoperti."""
    strada((3.2, 1.75))
    ve = liscio((.62, .80, .82), .05, 1., 0)
    c = gi(curva([(-.620, .330), (-.60, .560), (-.36, .740), (0, .780), (.36, .740), (.60, .560), (.620, .330), (0, .310)]))
    zc = pannello(spostata(c, .120, 0), ve, .050, .012, smusso=.026)
    pannello(poligono(24, .050), plastica("nero", .2, .8), .060, .012, x=.120, y=.815, smusso=.022)
    ritaglia([gi(riga(curva([(-.34, .46), (-.28, .60), (-.12, .69)], False, 8), .040))], spostata(c, .120, 0), pittura("bianco", 0, lucido=.9), zc + .0002, .0010)
    gr = granuloso((.94, .74, .32), (.88, .64, .22), 16, .002, .5)
    pannello(gi([(-.80, -.110), (-.18, -.110), (-.18, .210), (-.74, .020)]), gr, .070, .030, smusso=.018)
    for x, y, q in ((-.36, .050, .044), (-.52, -.030, .030), (-.28, -.060, .026)):
        sagomato([poligono(24, q)], .0016, pittura((.66, .42, .10), 0), .0995, .0003, x, y)
    pannello(gi(curva([(-.06, -.110), (-.10, .030), (0, .150), (.20, .170), (.36, .060), (.34, -.110), (.14, -.120)])), liscio((.94, .92, .86), .3, .5, .05), .070, .030, smusso=.032)
    pannello(rett(.420, .190, .05), granuloso((.66, .16, .12), (.84, .60, .54), 30, .002, .5), .070, .030, x=.650, y=-.020, smusso=.026)
    z = pannello(rett(2.88, .640, .05), vero("oak_veneer_01", 1., tinge=(.76, .52, .28), luce=1.25), .060, .020, y=-.440, smusso=.016)
    piatta("Mercato Scoperto", LOBSTER, 0, -.350, z, 2.30, .260, pittura("bordeaux", .05))
    piatta("salumi · formaggi · pane", LOBSTER, 0, -.620, z, 1.64, .120, pittura("bosco", .03))


@insegna("santamaria_madam")
def f():
    """Ristorante: la cappelliera a righe della signora, col fiocco."""
    strada((3.2, 1.5))
    q = gi(raccorda([(0, -.660), (1.30, -.660), (1.30, .250), (-1.30, .250), (-1.30, -.660), (0, -.660)], .06))
    z = pannello(q, pittura("panna", .08, lucido=.3), .070, .010, smusso=.020)
    for k in range(-6, 7):
        if k % 2:
            ritaglia([spostata(rett(.200, 2), k * .200, 0)], q, pittura("rosa", .06, lucido=.3), z, .0010, -.022)
    pannello(rett(2.80, .260, .05), pittura("bordeaux", .08, lucido=.5), .096, .010, y=.300, smusso=.024)
    fi = stoffa("fucsia")
    for s in (-1, 1):
        pannello(gi(curva([(s * .02, .300), (s * .20, .520), (s * .52, .690), (s * .66, .520), (s * .60, .330), (s * .30, .290)])), fi, .040, .100, smusso=.018)
    pannello(rett(.170, .190, .05), fi, .050, .114, y=.345, smusso=.018)
    zp = pannello(rett(1.94, .620, .30), pittura("panna", .08), .010, z + .001, y=-.215, filo=pittura("bordeaux", .04), dentro=.028, spesso=.011, smusso=.003)
    piatta("Madam", LIMELIGHT, 0, -.130, zp, 1.24, .250, pittura("bordeaux", .05))
    piatta("ciceri e tria · orecchiette", LIMELIGHT, 0, -.385, zp, 1.46, .105, pittura("notte", .02))


@insegna("santamaria_camera_con_caffe")
def f():
    """Caffè: il cartellino da appendere alla maniglia. Non disturbare, prima il caffè."""
    strada((3.2, 1.35))
    a = gi(raccorda([(0, -.560), (1.43, -.560), (1.43, .560), (-1.43, .560), (-1.43, -.560), (0, -.560)], .10))
    bu = spostata(poligono(50, .300), -.960, 0)
    sagomato([a, bu[::-1]], .024, pittura("petrolio", .08, lucido=.5), .010, .006)
    sagomato([largo_(a, -.045), largo_(a, -.057)[::-1]], .0010, pittura("crema", 0), .034, .0002)
    sagomato([spostata(poligono(50, .345), -.960, 0), spostata(poligono(50, .333), -.960, 0)[::-1]], .0010, pittura("crema", 0), .034, .0002)
    tornito([(0, .090), (.030, .088), (.060, .070), (.080, .030), (.085, 0)], metallo("ottone", .15, .1, .1), -.960, 0, .006, "Z")
    z = .034
    piatta("non disturbare", CAVEAT, .400, .400, z, 1.00, .110, pittura("menta", 0))
    piatta("Camera", YESEVA, .400, .170, z, 1.10, .220, pittura("crema", .05))
    piatta("con Caffè", YESEVA, .400, -.110, z, 1.30, .220, pittura("crema", .05))
    piatta("caffè · cornetti · pasticciotti", YESEVA, .400, -.375, z, 1.60, .098, pittura("giallo", .02))


@insegna("santamaria_calura")
def f():
    """Ristorante: il ventilatore sempre acceso, che ad agosto è il più pagato del locale."""
    strada((3.2, 1.65))
    x0, y0 = -.820, .050
    fe = metallo("acciaio", .2, .12, .1)
    pannello(gi(curva([(x0 - .36, -.760), (x0 - .30, -.680), (x0, -.620), (x0 + .30, -.680), (x0 + .36, -.760), (x0, -.775)])), pittura("petrolio", .10, lucido=.5), .080, .010, smusso=.026)
    pannello(rett(.110, .160, .02), pittura("petrolio", .10, lucido=.5), .050, .008, x=x0, y=-.620, smusso=.016)
    pala = gi(curva([(.06, -.03), (.20, -.20), (.44, -.26), (.55, -.08), (.44, .10), (.22, .09), (.07, .05)]))
    for k in range(4):
        pannello(spostata(pala, x0, y0, 90 * k + 20), liscio(col("petrolio"), .15, .9, .03), .016, .024, smusso=.006)
    for q in (.640, .450, .260):
        tubo([(x0 + q * math.cos(2 * math.pi * k / 60), y0 + q * math.sin(2 * math.pi * k / 60), .060) for k in range(60)], .014 if q > .6 else .007, fe, chiuso=True)
    for k in range(20):
        g = 2 * math.pi * k / 20
        tubo([(x0 + .09 * math.cos(g), y0 + .09 * math.sin(g), .068), (x0 + .64 * math.cos(g), y0 + .64 * math.sin(g), .060)], .006, fe, morbido=False)
    zc = pannello(poligono(40, .110), pittura("giallo", .06, lucido=.5), .024, .066, x=x0, y=y0, smusso=.010)
    sul_muro("Calura", LOBSTER, .680, .200, 1.36, .430, pittura("carminio", .05))
    for k, y in enumerate((-.150, -.290)):
        tubo([(.00 + .10 * k, y, .020), (.30, y + .04, .020), (.66, y - .03, .020), (1.00, y + .04, .020), (1.36 - .1 * k, y, .020)], .015, pittura("petrolio", .04))
    sul_muro("antipasti · primi · dolci", LOBSTER, .680, -.520, 1.40, .140, pittura("bordeaux", .04))


@insegna("santamaria_lo_sfizietto")
def f():
    """Market: il lecca-lecca a girella, lo sfizio più piccolo che c'è, fatto grande."""
    strada((3.2, 1.55))
    x0 = -.760
    pannello(rett(2.24, .760, .38), pittura("blu", .14, lucido=.4), .034, .010, x=.310, y=-.0, filo=pittura("panna", .04), dentro=.034, spesso=.012, smusso=.008)
    tubo([(x0 - .36, -.52, .030), (x0 - .66, -.735, .030)], .026, pittura("panna", .02), morbido=False)
    z = pannello(poligono(100, .660), liscio(col("panna"), .08, 1., .02), .070, .020, x=x0, smusso=.030)
    for k in range(6):
        p, q = [], []
        for j in range(25):
            r_ = .030 + .600 * j / 24
            g = 2 * math.pi * k / 6 + 1.9 * j / 24
            p.append((x0 + r_ * math.cos(g), r_ * math.sin(g)))
            q.append((x0 + r_ * math.cos(g + math.pi / 6), r_ * math.sin(g + math.pi / 6)))
        sagomato([gi(p + q[::-1])], .0016, liscio(col(("carminio", "arancio")[k % 2]), .08, 1., 0), z, .0004)
    piatta("Lo", LOBSTER, .200, .190, .044, None, .190, pittura("giallo", .04))
    piatta("Sfizietto", LOBSTER, .640, -.030, .044, 1.24, .270, pittura("panna", .05))
    piatta("alimentari · casa", LOBSTER, .600, -.265, .044, .96, .110, pittura("giallo", .02))


costruisci_tutte()
