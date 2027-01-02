"""Le insegne di Nardò, decima parte (novantacinquesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_gli_artigli")
def f():
    """Rosticceria: il rustico leccese con tre unghiate. Non è stato il gatto: è stato il primo della fila, che aveva fame dalle undici."""
    strada((3.2, 1.6))
    cx = -.800
    sf = [granuloso(a, b, 26, .010, .5) for a, b in (((.86, .56, .22), (.66, .36, .10)), ((.78, .46, .16), (.56, .28, .08)))]
    sagomato([cerchio(.740, 90)], .070, sf[1], .012, .030, cx, 0)
    z = pannello(cerchio(.560, 90), sf[0], .150, .030, x=cx, smusso=.090)
    for k in range(40):
        t = 2 * math.pi * k / 40
        sagomato([rett(.110, .016, .007)], .010, sf[0], .078, .004, cx + .655 * math.cos(t), .655 * math.sin(t), math.degrees(t))
    for k in range(3):
        x = cx - .24 + .24 * k
        h = (.40, .46, .40)[k]
        p = [(x + .10, h), (x + .075, .05), (x - .02, -h), (x - .10, -h * .95), (x - .030, .02), (x + .05, h * .96)]
        a = verso_su(curva(p, True, 6))
        sagomato([largo_(a, .016)], .006, sf[1], z - .002, .002)
        sagomato([a], .006, liscio(tinta("#b5281a"), .15, .9, .01), z + .003, .002)
        sagomato([verso_su([(u * .5 + x * .5 + .0, v * .72) for u, v in a])], .006, liscio(tinta("#fff3d6"), .2, .8, .01), z + .008, .002)
    scritta("Gli", LOBSTER, .560, .490, .012, .70, .310, liscio(col("bordeaux"), .2, .7, .04), d=.042, smusso=.006)
    scritta("Artigli", LOBSTER, .760, .080, .012, 1.40, .460, liscio(col("bordeaux"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("rustici", JOSEFINO, .760, -.360, .86, .210, pittura("bosco", .05), peso=700)
    sul_muro("parmigiana", JOSEFINO, .760, -.610, 1.20, .200, pittura("bosco", .05), peso=700)


@insegna("nardo_cibo_cafe")
def f():
    """Caffè: la forchetta che infilza un chicco. Per chi il caffè lo considera un piatto unico, con contorno di cornetto."""
    strada((3.2, 1.3))
    ac = metallo("alluminio", .10, .05, .1)
    a = verso_su(raccorda([(-1.46, -.12), (.10, -.06), (.24, -.20), (.44, -.24), (.44, .30), (.24, .26), (.10, .12), (-1.46, .18), (-1.46, -.12)], .05)[:-1])
    z = pannello(a, ac, .050, .050, smusso=.020)
    for k in range(4):
        y = -.205 + .157 * k
        sagomato([verso_su([(.42, y - .030), (1.32, y - .020), (1.46, y), (1.32, y + .020), (.42, y + .030)])], .040, ac, .060, .012)
    c = ovale(.880 / 2, .620 / 2, 70)
    zc = pannello(c, liscio(tinta("#5a2f18"), .22, .8, .04), .140, .040, x=.920, y=.030, gradi=-14, smusso=.080)
    p = spostata(curva([(-.40, .03), (-.20, -.06), (0, .0), (.20, .07), (.40, -.02)], False, 8), .920, .030, -14)
    tubo([(x, y, zc - .004 - .09 * ((x - .92) / .42) ** 2) for x, y in p], .022, liscio(tinta("#24100a"), .6, .3, 0))
    piatta("Cibo Cafè", LILITA, -.660, .030, z + .002, 1.34, .225, pittura("bordeaux", .02))
    sul_muro("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.500, 2.70, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_sammartino_bottega")
def f():
    """Bevande: il mantello di san Martino, tagliato in due con la spada. Metà al povero, metà alla cantina: a novembre ogni mosto è vino."""
    strada((3.2, 1.6))
    st = stoffa("bordeaux", .05, .03)
    pl = liscio(tinta("#4c1420"), .8, .1, .02)
    for s in (-1, 1):
        a = curva([(s * .16, .56), (s * .60, .60), (s * .96, .44), (s * 1.24, .0), (s * 1.44, -.46), (s * 1.10, -.56), (s * .76, -.48), (s * .44, -.58), (s * .30, -.52)], False, 8) + [(s * (.26 - .02 * (k % 2)), -.46 + .100 * k) for k in range(10)]
        z = pannello(verso_su(a), st, .060, .012, smusso=.026)
        for x0, x1 in ((.70, .78), (.98, 1.12)):
            tubo([(s * x0, .42 if x0 < .8 else .26, z - .002), (s * (x0 + x1) / 2 + s * .02, -.02, z), (s * x1, -.46, z - .006)], .010, pl)
        borchia(s * .30, .50, z, .060, metallo("oro", .1))
    ac = metallo("alluminio", .08)
    sagomato([verso_su([(-.055, .52), (.055, .52), (.045, -.60), (0, -.755), (-.045, -.60)])], .040, ac, .030, .016)
    sagomato([rett(.400, .060, .03)], .070, metallo("oro", .1), .024, .018, 0, .530)
    sagomato([rett(.060, .160, .02)], .060, liscio(col("marrone"), .6, .3, .02), .024, .016, 0, .640)
    piatta("Samm", LOBSTER, -.690, .130, z + .016, .80, .300, pittura("crema", .02))
    piatta("artino", LOBSTER, .710, .120, z + .016, .80, .300, pittura("crema", .02))
    piatta("bottega", JOSEFINO, -.760, -.200, z + .016, .74, .150, pittura("giallo", .02), peso=700)
    piatta("vini", JOSEFINO, .780, -.200, z + .016, .44, .150, pittura("giallo", .02), peso=700)


@insegna("nardo_mezzo_tondo")
def f():
    """Tabacchi: la fiche del casinò tagliata a metà. Chi ha puntato tutto sul rosso ha vinto mezza fiche, e mezza birra."""
    strada((3.2, 1.6))
    def mezzo(r0, r1, a0=0, a1=180, n=50):
        y0 = -.740
        g = [math.radians(a0 + (a1 - a0) * k / n) for k in range(n + 1)]
        p = [(r1 * math.cos(t), y0 + r1 * math.sin(t)) for t in g]
        return verso_su(p + ([(r0 * math.cos(t), y0 + r0 * math.sin(t)) for t in g[::-1]] if r0 else [(0, y0)] if a1 - a0 < 180 else []))
    sagomato([mezzo(0, 1.460)], .110, liscio(col("carminio"), .18, .85, .03), .012, .024)
    for k in range(6):
        sagomato([mezzo(1.130, 1.440, 7.5 + 30 * k, 22.5 + 30 * k, 10)], .004, liscio(col("crema"), .3, .7, .03), .121, .001)
    sagomato([mezzo(1.060, 1.100)], .006, metallo("oro", .1), .121, .002)
    sagomato([mezzo(0, 1.040)], .008, liscio(tinta("#f4ead0"), .3, .7, .03), .121, .002)
    piatta("MEZZO", ALFA, 0, -.080, .131, 1.06, .270, pittura("notte", .02))
    piatta("TONDO", ALFA, 0, -.380, .131, 1.40, .290, pittura("carminio", .02))
    piatta("tabacchi · giochi · ricariche", JOSEFINO, 0, -.630, .131, 1.72, .125, pittura("notte", .02), peso=700)


@insegna("nardo_lo_sbizzico")
def f():
    """Ristorante: il filone spizzicato tornando a casa. Era un chilo giusto: il resto l'ha avuto il passero, dice lui."""
    strada((3.2, 1.1))
    cr, mo = granuloso((.74, .44, .17), (.54, .28, .09), 14, .016, .75), granuloso((.97, .90, .72), (.86, .75, .52), 22, .014, .95)
    a = [(-1.44, .04), (-1.34, .30), (-1.00, .42), (-.40, .46), (.30, .44), (.66, .38), (.56, .22), (.72, .10), (.60, -.06), (.74, -.18), (.56, -.30), (.10, -.33), (-.60, -.34), (-1.20, -.28), (-1.40, -.14)]
    z = pannello(verso_su(curva(a, True, 5)), cr, .170, .012, smusso=.080)
    b = [(.40, .36), (.60, .33), (.52, .22), (.68, .10), (.56, -.06), (.69, -.17), (.52, -.25), (.38, -.20), (.46, .06)]
    sagomato([verso_su(curva(b, True, 5))], .050, mo, .110, .020)
    for k, x in enumerate((-1.10, .22)):
        sagomato([goccia(x - .08, -.10, .46, .070, 66)], .006, mo, z - .004, .002)
    r = random.Random(4)
    for k in range(18):
        x = .84 + .56 * r.random()
        sagomato([cerchio(r.uniform(.016, .036), 7)], .030, mo if k % 3 else cr, .014, .010, x, -.20 - .14 * r.random())
    pi = [liscio(tinta(c), .8, .15, .02) for c in ("#8a5a36", "#5c3a22", "#e6d6bc")]
    sagomato([verso_su(curva([(.90, .10), (1.02, .28), (1.18, .36), (1.34, .28), (1.38, .10), (1.24, -.04), (1.04, -.04)], True, 7))], .100, pi[2], .016, .045)
    sagomato([cerchio(.130, 40)], .110, pi[0], .030, .050, .950, .230)
    sagomato([goccia(.84, .22, .110, .060, 200)], .050, liscio((.10, .08, .07), .4, .5, 0), .060, .014)
    borchia(.905, .262, .132, .016, liscio((.02, .02, .02), .05, 1., 0))
    sagomato([goccia(1.06, .16, .44, .190, 12)], .040, pi[1], .100, .016)
    for x in (1.10, 1.22):
        tubo([(x, -.02, .060), (x + .01, -.16, .050)], .010, pi[1], morbido=False)
    piatta("Lo Spizzico", LOBSTER, -.440, .060, z + .003, 1.46, .340, pittura("crema", .02))
    sul_muro("cucina salentina", JOSEFINO, -.300, -.450, 1.66, .150, pittura("bosco", .05), peso=700)


