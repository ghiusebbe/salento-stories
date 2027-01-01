"""Le insegne di Ugento, seconda parte (trentaseiesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("ugento_in_punta_di_tacchi")
def f():
    """Calzature: la décolleté rossa, larga quanto la vetrina, e il nome sotto l'arco del piede."""
    strada((3.2, 1.75))
    ro = liscio(col("carminio"), .10, .95, .03)
    pannello(gi([(-1.360, .360), (-1.060, .300), (-1.200, -.800), (-1.260, -.800)]), ro, .050, .010, smusso=.020)
    a = gi(curva([(-1.330, .740), (-1.400, .480), (-1.330, .240), (-1.060, .170), (-.700, .060), (-.200, -.330), (.260, -.620), (.700, -.720), (1.200, -.740), (1.420, -.690), (1.320, -.560), (.960, -.430), (.600, -.260), (.300, -.060), (.100, .100), (-.300, .200), (-.740, .330), (-1.100, .560)]))
    z = pannello(a, ro, .090, .014, smusso=.038)
    tubo([(-1.320, .235, .060), (-1.050, .140, .060), (-.700, .030, .060), (-.200, -.360, .060), (.260, -.655, .060), (.700, -.760, .060), (1.200, -.780, .060), (1.410, -.720, .060)], .018, pittura("nero", .05))
    sul_muro("In Punta", LOBSTER, .440, .580, 1.40, .330, pittura("notte", .05))
    sul_muro("di Tacchi", LOBSTER, .760, .250, 1.24, .310, pittura("notte", .05))
    sul_muro("scarpe", LOBSTER, -.660, -.400, None, .190, pittura("bordeaux", .04))
    sul_muro("sandali", LOBSTER, -.560, -.650, None, .200, pittura("bordeaux", .04))


@insegna("ugento_la_pezza")
def f():
    """Abbigliamento: il ginocchio dei jeans, e la pezza a quadri cucita sopra dalla nonna."""
    strada((3.2, 1.5))
    a = rotta(2.84, 1.32, .012, .05, 7)
    z = pannello(a, stoffa("blu"), .020, .012, smusso=.005)
    for d in (0, .040):
        O.cuciti(rett(2.66 - 2 * d, 1.16 - 2 * d, .02), pittura("ocra", 0), z + .001)
    b = spostata(rett(2.20, .860, .04), 0, 0, -2)
    zp = pannello(b, stoffa("panna"), .012, z + .002, smusso=.004)
    for k in range(12):
        ritaglia([spostata(rett(.090, 1.2), -1.10 + .200 * k, 0, -2)], b, stoffa("rosa"), zp - .0006, .0012, -.004)
    for k in range(5):
        ritaglia([spostata(rett(2.6, .090), 0, -.400 + .200 * k, -2)], b, stoffa("carminio"), zp - .0006, .0018, -.004)
    zz = pannello(spostata(rett(1.80, .540, .03), 0, 0, -2), stoffa("crema"), .006, zp + .0014, smusso=.0015)
    filo_ = pittura("nero", 0, lucido=0)
    r = random.Random(4)
    for k in range(44):
        t = k / 44 * 6.12
        if t < 2.2: p = (-1.10 + t, .430, 90)
        elif t < 3.06: p = (1.10, .430 - (t - 2.2), 0)
        elif t < 5.26: p = (1.10 - (t - 3.06), -.430, 90)
        else: p = (-1.10, -.430 + (t - 5.26), 0)
        q = spostata([(p[0], p[1])], 0, 0, -2)[0]
        g = math.radians(p[2] - 2 + r.uniform(-14, 14))
        tubo([(q[0] - .055 * math.cos(g), q[1] - .055 * math.sin(g), z + .004), (q[0], q[1], zp + .008), (q[0] + .055 * math.cos(g), q[1] + .055 * math.sin(g), z + .004)], .007, filo_)
    piatta("La Pezza", SHRIK, 0, .070, zz, 1.50, .250, pittura("blu", .04, lucido=0), gradi=-2)
    piatta("moda donna · uomo", SHRIK, 0, -.175, zz, 1.24, .105, pittura("carminio", .03, lucido=0), gradi=-2)


@insegna("ugento_la_botte_piena")
def f():
    """Trattoria: la botte coricata, così piena che il vino trabocca dal tappo."""
    strada((3.2, 1.6))
    a = gi(curva([(-1.30, .400), (-.70, .560), (0, .610), (.70, .560), (1.30, .400), (1.36, 0), (1.30, -.400), (.70, -.560), (0, -.610), (-.70, -.560), (-1.30, -.400), (-1.36, 0)]))
    a = [(x, y - .110) for x, y in a]
    le = vero("wood_table_worn", 1., tinge=(.52, .31, .16), forza=.5, luce=1.4)
    z = pannello(a, le, .120, .012, smusso=.054)
    for k in range(7):
        q = -.75 + .25 * k
        tubo([(x, -.110 + .590 * q * (1 - .16 * (x / 1.3) ** 2), z - (.02 if abs(x) > 1.2 else 0)) for x in [-1.26 + .21 * j for j in range(13)]], .004, pittura("nero", 0))
    fe = metallo("acciaio", .5, .3, .35)
    for x in (-1.130, -.860, .860, 1.130):
        h = .610 * (1 - .18 * (abs(x) / 1.3) ** 2) + .008
        pannello(rett(.090, 2 * h, .02), fe, .020, z - .008, x=x, y=-.110, smusso=.008)
    vi = liscio((.30, .012, .04), .06, 1., .02)
    pannello(gi(curva([(-.130, .660), (.130, .660), (.210, .560), (.440, .500), (.560, .440), (.400, .400), (.300, .330), (.250, .180), (.190, .320), (.040, .400), (-.100, .330), (-.160, .060), (-.230, .050), (-.260, .330), (-.430, .420), (-.500, .490), (-.250, .550)])), vi, .030, z - .006, smusso=.014)
    for x, y, q in ((-.200, .720, .040), (.060, .770 - .03, .050), (.240, .690, .030)):
        pannello(poligono(24, q), vi, .040, .030, x=x, y=y, smusso=.018)
    piatta("La Botte Piena", BERK, 0, -.190, z + .005, 1.56, .230, pittura("crema", .05))
    piatta("antipasti · primi · dolci", BERK, 0, -.440, z + .005, 1.44, .125, pittura("giallo", .03))


