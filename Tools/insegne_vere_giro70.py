"""Le insegne di Copertino rifatte, terza parte (settantesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("copertino_nevica_collection")
def f():
    """Abbigliamento: il paio di sci di legno, coi lacci di una volta, che ha già fatto la scia."""
    strada((3.2, 1.4))
    le = vero("lacquered_cherry_wood", .9, forza=.45, luce=1.3)
    ne = granuloso((.93, .94, .96), (.82, .86, .92), 14, .014, .8)
    sagomato([verso_su(curva([(-1.47, -.30), (-1.0, -.36), (-.2, -.33), (.7, -.37), (1.46, -.31), (1.44, -.60), (.5, -.64), (-.5, -.62), (-1.44, -.64)], True, 8))], .040, ne, .010, .024)
    for y, x in ((.390, -.02), (-.020, .04)):
        b = [(-1.40 + x, .165), (1.00 + x, .165), (1.16 + x, .150), (1.29 + x, .105), (1.38 + x, .045), (1.41 + x, 0), (1.38 + x, -.045), (1.29 + x, -.105), (1.16 + x, -.150), (1.00 + x, -.165), (-1.40 + x, -.165)]
        zz = pannello([(px, py + y) for px, py in verso_su(b)], le, .050, .040, smusso=.016)
        for px in (-1.28, 1.02):
            sagomato([rett(.050, .330, .004)], .003, pittura("carminio", .04), zz, .001, px + x, y)
    piatta("NEVICA", RIGHTEOUS, -.100, .390, zz, 1.90, .260, pittura("crema", .03), spazio=.03)
    piatta("COLLECTION", RIGHTEOUS, -.060, -.020, zz, 2.00, .230, pittura("giallo", .03))
    piatta("moda · accessori", RIGHTEOUS, 0, -.490, .0502, 1.60, .140, pittura("blu", .04))


@insegna("copertino_il_lume_del_greco")
def f():
    """Trattoria: il candelabro d'ottone a cinque bracci, acceso: la tavola si vede, il conto un po' meno."""
    strada((3.2, 1.6), sole=.6)
    ot = metallo("ottone", .14, .2, .3)
    ca = liscio(col("crema"), .3, .5, .02)
    for s in (-1, 1):
        tubo([(0, -.30, .060), (s * .50, -.42, .060), (s * 1.06, -.34, .060), (s * 1.28, -.10, .060)], .030, ot)
        tubo([(0, -.22, .060), (s * .30, -.28, .060), (s * .56, -.22, .060), (s * .66, -.08, .060)], .026, ot)
    tornito([(0, 0), (.30, .0), (.28, .05), (.10, .10), (.050, .18), (.085, .26), (.045, .36), (.045, .62), (0, .62)], ot, 0, -.74, .070, "Y", 44)
    for x, y in ((-1.28, -.08), (-.66, -.06), (0, -.15), (.66, -.06), (1.28, -.08)):
        tornito([(0, 0), (.040, .0), (.110, .05), (.115, .07), (.05, .075), (0, .075)], ot, x, y, .070, "Y", 30)
    for x, y, h in ((-1.28, -.01, .20), (1.28, -.01, .20), (-.66, .01, .11), (.66, .01, .11), (0, -.08, .14)):
        tornito([(0, 0), (.046, 0), (.046, h - .02), (.03, h), (0, h)], ca, x, y, .070, "Y", 24)
        tornito([(0, 0), (.034, .05), (.040, .09), (.018, .17), (0, .22)], acceso((1., .55, .14), 3.4), x, y + h + .01, .070, "Y", 20)
    scritta("Il Lume del Greco", MARCELLUS, 0, .590, .012, 2.70, .330, liscio(col("bordeaux"), .3, .5, .05), d=.032, grasso=.008, smusso=.004)
    sul_muro("ciceri e tria", MARCELLUS, -.880, -.600, 1.00, .150, pittura("petrolio", .05), peso=700)
    sul_muro("orecchiette", MARCELLUS, .880, -.600, .96, .150, pittura("petrolio", .05), peso=700)


@insegna("copertino_io_e_nonna")
def f():
    """Abbigliamento: la coperta a quadrotti della nonna, all'uncinetto, e il nome cucito in mezzo."""
    strada((3.2, 1.45))
    r = random.Random(3)
    n, m, q = 8, 4, .350
    pal = ("carminio", "giallo", "petrolio", "rosa", "arancio", "verde", "viola", "celeste")
    fo = stoffa("notte", .05, .03)
    sagomato([rett(n * q + .08, m * q * .94 + .06, .06)], .030, fo, .010, .012)
    for j in range(m):
        for k in range(n):
            x, y = (k - (n - 1) / 2) * q, (j - (m - 1) / 2) * q * .94
            if 0 < j < 3 and 0 < k < 7:
                continue
            c = [pal[(k * 3 + j * 5 + i * 3) % 8] for i in range(3)]
            for i, w in enumerate((.300, .215, .130)):
                b = rett(w, w * .94, .030)
                sagomato([b, largo_(b, -.034)[::-1]], .020, stoffa(c[i], .03, .03), .038 + .004 * i, .010, x, y)
            for g in range(8):
                t = math.radians(45 * g)
                sagomato([ovale(.040, .024, 12)], .014, stoffa(c[0], .03, .02), .046 + .0009 * g, .005, x + .028 * math.cos(t), y + .028 * math.sin(t), 45 * g)
    a = rett(6 * q - .02, 2 * q * .94 - .02, .05)
    z = pannello(a, stoffa("crema", .05, .05), .030, .034, smusso=.014)
    cuciti(largo_(a, -.045), stoffa("carminio", .03, .02), z, .060, .006)
    piatta("Io e Nonna", LECKERLI, 0, .070, z, 1.80, .330, stoffa("carminio", .03, .03))
    piatta("moda donna · uomo", JOSEFINO, 0, -.200, z, 1.36, .120, pittura("notte", .03), peso=700)