@insegna("nardo_lo_spizzichino")
def f():
    """Pizzeria: la pizza dove hanno già spizzicato tutti, un morsetto per uno. Nessuno l'ha ordinata, ma è finita."""
    strada((3.2, 1.6))
    r = random.Random(5)
    cx, n = 0, 160
    p = []
    M = [(20, .17), (64, .13), (101, .19), (150, .14), (205, .18), (262, .15), (318, .19)]
    for k in range(n):
        t = 2 * math.pi * k / n
        g = math.degrees(t)
        q = 1.
        for m, am in M:
            d = abs((g - m + 180) % 360 - 180)
            l = 13
            if d < l:
                q = min(q, 1 - am * math.sqrt(1 - (d / l) ** 2) - .012 * (k % 3))
        p.append((1.400 * q * math.cos(t), .745 * q * math.sin(t)))
    z = pannello(verso_su(p), granuloso((.88, .62, .30), (.66, .40, .14), 14, .014, .8), .100, .012, smusso=.030)
    dentro_ = [(x * .88, y * .84) for x, y in p]
    zs = pannello(verso_su(dentro_), liscio(tinta("#c2321d"), .3, .6, .03), .008, z - .004, smusso=.003)
    for x, y, q in ((-.96, .16, .085), (-.80, -.26, .080), (.92, .22, .080), (.78, -.28, .085), (-.30, .48, .070), (.36, .47, .075), (.10, -.49, .070), (-.40, -.47, .060)):
        sagomato([verso_su(curva([(x + q * r.uniform(.8, 1.2) * math.cos(k), y + q * .8 * r.uniform(.8, 1.2) * math.sin(k)) for k in [2 * math.pi * j / 8 for j in range(8)]], True, 4))], .010, liscio(tinta("#fff6e0"), .35, .6, .01), zs - .001, .004)
    piatta("Lo Spizzichino", LOBSTER, 0, .080, zs + .002, 1.66, .370, pittura("crema", .02))
    piatta("forno a legna", JOSEFINO, 0, -.260, zs + .002, 1.20, .170, pittura("giallo", .02), peso=700)