@insegna("ugento_pet_plutone")
def f():
    """Animali: il collare rosso steso, con la medaglietta tonda che è un pianeta piccolo piccolo."""
    strada((3.2, 1.55))
    cu = vero("lacquered_cherry_wood", .4, tinge=(.62, .06, .05), forza=.3, luce=1.2, lucido=.5)
    ac = metallo("acciaio", .15, .1, .1)
    a = gi(raccorda([(0, .140), (1.30, .140), (1.43, .400), (1.30, .660), (-1.16, .660), (-1.16, .140), (0, .140)], .05))
    z = pannello(a, cu, .050, .012, smusso=.018)
    O.cuciti(largo_(a, -.040), pittura("crema", 0), z)
    sagomato([spostata(rett(.300, .680, .08), -1.220, .400), spostata(rett(.180, .540, .05), -1.220, .400)[::-1]], .050, ac, .040, .020)
    tubo([(-1.30, .400, z + .030), (-1.02, .400, z + .030)], .022, ac, morbido=False)
    for k in range(3):
        sagomato([poligono(20, .030)], .003, pittura("nero", 0), z, .0005, .960 + .130 * k, .400)
    piatta("Pet Plutone", PAYTONE, -.060, .400, z, 1.56, .240, pittura("crema", .05))
    tubo([(-.02 + .060 * math.cos(2 * math.pi * k / 24), .090 + .070 * math.sin(2 * math.pi * k / 24), .060) for k in range(24)], .014, ac, chiuso=True)
    zm = pannello(poligono(80, .400), metallo("ottone", .2, .15, .15), .040, .030, x=-.020, y=-.340, smusso=.016)
    figura_("paw", -.020, -.330, zm, .400, pittura("bordeaux", .04), d=.008)
    for s, t in ((-1, "crocchette"), (1, "toelettatura")):
        sul_muro(t, PAYTONE, s * .900 - .02, -.340, .84, .150, pittura("notte", .04))


@insegna("ugento_tosti")
def f():
    """Ristorante: il toast tagliato in due triangoli, che a guardarlo bene sono due montagne."""
    strada((3.2, 1.55))
    cr = granuloso((.72, .44, .18), (.54, .29, .10), 7, .005, .7)
    mo = granuloso((.95, .78, .48), (.84, .58, .28), 7, .006, .7)
    for k, x in enumerate((.700, -.700)):
        def t(q, dy=0): return gi(raccorda([(x, -.660 + q * .9 + dy), (x + .720 - q * 2.1, -.660 + q * .9 + dy), (x, .680 - q * 1.9 + dy), (x - .720 + q * 2.1, -.660 + q * .9 + dy), (x, -.660 + q * .9 + dy)], .07))
        pannello(t(0), cr, .030, .010 + .002 * k, smusso=.012)
        o = [(x - .700, -.640)] + [(x - .700 + .1 * j, -.700 - .030 * (j % 2)) for j in range(15)] + [(x + .700, -.640)]
        pannello(gi(raccorda(o + o[:1], .02)), pittura("giallo", .03, lucido=.7), .046, .020 + .002 * k, smusso=.014)
        z = pannello(t(.0, .02), cr, .050, .040 + .002 * k, smusso=.022)
        zz = pannello(t(.045, .02), mo, .010, z - .004, smusso=.004)
    for x, y, g in ((.700, .250, 0), (-.700, .250, 0)):
        pannello(poligono(28, .070), pittura("oliva", .03, lucido=.9), .060, zz - .004, x=x, y=y + .020, smusso=.028)
        sagomato([poligono(18, .024)], .004, pittura("rosso", 0), zz + .055, .001, x, y + .020)
    piatta("To", LILITA, -.700, -.160, zz - .002, None, .360, pittura("bordeaux", .05))
    piatta("stì", LILITA, .700, -.160, zz, None, .360, pittura("bordeaux", .05))
    piatta("antipasti", LILITA, -.700, -.455, zz - .002, .70, .125, pittura("bosco", .03))
    piatta("primi · dolci", LILITA, .700, -.455, zz, .80, .125, pittura("bosco", .03))


@insegna("ugento_fermati")
def f():
    """Ferramenta: il guanto da lavoro alzato: altolà, che una vite serve sempre."""
    strada((3.2, 1.75))
    gu = stoffa("giallo")
    x = -.960
    for dx, y, h, g in ((-.250, .400, .460, 7), (-.085, .500, .560, 2), (.085, .490, .540, -3), (.245, .390, .440, -9)):
        pannello(spostata(rett(.160, h, .078), x + dx, y, g), gu, .090, .012, smusso=.040)
    pannello(spostata(rett(.170, .480, .08), x + .440, .0, -42), gu, .090, .012, smusso=.040)
    z = pannello(gi(raccorda([(x, -.460), (x + .300, -.460), (x + .360, .220), (x - .340, .220), (x - .320, -.460), (x, -.460)], .09)), gu, .104, .012, smusso=.040)
    pannello(rett(.740, .300, .05), pittura("carminio", .08, lucido=.3), .110, .012, x=x - .010, y=-.620, smusso=.036)
    for k in range(4):
        for j in range(4):
            sagomato([poligono(16, .026)], .006, pittura("arancio", 0), z - .002, .002, x - .210 + .140 * k, -.330 + .140 * j)
    zp = pannello(rett(1.66, .860, .04), pittura("rosso", .15, lucido=.5), .034, .010, x=.600, y=-.140, filo=pittura("bianco", .05), dentro=.036, spesso=.016, smusso=.008)
    piatta("Fermati", OSWALD, .600, .020, zp, 1.30, .300, pittura("bianco", .05), peso=700)
    piatta("ferramenta · casalinghi", OSWALD, .600, -.360, zp, 1.32, .110, pittura("giallo", .03), peso=700)


