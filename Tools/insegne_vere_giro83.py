"""Le insegne di Tricase rifatte, sesta parte (ottantatreesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_riber_caffe")
def f():
    """Caffè: la canoa vista dall'alto, con le due pagaie. Il fiume nel Salento non c'è: si fa col caffè lungo."""
    strada((3.2, 1.4))
    le, ro = vero("oak_veneer_01", .8, forza=.5, luce=1.3), liscio(col("carminio"), .2, .8, .05)
    for s in (-1, 1):
        tubo([(-1.10, s * .575, .040), (1.10, s * .575, .040)], .018, le, morbido=False)
        for d in (-1, 1):
            sagomato([ovale(.220, .070, 40)], .030, ro, .026, .008, d * 1.220, s * .575)
    a = verso_su([(1.46 * k / 30, .44 * (1 - abs(k / 30) ** 2.1)) for k in range(-30, 31)] + [(-1.46 * k / 30, -.44 * (1 - abs(k / 30) ** 2.1)) for k in range(-29, 30)])
    z = pannello(a, ro, .110, .030, smusso=.030)
    b = [(x * .93, y * .84) for x, y in a]
    z1 = pannello(b, le, .006, z - .002, smusso=.002)
    for s in (-1, 1):
        sagomato([verso_su(raccorda([(s * 1.00, -.15), (s * 1.10, -.10), (s * 1.10, .10), (s * 1.00, .15), (s * 1.00, -.15)], .03)[:-1])], .020, ro, z1, .006)
    zt = pannello(rett(1.76, .500, .06), liscio(col("crema"), .4, .5, .04), .012, z1, smusso=.004)
    piatta("RIVER", RIGHTEOUS, -.360, .085, zt, .92, .220, pittura("carminio", .03))
    piatta("caffè", LOBSTER, .460, .095, zt, .58, .230, pittura("petrolio", .03))
    piatta("cornetti · pasticciotti", JOSEFINO, 0, -.150, zt, 1.44, .110, pittura("bordeaux", .03), peso=700)


@insegna("tricase_igi_go")
def f():
    """Calzature: il pattino a rotelle. La scarpa che arriva prima del piede."""
    strada((3.2, 1.6))
    bi, ro = liscio(col("crema"), .25, .7, .05), liscio(col("carminio"), .2, .8, .04)
    a = verso_su(raccorda([(-1.30, -.36), (1.30, -.36), (1.44, -.16), (1.20, .10), (.50, .16), (-.16, .26), (-.28, .74), (-1.30, .74), (-1.24, .10), (-1.30, -.36)], .11)[:-1])
    z = pannello(a, bi, .120, .012, smusso=.045)
    sagomato([rett(1.06, .110, .04)], .140, ro, .011, .034, -.790, .690)
    sagomato([rett(2.76, .070, .03)], .150, liscio((.06, .055, .06), .4, .5, .04), .010, .014, .020, -.385)
    for x in (-.94, .94):
        sagomato([verso_su([(x - .16, -.40), (x + .16, -.40), (x + .07, -.56), (x - .07, -.56)])], .090, metallo("alluminio", .15, .1, .2), .030, .014)
        for d in (-.190, .190):
            sagomato([cerchio(.170, 60)], .110, liscio(col("giallo"), .15, .9, .04), .012 + (.02 if d > 0 else 0), .034, x + d, -.600)
            borchia(x + d, -.600, .125 + (.02 if d > 0 else 0), .050, metallo("alluminio", .1))
    for k in range(4):
        y = .560 - .125 * k
        tubo([(-.66 + .05 * k, y, z), (-.50 + .05 * k, y - .03, z + .018), (-.31 + .05 * k, y - .02, z - .006)], .015, corda_((.75, .14, .16)))
    piatta("IGI&GO", RACING, .060, -.085, z + .002, 2.10, .330, pittura("viola", .03))
    sul_muro("scarpe · borse", JOSEFINO, .640, .520, 1.50, .190, pittura("viola", .05), peso=700)


@insegna("tricase_absha")
def f():
    """Regali: lo scacciapensieri col vento, una lettera per canna. Con lo scirocco non chiude occhio nessuno."""
    strada((3.2, 1.6))
    le = vero("dark_wood", .6, luce=1.5)
    z = pannello(rett(2.90, .230, .08), le, .110, .012, y=.640, smusso=.040)
    piatta("idee regalo", JOSEFINO, 0, .640, z + .002, 1.30, .150, pittura("crema", .03), peso=700)
    al = [liscio(tinta(c), .12, .9, .03) for c in ("#2f8f94", "#d9a53a", "#b5404a", "#5a7fb0", "#7a5a9c")]
    L = (1.02, .90, 1.10, .86, 1.00)
    for k, t in enumerate("ABSHA"):
        x = -1.160 + .580 * k
        for d in (-.10, .10):
            tubo([(x + d, .540, .070), (x + d, .360, .070)], .007, corda_((.92, .86, .70)), morbido=False)
        z = pannello([(x + px, .400 - L[k] / 2 + py) for px, py in rett(.400, L[k], .05)], al[k], .090, .020, smusso=.042)
        piatta(t, BOWLBY, x, -.060, z + .002, .32, .300, pittura("crema", .03))


@insegna("tricase_f_chiuli")
def f():
    """Macelleria: il tritacarne da avvitare al tavolo. La manovella la girava sempre il figlio più piccolo."""
    strada((3.2, 1.6))
    fe = liscio(tinta("#c3c8ca"), .2, .8, .05)
    sagomato([verso_su([(-.30, .74), (.62, .74), (.36, .30), (-.06, .30)])], .130, fe, .012, .018)
    sagomato([verso_su(raccorda([(-.10, -.20), (.34, -.20), (.26, -.74), (-.10, -.74), (-.10, -.20)], .04)[:-1])], .090, fe, .012, .030)
    z = pannello(verso_su(raccorda([(-.94, .40), (.90, .34), (1.04, .22), (1.04, -.16), (.90, -.28), (-.94, -.34), (-.94, .40)], .06)[:-1]), fe, .150, .012, smusso=.055)
    sagomato([rett(.180, .900, .05)], .175, metallo("alluminio", .15, .1, .25), .010, .040, -.980, .030)
    r = random.Random(31)
    ca = [granuloso(c, d, 30, .006, .5) for c, d in (((.72, .24, .20), (.90, .66, .58)), ((.62, .16, .14), (.85, .58, .5)))]
    for k in range(13):
        y = .340 - .052 * k
        tubo([(-1.06, y, .090), (-1.22, y + r.uniform(-.02, .02), .100 + r.uniform(-.02, .02)), (-1.36, y - .06 + r.uniform(-.04, .02), .080), (-1.43 + r.uniform(-.02, .03), y - .24 + r.uniform(-.08, .04), .060)], .027, ca[k % 2])
    tubo([(1.02, .030, .110), (1.24, .030, .120), (1.34, -.10, .120), (1.34, -.44, .120)], .036, fe)
    tubo([(1.34, -.42, .130), (1.34, -.70, .130)], .058, liscio(tinta("#8a4b28"), .4, .5, .04), morbido=False)
    piatta("F. CHIULI", ALFA, .060, .090, z + .002, 1.66, .290, pittura("bordeaux", .03))
    piatta("carne · fornello", JOSEFINO, .060, -.140, z + .002, 1.34, .135, pittura("notte", .03), peso=700)


@insegna("tricase_colouls")
def f():
    """Abbigliamento: sette pastelli a cera, una lettera l'uno. Il bianco nella scatola è sempre nuovo."""
    strada((3.2, 1.6))
    C = ("#c8323c", "#e8862e", "#e9c22f", "#3f9a4b", "#2b7f90", "#3a56b0", "#7b4aa5")
    A = (.02, .09, -.03, .06, -.02, .10, .0)
    for k, t in enumerate("COLOURS"):
        x = -1.245 + .415 * k
        m = liscio(tinta(C[k]), .55, .4, .04)
        y = A[k] + .030
        sagomato([verso_su(raccorda([(x - .165, y + .380), (x + .165, y + .380), (x + .065, y + .620), (x - .065, y + .620), (x - .165, y + .380)], .025)[:-1])], .110, m, .020, .018)
        z = pannello([(x + a, y - .060 + b) for a, b in rett(.385, .960, .03)], m, .120, .012, smusso=.022)
        zt = pannello([(x + a, y - .060 + b) for a, b in rett(.385, .720, .005)], liscio(tuple(min(1., v * .55 + .42) for v in tinta(C[k])[:3]), .7, .2, .04), .006, z - .002, smusso=.001)
        for d in (-.300, .300):
            sagomato([rett(.385, .026, .002)], .001, liscio((.05, .045, .05), .6, .2, 0), zt, .0002, x, y - .060 + d)
        piatta(t, CHANGO, x, y - .060, zt, .33, .330, liscio((.05, .045, .05), .6, .2, 0))
    sul_muro("moda donna · uomo", JOSEFINO, 0, -.685, 1.90, .125, pittura("petrolio", .05), peso=700)