@insegna("nardo_il_zuccherino_forno")
def f():
    """Panificio: la fetta di pane con la marmellata, quella delle quattro del pomeriggio. Cade sempre, e sempre dalla stessa parte."""
    strada((3.2, 1.1))
    a = curva([(-1.44, -.30), (-1.46, .10), (-1.30, .40), (-.90, .46), (.0, .44), (.90, .46), (1.30, .40), (1.46, .10), (1.44, -.30), (1.20, -.48), (.0, -.47), (-1.20, -.48)], True, 8)
    a = verso_su(a)
    z = pannello(a, granuloso((.66, .38, .14), (.46, .24, .07), 16, .012, .75), .100, .012, smusso=.024)
    zm = pannello(largo_(a, -.050), granuloso((.97, .90, .72), (.86, .75, .52), 22, .014, .95), .008, z - .004, smusso=.003)
    m = curva([(-1.20, -.14), (-1.24, .16), (-.90, .31), (-.30, .27), (.30, .32), (.90, .28), (1.22, .17), (1.24, -.06), (1.02, -.16), (.90, -.34), (.78, -.18), (.30, -.24), (-.20, -.20), (-.44, -.36), (-.58, -.20), (-.90, -.26)], True, 7)
    zr = pannello(verso_su(m), liscio(tinta("#8f1020"), .06, .96, .01), .020, zm - .002, smusso=.010)
    piatta("Il Forno Dolce", LOBSTER, 0, .050, zr + .002, 1.90, .320, pittura("crema", .02))
    piatta("pane · friselle · pizzi", JOSEFINO, .170, -.345, zm + .002, 1.10, .105, pittura("nero", .02), peso=700)


@insegna("nardo_torello")
def f():
    """Parrucchiere: le corna coi bigodini infilati. Torello è entrato furioso, ma sotto il casco si è addormentato."""
    strada((3.2, 1.6))
    av = liscio(tinta("#efe4c8"), .18, .8, .03)
    for s in (-1, 1):
        p = curva([(s * .50, .0), (s * .86, .02), (s * 1.16, .16), (s * 1.34, .42), (s * 1.36, .70)], False, 9)
        n = len(p)
        su, gi = [], []
        for k, (x, y) in enumerate(p):
            x0, y0 = p[max(0, k - 1)]
            x1, y1 = p[min(n - 1, k + 1)]
            l = math.hypot(x1 - x0, y1 - y0) or 1
            q = .135 * (1 - .93 * (k / (n - 1)) ** 1.5)
            su.append((x - (y1 - y0) / l * q, y + (x1 - x0) / l * q))
            gi.append((x + (y1 - y0) / l * q, y - (x1 - x0) / l * q))
        sagomato([verso_su(su + gi[::-1])], .100, av, .020, .030)
        for t, c in ((.24, "fucsia"), (.47, "azzurro"), (.70, "fucsia")):
            k = int(t * (n - 1))
            (x0, y0), (x1, y1) = p[k - 1], p[k + 1]
            g = math.degrees(math.atan2(y1 - y0, x1 - x0))
            h = .360 - .16 * t
            sagomato([rett(.200, h, .04)], .150, liscio(col(c), .4, .5, .02), .016, .040, p[k][0], p[k][1], g)
            for d in (-.06, 0, .06):
                sagomato([rett(.016, h * .84, .006)], .006, liscio(col("crema"), .5, .4, 0), .166, .002, p[k][0] + d * math.cos(math.radians(g)), p[k][1] + d * math.sin(math.radians(g)), g)
    pe = [liscio(tinta(c), .6, .35, .02) for c in ("#3a1d12", "#57301d")]
    z = pannello(verso_su(curva([(-.66, .16), (-.60, .44), (0, .58), (.60, .44), (.66, .16), (.66, -.16), (.46, -.40), (0, -.48), (-.46, -.40), (-.66, -.16)], True, 8)), pe[0], .140, .024, smusso=.060)
    for k in range(7):
        x = -.45 + .15 * k
        y = .46 + .07 * (1 - (x / .45) ** 2)
        tubo([(x + (.012 + .0042 * j) * math.cos(.9 * j), y + (.012 + .0042 * j) * math.sin(.9 * j), .150) for j in range(15)], .018, pe[1])
    piatta("Torello", LOBSTER, 0, .060, z + .003, 1.08, .360, pittura("crema", .02))
    sul_muro("taglio · piega", JOSEFINO, 0, -.640, 1.60, .200, pittura("bordeaux", .05), peso=700)