@insegna("ugento_decoro")
def f():
    """Abbigliamento: la spilla coi nastrini e le tre medaglie. Al decoro."""
    strada((3.2, 1.7))
    oro_ = metallo("oro", .2, .12, .1)
    z = pannello(rett(2.86, .560, .03), pittura("bosco", .13, lucido=.4), .050, .010, y=.490, filo=oro_, dentro=.028, spesso=.012, smusso=.010)
    piatta("Decoro", CINZEL, 0, .500, z, 1.86, .310, pittura("crema", .05), peso=900)
    for k, (x, c, d) in enumerate(((-.960, "carminio", "panna"), (0, "blu", "giallo"), (.960, "bosco", "carminio"))):
        n = gi([(x - .210, .220), (x + .210, .220), (x + .210, -.110), (x, -.260), (x - .210, -.110)])
        zn = pannello(n, stoffa(c), .016, .014, smusso=.003)
        ritaglia([spostata(rett(.120, 1), x, 0)], n, stoffa(d), zn - .0005, .0014, -.003)
        if k == 1:
            st = [((.330 if j % 2 == 0 else .200) * math.cos(math.radians(90 + 36 * j)), (.330 if j % 2 == 0 else .200) * math.sin(math.radians(90 + 36 * j))) for j in range(10)]
            zm = pannello(spostata(gi(st), x, -.500), oro_, .050, .030, smusso=.020)
        else:
            zm = pannello(poligono(60, .285), oro_, .050, .030, x=x, y=-.500, smusso=.020)
            sagomato([poligono(50, .235), poligono(50, .220)[::-1]], .004, pittura("marrone", 0), zm - .002, .001, x, -.500)
        piatta(("moda", "1ª", "stile")[k], YESEVA, x, -.500, zm, (.34, None, .34)[k], (.110, .100, .110)[k], pittura("bordeaux", .02))
    sul_muro("donna", YESEVA, -.480, -.720, None, .120, pittura("bordeaux", .04))
    sul_muro("uomo", YESEVA, .480, -.720, None, .105, pittura("bordeaux", .04))


@insegna("ugento_controsenso")
def f():
    """Abbigliamento: due frecce una contro l'altra. Ha ragione chi si veste meglio."""
    strada((3.2, 1.45))
    for s, y, c, t in ((-1, .300, "blu", "Contro"), (1, -.300, "carminio", "senso")):
        m = [(-1.43, 0), (-1.00, .330), (-1.00, .215), (1.30, .215), (1.30, -.215), (-1.00, -.215), (-1.00, -.330)]
        a = gi([(u if s < 0 else -u, y + v * .80) for u, v in m])
        z = pannello(a, pittura(c, .15, lucido=.5), .030, .012 + (.022 if s > 0 else 0), smusso=.006, filo=pittura("bianco", .05), dentro=.026, spesso=.014)
        piatta(t, ALFA, .340 if s < 0 else -.340, y, z, None, .230, pittura("bianco", .05))
        piatta("moda" if s < 0 else "accessori", ALFA, -.580 if s < 0 else .620, y, z, None, .110, pittura("giallo", .03))