@insegna("tricase_putea_verde")
def f():
    """Profumeria: la foglia d'aloe tagliata, con la sua goccia. Va bene per tutto, diceva la nonna: pure per il motorino."""
    strada((3.2, 1.2))
    ve = liscio(tinta("#4f8f4a"), .25, .7, .05)
    su = [(-1.47, .0), (-1.10, .16), (-.50, .32), (.20, .42), (.90, .44), (1.10, .42)]
    c = curva(su, False, 9)
    for s in (1, -1):
        for k in range(15):
            x = -1.16 + .155 * k
            y = [b for a, b in c if a <= x][-1]
            sagomato([verso_su([(x - .030, s * (y - .03)), (x + .050, s * (y - .03)), (x - .030, s * (y + .050))])], .060, liscio(tinta("#8fc07a"), .3, .6, .03), .014, .008)
    z = pannello(verso_su(c + [(x, -y) for x, y in c[::-1]]), ve, .120, .012, smusso=.055)
    ge = liscio(tinta("#d8f0c0"), .03, 1., 0)
    sagomato([verso_su(raccorda([(1.06, .40), (1.18, .40), (1.18, -.40), (1.06, -.40), (1.06, .40)], .05)[:-1])], .100, ge, .020, .040)
    sagomato([verso_su([(1.30 + .075 * math.sin(t), -.40 + .083 * math.cos(t) + .12 * max(0, math.cos(t)) ** 6) for t in [2 * math.pi * k / 40 for k in range(40)]])], .070, ge, .014, .030)
    piatta("Putea Verde", LOBSTER, .160, .100, z + .002, 1.64, .320, pittura("crema", .03))
    piatta("cosmesi · profumi", JOSEFINO, .240, -.180, z + .002, 1.34, .125, pittura("giallo", .03), peso=700)