@insegna("nardo_fuoco_lento")
def f():
    """Ristorante: la bombetta cotta col sole e la lente d'ingrandimento. Pronta per le sette e mezza, se non si annuvola."""
    strada((3.2, 1.6))
    cx, cy = -.860, .130
    sagomato([cerchio(.170, 50)], .020, liscio(col("giallo"), .4, .5, .01), .012, .006, -1.300, .590)
    for k in range(9):
        t = math.radians(-150 + 40 * k)
        x0, y0 = -1.300 + .20 * math.cos(t), .590 + .20 * math.sin(t)
        sagomato([rett(.070, .024, .01)], .014, liscio(col("giallo"), .4, .5, .01), .012, .004, x0 + .03 * math.cos(t), max(-.7, min(.74, y0 + .03 * math.sin(t))), math.degrees(t))
    sagomato([verso_su([(-.900, .30), (-.56, .06), (-.760, -.44)])], .004, acceso((1., .80, .34), .9), .012, .001)
    an = [(cx + .12 + .340 * math.cos(t), cy + .10 + .340 * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]]
    sagomato([verso_su(an), [(cx + .12 + .285 * math.cos(t), cy + .10 + .285 * math.sin(t)) for t in [2 * math.pi * k / 60 for k in range(60)]][::-1]], .070, liscio((.05, .05, .055), .2, .8, .02), .060, .020)
    sagomato([cerchio(.286, 60)], .010, liscio(tinta("#cfe9ef"), .03, 1., 0), .070, .004, cx + .12, cy + .10)
    tubo([(-.50, .46, .095), (-.24, .68, .095)], .044, vero("dark_wood", .3, luce=1.4), morbido=False)
    ca = granuloso((.50, .22, .12), (.32, .12, .06), 12, .016, .5)
    for x in (-1.06, -.74, -.42):
        sagomato([ovale(.300 / 2, .230 / 2, 40)], .130, ca, .020, .060, x, -.540)
        tubo([(x - .10, -.50, .155), (x + .02, -.53, .165), (x + .10, -.58, .150)], .018, liscio(tinta("#f1dcae"), .4, .5, .01))
    tubo([(-1.38, -.54, .080), (-.10, -.54, .080)], .014, vero("oak_veneer_01", .3), morbido=False)
    scritta("Fuoco", LOBSTER, .740, .420, .012, 1.30, .400, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("Lento", LOBSTER, .740, .010, .012, 1.24, .390, liscio(col("arancio"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("bombette", JOSEFINO, .740, -.350, 1.10, .200, pittura("bosco", .05), peso=700)
    sul_muro("carne alla brace", JOSEFINO, .700, -.610, 1.50, .180, pittura("bosco", .05), peso=700)


@insegna("nardo_cambia_tempo")
def f():
    """Barbiere: il sole coi baffi e la barba di nuvole. Domani schiarite, e una regolatina ai lati."""
    strada((3.2, 1.6))
    gi = liscio(col("giallo"), .35, .6, .02)
    cy = .200
    for k in range(13):
        g = -6 + 16 * k
        t = math.radians(g)
        x, y = .66 * math.cos(t), cy + .46 * math.sin(t)
        sagomato([spostata(verso_su([(0, -.075), (.20 if abs(math.sin(t)) < .6 else .08, 0), (0, .075)]), x, min(y, .70), g)], .030, liscio(col("arancio"), .4, .5, .02), .012, .010)
    sagomato([ovale(1.300 / 2, .920 / 2, 80)], .050, gi, .016, .024, 0, cy)
    bi = [liscio(tinta(c), .9, .1, 0) for c in ("#ffffff", "#eef2f5", "#dfe7ee")]
    for k, (x, y, q) in enumerate(((-1.16, -.20, .250), (-.84, -.02, .270), (-.84, -.42, .300), (1.16, -.20, .250), (.84, -.02, .270), (.84, -.42, .300), (-.44, -.46, .280), (.44, -.46, .280), (0, -.47, .280), (-.48, -.06, .200), (.48, -.06, .200))):
        sagomato([cerchio(q, 50)], .090, bi[k % 3], .050 + .0015 * k, .050, x, y)
    z = pannello(rett(2.00, .520, .24), bi[0], .100, .062, y=-.330, smusso=.050)
    ma = liscio(tinta("#5a2f18"), .4, .5, .02)
    for s in (-1, 1):
        sagomato([verso_su(curva([(0, .100), (s * .16, .170), (s * .36, .100), (s * .54, .180), (s * .44, .020), (s * .20, -.005), (0, .050)], True, 7))], .040, ma, .165 + .001 * s, .016)
    piatta("Cambia Tempo", LOBSTER, 0, -.270, z + .002, 1.74, .310, pittura("blu", .02))
    piatta("barba · capelli", JOSEFINO, 0, -.540, z + .002, 1.20, .140, pittura("carminio", .02), peso=700)


@insegna("nardo_ciao_sushi")
def f():
    """Ristorante: la manica a vento dei bambini giapponesi, quella a forma di carpa. A Nardò il vento non manca mai, il wasabi a volte."""
    strada((3.2, 1.3))
    ro = liscio(tinta("#d8402a"), .5, .4, .02)
    a = verso_su(curva([(-1.16, .40), (-.60, .50), (.10, .46), (.70, .28), (1.02, .18), (1.46, .46), (1.34, .08), (1.46, -.34), (1.02, -.06), (.70, -.16), (.10, -.34), (-.60, -.40), (-1.16, -.32), (-1.22, .04)], True, 8))
    z = pannello(a, ro, .090, .014, smusso=.036)
    sagomato([ovale(.130 / 2, .700 / 2, 50), ovale(.080 / 2, .600 / 2, 50)[::-1]], .120, liscio(col("bianco"), .5, .4, .01), .014, .016, -1.190, .040)
    tubo([(-1.20, .36, .070), (-1.40, .05, .060), (-1.20, -.28, .070)], .008, liscio(col("nero"), .6, .3, 0), morbido=False)
    tubo([(-1.40, .05, .060), (-1.47, .05, .060)], .016, liscio(col("nero"), .6, .3, 0), morbido=False)
    sagomato([cerchio(.115, 40)], .006, liscio(col("bianco"), .4, .5, 0), z - .002, .001, -.900, .170)
    sagomato([cerchio(.060, 30)], .006, liscio((.03, .03, .03), .2, .8, 0), z + .004, .001, -.890, .170)
    sc = liscio(tinta("#f4c9a0"), .5, .4, .01)
    for k in range(3):
        for j in range(5 - k):
            x, y = .70 + .15 * k, .235 - .130 * j - .020 * k
            if abs(y - .05) > .30 - .17 * k:
                continue
            tubo([(x + .055 * math.cos(t), y + .060 * math.sin(t), z + .001) for t in [math.radians(g) for g in range(-90, 91, 20)]], .010, sc)
    for y in (.30, .05, -.18):
        tubo([(1.10, .05 + (y - .05) * .25, z - .010), (1.34, .05 + (y - .05) * .95, z - .012)], .010, sc, morbido=False)
    piatta("Ciao Sushi", LILITA, -.100, .060, z + .003, 1.34, .310, pittura("crema", .02))
    sul_muro("sushi · cucina giapponese", JOSEFINO, 0, -.540, 2.20, .190, pittura("notte", .05), peso=700)


@insegna("nardo_lain_er")
def f():
    """Parrucchiere: l'aereo di linea con due pettini al posto delle ali. Decollo alle nove, permanente all'arrivo."""
    strada((3.2, 1.6))
    bi = liscio(col("bianco"), .15, .85, .03)
    ro = liscio(col("carminio"), .2, .8, .02)
    ne = liscio(tinta("#2a2430"), .15, .9, .02)
    for s in (-1, 1):
        p0 = [(-.06, s * .16), (.20, s * .16), (-.16, s * .72), (-.34, s * .72)]
        sagomato([verso_su(p0)], .050, ne, .016, .014)
        for k in range(11):
            t = k / 10
            x, y = .18 - .34 * t, s * (.19 + .50 * t)
            sagomato([verso_su([(x, y - .016), (x + .30 - .10 * t, y - .008), (x + .30 - .10 * t, y + .008), (x, y + .016)])], .036, ne, .018, .008)
    sagomato([verso_su([(-1.40, .58), (-1.20, .58), (-.84, .14), (-1.30, .10)])], .060, ro, .016, .016)
    a = verso_su(curva([(-1.46, .10), (-1.10, .20), (-.40, .25), (.70, .25), (1.20, .18), (1.46, .0), (1.20, -.17), (.70, -.23), (-.40, -.23), (-1.10, -.12), (-1.44, .02)], True, 8))
    z = pannello(a, bi, .150, .050, smusso=.060)
    sagomato([verso_su([(1.16, .11), (1.30, .07), (1.26, .01), (1.10, .03)])], .004, liscio(tinta("#1c2c40"), .05, 1., 0), z - .006, .001)
    for k in range(17):
        sagomato([rett(.050, .060, .022)], .003, liscio(tinta("#1c2c40"), .05, 1., 0), z - .001, .0008, -.98 + .120 * k, .145)
    piatta("Lain Er", RACING, .060, -.040, z + .003, 1.30, .220, pittura("carminio", .02), grasso=.006)
    sul_muro("taglio · colore", JOSEFINO, .900, .540, 1.10, .180, pittura("petrolio", .05), peso=700)
    sul_muro("piega", JOSEFINO, .920, -.530, .70, .200, pittura("petrolio", .05), peso=700)


@insegna("nardo_il_bronx")
def f():
    """Bar: l'idrante all'angolo e il nome spruzzato sul muro. Il quartiere più pericoloso di Nardò: alle dieci chiude anche lui."""
    strada((3.2, 1.6))
    ro = liscio(col("carminio"), .25, .75, .08)
    cx = -1.060
    sagomato([rett(.620, .110, .02)], .110, ro, .012, .024, cx, -.690)
    z = pannello(rett(.400, .900, .05), ro, .170, .012, x=cx, y=-.220, smusso=.060)
    sagomato([rett(.540, .100, .03)], .190, ro, .012, .030, cx, .250)
    sagomato([verso_su(curva([(cx - .22, .28), (cx - .16, .48), (cx, .56), (cx + .16, .48), (cx + .22, .28)], False, 8))], .170, ro, .012, .060)
    sagomato([rett(.100, .110, .02)], .110, ro, .030, .020, cx, .600)
    for s in (-1, 1):
        sagomato([rett(.150, .220, .03)], .120, ro, .024, .030, cx + s * .260, -.060)
        sagomato([rett(.060, .260, .03)], .130, metallo("alluminio", .2), .024, .020, cx + s * .345, -.060)
    borchia(cx, -.060, z - .01, .130, metallo("alluminio", .2))
    sagomato([poligono(6, .050)], .040, ro, z + .05, .010, cx, -.060)
    p = curva([(-.56, .10), (-.50, .52), (.00, .64), (.50, .56), (1.00, .66), (1.44, .46), (1.45, .02), (1.20, -.20), (.60, -.14), (.10, -.24), (-.40, -.16)], True, 7)
    zg = pannello(verso_su(p), liscio(tinta("#35b6c9"), .8, .1, .02), .003, .011, smusso=.001)
    piatta("IL BRONX", KNEWAVE, .475, .185, zg + .0005, 1.72, .530, pittura("nero", .03))
    piatta("IL BRONX", KNEWAVE, .450, .215, zg + .0030, 1.72, .530, pittura("giallo", .03))
    for x, l in ((-.10, .16), (.46, .24), (1.02, .14)):
        tubo([(x, -.16, .014), (x, -.20 - l, .014)], .012, liscio(tinta("#35b6c9"), .6, .3, 0), morbido=False)
    sul_muro("caffè in ghiaccio · panini", JOSEFINO, .440, -.610, 1.96, .170, pittura("bordeaux", .05), peso=700)


@insegna("nardo_leun")
def f():
    """Cartoleria: il leone di trucioli. La criniera è il ricciolo del temperamatite, tre scatole di pastelli per farla così."""
    strada((3.2, 1.1))
    cx, cy = -.980, .0
    le = [vero("coated_pine_02", .3, luce=.95), vero("coated_pine_02", .3, luce=.75)]
    C = ("carminio", "arancio", "giallo", "verde", "blu", "viola")
    n = 24
    for k in range(n):
        t0, t1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1.25) / n
        p = [(cx + q * math.cos(t), cy + q * math.sin(t)) for q, t in ((.200, t0), (.475, t0 + .05), (.485, (t0 + t1) / 2), (.455, t1), (.200, t1))]
        sagomato([verso_su(p)], .022, le[k % 2], .014 + .004 * (k % 3) + .0005 * k, .006)
        q = [(cx + q * math.cos(t), cy + q * math.sin(t)) for q, t in ((.462, t0 + .05), (.492, t0 + .05), (.500, (t0 + t1) / 2), (.472, t1), (.440, t1), (.470, (t0 + t1) / 2))]
        sagomato([verso_su(q)], .006, liscio(col(C[k % 6]), .5, .4, .01), .036 + .004 * (k % 3) + .0005 * k, .002)
    mu = liscio(tinta("#e0a548"), .7, .2, .02)
    sagomato([cerchio(.245, 60)], .080, mu, .050, .040, cx, cy)
    for s in (-1, 1):
        sagomato([cerchio(.085, 30)], .030, liscio(tinta("#f4e2bd"), .7, .2, .01), .122, .014, cx + s * .070, cy - .070)
        borchia(cx + s * .090, cy + .070, .124, .022, liscio((.02, .02, .02), .05, 1., 0))
    sagomato([verso_su(raccorda([(cx - .060, cy + .020), (cx + .060, cy + .020), (cx, cy - .050), (cx - .060, cy + .020)], .014)[:-1])], .030, liscio((.08, .05, .04), .3, .6, 0), .140, .010)
    scritta("LEUN", PAYTONE, .560, .110, .012, 1.70, .440, liscio(col("blu"), .2, .7, .04), d=.042, smusso=.007)
    sul_muro("cartoleria · scuola", JOSEFINO, .560, -.310, 1.76, .210, pittura("bosco", .05), peso=700)


@insegna("nardo_briccocolor")
def f():
    """Ferramenta: il bricco del caffè che versa la vernice. Attenzione a colazione: il verde bosco macchia anche dentro."""
    strada((3.2, 1.1))
    sm = liscio(tinta("#f3efe2"), .10, .92, .03)
    bl = liscio(col("blu"), .15, .85, .02)
    g, px, py = 24, -1.020, .060
    def s_(p):
        return verso_su(spostata(p, px, py, g))
    sagomato([s_(raccorda([(-.24, .26), (-.20, -.34), (.34, -.34), (.28, .26), (-.24, .26)], .06)[:-1])], .150, sm, .016, .060)
    sagomato([s_(raccorda([(-.22, -.20), (-.46, .30), (-.36, .32), (-.16, .02), (-.22, -.20)], .03)[:-1])], .090, sm, .024, .030)
    sagomato([s_([(x + .02, y + .27) for x, y in rett(.560, .060, .02)])], .160, bl, .016, .020)
    q = spostata([(.28, .16), (.52, .20), (.56, -.10), (.32, -.22)], px, py, g)
    tubo([(x, y, .080) for x, y in q], .034, bl)
    b = spostata([(-.41, .31)], px, py, g)[0]
    C = ("carminio", "giallo", "verde", "blu")
    # la vernice esce dal becco e diventa la riga sotto al nome
    for k, c in enumerate(C):
        x = b[0] - .030 + .022 * k
        tubo([(b[0], b[1], .060), (x - .03, b[1] - .16, .050), (x, -.26, .040), (x + .12, -.36 - .030 * k, .034), (.40, -.36 - .032 * k, .030), (1.46, -.36 - .032 * k, .030)], .019, liscio(col(c), .08, .95, 0))
    scritta("BriccoColor", LILITA, .490, .200, .012, 1.94, .340, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("ferramenta · casalinghi", JOSEFINO, .490, -.140, 1.86, .190, pittura("notte", .05), peso=700)


@insegna("nardo_bliko_color")
def f():
    """Ferramenta: il barattolo di vernice caduto dal furgone. Il nome è rimasto sull'asfalto, e il vigile l'ha multato per affissione."""
    strada((3.2, 1.1))
    ac = metallo("alluminio", .15)
    z = pannello(rett(.760, .700, .03), liscio(col("giallo"), .3, .6, .03), .190, .012, x=-1.020, y=.060, smusso=.080)
    for x in (-1.400, -.640):
        sagomato([rett(.070, .760, .02)], .210, ac, .012, .030, x, .060)
    piatta("2 L", ANTON, -1.020, .060, z + .002, .40, .260, pittura("carminio", .02))
    m = curva([(-.62, .30), (-.20, .40), (.30, .44), (.90, .40), (1.36, .30), (1.45, .02), (1.30, -.22), (.90, -.30), (.60, -.28), (.10, -.32), (-.36, -.24), (-.62, -.14)], True, 8)
    zm = pannello(verso_su(m), liscio(col("blu"), .05, .97, .01), .040, .012, smusso=.020)
    for x, y, q in ((1.38, -.36, .045), (.98, -.44, .032), (-.44, -.38, .040)):
        sagomato([cerchio(q, 30)], .024, liscio(col("blu"), .05, .97, 0), .012, .012, x, y)
    piatta("Bliko Color", LILITA, .440, .080, zm + .002, 1.62, .310, pittura("crema", .02))
    piatta("ferramenta · casalinghi", JOSEFINO, .440, -.170, zm + .002, 1.50, .140, pittura("giallo", .02), peso=700)


@insegna("nardo_bottega_dei_saputi")
def f():
    """Alimentari: la noce aperta, che dentro è un cervello. I saputi la mangiano per la memoria, poi si scordano il resto."""
    strada((3.2, 1.6))
    gu, sc = granuloso((.60, .36, .17), (.42, .23, .09), 9, .026, .8), liscio(tinta("#3a2012"), .8, .1, .02)
    cx = .760
    sagomato([ovale(1.380 / 2, 1.440 / 2, 90)], .090, gu, .012, .040, cx, 0)
    sagomato([ovale(1.240 / 2, 1.300 / 2, 90)], .004, sc, .100, .001, cx, 0)
    ge = [granuloso(a, b, 20, .010, .7) for a, b in (((.84, .62, .36), (.70, .47, .24)), ((.77, .54, .29), (.62, .40, .19)))]
    for s in (-1, 1):
        B = [(s * .16, .44, .22, .17, 20), (s * .34, .28, .24, .17, -30), (s * .17, .20, .22, .17, 10), (s * .40, .04, .22, .16, -70), (s * .18, -.04, .24, .17, -12), (s * .36, -.20, .24, .17, 26), (s * .16, -.28, .22, .17, 8), (s * .26, -.44, .24, .16, 24)]
        for j, (x, y, w, h, g) in enumerate(B):
            tubo([(cx + x + q * .5 * w * math.cos(math.radians(s * g)), y + q * .5 * w * math.sin(math.radians(s * g)) + .030 * math.sin(4 * q), .115 + .002 * j) for q in (-1, -.5, 0, .5, 1)], h * .50, ge[j % 2])
    tubo([(cx, .54, .110), (cx + .01, 0, .112), (cx, -.54, .110)], .012, sc)
    z = pannello(ovale(1.480 / 2, 1.480 / 2, 90), gu, .140, .014, x=-.720, smusso=.080)
    piatta("Bottega", LOBSTER, -.720, .310, z + .003, 1.00, .270, pittura("crema", .02))
    piatta("dei Saputi", LOBSTER, -.720, -.020, z + .003, 1.16, .290, pittura("crema", .02))
    piatta("prodotti tipici", JOSEFINO, -.720, -.320, z + .003, 1.00, .140, pittura("giallo", .02), peso=700)


@insegna("nardo_il_re_pescatore")
def f():
    """Pescheria: la corona del re, e le punte sono code di pesce. I sudditi sono cozze: applaudono, ma a bocca chiusa."""
    strada((3.2, 1.1))
    oro = metallo("oro", .10, .1, .12)
    pe = [liscio(tinta(c), .12, .85, .02) for c in ("#3b7fa6", "#5da3bf")]
    for k in range(7):
        x = -1.200 + .400 * k
        h = .30 + .09 * (1 - abs(k - 3) / 3)
        p = [(-.070, -.10), (-.050, h * .55), (-.150, h * .98), (-.02, h * .80), (.02, h * .80), (.150, h * .98), (.050, h * .55), (.070, -.10)]
        sagomato([verso_su([(x + u, .14 + v) for u, v in curva(p, False, 5)])], .060, pe[k % 2], .020 + .002 * (k % 2), .020)
    a = verso_su(curva([(-1.42, .18), (-.70, .14), (0, .13), (.70, .14), (1.42, .18), (1.36, -.30), (.70, -.36), (0, -.38), (-.70, -.36), (-1.36, -.30)], True, 7))
    z = pannello(a, liscio(col("bordeaux"), .7, .2, .02), .100, .014, smusso=.016)
    for s, y0 in ((1, .155), (-1, -.350)):
        q = [(x, y) for x, y in curva([(-1.42, .18), (-.70, .14), (0, .13), (.70, .14), (1.42, .18)] if s > 0 else [(-1.36, -.30), (-.70, -.36), (0, -.38), (.70, -.36), (1.36, -.30)], False, 8)]
        tubo([(x, y, .100) for x, y in q], .036, oro)
    for k in range(9):
        x = -1.240 + .310 * k
        borchia(x, .150 + .020 * (abs(x) / 1.3) ** 2, .132, .030, liscio(tinta("#f6f0e4"), .05, 1., 0))
    piatta("Il Re Pescatore", LOBSTER, 0, -.060, z + .002, 1.96, .270, pittura("crema", .02))
    piatta("pesce fresco", JOSEFINO, 0, -.265, z + .002, .90, .105, pittura("giallo", .02), peso=700)


@insegna("nardo_besame")
def f():
    """Estetica: la bocca rossa, larga quanto la vetrina. Besame mucho, ma prima si paga la ceretta ai baffetti."""
    strada((3.2, 1.5))
    ro, sc = liscio(tinta("#c3122f"), .10, .92, .01), liscio(tinta("#a50d26"), .10, .92, .01)
    su = curva([(-1.46, .02), (-.90, .40), (-.34, .68), (0, .54), (.34, .68), (.90, .40), (1.46, .02), (.80, .12), (.30, .16), (0, .10), (-.30, .16), (-.80, .12)], True, 8)
    sagomato([verso_su(su)], .130, sc, .012, .055)
    gi = curva([(-1.38, -.02), (-.80, .04), (-.30, .07), (0, .01), (.30, .07), (.80, .04), (1.38, -.02), (.96, -.42), (.40, -.66), (0, -.70), (-.40, -.66), (-.96, -.42)], True, 8)
    z = pannello(verso_su(gi), ro, .150, .012, smusso=.060)
    sagomato([ovale(2.40 / 2, .200 / 2, 50)], .020, liscio((.10, .01, .02), .6, .3, 0), .012, .002, 0, .070)
    piatta("Besame", PACIFICO, 0, -.240, z + .003, 1.46, .380, pittura("crema", .02))
    piatta("bellezza · benessere", JOSEFINO, 0, -.535, z + .003, .90, .095, pittura("crema", .02), peso=700)
    for s in (-1, 1):
        sagomato([verso_su(curva([(s * .30, .56), (s * .62, .44), (s * .86, .32), (s * .60, .40), (s * .34, .51)], True, 6))], .003, liscio(tinta("#f08a98"), .1, .9, 0), .141, .001)


@insegna("nardo_sodalizio")
def f():
    """Parrucchiere: due pettini che si danno i denti. Soci dal '92: uno tiene i clienti, l'altro la cassa, e si pettinano a vicenda."""
    strada((3.2, 1.6))
    C = ("petrolio", "arancio")
    for s, c in ((1, 0), (-1, 1)):
        m = liscio(col(C[c]), .12, .9, .02)
        dx = .06 * s
        z = pannello([(x + dx, y + s * .470) for x, y in rett(2.78, .440, .14)], m, .060, .014, smusso=.018)
        for k in range(25):
            x = -1.290 + .1075 * k + (.027 if s > 0 else -.027)
            sagomato([verso_su([(x - .019, s * .28), (x + .019, s * .28), (x + .011, -s * .215), (x - .011, -s * .215)])], .040, m, .020, .008)
    piatta("Sodalizio", LOBSTER, .06, .475, z + .002, 1.60, .350, pittura("crema", .02))
    piatta("taglio · piega", JOSEFINO, -.06, -.470, z + .002, 1.66, .230, pittura("notte", .02), peso=700)


costruisci_tutte()