@insegna("ugento_la_comeda")
def f():
    """Pub: la stella cometa d'oro, e la coda sono tre strisce di birra, dalla chiara alla scura."""
    strada((3.2, 1.55))
    for k, c in enumerate(("giallo", "arancio", "mattone")):
        y = .330 - .330 * k
        pannello(gi(curva([(-.90, y + .150), (-.10, y + .190 - .03 * k), (.70, y + .100 - .04 * k), (1.42, y + .02 - .06 * k), (.70, y - .190 - .03 * k), (-.10, y - .150), (-.90, y - .150)])), pittura(c, .07, lucido=.5), .030, .010 + .006 * k, smusso=.010)
    st = [((.620 if j % 2 == 0 else .290) * math.cos(math.radians(100 + 36 * j)), (.620 if j % 2 == 0 else .290) * math.sin(math.radians(100 + 36 * j))) for j in range(10)]
    pannello(spostata(gi(raccorda(st + st[:1], .04)), -.820, .0), metallo("oro", .2, .1, .1), .090, .020, smusso=.030)
    zp = pannello(rett(1.90, .640, .05), pittura("notte", .12, lucido=.5), .034, .060, x=.400, y=-.010, filo=pittura("giallo", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("La Cometa", SANSITA, .460, .080, zp, 1.46, .250, pittura("crema", .05))
    piatta("birre · panini", SANSITA, .460, -.185, zp, 1.00, .120, pittura("giallo", .03))


@insegna("ugento_la_muffa_nobile")
def f():
    """Ristorante: la mezza forma di erborinato con le vene blu e la corona: nobile, appunto."""
    strada((3.2, 1.7))
    a = gi([(-1.40, -.700), (1.40, -.700)] + [(1.40 * math.cos(math.radians(g)), 1.060 * math.sin(math.radians(g)) - .560) for g in range(0, 181, 5)])
    cr = granuloso((.62, .44, .26), (.46, .30, .16), 10, .008, .9)
    pannello(a, cr, .080, .010, smusso=.026)
    b = largo_(a, -.075)
    fo = granuloso((.95, .90, .76), (.89, .82, .64), 12, .004, .6)
    z = pannello(b, fo, .020, .074, smusso=.006)
    r = random.Random(41)
    bl = pittura("petrolio", .05, lucido=.1)
    n = 0
    for _ in range(900):
        x, y = r.uniform(-1.25, 1.25), r.uniform(-.60, .40)
        if (abs(x) < .98 and -.580 < y < .150) or not O.nel_pieno(x, y, [largo_(b, -.05)]) or n > 54:
            continue
        q = r.uniform(.016, .044)
        m = [(x + q * r.uniform(.5, 1.5) * math.cos(2 * math.pi * k / 7), y + q * r.uniform(.5, 1.5) * math.sin(2 * math.pi * k / 7)) for k in range(7)]
        sagomato([gi(curva(m, True, 4))], .0016, bl, z - .0008 + .00002 * n, .0003)
        n += 1
    figura_("queen-crown", 0, .640, .030, .460, metallo("oro", .2, .1, .1), d=.050)
    piatta("La Muffa Nobile", YESEVA, 0, -.010, z + .0005, 1.84, .230, pittura("bordeaux", .05))
    piatta("ciceri e tria", YESEVA, 0, -.270, z + .0005, 1.04, .135, pittura("petrolio", .03))
    piatta("orecchiette", YESEVA, 0, -.460, z + .0005, None, .135, pittura("petrolio", .03))


@insegna("ugento_la_brigantessa")
def f():
    """Edicola: il cappello a pan di zucchero dei briganti, coi nastri e la penna."""
    strada((3.2, 1.5))
    x = -.920
    fe = stoffa("nero")
    pannello(spostata(gi(curva([(0, -.03), (.20, -.10), (.46, -.07), (.62, .04), (.42, .07), (.18, .05), (0, .03)])), x + .10, .100, 62), pittura("arancio", .05), .016, .012, smusso=.006)
    z = pannello(gi(raccorda([(x, -.220), (x + .330, -.220), (x + .120, .600), (x - .120, .600), (x - .330, -.220), (x, -.220)], .05)), fe, .100, .016, smusso=.040)
    for y, c, k in ((-.100, "carminio", .300), (.030, "giallo", .268), (.160, "bosco", .236)):
        pannello(rett(2 * k + .010, .060, .01), stoffa(c), .016, z - .010, x=x, y=y, smusso=.006)
    pannello(ovale(.520, .120, 50), fe, .120, .014, x=x, y=-.270, smusso=.048)
    for k, (c, dx) in enumerate((("carminio", -.06), ("giallo", .04), ("bosco", .14))):
        pannello(gi(curva([(x + .20 + dx, -.10), (x + .28 + dx, -.10), (x + .33 + dx, -.36), (x + .30 + dx, -.60), (x + .23 + dx, -.60), (x + .25 + dx, -.36)])), stoffa(c), .008, .140 + .004 * k, smusso=.002)
    zp = pannello(rett(1.80, .900, .02), pittura("crema", .10, lucido=.1), .034, .010, x=.520, y=.0, filo=pittura("nero", .05), dentro=.034, spesso=.010, smusso=.006)
    piatta("La", SANCREEK, .520, .300, zp, None, .150, pittura("nero", .05))
    piatta("Brigantessa", SANCREEK, .520, .050, zp, 1.56, .290, pittura("carminio", .05))
    piatta("giornali · riviste", SANCREEK, .520, -.270, zp, 1.26, .130, pittura("nero", .03))


@insegna("ugento_lindl")
def f():
    """Supermercato: il nastro della cassa con la spesa sopra, e il nome sul divisorio del cliente dopo."""
    strada((3.2, 1.7))
    # la spesa
    zl = pannello(gi(raccorda([(-1.18, -.160), (-.92, -.160), (-.92, .400), (-1.05, .560), (-1.18, .400), (-1.18, -.160)], .015)), pittura("bianco", .05, lucido=.5), .070, .012, smusso=.010)
    pannello(rett(.260, .200, .004), pittura("celeste", .04), .002, zl, x=-1.050, y=.160, smusso=.0005)
    piatta("latte", LILITA, -1.050, .160, zl + .002, .20, .080, pittura("blu", 0))
    pannello(spostata(rett(1.02, .200, .09), -.300, -.060, 0), granuloso((.88, .62, .32), (.70, .42, .16), 8, .005, .6), .080, .014, smusso=.038)
    for k in range(4):
        tubo([(-.64 + .220 * k, -.130, .096), (-.56 + .220 * k, .010, .096)], .012, pittura("crema", 0), morbido=False)
    for x, y, c in ((.380, -.040, "rosso"), (.600, -.040, "verde"), (.490, .140, "giallo")):
        pannello(gi(curva([(x, y + .095), (x + .07, y + .115), (x + .118, y + .03), (x + .07, y - .11), (x, y - .100), (x - .07, y - .11), (x - .118, y + .03), (x - .07, y + .115)])), pittura(c, .04, lucido=.9), .080, .014, smusso=.038)
        tubo([(x, y + .09, .060), (x + .02, y + .150, .060)], .010, pittura("marrone", 0))
    zt = pannello(rett(.340, .480, .03), metallo("acciaio", .2, .1, .1), .070, .012, x=1.020, y=.080, smusso=.020)
    pannello(rett(.350, .340, .004), pittura("carminio", .05, lucido=.5), .074, .012, x=1.020, y=.080, smusso=.018)
    figura_("tomato", 1.020, .080, .086, .240, pittura("crema", 0), d=.004)
    # il nastro
    pannello(rett(2.88, .110, .05), plastica("nero", .5, .3), .130, .010, y=-.210, smusso=.030)
    for s in (-1, 1):
        pannello(poligono(36, .075), metallo("acciaio", .2), .020, .130, x=s * 1.340, y=-.210, smusso=.008)
    z = pannello(rett(2.86, .560, .03), pittura("arancio", .10, lucido=.6), .090, .012, y=-.540, smusso=.014)
    piatta("Lindl", BOWLBY, -.640, -.540, z, None, .290, pittura("bianco", .05))
    piatta("spesa di tutti i giorni", LILITA, .600, -.540, z, 1.34, .130, pittura("bordeaux", .03))


@insegna("ugento_il_tempietto")
def f():
    """Estetica: la saponetta col nome stampato in mezzo e la schiuma attorno."""
    strada((3.2, 1.45))
    r = random.Random(14)
    sc = [liscio(c, .08, .9, 0) for c in ((.92, .95, .96), (.84, .91, .94), (.95, .90, .93))]
    for k in range(34):
        g = 2 * math.pi * k / 34 + r.uniform(-.05, .05)
        pannello(poligono(28, r.uniform(.070, .130)), sc[k % 3], .050, .010 + .004 * (k % 4), x=1.24 * math.copysign(abs(math.cos(g)) ** .7, math.cos(g)), y=.500 * math.copysign(abs(math.sin(g)) ** .7, math.sin(g)), smusso=.024)
    sa = liscio((.62, .80, .66), .28, .7, .03)
    z = pannello(ovale(1.220, .500, 80, .66), sa, .110, .016, smusso=.050)
    b = ovale(1.080, .385, 80, .66)
    sagomato([b, largo_(b, -.018)[::-1]], .010, sa, z - .004, .004)
    figura_("laurels", -.800, .020, z, .340, pittura("bosco", .02), d=.006)
    piatta("Il Tempietto", CINZEL, .180, .090, z, 1.44, .210, pittura("bosco", .04), peso=900)
    piatta("bellezza · benessere", CINZEL, .180, -.170, z, 1.36, .100, pittura("bordeaux", .02), peso=900)


@insegna("ugento_l_angioletto_dolce")
def f():
    """Pasticceria: il pasticciotto con le ali e l'aureola: chi lo mangia va in paradiso."""
    strada((3.2, 1.7))
    bi = pittura("bianco", .05, lucido=.4)
    for s in (-1, 1):
        for k, (l, g) in enumerate(((.78, 42), (.84, 26), (.82, 10), (.72, -6), (.58, -24))):
            b = gi(curva([(0, .06), (l * .5, .110), (l * .9, .080), (l, 0), (l * .88, -.070), (l * .5, -.080), (0, -.06)]))
            b = spostata(b, .580, .130 - .035 * k, g)
            pannello(gi([(s * x, y) for x, y in b]), bi, .034, .012 + .009 * k, smusso=.014)
    do = granuloso((.90, .62, .28), (.72, .42, .14), 9, .004, .4)
    pannello(ovale(.800, .440, 70), do, .080, .020, y=.040, smusso=.030)
    z = pannello(ovale(.720, .370, 70), do, .050, .080, y=.050, smusso=.036)
    tubo([(.330 * math.cos(2 * math.pi * k / 50), .660 + .085 * math.sin(2 * math.pi * k / 50), .060 - .03 * math.sin(2 * math.pi * k / 50)) for k in range(50)], .024, metallo("oro", .1, .06, .06), chiuso=True)
    ne = pittura("cacao", 0)
    for s in (-1, 1):
        sagomato([gi(riga(curva([(s * .190 - .07, .140), (s * .190, .185), (s * .190 + .07, .140)], False, 6), .020))], .004, ne, z, .0008)
    sagomato([gi(riga(curva([(-.11, .020), (0, -.030), (.11, .020)], False, 6), .020))], .004, ne, z, .0008)
    zp = pannello(rett(2.80, .600, .05), pittura("celeste", .10, lucido=.3), .060, .100, y=-.500, filo=pittura("bianco", .05), dentro=.028, spesso=.012, smusso=.012)
    piatta("L'Angioletto Dolce", LOBSTER, 0, -.415, zp, 2.30, .230, pittura("bordeaux", .05))
    piatta("pasticciotti · fruttoni", LOBSTER, 0, -.665, zp, 1.36, .110, pittura("notte", .03))


@insegna("ugento_torniamo")
def f():
    """Abbigliamento: il boomerang. Lanciato lunedì, atteso per cena."""
    strada((3.2, 1.4))
    le = vero("lacquered_cherry_wood", .6, tinge=(.66, .30, .10), forza=.3, luce=1.4, lucido=.5)
    a = gi(curva([(-1.43, -.480), (-1.34, -.240), (-.80, .220), (-.30, .540), (0, .640), (.30, .540), (.80, .220), (1.34, -.240), (1.43, -.480), (1.26, -.560), (.70, -.240), (.26, .030), (0, .100), (-.26, .030), (-.70, -.240), (-1.26, -.560)]))
    z = pannello(a, le, .060, .012, smusso=.030)
    for s in (-1, 1):
        for k, c in enumerate(("panna", "carminio", "panna")):
            u = .880 + .110 * k
            ritaglia([spostata(rett(.060, .9), s * u, .02 - .09 * k, s * 50)], a, pittura(c, .04, lucido=.3), z, .0012 + .0002 * k, -.030)
    zp = pannello(rett(2.10, .560, .05), pittura("notte", .12, lucido=.4), .030, .080, y=-.060 - .300, filo=pittura("giallo", .05), dentro=.028, spesso=.012, smusso=.008)
    piatta("Torniamo", KNEWAVE, 0, -.280, zp, 1.60, .260, pittura("crema", .05))
    piatta("abiti · maglie · jeans", OSWALD, 0, -.535, zp, 1.20, .095, pittura("giallo", .03), peso=700)


@insegna("ugento_corto_circuito")
def f():
    """Elettronica: il fusibile di vetro, bruciato proprio in mezzo."""
    strada((3.2, 1.3), alone=.07)
    ac = metallo("acciaio", .12, .1, .08)
    z = pannello(rett(2.30, .760, .10), liscio((.80, .88, .88), .05, 1., 0), .070, .016, smusso=.032)
    zi = pannello(rett(2.20, .600, .06), pittura("notte", .10, lucido=.7), .004, z - .002, smusso=.001)
    for s in (-1, 1):
        pannello(rett(.400, .880, .05), ac, .110, .012, x=s * 1.220, smusso=.044)
        for d in (-.100, .100):
            pannello(rett(.024, .840, .008), ac, .010, .118, x=s * 1.220 + d, smusso=.004)
        tubo([(s * 1.02, 0 - .215, zi + .014), (s * .60, -.235, zi + .016), (s * .24, -.215, zi + .016), (s * .10, -.170, zi + .020)], .010, metallo("rame", .1))
    LUCI.append(sagomato([gi([(.050, -.100), (-.070, -.205), (-.010, -.205), (-.050, -.285), (.070, -.180), (.010, -.180)])], .006, acceso((1., .74, .20), 1.1), zi + .012, .002))
    piatta("Corto Circuito", AUDIO, 0, .130, zi, 1.76, .200, pittura("giallo", .03))
    zp = pannello(rett(1.50, .190, .095), pittura("carminio", .10, lucido=.4), .030, .010, y=-.520, smusso=.008)
    piatta("elettronica · casa", AUDIO, 0, -.520, zp, 1.24, .100, pittura("crema", .02))


@insegna("ugento_barba_e_baffi")
def f():
    """Abbigliamento: una barba rossa larga tre metri, coi baffi all'insù. Il viso ce lo mette il cliente."""
    strada((3.2, 1.75))
    ba = granuloso((.72, .30, .09), (.50, .18, .05), 34, .010, .8)
    bu = granuloso((.80, .36, .12), (.58, .22, .07), 34, .010, .8)
    a = gi(curva([(-1.36, .740), (-1.42, .300), (-1.24, -.200), (-.84, -.540), (-.44, -.700), (0, -.820), (.44, -.700), (.84, -.540), (1.24, -.200), (1.42, .300), (1.36, .740), (1.14, .560), (.96, .330), (.50, .260), (0, .300), (-.50, .260), (-.96, .330), (-1.14, .560)]))
    z = pannello(a, ba, .070, .012, smusso=.030)
    for s in (-1, 1):
        pannello(gi([(s * u, v) for u, v in curva([(0, .340), (.24, .480), (.56, .440), (.80, .400), (.96, .560), (1.02, .420), (.84, .220), (.50, .170), (.20, .210), (0, .270)])]), bu, .070, .070 + (.002 if s > 0 else 0), smusso=.030)
    piatta("Barba e Baffi", BERK, 0, -.060, z, 1.90, .270, pittura("crema", .05))
    piatta("abiti · maglie", BERK, 0, -.330, z, 1.10, .135, pittura("giallo", .03))
    piatta("jeans", BERK, 0, -.520, z, None, .130, pittura("giallo", .03))


@insegna("ugento_le_malizie_dell_orto")
def f():
    """Fruttivendolo: la melanzana con le corna e la coda del diavolo."""
    strada((3.2, 1.45))
    me = liscio((.085, .018, .11), .08, 1., .02)
    ve = pittura("bosco", .06, lucido=.4)
    ro = pittura("rosso", .05, lucido=.7)
    tubo([(-1.18, -.140, .040), (-1.38, -.300, .040), (-1.34, -.560, .040), (-1.12, -.600, .040)], .018, ro)
    pannello(gi([(-.94, -.600), (-1.15, -.500), (-1.11, -.600), (-1.15, -.700)]), ro, .040, .020, smusso=.012)
    for s, x in ((-1, -.860), (1, -.300)):
        pannello(gi(curva([(x - .09, .380), (x + .09, .400), (x + s * .03 + .03, .600), (x + s * .10, .700), (x + s * .01 - .05, .600)])), ro, .060, .010, smusso=.024)
    tubo([(1.14, .030, .070), (1.30, .080, .070), (1.42, .200, .060)], .050, ve)
    z = pannello(gi(curva([(-1.30, .0), (-1.16, .340), (-.70, .480), (-.10, .440), (.60, .330), (1.10, .200), (1.22, .0), (1.10, -.190), (.60, -.330), (-.10, -.450), (-.70, -.490), (-1.16, -.340)])), me, .120, .014, smusso=.058)
    for k, (g, l) in enumerate(((162, .40), (184, .46), (206, .40), (140, .26), (230, .26))):
        pannello(gi(spostata(curva([(0, .060), (l * .5, .070), (l, 0), (l * .5, -.070), (0, -.060)]), 1.20, .010, g)), ve, .024, z - .012 + .003 * k, smusso=.010)
    piatta("Le Malizie", LOBSTER, -.300, .170, z, 1.26, .260, pittura("panna", .05))
    piatta("dell'Orto", LOBSTER, -.300, -.080, z, None, .230, pittura("panna", .05))
    piatta("frutta · verdura", LOBSTER, -.320, -.285, z, 1.00, .120, pittura("giallo", .03))


@insegna("ugento_dal_pescato")
def f():
    """Ristorante: un pesce fatto di pesca, con la fogliolina per pinna. Dal pescato, no?"""
    strada((3.2, 1.55))
    pe = granuloso((.98, .62, .34), (.92, .38, .24), 2.2, .002, .6)
    x = -.820
    pannello(gi(raccorda([(x - .420, .0), (x - .610, .360), (x - .500, 0), (x - .610, -.360), (x - .420, 0)], .02)), pe, .060, .010, smusso=.016)
    z = pannello(spostata(ovale(.480, .480, 60), x + .060, 0), pe, .110, .014, smusso=.054)
    tubo([(x + .10, .475, z - .046), (x + .22, .300, z + .002), (x + .24, .0, z + .002), (x + .18, -.300, z + .002), (x + .07, -.475, z - .046)], .010, pittura("mattone", 0))
    tubo([(x + .08, .470, .060), (x + .10, .620, .060)], .024, pittura("marrone", 0))
    pannello(gi(spostata(curva([(0, 0), (.14, .120), (.34, .100), (.46, 0), (.30, -.070), (.12, -.060)]), x + .09, .560, 168)), pittura("verde", .06, lucido=.4), .018, .066, smusso=.007)
    pannello(poligono(30, .066), pittura("bianco", 0, lucido=.9), .016, z - .002, x=x + .370, y=.130, smusso=.006)
    sagomato([poligono(20, .034)], .004, pittura("nero", 0), z + .013, .001, x + .382, .130)
    pannello(gi(spostata(curva([(0, .03), (.12, .130), (.26, .120), (.22, .0), (.26, -.120), (.12, -.130), (0, -.03)]), x + .06, -.060, 180)), pittura("verde", .06, lucido=.4), .018, z, smusso=.007)
    zp = pannello(rett(1.62, .860, .05), pittura("petrolio", .14, legno=True), .034, .010, x=.620, filo=pittura("crema", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Dal", LOBSTER, .620, .260, zp, None, .170, pittura("crema", .05))
    piatta("Pescato", LOBSTER, .620, .030, zp, 1.26, .300, pittura("crema", .05))
    piatta("pesce fresco", LOBSTER, .620, -.260, zp, .96, .140, pittura("giallo", .03))


@insegna("ugento_piazza_italica")
def f():
    """Caffetteria: il tavolino visto dal balcone, con tre tazzine: verde, bianca e rossa."""
    strada((3.2, 1.45))
    bi = pittura("bianco", .03, lucido=.9)
    ca = liscio((.24, .10, .03), .08, .9, 0)
    for k, c in enumerate(("bosco", "panna", "carminio")):
        x, y = -.960 + .960 * k, .270
        co = pittura(c, .05, lucido=.9)
        z = pannello(poligono(70, .400), bi if k != 1 else pittura("panna", .04, lucido=.9), .030, .012, x=x, y=y, smusso=.014)
        sagomato([poligono(60, .350), poligono(60, .325)[::-1]], .003, co if k != 1 else pittura("ocra", .03), z - .001, .0008, x, y)
        g = (35, 20, 50)[k]
        u = math.radians(g)
        pannello(spostata(rett(.190, .070, .030), x + .300 * math.cos(u), y + .300 * math.sin(u), g), co, .034, z + .020, smusso=.014)
        sagomato([poligono(60, .235), poligono(60, .200)[::-1]], .070, co, z, .012, x, y)
        sagomato([poligono(50, .204)], .044, ca, z, .001, x, y)
        sagomato([poligono(40, .150), poligono(40, .120)[::-1]], .002, granuloso((.78, .52, .26), (.58, .34, .14), 20, .001, .5), z + .0445, .0004, x + .01, y)
    zp = pannello(rett(2.86, .560, .05), pittura("crema", .12, legno=True), .050, .080, y=-.390, filo=pittura("bosco", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Piazza Italica", YESEVA, 0, -.310, zp, 2.10, .220, pittura("bordeaux", .05))
    piatta("caffè · cornetti · pasticciotti", YESEVA, 0, -.545, zp, 1.70, .105, pittura("bosco", .03))


@insegna("ugento_l_alfiere")
def f():
    """Caseificio: l'alfiere degli scacchi, tornito nella ricotta."""
    strada((3.2, 1.75))
    la = granuloso((.97, .95, .89), (.92, .89, .81), 30, .003, .45)
    x = -1.040
    p = [(0, -.800), (.360, -.800), (.370, -.740), (.330, -.690), (.300, -.680), (.310, -.630), (.270, -.580), (.170, -.480), (.125, -.300), (.105, -.060), (.120, .060), (.200, .090), (.210, .130), (.130, .165), (.150, .200), (.205, .300), (.215, .400), (.170, .530), (.090, .640), (.050, .680), (.072, .720), (.050, .770), (0, .785)]
    b = gi([(x + u, v) for u, v in p] + [(x - u, v) for u, v in p[1:-1]][::-1])
    z = pannello(b, la, .110, .012, smusso=.040)
    tubo([(x - .02, .360, z + .001), (x + .150, .540, z + .001)], .014, pittura("ardesia", 0), morbido=False)
    for y in (-.655, .112):
        h = .300 if y < 0 else .195
        tubo([(x - h, y, z - .024), (x - h * .7, y - .012, z), (x + h * .7, y - .012, z), (x + h, y, z - .024)], .010, pittura("sabbia", 0))
    zp = pannello(rett(1.90, .940, .04), pittura("nero", .10, lucido=.5), .034, .010, x=.480, y=-.040, smusso=.008)
    for k in range(13):
        for j in (0, 1):
            if (k + j) % 2:
                for s in (-1, 1):
                    sagomato([rett(.140, .070)], .0012, pittura("panna", .03), zp, .0002, .480 - .840 + .140 * k, -.040 + s * (.365 + .035 - .07 * j))
    piatta("L'Alfiere", CINZEL, .480, .090, zp, 1.50, .250, pittura("crema", .05), peso=900)
    piatta("ricotta · mozzarelle", CINZEL, .480, -.140, zp, 1.44, .110, pittura("ocra", .02), peso=900)
    piatta("giuncata", CINZEL, .480, -.280, zp, None, .100, pittura("ocra", .02), peso=900)


@insegna("ugento_fruids_more")
def f():
    """Fruttivendolo: l'ananas coricato, che col suo ciuffo prende tutta la porta."""
    strada((3.2, 1.5))
    ve = [pittura(c, .06, lucido=.4) for c in ("bosco", "verde", "salvia")]
    for k, (g, l) in enumerate(((58, .48), (-58, .48), (42, .62), (-42, .62), (26, .72), (-26, .72), (12, .76), (-12, .76), (0, .74))):
        b = gi(curva([(0, .075), (l * .5, .080), (l, .0), (l * .5, -.080), (0, -.075)]))
        pannello(spostata(b, .660, 0, g), ve[k % 3], .026, .010 + .007 * k, smusso=.011)
    a = ovale(1.080, .600, 80, .88)
    a = [(x - .350, y) for x, y in a]
    an = granuloso((.92, .62, .14), (.80, .44, .08), 9, .004, .5)
    pannello(a, pittura("mattone", .05), .070, .012, smusso=.030)
    b = largo_(a, -.030)
    for j in range(-5, 6):
        for k in range(-8, 9):
            x, y = -.350 + .190 * k + (.095 if j % 2 else 0), .115 * j
            d = [(x + .088, y), (x, y + .106), (x - .088, y), (x, y - .106)]
            if all(O.nel_pieno(u, v, [b]) for u, v in d) and not (abs(x + .350) < .76 and abs(y) < .26):
                pannello(gi(d), an, .030, .074, smusso=.014)
                sagomato([poligono(10, .012)], .003, pittura("bosco", 0), .1035, .0005, x, y)
    z = pannello(ovale(.900, .400, 70, .70), pittura("crema", .08, lucido=.3), .020, .104, x=-.350, smusso=.006, filo=pittura("bosco", .05), dentro=.030, spesso=.012)
    piatta("Fruits & More", LILITA, -.350, .070, z, 1.44, .220, pittura("bosco", .05))
    piatta("frutta · verdura", LILITA, -.350, -.170, z, 1.06, .120, pittura("carminio", .03))


@insegna("ugento_bebi_coccole")
def f():
    """Abbigliamento per bambini: il biberon coricato, con le tacche e il latte a metà."""
    strada((3.2, 1.25))
    a = rett(2.02, .940, .16)
    a = [(x - .400, y) for x, y in a]
    ve = liscio((.84, .91, .93), .06, 1., 0)
    z = pannello(a, ve, .090, .012, smusso=.042)
    b = largo_(a, -.070)
    ritaglia([gi([(-3, -1), (3, -1), (3, -.130)] + [(1.0 - .06 * k, -.130 + .014 * math.sin(.9 * k)) for k in range(50)] + [(-3, -.130)])], b, pittura("bianco", .02, lucido=.5), z - .001, .0025, 0)
    for k in range(9):
        scatola(.012, .110 if k % 2 == 0 else .065, .002, pittura("azzurro", 0), -1.18 + .190 * k, .345 if k % 2 == 0 else .3675, z + .0006, 0)
    pannello(rett(.240, 1.040, .05), plastica("rosa", .2, .8), .110, .012, x=.720, smusso=.040)
    for k in range(9):
        pannello(rett(.200, .030, .012), plastica("rosa", .2, .8), .012, .116, x=.720, y=-.380 + .095 * k, smusso=.005)
    te = plastica("ocra", .35, .6)
    pannello(gi(curva([(.820, .330), (.920, .320), (1.060, .190), (1.280, .130), (1.400, .100), (1.430, 0), (1.400, -.100), (1.280, -.130), (1.060, -.190), (.920, -.320), (.820, -.330)])), te, .090, .012, smusso=.042)
    piatta("Bebi Coccole", FREDOKA, -.400, .090, z + .0004, 1.66, .250, pittura("carminio", .04))
    piatta("abiti · maglie · jeans", FREDOKA, -.400, -.275, z + .0016, 1.50, .130, pittura("blu", .03))


@insegna("ugento_panna_fondente")
def f():
    """Caffè: la tavoletta fondente, e la panna che le cade addosso da un lato."""
    strada((3.2, 1.45))
    ci = liscio((.115, .045, .020), .25, .7, .05)
    pannello(rett(2.86, 1.16, .03), ci, .040, .010, y=-.060, smusso=.014)
    for k in range(6):
        for j in range(3):
            pannello(rett(.440, .350, .03), ci, .040, .046, x=-1.165 + .466 * k, y=-.060 + .372 * (j - 1), smusso=.026)
    pa = pittura("panna", .04, lucido=.7)
    g = [(-1.43, .690), (-1.43, -.300), (-1.36, -.440), (-1.27, -.300), (-1.22, -.020), (-1.12, .040), (-1.03, -.120), (-.94, -.060), (-.90, .190), (-.78, .300), (-.60, .250), (-.50, .330), (-.30, .420), (-.16, .330), (-.04, .400), (.20, .460), (.34, .340), (.46, .440), (.80, .500), (.94, .400), (1.06, .500), (1.43, .540), (1.43, .690)]
    pannello(gi(raccorda(g + g[:1], .045)), pa, .060, .060, smusso=.027)
    z = pannello(rett(2.10, .560, .28), pittura("crema", .08, lucido=.4), .030, .096, x=.220, y=-.120, filo=pittura("cacao", .05), dentro=.028, spesso=.012, smusso=.008)
    piatta("Panna & Fondente", OLEO, .220, -.050, z, 1.66, .190, pittura("cacao", .05))
    piatta("espressino · cornetti", OLEO, .220, -.275, z, 1.16, .100, pittura("carminio", .03))


@insegna("ugento_la_putea_italiana")
def f():
    """Market: tre barattoli di latta sulla mensola: pasta, sale e pomodoro. Cioè la cena."""
    strada((3.2, 1.6))
    for k, (c, t, s) in enumerate((("bosco", "pasta", "crema"), ("panna", "sale", "blu"), ("carminio", "pelati", "crema"))):
        x = -.900 + .900 * k
        h = (.640, .560, .640)[k]
        z = pannello(rett(.620, h, .03), pittura(c, .16, lucido=.6), .100, .012, x=x, y=-.060 + h / 2, smusso=.046)
        pannello(rett(.660, .100, .03), pittura(c, .12, lucido=.6), .114, .010, x=x, y=-.060 + h, smusso=.044)
        pannello(poligono(28, .045), metallo("ottone", .2), .050, .030, x=x, y=-.060 + h + .085, smusso=.020)
        piatta(t, LILITA, x, -.060 + h * .46, z, .42, .160, pittura(s, .04))
    pannello(rett(2.88, .080, .01), vero("oak_veneer_01", .8, tinge=(.72, .48, .26)), .130, .010, y=-.110, smusso=.014)
    z = pannello(rett(2.80, .560, .04), pittura("crema", .13, legno=True), .050, .010, y=-.440, filo=pittura("bosco", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("La Putea Italiana", LOBSTER, 0, -.360, z, 2.10, .240, pittura("bosco", .05))
    piatta("alimentari · casa", LOBSTER, 0, -.610, z, 1.10, .110, pittura("carminio", .03))


@insegna("ugento_biuti_dress")
def f():
    """Lavanderia: l'asse da stiro in lungo, col ferro caldo che ha appena lisciato il nome."""
    strada((3.2, 1.35))
    a = gi(curva([(-1.42, 0), (-1.30, .250), (-.90, .420), (-.20, .470), (.60, .470), (1.34, .470), (1.42, .420), (1.42, -.420), (1.34, -.470), (.60, -.470), (-.20, -.470), (-.90, -.420), (-1.30, -.250)]))
    z = pannello(a, stoffa("celeste"), .060, .012, smusso=.026)
    b = largo_(a, -.030)
    for k in range(16):
        ritaglia([spostata(rett(.050, 2), -1.38 + .180 * k, 0)], b, stoffa("bianco"), z - .0006, .0014, 0)
    zp = pannello(spostata(rett(1.72, .640, .03), -.240, 0), stoffa("panna"), .006, z + .0012, smusso=.0015)
    piatta("Biuti Dress", LECKERLI, -.240, .080, zp, 1.48, .250, pittura("blu", .04, lucido=0))
    piatta("lavaggio · stiro", LECKERLI, -.240, -.190, zp, 1.06, .125, pittura("carminio", .03, lucido=0))
    # il ferro, visto dall'alto, con la punta verso il nome
    f_ = gi(curva([(.640, 0), (.800, .210), (1.060, .290), (1.300, .290), (1.330, .0), (1.300, -.290), (1.060, -.290), (.800, -.210)]))
    pannello(f_, metallo("acciaio", .1, .08, .08), .030, z + .004, smusso=.010)
    zc = pannello(largo_(f_, -.035), pittura("carminio", .06, lucido=.9), .060, z + .030, smusso=.028)
    tubo([(.880, 0, zc), (.920, 0, zc + .050), (1.220, 0, zc + .050), (1.260, 0, zc)], .038, plastica("nero", .3, .6))
    tubo([(1.28, .10, zc - .02), (1.40, .20, z + .030), (1.36, .420, z + .020), (1.30, .600, .030)], .014, plastica("nero", .4, .5))


costruisci_tutte()