@insegna("tricase_maly")
def f():
    """Abbigliamento: il ditale della sarta, coi puntini. È piccolo, ma ha salvato più dita della penicillina."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .13, .1, .15)
    a = [(-1.02, -.60), (-.84, .30)] + [(.84 * math.cos(math.radians(180 - 6 * k)), .30 + .44 * math.sin(math.radians(6 * k))) for k in range(1, 30)] + [(.84, .30), (1.02, -.60)]
    z = pannello(verso_su(a), ot, .150, .012, smusso=.060)
    sagomato([rett(2.20, .130, .06)], .190, ot, .010, .050, 0, -.640)
    sc = liscio((.16, .10, .03), .6, .4, 0)
    for j in range(7):
        y = .640 - .070 * j
        w = .84 * math.sqrt(max(0, 1 - ((y - .30) / .44) ** 2)) if y > .30 else .86
        n = int((w - .10) / .070)
        for k in range(-n, n + 1):
            sagomato([cerchio(.019, 14)], .002, sc, z - .0004, .0004, k * .070 + (.035 if j % 2 else 0), y)
    sagomato([rett(1.74, .440, .04)], .003, liscio(col("notte"), .3, .6, .03), z, .0008, 0, -.090)
    piatta("Maly", ABRIL, 0, -.090, z + .003, 1.40, .360, pittura("crema", .03))
    piatta("donna · uomo", JOSEFINO, 0, -.440, z + .002, 1.20, .150, pittura("notte", .03), peso=700)


@insegna("tricase_modelna")
def f():
    """Ottica: gli occhiali del cinema in tre dimensioni, di cartone. Il futuro era così, e durava novanta minuti."""
    strada((3.2, 1.4))
    ca = liscio(col("crema"), .75, .2, .06)
    a = raccorda([(-1.44, .62), (1.44, .62), (1.46, -.06), (1.20, -.34), (.26, -.34), (.10, -.06), (-.10, -.06), (-.26, -.34), (-1.20, -.34), (-1.46, -.06), (-1.44, .62)], .09)[:-1]
    z = pannello(verso_su(a), ca, .024, .030, smusso=.005)
    for s, c in ((-1, "#d42a35"), (1, "#2a62c8")):
        zl = pannello([(x + s * .740, y - .030) for x, y in rett(1.04, .460, .06)], liscio(tinta(c), .04, 1., 0), .006, z, smusso=.002)
        piatta("occhiali" if s < 0 else "lenti", JOSEFINO, s * .740, -.030, zl, .80, .190, pittura("crema", .02), peso=700)
    for d, c in ((-.018, "#d42a35"), (.018, "#2a62c8")):
        piatta("MODERNA", MONT, d, .405 + d * .4, z + .0008 * (d > 0), 2.10, .270, pittura(tinta(c), .03), peso=900)
    piatta("MODERNA", MONT, 0, .405, z + .0018, 2.10, .270, pittura("notte", .03), peso=900)
    for s in (-1, 1):
        sagomato([verso_su([(s * 1.44, .48), (s * 1.44, .30), (s * 1.18, -.60), (s * 1.02, -.62), (s * 1.04, -.44), (s * 1.24, .32)])], .014, liscio(tinta("#d8c9a4"), .8, .2, .06), .012, .003)


@insegna("tricase_ila_chiga")
def f():
    """Abbigliamento: la peineta, il pettine grande delle spagnole, con la rosa. Seduta davanti al cinema, è una tragedia."""
    strada((3.2, 1.6))
    ta = liscio(tinta("#6b2f16"), .06, 1., .04)
    o = [(1.42 * math.cos(math.radians(k)), -.16 + .90 * math.sin(math.radians(k)) * (1 + .05 * abs(math.sin(math.radians(k * 6))))) for k in range(0, 181, 2)]
    z = pannello(verso_su(o), ta, .070, .024, smusso=.026)
    bu = liscio(tinta("#d8c39a"), .9, 0, 0)
    for k in range(13):
        t = math.radians(12 + 13 * k)
        sagomato([goccia(1.10 * math.cos(t), -.16 + .68 * math.sin(t), .20, .085, math.degrees(t))], .002, bu, z - .001, .0004)
    for k in range(15):
        x = -1.19 + .170 * k
        sagomato([verso_su(raccorda([(x - .045, -.14), (x + .045, -.14), (x + .016, -.72), (x - .016, -.72), (x - .045, -.14)], .012)[:-1])], .060, ta, .026, .018)
    piatta("La Chica", LOBSTER, 0, .150, z + .002, 1.62, .400, pittura("giallo", .03))
    zt = pannello(rett(1.96, .210, .05), liscio(col("carminio"), .3, .6, .04), .020, .094, y=-.190, smusso=.006)
    piatta("moda donna · uomo", JOSEFINO, 0, -.190, zt, 1.60, .140, pittura("crema", .03), peso=700)
    ro = [liscio(tinta(c), .5, .4, .02) for c in ("#c41f30", "#e04450", "#a01624")]
    for q, n in ((.200, 7), (.140, 6), (.080, 4)):
        for j in range(n):
            t = 2 * math.pi * j / n + q * 9
            sagomato([ovale(q * .62, q * .48, 24)], .030, ro[j % 3], .100 + .024 * (.2 - q) / .06 + .0015 * j, .012, 1.160 + q * .6 * math.cos(t), .440 + q * .6 * math.sin(t), math.degrees(t) + 90)
    for g in (200, 330):
        sagomato([goccia(1.160 + .12 * math.cos(math.radians(g)), .440 + .12 * math.sin(math.radians(g)), .26, .13, g)], .020, liscio(col("verde"), .4, .5, .03), .094, .006)


@insegna("tricase_chiuli")
def f():
    """Abbigliamento: l'alamaro del cappotto, legno e corda. D'inverno si chiude in due minuti, coi guanti in dieci."""
    strada((3.2, 1.5))
    st = stoffa("bosco", .09, .05)
    zs = pannello(rett(2.94, 1.40, .03), st, .030, .012, smusso=.008)
    for y in (-.640, .640):
        cuciti([(-1.42, y), (1.42, y), (1.42, y + .002), (-1.42, y + .002)], corda_((.90, .80, .55)), zs, .060, .005)
    co = corda_((.88, .80, .62))
    for s in (-1, 1):
        for d in (-.060, .060):
            tubo([(s * 1.36, d, zs + .016), (s * 1.10, d, zs + .024), (s * .86, d * 1.6, zs + .080), (s * .62, d * 2.4, zs + .120)], .026, co)
        pannello(verso_su([(s * 1.42, .20), (s * 1.42, -.20), (s * 1.18, -.13), (s * 1.18, .13)]), vero("brown_leather", .4, tinge=(.5, .28, .15), forza=.5, luce=1.3), .040, zs + .004, smusso=.008)
    a = [(1.06 * math.copysign(abs(math.cos(t)) ** .8, math.cos(t)), .300 * math.sin(t)) for t in [2 * math.pi * k / 100 for k in range(100)]]
    z = pannello(a, vero("oak_veneer_01", .8, forza=.5, luce=1.1), .140, zs + .020, smusso=.065)
    piatta("Chiuli", YESEVA, 0, .010, z + .002, 1.20, .330, pittura("bordeaux", .03))
    piatta("moda donna", JOSEFINO, 0, .480, zs, 1.30, .160, pittura("crema", .03), peso=700)
    piatta("uomo", JOSEFINO, 0, -.470, zs, .60, .160, pittura("crema", .03), peso=700)


@insegna("tricase_locanta_del_levante")
def f():
    """Ristorante: il campanello della reception che sorge come il sole. Si suona una volta: alla seconda arriva il conto."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .12, .1, .12)
    for k in range(13):
        t = math.radians(8 + 164 * k / 12)
        l = .30 if k % 2 == 0 else .18
        x0, y0 = 1.02 * math.cos(t), -.20 + .72 * math.sin(t)
        m = liscio(col("giallo" if k % 2 == 0 else "arancio"), .25, .7, .03)
        dx, dy = math.cos(t), math.sin(t) * .8
        sagomato([verso_su([(x0 - dy * .055, y0 + dx * .055), (x0 + dy * .055, y0 - dx * .055), (x0 + dx * l, y0 + dy * l)])], .030, m, .012, .006)
    z = pannello(verso_su([(.94, -.24)] + [(.94 * math.cos(math.radians(6 * k)), -.20 + .64 * math.sin(math.radians(6 * k))) for k in range(31)] + [(-.94, -.24)]), ot, .130, .014, smusso=.060)
    sagomato([rett(.070, .110, .02)], .100, ot, .020, .024, 0, .480)
    sagomato([rett(.180, .060, .03)], .110, ot, .020, .020, 0, .545)
    zb = pannello(rett(2.90, .440, .07), liscio(col("bordeaux"), .2, .7, .04), .170, .012, y=-.500, smusso=.030)
    piatta("Locanda", LOBSTER, 0, .110, z + .002, 1.24, .290, pittura("bordeaux", .03))
    piatta("del Levante", LOBSTER, 0, -.430, zb, 1.50, .250, pittura("giallo", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.640, zb, 1.30, .115, pittura("crema", .03), peso=700)


@insegna("tricase_antales")
def f():
    """Borse: il secchiello coi lacci, e sopra la costellazione dello Scorpione. Nel fondo c'è sempre un buco nero."""
    strada((3.2, 1.6))
    st = liscio(col("notte"), .5, .5, .04)
    z = pannello(verso_su(raccorda([(-1.16, .34), (1.16, .34), (1.34, -.72), (-1.34, -.72), (-1.16, .34)], .14)[:-1]), st, .110, .012, smusso=.045)
    p = [(-1.10, .40)] + [(-1.10 + 2.20 * k / 12, .66 + (.05 if k % 2 else -.03)) for k in range(13)] + [(1.10, .40)]
    sagomato([verso_su(p)], .080, st, .012, .028)
    co = corda_((.90, .68, .22))
    tubo([(-1.18, .380, .116), (-.5, .350, .136), (.5, .350, .136), (1.18, .380, .116)], .022, co)
    for s in (-1, 1):
        tubo([(s * .05, .355, .140), (s * .14, .22, .150), (s * .12, .09, .140)], .016, co)
        sagomato([verso_su([(s * .12 - .035, .09), (s * .12 + .035, .09), (s * .12 + .05, -.02), (s * .12 - .05, -.02)])], .034, liscio(col("giallo"), .4, .5, .03), z, .006)
    SC = ((-1.06, .16, .9), (-1.10, -.02, .9), (-1.04, -.20, .8), (-.90, .02, 1.8), (-.74, -.10, .8), (-.60, -.24, .8))
    q = [(a, b) for a, b, _ in SC]
    li = pittura("azzurro", .05)
    for i, j in ((0, 3), (1, 3), (2, 3), (3, 4), (4, 5)):
        tubo([(*q[i], z + .002), (*q[j], z + .002)], .0045, li, morbido=False)
    for a, b, s in SC:
        sagomato([[(x + a, y + b) for x, y in cerchio(.026 * s, 16)]], .010, acceso((1., .45, .30) if s > 1 else (1., .95, .8), 2.), z + .004, .002)
    r = random.Random(6)
    for k in range(40):
        x, y = r.uniform(-1.14, 1.14), r.uniform(-.66, .28)
        if abs(y + .36) > .24 and abs(x) > .2:
            sagomato([cerchio(r.uniform(.004, .009), 8)], .001, pittura("crema", 0), z, .0002, x, y)
    piatta("Antares", KAUSHAN, .160, -.330, z + .002, 1.50, .350, pittura("giallo", .03))
    piatta("borse · accessori", JOSEFINO, 0, -.610, z + .002, 1.60, .130, pittura("crema", .03), peso=700)


@insegna("tricase_neglo")
def f():
    """Boutique: il manichino della sarta, con la fascia da miss. Era l'unica in gara, ma ha vinto con un certo distacco."""
    strada((3.2, 1.6))
    cx = -.960
    le = vero("smoked_walnut_veneer", .5, luce=.7)
    tubo([(cx, -.46, .060), (cx, -.72, .060)], .030, le, morbido=False)
    sagomato([rett(.560, .060, .025)], .070, le, .012, .018, cx, -.735)
    sagomato([rett(.130, .120, .03)], .080, le, .014, .030, cx, .640)
    borchia(cx, .735, .050, .044, le)
    m = [(.075, .60), (.100, .50), (.30, .43), (.405, .33), (.390, .18), (.345, .04), (.245, -.14), (.270, -.28), (.360, -.44), (.370, -.52)]
    b = curva([(x, y) for x, y in m], False, 8)
    a = verso_su([(cx + x, y) for x, y in b] + [(cx - x, y) for x, y in b[::-1]])
    z = pannello(a, liscio(tinta("#262229"), .8, .15, .04), .110, .014, smusso=.060)
    for y, w in ((-.140, .205), ):
        tubo([(cx - w, y, z - .010), (cx, y - .012, z + .002), (cx + w, y, z - .010)], .006, liscio(col("fucsia"), .4, .5, 0))
    fa = dentro([spostata(rett(1.50, .190, .004), cx, .130, -38)], largo_(a, -.016))
    for p in (fa if isinstance(fa[0][0], (list, tuple)) else [fa]):
        sagomato([verso_su(p)], .006, stoffa("fucsia", .05, .02), z + .001, .002)
    piatta("MISS VETRINA", OSWALD, cx, .130, z + .009, .60, .080, pittura("crema", .02), peso=700, gradi=-38)
    scritta("NEGLO", ABRIL, .640, .200, .012, 1.70, .420, liscio(col("fucsia"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("moda", JOSEFINO, .640, -.290, .90, .220, pittura("notte", .05), peso=700)


@insegna("tricase_droprist")
def f():
    """Abbigliamento: il paracadute, col pacco che scende. La roba nuova arriva dal cielo, e finisce in un minuto."""
    strada((3.2, 1.6))
    n = 8
    X = lambda k: 1.42 * math.sin(math.pi * (k / n - .5))
    for k in range(n):
        x0, x1 = X(k), X(k + 1)
        m = [(x0 * math.sin(math.pi / 2 * j / 14), -.10 + .84 * math.cos(math.pi / 2 * j / 14)) for j in range(15)]
        d = [(x1 * math.sin(math.pi / 2 * j / 14), -.10 + .84 * math.cos(math.pi / 2 * j / 14)) for j in range(15)]
        or_ = [(x0 + (x1 - x0) * j / 8, -.10 + .060 * math.sin(math.pi * j / 8)) for j in range(1, 8)]
        sagomato([verso_su(m + or_ + d[:0:-1])], .100, liscio(col("petrolio" if k % 2 else "arancio"), .4, .5, .04), .012 + .0006 * (k % 2), .020)
    co = corda_((.92, .88, .76))
    for k in range(n + 1):
        tubo([(X(k) * .985, -.090, .060), (X(k) * .17, -.440, .070)], .006, co, morbido=False)
    zt = pannello(nastro(2.20, .340, .12, .0), liscio(col("crema"), .4, .5, .03), .014, .116, y=.200, smusso=.004)
    piatta("DROPLIST", BUNGEE, 0, .200, zt, 1.66, .240, pittura("petrolio", .03))
    z = pannello(rett(1.80, .290, .02), vero("oak_veneer_01", .6, forza=.5, luce=1.3), .120, .012, y=-.590, smusso=.014)
    piatta("moda donna · uomo", JOSEFINO, 0, -.590, z, 1.54, .145, pittura("bordeaux", .03), peso=700)


@insegna("tricase_nero_palm")
def f():
    """Abbigliamento: l'isola deserta, tutta nera contro il sole. Una palma, un'amaca e nessuno che ti chiede la taglia."""
    strada((3.2, 1.6))
    sagomato([verso_su([(-.20 + .74 * math.cos(math.radians(6 * k)), -.20 + .90 * math.sin(math.radians(6 * k))) for k in range(31)])], .016, liscio(col("arancio"), .4, .5, .03), .012, .004)
    ne = liscio((.045, .042, .05), .5, .4, .03)
    def palma(x, y, h, pieg, l):
        q = [(x + pieg * (k / 14) ** 1.7, y + h * k / 14) for k in range(15)]
        w = lambda k: .046 - .020 * k / 14
        sagomato([verso_su([(a - w(k), b) for k, (a, b) in enumerate(q)] + [(a + w(14 - k), b) for k, (a, b) in enumerate(q[::-1])])], .060, ne, .034, .014)
        cx, cy = q[-1]
        for g, m in ((8, 1.), (38, .9), (82, .7), (128, .85), (165, 1.), (200, .9), (-26, .9)):
            t = math.radians(g)
            c = [(cx + l * m * s * math.cos(t), cy + l * m * (s * math.sin(t) - .62 * s * s)) for s in [j / 10 for j in range(11)]]
            sagomato([verso_su([(a, b + .050 * math.sin(math.pi * min(1, j / 9))) for j, (a, b) in enumerate(c)] + [(a, b - .050 * math.sin(math.pi * min(1, j / 9)) - .002) for j, (a, b) in list(enumerate(c))[::-1]])], .030, ne, .060 + .0015 * (g % 7), .008)
    palma(-.72, -.24, .74, .30, .46)
    palma(.52, -.24, .56, -.22, .36)
    z = pannello(verso_su(curva([(-1.40, -.36), (-.90, -.20), (-.10, -.16), (.80, -.20), (1.40, -.36), (1.36, -.66), (.60, -.74), (-.60, -.74), (-1.36, -.66)], True, 8)), ne, .080, .030, smusso=.024)
    piatta("Palma Nera", PACIFICO, 0, -.395, z + .002, 1.90, .300, pittura("giallo", .03))
    piatta("moda donna · uomo", JOSEFINO, 0, -.630, z + .002, 1.50, .120, pittura("crema", .03), peso=700)


@insegna("tricase_delitia_coffee_mole")
def f():
    """Caffè: la ciambella con la glassa e gli zuccherini. Il buco è la parte senza calorie."""
    strada((3.2, 1.6))
    a, b = ovale(.720, .720, 100), ovale(.230, .230, 60)[::-1]
    sagomato([a, b], .150, granuloso((.80, .52, .24), (.60, .34, .12), 20, .006, .8), .012, .060, -.720, 0)
    g = lambda r0, am, n, f0: [((r0 + am * math.sin(n * t + f0)) * math.cos(t), (r0 + am * math.sin(n * t + f0)) * math.sin(t)) for t in [2 * math.pi * k / 120 for k in range(120)]]
    gl = liscio(tinta("#5a2a14"), .06, 1., .02)
    sagomato([g(.630, .030, 9, 0), g(.300, .018, 6, 1)[::-1]], .060, gl, .130, .028, -.720, 0)
    r = random.Random(5)
    C = ("giallo", "fucsia", "azzurro", "bianco", "verde", "arancio")
    for k in range(54):
        t, q = 2 * math.pi * ((k * .618) % 1), .360 + .210 * ((k * .382) % 1)
        sagomato([spostata(rett(.070, .022, .011), -.720 + q * math.cos(t), q * math.sin(t), r.uniform(0, 180))], .018, liscio(col(C[k % 6]), .2, .8, 0), .184, .007)
    scritta("Delizia", LOBSTER, .780, .330, .012, 1.34, .440, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.007)
    scritta("COFFEE & MORE", ANTON, .780, -.040, .012, 1.36, .200, liscio(col("petrolio"), .2, .7, .04), d=.030, smusso=.004)
    sul_muro("cornetti", JOSEFINO, .780, -.330, .80, .150, pittura("bordeaux", .05), peso=700)
    sul_muro("pasticciotti", JOSEFINO, .780, -.560, 1.10, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_le_striddule")
def f():
    """Rosticceria: il calderone di rame con le strittule che bollono. Chi passa col naso basso è già entrato."""
    strada((3.2, 1.6))
    ra = metallo("rame", .16, .25, .3)
    sagomato([rett(2.40, .300, .14)], .100, liscio(tinta("#4a2412"), .5, .4, .05), .012, .020, 0, .330)
    gr = [granuloso(c, d, 24, .010, .6) for c, d in (((.84, .56, .24), (.62, .34, .10)), ((.74, .44, .16), (.50, .25, .07)), ((.90, .70, .40), (.70, .44, .18)))]
    r = random.Random(23)
    for k in range(46):
        x = -1.06 + 2.12 * ((k * .618) % 1)
        y = .340 + r.uniform(-.04, .20) * (1 - (x / 1.2) ** 2 * .6)
        p = [(x + r.uniform(.045, .095) * math.cos(2 * math.pi * j / 7), y + r.uniform(.035, .075) * math.sin(2 * math.pi * j / 7)) for j in range(7)]
        sagomato([verso_su(curva(p, True, 3))], .070, gr[k % 3], .050 + .003 * (k % 11), .022)
    z = pannello(verso_su(curva([(-1.26, .28), (-1.30, -.10), (-1.10, -.50), (-.60, -.70), (0, -.74), (.60, -.70), (1.10, -.50), (1.30, -.10), (1.26, .28), (0, .285)], True, 8)), ra, .160, .012, smusso=.060)
    sagomato([rett(2.66, .090, .04)], .190, ra, .010, .038, 0, .270)
    for s in (-1, 1):
        tubo([(s * 1.24, .18, .120), (s * 1.42, .22, .130), (s * 1.46, .06, .130), (s * 1.28, -.02, .120)], .026, liscio((.06, .055, .05), .5, .4, .04))
    piatta("Le Strittule", LOBSTER, 0, -.060, z + .002, 1.90, .370, pittura("crema", .02))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.400, z + .002, 1.64, .125, pittura("giallo", .02), peso=700)


@insegna("tricase_du_nord")
def f():
    """Abbigliamento: il maglione coi disegni del nord, che pizzica. A Tricase si mette tre giorni l'anno, e ci si vanta."""
    strada((3.2, 1.6))
    la, bi = stoffa("carminio", .05, .03), stoffa("crema", .05, .02)
    z = pannello(verso_su(raccorda([(-.74, .70), (-.30, .70), (0, .60), (.30, .70), (.74, .70), (1.46, -.20), (1.16, -.46), (.90, -.16), (.90, -.72), (-.90, -.72), (-.90, -.16), (-1.16, -.46), (-1.46, -.20), (-.74, .70)], .05)[:-1]), la, .090, .012, smusso=.030)
    q = .036
    fiocco = ("..#.#.#..", "...###...", "#..#.#..#", ".##.#.##.", "###.#.###", ".##.#.##.", "#..#.#..#", "...###...", "..#.#.#..")
    def maglia(rg, x0, y0, m, s=q):
        for j, l in enumerate(rg):
            for i, c in enumerate(l):
                if c == "#":
                    sagomato([rett(s * .94, s * .94, .004)], .004, m, z - .0006, .001, x0 + (i - len(l) / 2 + .5) * s, y0 - (j - len(rg) / 2 + .5) * s)
    for x in (-.52, 0, .52):
        maglia(fiocco, x, .340, bi)
    zi = ["".join("#" if (i + j) % 4 == 0 or (i - j) % 4 == 0 else "." for i in range(44)) for j in range(3)]
    maglia(zi, 0, .110, bi)
    maglia(zi, 0, -.420, bi)
    for s in (-1, 1):
        sagomato([verso_su([(s * 1.455, -.205), (s * 1.165, -.455), (s * 1.10, -.38), (s * 1.395, -.13)])], .100, bi, .011, .024)
    sagomato([rett(1.80, .110, .03)], .100, bi, .011, .030, 0, -.680)
    sagomato([verso_su([(-.32, .72), (.32, .72), (.26, .58), (0, .53), (-.26, .58)])], .104, bi, .011, .030)
    piatta("DU NORD", ALFA, 0, -.160, z + .002, 1.60, .290, pittura("crema", .03))
    piatta("moda donna · uomo", JOSEFINO, 0, -.550, z + .002, 1.40, .115, pittura("crema", .03), peso=700)


@insegna("tricase_rione_antico")
def f():
    """Pizzeria: il rione costruito sulla pizza: case, campanile e panni stesi. Gli affitti vanno a spicchi."""
    strada((3.2, 1.6))
    r = random.Random(12)
    C = ("crema", "ocra", "rosa", "bianco", "salmone", "crema", "tortora", "ocra")
    x = -1.16
    for k, (w, h) in enumerate(((.30, .36), (.28, .52), (.32, .40), (.24, .74), (.34, .46), (.28, .60), (.32, .38), (.24, .30))):
        xc = x + w / 2
        x += w
        d = .060 + .006 * (k % 3)
        sagomato([rett(w - .004, h, .004)], d, liscio(col(C[k]), .8, .2, .08), .012, .004, xc, .0 + h / 2 - .02)
        if k == 3:
            sagomato([rett(.110, .190, .054)], .002, liscio((.06, .05, .05), .8, 0, 0), .012 + d, .0004, xc, .580)
        elif k % 2:
            sagomato([verso_su([(xc - w / 2 - .02, h - .02), (xc + w / 2 + .02, h - .02), (xc, h + .08)])], d + .010, liscio(col("terracotta"), .6, .3, .05), .012, .004)
        for j in range(0 if k == 3 else 1 if h < .45 else 2):
            sagomato([rett(.060, .090, .004)], .002, liscio(tinta("#33566b"), .2, .8, 0), .012 + d, .0004, xc + .04 * (j - .5), h - .16 - .18 * j)
    tubo([(-.84, .300, .090), (-.66, .270, .094), (-.50, .290, .090)], .005, corda_((.9, .85, .7)))
    for k, c in enumerate(("carminio", "bianco", "azzurro")):
        sagomato([rett(.070, .100, .006)], .006, stoffa(c, .03), .090, .002, -.760 + .090 * k, .225)
    cr = granuloso((.84, .58, .28), (.58, .32, .12), 14, .014, .8)
    sagomato([verso_su(curva([(-1.46, -.02), (-1.30, .07), (0, .09), (1.30, .07), (1.46, -.02), (1.30, -.12), (0, -.14), (-1.30, -.12)], True, 8))], .150, cr, .012, .060)
    z = pannello(verso_su([(-1.34, -.06), (1.34, -.06), (1.24, -.72), (-1.24, -.72)]), liscio(tinta("#c23a26"), .35, .6, .04), .100, .014, smusso=.016)
    mo = liscio(tinta("#f4e6bf"), .25, .7, .02)
    g = [(-1.33, -.06), (1.33, -.06)] + [(1.33 - 2.66 * k / 60, -.17 - .030 * math.sin(k * .9) - .030 * math.sin(k * .37)) for k in range(61)]
    sagomato([verso_su(g)], .014, mo, z - .002, .005)
    piatta("RIONE ANTICO", ALFA, 0, -.370, z + .002, 2.14, .250, pittura("crema", .03))
    piatta("cucina salentina", JOSEFINO, 0, -.605, z + .002, 1.50, .130, pittura("giallo", .03), peso=700)


@insegna("tricase_falmacia_balboa")
def f():
    """Bar: la croce verde di notte, e in mezzo la tazzina. Uno spritz ogni otto ore, salvo diverso parere del barista."""
    strada((3.2, 1.6))
    cx = -.800
    cr = [(-.25, .68), (.25, .68), (.25, .25), (.68, .25), (.68, -.25), (.25, -.25), (.25, -.68), (-.25, -.68), (-.25, -.25), (-.68, -.25), (-.68, .25), (-.25, .25)]
    c = verso_su([(x + cx, y) for x, y in cr])
    z = pannello(c, liscio((.05, .065, .055), .3, .6, .03), .100, .012, smusso=.014)
    ve = acceso((.10, 1., .35), 1.6)
    for d in (.045, .110):
        q = largo_(c, -d)
        sagomato([q, largo_(c, -d - .018)[::-1]], .012, ve, z - .002, .003)
    figura_("coffee-cup", cx, .010, z, .440, acceso((1., .92, .75), 1.5))
    scritta("Farmacia", KAUSHAN, .700, .380, .012, 1.44, .330, liscio(col("bosco"), .2, .7, .04), d=.036, smusso=.006)
    scritta("BARBOA", ALFA, .700, .010, .012, 1.44, .290, liscio(col("carminio"), .2, .7, .04), d=.036, smusso=.006)
    sul_muro("caffè", JOSEFINO, .700, -.330, .56, .160, pittura("bordeaux", .05), peso=700)
    sul_muro("aperitivi", JOSEFINO, .700, -.570, .90, .170, pittura("bordeaux", .05), peso=700)


costruisci_tutte()