@insegna("copertino_al_cannetto")
def f():
    """Trattoria: il flauto di Pan fatto con le canne del canneto: nove canne, nove lettere."""
    strada((3.2, 1.55))
    cn = [granuloso(c, tuple(v * .72 for v in c), 9, .006, .55) for c in ((.72, .56, .24), (.64, .52, .20), (.78, .62, .30))]
    sc = liscio((.05, .03, .015), .8, 0, 0)
    q = .310
    for k, t in enumerate("CANNETTO"):
        x = -1.085 + q * k
        h = 1.28 - .088 * k
        tornito([(0, 0), (.120, .0), (.146, .03), (.146, h - .01), (.140, h), (.105, h), (.105, h - .02), (0, h - .02)], cn[k % 3], x, .700 - h, .080, "Y", 30)
        for v in (.34, .74):
            tornito([(.140, 0), (.156, .012), (.140, .024)], cn[(k + 1) % 3], x, .700 - h + h * v - .06, .080, "Y", 30) if abs(.700 - h + h * v - .06 - .28) > .25 else None
    co = corda_((.50, .30, .13))
    for y in (-.065, -.100, .600, .635):
        tubo([(-1.27, y, .236), (1.24, y, .236)], .018, co)
    z = pannello(rett(2.56, .440, .03), vero("dark_wood", .7, forza=.4, luce=1.3), .020, .222, x=0, y=.290, smusso=.006)
    piatta("al Cannetto", YESTER, 0, .290, z, 2.16, .350, pittura("crema", .03), grasso=.008)
    sul_muro("ciceri e tria", JOSEFINO, .900, -.400, .96, .140, pittura("bosco", .05), peso=700)
    sul_muro("orecchiette", JOSEFINO, .960, -.600, .92, .140, pittura("bosco", .05), peso=700)


@insegna("copertino_concept_brigandi_lounge_bar")
def f():
    """Bar: il cappello a punta del brigante, coi nastri e la penna. La borsa o il pasticciotto."""
    strada((3.2, 1.6))
    fe = stoffa((.045, .036, .032), .08, .05)
    a = verso_su(curva([(-1.44, -.16), (-1.10, -.30), (-.4, -.38), (.4, -.38), (1.10, -.30), (1.44, -.16), (1.30, -.08), (.8, -.14), (.56, -.10), (-.56, -.10), (-.8, -.14), (-1.30, -.08)], True, 8))
    c = verso_su(raccorda([(-.92, -.20), (-.34, .60), (-.16, .70), (.18, .70), (.34, .60), (.92, -.20), (-.92, -.20)], .06)[:-1])
    z = pannello(c, fe, .100, .014, smusso=.040)
    f_ = lambda y0, y1, m, zz: sagomato([verso_su([(-.92 + .725 * (y0 + .20), y0), (.92 - .725 * (y0 + .20), y0), (.92 - .725 * (y1 + .20), y1), (-.92 + .725 * (y1 + .20), y1)])], .012, m, zz, .004)
    f_(-.13, -.04, stoffa("carminio", .06, .03), z)
    f_(.42, .47, stoffa("giallo", .06, .03), z)
    f_(.49, .54, stoffa("verde", .06, .03), z)
    sagomato([a], .130, fe, .016, .034)
    for k, n in enumerate(("carminio", "giallo", "verde")):
        tubo([(.86 + .05 * k, -.10, .150), (1.06 + .08 * k, -.36, .120), (.98 + .10 * k, -.58 - .03 * k, .040)], .022, stoffa(n, .05, .03))
    for k in range(20):
        u = k / 19
        x, y = .52 + .52 * u, .20 + .50 * u ** .8
        for s in (-1, 1):
            sagomato([goccia(x, y, .20 * (1 - .45 * u), .042, 46 + s * (46 - 20 * u))], .008, liscio(col("bianco" if k % 5 else "carminio"), .6, .2, .03), .125 + .0012 * (19 - k), .002)
    piatta("BRIGANTI", RYE, 0, .165, z, .98, .250, pittura("crema", .03))
    sul_muro("LOUNGE BAR", RYE, 0, -.545, 1.20, .130, pittura("bordeaux", .05))
    sul_muro("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.715, 1.76, .105, pittura("bosco", .05), peso=700)


@insegna("copertino_san_sebastien")
def f():
    """Vini: l'otre di pelle trafitto come il santo, e da ogni freccia zampilla il primitivo."""
    strada((3.2, 1.5))
    cu = vero("brown_leather", .8, forza=.5, luce=1.4)
    a = verso_su(curva([(-1.20, .20), (-.90, .46), (-.3, .54), (.4, .50), (.84, .34), (1.06, .14), (1.34, .12), (1.34, -.12), (1.06, -.14), (.84, -.34), (.4, -.50), (-.3, -.54), (-.90, -.46), (-1.20, -.20), (-1.28, 0)], True, 8))
    z = pannello(a, cu, .120, .012, smusso=.080)
    sagomato([rett(.100, .300, .03)], .120, corda_((.60, .45, .24)), .020, .030, 1.060, 0)
    sagomato([rett(.120, .200, .03)], .100, vero("dark_wood", .3, forza=.4, luce=1.4), .020, .024, 1.400, 0)
    le, fe, vi = vero("oak_veneer_01", .4, forza=.4, luce=1.3), liscio(col("carminio"), .5, .3, .04), liscio((.30, .008, .03), .08, 1., 0)
    for x, y, g, l in ((-.98, .28, 128, .50), (-.34, .44, 104, .36), (.36, .42, 74, .38), (.84, .22, 48, .50), (-1.00, -.26, 222, .46)):
        t = math.radians(g)
        x1, y1 = x + l * math.cos(t), y + l * math.sin(t)
        x1, y1 = max(-1.42, min(1.42, x1)), max(-.66, min(.66, y1))
        tubo([(x, y, .100), (x1, y1, .150)], .012, le, morbido=False)
        for j in range(3):
            d = .04 + .045 * j
            for s in (-1, 1):
                px, py = x1 - d * math.cos(t), y1 - d * math.sin(t)
                sagomato([goccia(px, py, .100, .036, g + s * 36)], .006, fe, .148, .002)
    for x, y, h in ((-.62, -.47, .14), (.14, -.51, .11), (.62, -.43, .20)):
        tubo([(x, y, .060), (x + .02, y - h * .6, .050), (x + .01, y - h, .030)], .016, vi)
        tornito([(0, 0), (.030, .01), (.034, .03), (.012, .075), (0, .09)], vi, x + .01, y - h - .03, .034, "Y", 18)
    piatta("San Sebastièn", OLEO, -.100, .080, z, 1.62, .350, pittura("crema", .03))
    piatta("negroamaro · primitivo", OLEO, -.100, -.210, z, 1.30, .140, pittura("giallo", .03))


@insegna("copertino_la_antica_locanda")
def f():
    """Locanda: il letto d'ottone già fatto, coi cuscini gonfi. Chi mangia troppo resta."""
    strada((3.2, 1.35))
    ot = metallo("ottone", .15, .15, .25)
    for s in (-1, 1):
        h = 1.16 if s < 0 else .92
        for x in (s * 1.420, s * 1.300):
            tubo([(x, -.62, .060), (x, -.62 + h, .060)], .026, ot, morbido=False)
            tornito([(0, 0), (.026, 0), (.052, .03), (.052, .06), (.02, .09), (0, .095)], ot, x, -.62 + h, .060, "Y", 24)
        for y in (.30, .10, -.10):
            tubo([(s * 1.42, y, .060), (s * 1.30, y, .060)], .014, ot, morbido=False)
    sagomato([rett(2.56, .160, .03)], .080, vero("dark_wood", .8, forza=.4, luce=1.4), .012, .014, 0, -.480)
    b = verso_su(curva([(-1.24, -.44), (-1.26, .14), (-1.0, .22), (-.3, .27), (.5, .25), (1.1, .20), (1.26, .10), (1.25, -.44), (.9, -.50), (.55, -.45), (.2, -.50), (-.15, -.45), (-.5, -.50), (-.85, -.45)], True, 6))
    z = pannello(b, stoffa("carminio", .1, .04), .110, .016, smusso=.056)
    for w, x, g, dz in ((.640, -.900, 9, 0), (.600, -.460, -4, .022)):
        sagomato([rett(w, .270, .11)], .090, stoffa("bianco", .1, .03), .014 + dz, .044, x, .360, g)
    ritaglia([[(-2, .085), (2, .085), (2, .160), (-2, .160)]], b, stoffa("crema", .1, .03), z - .002, d=.004, bordo=-.060)
    piatta("L'Antica Locanda", YESTER, 0, -.100, z, 2.16, .270, pittura("crema", .03), grasso=.006)
    piatta("cucina salentina", JOSEFINO, 0, -.325, z, 1.30, .125, pittura("giallo", .03), peso=700)


@insegna("copertino_la_sbiadita")
def f():
    """Lavanderia: il nome perde il colore lettera dopo lettera, e il colore è tutto per terra."""
    strada((3.2, 1.5))
    sc, ch = (.42, .015, .045), (.84, .74, .72)
    t, f_ = "SBIADITA", ALFA
    w = (.36, .38, .21, .40, .39, .21, .37, .40)
    x = -1.400
    tot = sum(w)
    k_ = 2.80 / tot
    for k, c in enumerate(t):
        u = k / 7
        m = liscio(tuple(a + (b - a) * u ** .8 for a, b in zip(sc, ch)), .3, .5, .04)
        xc = x + w[k] * k_ / 2
        scritta(c, f_, xc, .130, .012, w[k] * k_ - .030, .500, m, d=.060, smusso=.010)
        if k < 7:
            for j, (d, h) in enumerate(((-.08, .20), (.07, .32))):
                h = h * (1 - .45 * u) * (1 if (k + j) % 2 else .7)
                tubo([(xc + d, -.110, .030), (xc + d, -.110 - h, .024)], .015, m)
                tornito([(0, 0), (.020, .008), (.024, .026), (.010, .06), (0, .07)], m, xc + d, -.125 - h, .024, "Y", 16)
        x += w[k] * k_
    scritta("La", LOBSTER, -1.160, .550, .012, None, .260, liscio(sc, .3, .5, .04), d=.030, smusso=.004)
    a = verso_su(curva([(-1.44, -.58), (-1.0, -.46), (-.3, -.50), (.4, -.45), (1.1, -.50), (1.45, -.58), (1.1, -.69), (.3, -.66), (-.5, -.70), (-1.1, -.68)], True, 8))
    z = pannello(a, liscio(sc, .06, 1., 0), .016, .010, smusso=.008)
    piatta("lavaggio · stiro", LOBSTER, 0, -.575, z, 1.20, .150, pittura("crema", .02))


@insegna("copertino_taremi")
def f():
    """Abbigliamento: lo xilofono dei bambini: ta, re, mi, una lettera per tasto, e le due bacchette."""
    strada((3.2, 1.55))
    le = vero("oak_veneer_01", .7, forza=.4, luce=1.2)
    for s in (-1, 1):
        sagomato([verso_su([(-1.42, .10 + s * .36 + .055), (1.42, .10 + s * .22 + .055), (1.42, .10 + s * .22 - .055), (-1.42, .10 + s * .36 - .055)])], .040, le, .012, .010)
    cl = ("carminio", "arancio", "giallo", "verde", "petrolio", "viola")
    for k, t in enumerate("TAREMÌ"):
        x, h = -1.175 + .470 * k, 1.20 - .085 * k
        z = pannello(rett(.400, h, .06), liscio(col(cl[k]), .15, .8, .04), .040, .054, x=x, y=.100, smusso=.016)
        for s in (-1, 1):
            borchia(x, .100 + s * (h / 2 - .075), z, .026, metallo("alluminio", .15))
        piatta(t, FREDOKA, x, .100, z, .32, .430, pittura("crema" if t not in "R" else "bordeaux", .02), peso=700)
    sul_muro("abiti · maglie · jeans", FREDOKA, -.420, -.650, 1.80, .150, pittura("petrolio", .05), peso=700)
    for p, q in (((.76, -.57), (1.44, -.40)), ((.92, -.66), (1.46, -.54))):
        tubo([(p[0], p[1], .130), (q[0], q[1], .130)], .016, le, morbido=False)
        tornito([(0, 0), (.055, .03), (.070, .07), (.055, .11), (0, .14)], liscio(col("bordeaux"), .2, .8, .03), p[0], p[1], .070, "Z", 26)


@insegna("copertino_scarpette_rosse")
def f():
    """Abbigliamento: le scarpette da ballo rosse, coi nastri sciolti. Da sole stanno ferme."""
    strada((3.2, 1.55))
    ra, na = liscio(col("carminio"), .22, .7, .03), liscio(col("rosso"), .25, .6, .03)
    for cx, g, dz in ((-1.00, 74, 0), (-.72, 100, .034)):
        b = curva([(-.62, .02), (-.56, .13), (-.30, .155), (.10, .165), (.46, .125), (.62, .05), (.64, -.05), (.46, -.125), (.10, -.155), (-.30, -.15), (-.56, -.12)], True, 7)
        sagomato([spostata(verso_su(b), cx, .0, -g)], .060, ra, .012 + dz, .028)
        o = curva([(-.52, .01), (-.44, .085), (-.16, .100), (.04, .06), (.08, 0), (.04, -.06), (-.16, -.095), (-.44, -.080)], True, 6)
        sagomato([spostata(verso_su(o), cx, .0, -g)], .004, stoffa("cipria", .05, .03), .0722 + dz, .001)
        a = [(x * math.cos(math.radians(-g)) - y * math.sin(math.radians(-g)) + cx, x * math.sin(math.radians(-g)) + y * math.cos(math.radians(-g))) for x, y in o]
        tubo([(x, y, .076 + dz) for x, y in a], .010, na, True)
    tubo([(-1.10, .46, .100), (-.84, .66, .090), (-.40, .68, .060), (.10, .58, .040), (.60, .66, .040), (1.10, .58, .040), (1.44, .66, .040)], .020, na)
    tubo([(-.60, .44, .120), (-.44, .30, .100), (-.34, -.30, .050), (-.10, -.56, .040), (.50, -.50, .040), (1.00, -.60, .040), (1.44, -.50, .040)], .020, na)
    scritta("Scarpette", PARISIENNE, .560, .290, .012, 1.66, .420, liscio(col("carminio"), .25, .6, .04), d=.030, grasso=.014, smusso=.004)
    scritta("Rosse", PARISIENNE, .560, -.060, .012, 1.10, .340, liscio(col("carminio"), .25, .6, .04), d=.030, grasso=.014, smusso=.004)
    sul_muro("abiti · maglie · jeans", JOSEFINO, .560, -.350, 1.60, .140, pittura("petrolio", .05), peso=700)


@insegna("copertino_riro")
def f():
    """Parrucchiera: l'arricciacapelli coricato, e la ciocca che ne esce fa ri, ri, rò."""
    strada((3.2, 1.45))
    vi, ne = liscio(col("viola"), .15, .8, .04), liscio((.04, .04, .045), .35, .5, .05)
    z = pannello(verso_su(raccorda([(-1.28, .20), (-.20, .25), (-.20, -.25), (-1.28, -.20), (-1.28, .20)], .09)[:-1]), vi, .110, .014, y=.300, smusso=.050)
    tubo([(-1.28, .30, .060), (-1.44, .28, .050), (-1.46, .0, .030), (-1.38, -.40, .024), (-1.46, -.70, .024)], .022, ne)
    sagomato([rett(.100, .400, .04)], .120, ne, .012, .030, -.150, .300)
    tubo([(-.12, .300, .120), (1.28, .300, .120)], .090, metallo("alluminio", .08, .1, .1), morbido=False)
    ca = [liscio(tinta(c), .2, .8, .02) for c in ("#8a4a1c", "#a55e26")]
    p = []
    for j in range(140):
        u = j / 139
        t = 2 * math.pi * 7 * u
        p.append((.06 + .96 * u, .300 + .150 * math.cos(t), .120 + .150 * math.sin(t)))
    tubo(p, .040, ca[0])
    tubo([(1.02, .15, .10), (1.16, -.02, .07), (1.30, -.20, .05), (1.20, -.36, .05), (1.32, -.52, .05), (1.22, -.64, .05)], .038, ca[1])
    piatta("taglio · piega", JOSEFINO, -.730, .300, z, .86, .120, pittura("crema", .03), peso=700)
    scritta("Rirò", LOBSTER, -.060, -.300, .012, 1.90, .560, liscio(col("viola"), .25, .6, .05), d=.040, smusso=.006)


@insegna("copertino_le_buone_maniere")
def f():
    """Tabacchi: il papillon buono. Di qua «le buone», di là «maniere», e al nodo si dice permesso."""
    strada((3.2, 1.4))
    st, sc = stoffa("bordeaux", .08, .03), stoffa((.13, .010, .022), .08, .03)
    for s in (-1, 1):
        b = curva([(.10, .15), (.50, .36), (1.05, .54), (1.40, .50), (1.47, .20), (1.44, -.02), (1.47, -.24), (1.40, -.54), (1.05, -.56), (.50, -.38), (.10, -.15)], False, 6)
        z = pannello([(s * x, y + .08) for x, y in verso_su(b)] if s > 0 else verso_su([(-x, y + .08) for x, y in b]), st, .070, .012, smusso=.044)
        for y0, y1 in ((.07, .25), (.0, .04), (-.06, -.20)):
            sagomato([verso_su([(s * .14, .08 + y0 + .014), (s * .14, .08 + y0 - .014), (s * .44, .08 + y1)])], .003, sc, z, .001)
    sagomato([rett(.290, .400, .08)], .120, st, .014, .050, 0, .080)
    for x in (-.06, .05):
        sagomato([spostata(verso_su([(-.008, -.15), (.008, -.15), (.004, .15), (-.004, .15)]), x, .080, 4)], .004, sc, .133, .001)
    piatta("Le Buone", LOBSTER, -.880, .080, z, 1.00, .300, pittura("crema", .03))
    piatta("Maniere", LOBSTER, .880, .080, z, 1.00, .300, pittura("crema", .03))
    sul_muro("sali e tabacchi", LOBSTER, 0, -.590, 1.50, .180, pittura("bordeaux", .05))


@insegna("copertino_la_canna")
def f():
    """Trattoria: il bastone da passeggio del nonno, di canna, col manico curvo e la punta di gomma."""
    strada((3.2, 1.1))
    ba = vero("stained_pine", .9, forza=.5, luce=1.2)
    sagomato([verso_su(raccorda([(-1.34, .165), (.92, .165), (.92, -.205), (-1.34, -.205), (-1.34, .165)], .03)[:-1])], .100, ba, .014, .045)
    tubo([(.90, .0, .080), *[(.92 + .44 * math.sin(math.pi * j / 16), .0 - .215 + .215 * math.cos(math.pi * j / 16), .080) for j in range(1, 17)], (.62, -.432, .080), (.52, -.40, .080)], .082, ba)
    for x in (-.86, .50):
        sagomato([rett(.050, .410, .02)], .116, ba, .012, .020, x, -.020)
    sagomato([rett(.120, .410, .04)], .120, liscio((.04, .04, .045), .6, .3, .05), .012, .030, -1.400, -.020)
    sagomato([rett(.060, .400, .02)], .116, metallo("ottone", .15, .1, .2), .012, .020, .820, -.020)
    piatta("LA CANNA", CHANGO, -.180, -.015, .1145, 1.20, .260, pittura("crema", .03))
    sul_muro("ciceri e tria · orecchiette", JOSEFINO, -.400, -.380, 1.70, .140, pittura("bordeaux", .05), peso=700)


@insegna("copertino_vista_leone")
def f():
    """Ottica: la criniera del leone, pettinata col vento, e gli occhiali. Il leone è andato a leggere."""
    strada((3.2, 1.1))
    r = random.Random(9)
    cc = [liscio(tinta(c), .5, .4, .03) for c in ("#8a4512", "#a8601c", "#c98328", "#6b330d")]
    for j, (a, b, l) in enumerate(((1.02, .24, .46), (.94, .20, .38), (.86, .15, .30))):
        n = 62 - 8 * j
        for k in range(n):
            t = 2 * math.pi * (k + .5 * (j % 2)) / n
            x, y = a * math.cos(t), b * math.sin(t)
            g = math.degrees(math.atan2(math.sin(t) * 1.0, math.cos(t) * 1.3)) + r.uniform(-9, 9) + 10
            ll = l * r.uniform(.82, 1.0) * (.62 + .38 * abs(math.cos(t)))
            x1, y1 = x + ll * math.cos(math.radians(g)), y + ll * math.sin(math.radians(g))
            if abs(y1) > .505:
                ll *= max(.3, (.505 - abs(y)) / max(.01, abs(y1) - abs(y)))
            sagomato([goccia(x, y, ll, .120, g)], .026, cc[(k * 5 + j) % 4], .012 + .022 * j + .004 * (k % 3) + .00005 * k, .010)
    z = .090
    ne = liscio((.035, .03, .03), .12, .9, .03)
    for s, t in ((-1, "Vista"), (1, "Leone")):
        b = spostata(rett(.960, .580, .20), s * .540, 0)
        sagomato([largo_(b, .050), b[::-1]], .050, ne, z, .018)
        zt = pannello(b, liscio(col("crema"), .08, .9, .02), .012, z, smusso=.003)
        piatta(t, OLEO, s * .540, .050, zt, .80, .300, pittura("bordeaux", .03))
        piatta("occhiali" if s < 0 else "lenti", JOSEFINO, s * .540, -.170, zt, .56 if s < 0 else .34, .110, pittura("petrolio", .03), peso=700)
    sagomato([rett(.100, .060, .02)], .050, ne, z, .016, 0, .080)


@insegna("copertino_buonuomo")
def f():
    """Rosticceria: la fetta di parmigiana di profilo, a strati: una riga di melanzana, una di sugo, una di bontà."""
    strada((3.2, 1.45))
    r = random.Random(10)
    su, me, fo = liscio(col("carminio"), .2, .8, .03), liscio((.16, .05, .13), .3, .6, .04), granuloso((.92, .72, .36), (.80, .50, .16), 12, .012, .5)
    def strato(y, h, m, d, a=1.30, s=.014):
        up = [(x / 100, y + h / 2 + r.uniform(-s, s)) for x in range(int(-a * 100), int(a * 100) + 1, 13)]
        gi = [(x, y - h / 2 + r.uniform(-s, s)) for x, _ in up[::-1]]
        sagomato([verso_su(curva(up + gi, True, 4))], d, m, .012, .020)
    strato(-.540, .150, me, .090, 1.36)
    strato(-.430, .100, su, .080, 1.38)
    strato(-.345, .085, liscio(col("crema"), .3, .5, .03), .094, 1.34)
    strato(.335, .085, liscio(col("crema"), .3, .5, .03), .094, 1.34)
    strato(.420, .110, su, .080, 1.37)
    strato(.545, .190, fo, .110, 1.36, .026)
    for k in range(7):
        x = -1.10 + .36 * k
        tubo([(x, .46, .110), (x + .02, .34 - .05 * (k % 3), .112)], .030, liscio(col("crema"), .2, .8, .02))
    for x, g in ((-.14, 20), (.06, 160), (-.02, 90)):
        sagomato([goccia(-.02, .575, .17, .10, g)], .014, liscio((.05, .24, .06), .35, .5, .03), .124, .005)
    z = pannello(rett(2.66, .580, .10), me, .100, .012, y=.0, smusso=.040)
    piatta("Buonuomo", CHANGO, 0, .070, z, 2.20, .290, pittura("crema", .03))
    piatta("rustici · parmigiana", CHANGO, 0, -.165, z, 1.60, .120, pittura("giallo", .03))


@insegna("copertino_gif_animata")
def f():
    """Abbigliamento: la gruccia che dondola, sei fotogrammi uno sull'altro, e ricomincia sempre da capo."""
    strada((3.2, 1.55))
    cx, cy = 0, .700
    for k in range(7):
        g = -21 + 7 * k
        u = abs(k - 3) / 3
        m = liscio(tuple(a + (b - a) * u * .8 for a, b in zip(col("fucsia"), (.70, .60, .44))), .3, .5, .03)
        zz = .066 - .016 * abs(k - 3) + (.006 if k > 3 else 0)
        b = [(0, -.14), (.98, -.60), (1.02, -.68), (.96, -.72), (-.96, -.72), (-1.02, -.68), (-.98, -.60)]
        d = [(0, -.235), (.80, -.63), (-.80, -.63)]
        R = lambda p: [(cx + x * math.cos(math.radians(g)) - y * math.sin(math.radians(g)), cy + x * math.sin(math.radians(g)) + y * math.cos(math.radians(g))) for x, y in p]
        sagomato([verso_su(R(raccorda(b + [b[0]], .03)[:-1])), verso_su(R(d))[::-1]], .005, m, zz, .004)
        h = [(0, -.14), (0, -.06), (.05, -.03), (.05, .03), (0, .05), (-.04, .02)]
        tubo([(x, y, zz + .008) for x, y in R(h)], .012, metallo("alluminio", .2, .1, .2) if k == 3 else m)
    sf = pannello(rett(2.50, .400, .06), liscio((.05, .05, .06), .3, .5, .04), .030, .084, y=-.330, smusso=.008)
    piatta("GIF ANIMATA", PIXEL, 0, -.330, sf, 2.24, .270, pittura("giallo", .02))
    sul_muro("moda · accessori", PIXEL, 0, -.660, 1.70, .130, pittura("bordeaux", .05))


@insegna("copertino_le_mille_e_due_notti")
def f():
    """Fiori: la babbuccia della sultana, ricamata d'oro, e dentro ci ha messo i fiori."""
    strada((3.2, 1.55))
    ve = stoffa("viola", .1, .04)
    a = verso_su(curva([(-1.30, .10), (-1.02, .14), (-.50, .08), (.10, .10), (.66, -.02), (1.06, -.16), (1.28, -.02), (1.30, .22), (1.20, .36), (1.08, .30), (1.16, .22), (1.26, .24), (1.40, .32), (1.47, .0), (1.36, -.30), (1.06, -.52), (.5, -.62), (-.7, -.62), (-1.24, -.58), (-1.38, -.34)], True, 7))
    r = random.Random(4)
    fg = liscio((.06, .22, .06), .5, .3, .05)
    for k in range(34):
        x = r.uniform(-1.16, -.10)
        sagomato([goccia(x, .06, r.uniform(.30, .60), .11, r.uniform(50, 130))], .012, fg, .012 + .0006 * k, .004)
    for k, (x, y, q, c) in enumerate(((-1.06, .34, .15, "carminio"), (-.76, .50, .17, "giallo"), (-.42, .54, .15, "rosa"), (-.14, .36, .15, "arancio"), (-.60, .26, .14, "bianco"), (-.92, .18, .11, "fucsia"), (-.30, .18, .11, "carminio"))):
        sagomato([cerchio(q * .80, 30)], .010, liscio(tuple(v * .6 for v in col(c)), .5, .3, .03), .034, .002, x, y)
        for j in range(3):
            for p in range(8 - j):
                t = 2 * math.pi * (p + .5 * j) / (8 - j)
                d = q * (.62 - .2 * j)
                sagomato([ovale(q * .66, q * .46, 14)], .012, liscio(tuple(v * (1 - .12 * j) for v in col(c)), .5, .3, .03), .040 + .012 * j + .0013 * p, .004, x + d * math.cos(t), y + d * math.sin(t), math.degrees(t))
        sagomato([cerchio(q * .20, 18)], .016, liscio(col("giallo" if c != "giallo" else "mattone"), .5, .3, .03), .082, .006, x, y)
    z = pannello(a, ve, .090, .020, smusso=.044)
    oro = metallo("oro", .2, .1, .2)
    tubo([(x, y, z) for x, y in curva([(-1.26, .06), (-.98, .09), (-.50, .035), (.08, .05)], False, 6)], .016, oro)
    sagomato([verso_su(curva([(-1.30, -.56), (-.7, -.57), (.5, -.57), (1.04, -.47), (1.06, -.53), (.5, -.64), (-.7, -.65), (-1.28, -.62)], True, 6))], .100, oro, .016, .016)
    borchia(1.100, .310, .100, .066, oro)
    for k in range(9):
        tubo([(1.11 + .010 * (k - 4), .27, .090), (1.11 + .016 * (k - 4), .06, .080)], .006, liscio(col("giallo"), .5, .3, .03))
    piatta("Le Mille e Due Notti", LOBSTER, -.170, -.190, z, 1.96, .290, pittura("crema", .03))
    piatta("fiori · piante", LOBSTER, -.170, -.440, z, 1.00, .140, pittura("giallo", .03))


@insegna("copertino_dello_sgabello")
def f():
    """Bar: lo sgabello col sedile di mezza arancia. Ci si siede un minuto, giusto il tempo della spremuta."""
    strada((3.2, 1.6))
    cx, cy, q = 0, .68, 1.30
    me = [(q * 1.06 * math.cos(math.pi + math.pi * j / 60), cy + .86 * math.sin(math.pi + math.pi * j / 60)) for j in range(61)]
    le = vero("oak_veneer_01", .6, forza=.4, luce=1.1)
    for x0, x1 in ((-.86, -1.16), (0, 0), (.86, 1.16)):
        sagomato([verso_su([(x0 - .065, .10), (x0 + .065, .10), (x1 + .050, -.76), (x1 - .050, -.76)])], .070, le, .012, .018)
    sagomato([rett(2.06, .070, .02)], .050, le, .020, .014, 0, -.560)
    z = pannello(verso_su(me), liscio(col("arancio"), .3, .5, .06), .090, .030, smusso=.020)
    sc = lambda k: [(px * k, cy - .012 + (py - cy) * k) for px, py in me]
    sagomato([verso_su(sc(.945))], .004, liscio(col("crema"), .4, .4, .03), z, .001)
    for k in range(8):
        t0, t1 = math.pi * (1 + (k + .07) / 8), math.pi * (1 + (k + .93) / 8)
        b = [(.10 * math.cos((t0 + t1) / 2), cy - .05 + .07 * math.sin((t0 + t1) / 2))] + [(q * .965 * math.cos(t0 + (t1 - t0) * j / 10), cy - .035 + .745 * math.sin(t0 + (t1 - t0) * j / 10)) for j in range(11)]
        sagomato([verso_su(raccorda(b + [b[0]], .02)[:-1])], .010, liscio((.96, .46, .05), .1, .9, .02), z + .004, .005)
    zt = pannello(rett(2.10, .330, .10), liscio(col("crema"), .25, .6, .04), .016, z + .016, y=.330, orlo=liscio(col("bosco"), .3, .5, .04), largo=.018, smusso=.004)
    piatta("dello Sgabello", LOBSTER, 0, .335, zt, 1.80, .280, pittura("bosco", .03))
    sul_muro("colazioni", LOBSTER, -.480, -.330, .76, .170, pittura("bosco", .05))
    sul_muro("centrifugati", LOBSTER, .480, -.330, .78, .170, pittura("bosco", .05))


@insegna("copertino_ravioli_moda")
def f():
    """Abbigliamento: la borsetta di pasta fresca: un raviolo col manico, la catenella e il ripieno firmato."""
    strada((3.2, 1.6))
    pa = granuloso((.90, .74, .42), (.78, .58, .26), 18, .006, .7)
    b = []
    w, h, p = 1.28, .500, .082
    def dente(x0, y0, x1, y1):
        l = math.hypot(x1 - x0, y1 - y0)
        k = int(l / p)
        for j in range(k):
            for u, d in ((0, 0), (.25, .026), (.5, .034), (.75, .026)):
                v = (j + u) / k
                b.append((x0 + (x1 - x0) * v + (y1 - y0) / l * d, y0 + (y1 - y0) * v - (x1 - x0) / l * d))
    for q0, q1 in (((-w, -h), (w, -h)), ((w, -h), (w, h)), ((w, h), (-w, h)), ((-w, h), (-w, -h))):
        dente(*q0, *q1)
    z = pannello([(x, y - .210) for x, y in verso_su(b)], pa, .040, .012, smusso=.014)
    c = spostata(rett(2.08, .680, .22), 0, -.210)
    z2 = pannello(c, pa, .060, z - .010, smusso=.050)
    oro = metallo("oro", .15, .1, .2)
    for s in (-1, 1):
        sagomato([cerchio(.070, 30), cerchio(.044, 30)[::-1]], .024, oro, .050, .008, s * .720, .330)
    m = [(-.72, .36), (-.62, .58), (-.30, .71), (.30, .71), (.62, .58), (.72, .36)]
    m = curva(m, False, 5)
    for q0, q1 in zip(m, m[1:]):
        catena((*q0, .060), (*q1, .060), oro, .070, .012)
    sagomato([cerchio(.060, 30)], .030, oro, z, .012, 0, .235)
    piatta("Ravioli Moda", OLEO, 0, -.140, z2, 1.80, .330, pittura("bordeaux", .03))
    piatta("moda · accessori", OLEO, 0, -.405, z2, 1.16, .140, pittura("bosco", .03))


@insegna("copertino_over_the_tap")
def f():
    """Rosticceria: il rubinetto d'ottone, e invece dell'acqua scende la mozzarella."""
    strada((3.2, 1.55))
    ot = metallo("ottone", .14, .2, .35)
    z = pannello(verso_su(curva([(-1.10, .24), (.50, .24), (1.06, .20), (1.34, -.06), (1.38, -.30), (.98, -.30), (.92, -.14), (.74, -.10), (-1.10, -.14)], True, 6)), ot, .120, .020, smusso=.056)
    sagomato([rett(.130, .600, .03)], .140, ot, .012, .030, -1.180, .050)
    sagomato([rett(.120, .480, .02)], .130, ot, .012, .020, -1.400, .050)
    scatola(.24, .24, .10, ot, -1.300, .050, .012, .010)
    sagomato([rett(.500, .090, .03)], .140, ot, .020, .026, 1.180, -.320)
    sagomato([rett(.150, .240, .02)], .110, ot, .026, .024, -.060, .330)
    ro = liscio(col("carminio"), .15, .8, .04)
    sagomato([rett(1.06, .130, .06)], .100, ro, .030, .034, -.060, .480)
    for s in (-1, 1):
        tornito([(0, 0), (.090, .0), (.096, .05), (.07, .09), (0, .10)], ro, -.060 + s * .520, .480, .040, "Z", 30)
    mo = liscio(col("crema"), .15, .9, .02)
    sagomato([verso_su(curva([(1.00, -.34), (1.36, -.34), (1.33, -.48), (1.38, -.62), (1.28, -.70), (1.20, -.58), (1.14, -.52), (1.08, -.64), (1.00, -.60), (1.03, -.46)], True, 6))], .050, mo, .030, .022)
    zt = pannello(rett(1.70, .300, .06), liscio(col("crema"), .2, .7, .04), .012, z, x=-.180, y=.050, orlo=ro, largo=.018, smusso=.003)
    piatta("OVER THE TAP", BEBAS, -.180, .050, zt, 1.56, .250, pittura("bordeaux", .03))
    sul_muro("pizze · rustici", BEBAS, -.300, -.340, 1.30, .190, pittura("bordeaux", .05))
    sul_muro("panzerotti", BEBAS, -.300, -.600, 1.00, .190, pittura("bosco", .05))


costruisci_tutte()
