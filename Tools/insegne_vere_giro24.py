"""Le insegne di Leuca (ventiquattresimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("leuca_vinelia_renna")
def f():
    """Enoteca: la cantinetta con le bottiglie coricate, viste dal tappo."""
    strada((3.2, 1.5))
    leg = vero("smoked_walnut_veneer", 1., tinge=(.30, .15, .07), forza=.6, luce=1.2, lucido=.3)
    pannello(rett(2.88, .560, .02), leg, .020, .010, y=.380, smusso=.006)
    sagomato([spostata(rett(2.88, .560, .02), 0, .380), spostata(rett(2.78, .460, .01), 0, .380)[::-1]], .070, leg, .012, .008)
    cap = ("carminio", "oro", "bosco", "bordeaux", "notte", "oro", "carminio", "bosco")
    for k in range(8):
        x = -1.200 + .343 * k
        tornito([(0, .020), (.060, .018), (.130, .006), (.145, 0)], liscio((.045, .09, .045), .06, 1., .05), x, .380, .034, "Z")
        tornito([(0, .062), (.048, .060), (.054, .050), (.054, 0)], pittura(cap[k], .08, lucido=.6), x, .380, .046, "Z")
        if k:
            scatola(.024, .470, .060, leg, x - .1715, .380, .020, .004)
    z = pannello(rett(2.88, .700, .03), pittura("panna", .18, legno=True), .040, .010, y=-.300, filo=pittura("bordeaux", .05), dentro=.030, spesso=.011, smusso=.007)
    piatta("Vineria Lenna", OLEO, 0, -.235, z, 2.10, .280, pittura("bordeaux", .07))
    piatta("vini del Salento", OLEO, 0, -.505, z, .98, .110, pittura("cacao", .03))


@insegna("leuca_gi_erre_esse")
def f():
    """Abbigliamento: i cubi dell'alfabeto, e sotto come si leggono."""
    strada((3.2, 1.1))
    leg = vero("oak_veneer_01", .7, tinge=(.84, .64, .38), forza=.5, luce=1.4)
    for k, (t, s, c) in enumerate((("G", "gi", "carminio"), ("R", "erre", "petrolio"), ("S", "esse", "ocra"))):
        x = -1.080 + .640 * k
        z = pannello(rett(.580, .860, .05), leg, .090, .010, x=x, gradi=(-2, 1.5, -1)[k], smusso=.016)
        pannello(rett(.480, .520, .03), pittura(c, .12), .003, z, x=x, y=.110, gradi=(-2, 1.5, -1)[k], smusso=.0005)
        piatta(t, ALFA, x, .110, z + .003, None, .360, pittura("panna", .05), gradi=(-2, 1.5, -1)[k])
        piatta(s, CAVEAT, x, -.290, z, None, .150, pittura("cacao", .02), gradi=(-2, 1.5, -1)[k])
    sul_muro("moda", ALFA, 1.060, .130, .62, .170, pittura("carminio", .04))
    sul_muro("donna", ALFA, 1.060, -.110, .62, .150, pittura("bordeaux", .04))
    sul_muro("uomo", ALFA, 1.060, -.310, .62, .150, pittura("bordeaux", .04))


@insegna("leuca_santa_marina")
def f():
    """Ristorante: la stella marina, che per una santa è il simbolo giusto."""
    strada((3.2, 1.1))
    st = curva([((.440 if k % 2 == 0 else .155) * math.cos(math.radians(100 + 36 * k)), (.440 if k % 2 == 0 else .155) * math.sin(math.radians(100 + 36 * k))) for k in range(10)])
    z0 = pannello(st, granuloso((.78, .26, .09), (.66, .18, .06), 14, .004, .8), .060, .040, x=-1.060, smusso=.030)
    for k in range(5):
        for j in range(5):
            g = math.radians(100 + 72 * k)
            sagomato([poligono(12, .018 - .002 * j)], .007, pittura("crema", .04), z0 - .003, .003, -1.060 + (.06 + .066 * j) * math.cos(g), (.06 + .066 * j) * math.sin(g))
    z = pannello(rett(2.20, .640, .10), pittura("azzurro", .18, lucido=.3), .032, .010, x=.320, filo=pittura("panna", .05), dentro=.028, spesso=.011, smusso=.007)
    piatta("Santa Marina", LOBSTER, .460, .070, z, 1.60, .260, pittura("panna", .06))
    piatta("cucina salentina", LOBSTER, .460, -.180, z, .92, .105, pittura("giallo", .03))


@insegna("leuca_vesamo")
def f():
    """Ristorante: le due maracas del bolero. Vesamò, vesamò mucho."""
    strada((3.2, 1.4))
    for s in (-1, 1):
        c = pittura("carminio" if s < 0 else "bosco", .12, lucido=.6)
        tubo([(s * .72, .010, .050), (s * .30, -.500, .050)], .036, vero("oak_veneer_01", .6, tinge=(.80, .58, .32), luce=1.3), morbido=False)
        zm = pannello(spostata(ovale(.400, .300, 50), 0, 0), c, .090, .010, x=s * .980, y=.280, gradi=s * 46, smusso=.040)
        for k in range(7):
            sagomato([goccia(0, 0, .110, .050, 360 / 7 * k)], .0012, pittura("giallo", .04), zm, .0002, s * 1.050, .360)
    z = pannello(nastro(2.10, .520, .16), pittura("panna", .12), .030, .104, y=-.060, filo=pittura("carminio", .05), dentro=.028, spesso=.010, smusso=.006)
    piatta("Vesamò", BERK, 0, .020, z, 1.24, .270, pittura("carminio", .05), grasso=.003)
    piatta("antipasti · primi · dolci", BERK, 0, -.215, z, 1.18, .090, pittura("cacao", .02))


@insegna("leuca_capitan_nemmeno")
def f():
    """Ristorante: il cannocchiale tirato tutto fuori. Terra in vista? Nemmeno."""
    strada((3.2, .95))
    ott = metallo("ottone", .18, .14, .22)
    cuo = vero("lacquered_cherry_wood", .6, tinge=(.34, .12, .05), forza=.5, luce=1.1, lucido=.4)
    for x0, x1, h, d, m in ((-1.42, -1.02, .170, .050, ott), (-1.04, -.50, .225, .064, cuo), (-.54, 1.26, .300, .080, cuo)):
        z = pannello([(x0, -h), (x1, -h), (x1, h), (x0, h)], m, d, .010, smusso=.030)
    for x, h in ((-1.42, .200), (-1.03, .250), (-.53, .325)):
        pannello(rett(.070, 2 * h, .016), ott, .092, .010, x=x + .02, smusso=.016)
    pannello([(1.22, -.325), (1.43, -.365), (1.43, .365), (1.22, .325)], ott, .096, .010, smusso=.024)
    piatta("Capitan Nemmeno", SANCREEK, .350, .060, z, 1.46, .210, pittura("crema", .05))
    piatta("crudi · fritture di mare", SANCREEK, .350, -.140, z, 1.16, .092, pittura("ocra", .02))


@insegna("leuca_cortile_di_leuca")
def f():
    """Lavanderia: la tavola da lavare della nonna, coricata, con la saponetta."""
    strada((3.2, 1.4))
    leg = vero("oak_veneer_01", 1., tinge=(.72, .50, .28), forza=.6, luce=1.35)
    for y in (-.560, .560):
        scatola(2.84, .120, .070, leg, 0, y, .010, .012)
    for x in (-1.360, .720):
        scatola(.120, 1.14, .062, leg, x, 0, .010, .010)
    zi = metallo("alluminio")
    for k in range(21):
        tubo([(-1.270 + .0955 * k, -.500, .030), (-1.270 + .0955 * k, .500, .030)], .034, zi, morbido=False)
    sap = pannello(rett(.560, .380, .14), liscio((.50, .62, .36), .2, .8, .05), .080, .010, x=1.080, y=-.100, smusso=.034)
    piatta("72%", ALFA, 1.080, -.100, sap, None, .120, pittura("bosco", 0))
    for x, y, q in ((.95, .22, .070), (1.14, .30, .050), (1.27, .17, .038)):
        sagomato(sposta(anello(q, q, .010, 30), x, y), .010, plastica("celeste", .1, 1.), .010, .003)
    z = pannello(rett(1.84, .640, .03), pittura("blu", .14, lucido=.3), .026, .066, x=-.320, filo=pittura("panna", .04), dentro=.026, spesso=.010, smusso=.006)
    piatta("Cortile di Leuca", YESEVA, -.320, .070, z, 1.56, .200, pittura("panna", .05))
    piatta("lavanderia · stireria", YESEVA, -.320, -.160, z, 1.14, .100, pittura("celeste", .02))


@insegna("leuca_la_zuccherino_leuca")
def f():
    """Gelateria: il cono coricato, lungo tre metri, con le palle in fondo."""
    strada((3.2, 1.3))
    cia = granuloso((.80, .52, .22), (.68, .39, .13), 8, .002, .6)
    a = [(-1.43, -.030), (.56, -.430), (.56, .430), (-1.43, .030)]
    for k, (x, y, c) in enumerate(((.78, .210, "rosa"), (.78, -.210, "menta"), (1.10, 0, "crema"))):
        pannello(curva([((.300 + .014 * math.sin(7 * t)) * math.cos(t), (.290 + .014 * math.sin(7 * t)) * math.sin(t)) for t in (2 * math.pi * j / 28 for j in range(28))]), liscio(col(c), .45, .4, .04), .080 + .004 * k, .010 + .006 * k, x=x, y=y, smusso=.040)
    z = pannello(largo_(a, 0), cia, .070, .030, smusso=.020)
    scu = granuloso((.56, .30, .09), (.48, .24, .06), 20, .001, .7)
    for k in range(18):
        for s in (-1, 1):
            x = -1.5 + .130 * k
            ritaglia([riga([(x, -s * .5), (x + .60, s * .5)], .012)], a, scu, z + (.0006 if s > 0 else 0), .0015, -.012)
    pannello(rett(.110, .960, .04), cia, .084, .034, x=.560, smusso=.018)
    zt = pannello([(-.66, -.140), (.40, -.300), (.40, .300), (-.66, .140)], pittura("panna", .06), .004, z + .002, smusso=.001)
    piatta("Leuca", LOBSTER, -.030, .060, zt, .62, .190, pittura("fucsia", .03))
    piatta("Dolce", LOBSTER, .060, -.120, zt, .50, .150, pittura("petrolio", .03))
    sul_muro("gelati · spumoni", LOBSTER, -.800, -.500, 1.00, .130, pittura("bordeaux", .04))


@insegna("leuca_volpe_di_mare")
def f():
    """Ristorante: un pesce rosso di pelo, con le orecchie e la coda di volpe."""
    strada((3.2, 1.05))
    ros, bia, ner = pittura("arancio", .12, lucido=.4), pittura("panna", .08), pittura("cacao", .08)
    pannello([(-.70, .300), (-1.00, .210), (-.95, .470)], ros, .034, .008, smusso=.008)
    pannello([(-.50, .340), (-.74, .300), (-.66, .500)], ros, .034, .014, smusso=.008)
    coda = curva([(.86, -.060), (1.10, -.320), (1.40, -.420), (1.34, -.16), (1.43, .05), (1.34, .22), (1.36, .440), (1.08, .300), (.86, .060)])
    pannello(coda, ros, .040, .008, smusso=.014)
    ritaglia([[(1.24, -.6), (1.6, -.6), (1.6, .6), (1.24, .6), (1.30, .3), (1.20, .1), (1.30, -.1), (1.20, -.3)]], coda, bia, .0482, .0014, -.014)
    a = coricato([(-1.43, .010), (-1.16, .170), (-.70, .350), (-.10, .400), (.50, .290), (.96, .090)])
    z = pannello(a, ros, .070, .012, smusso=.030)
    ritaglia([[(-1.5, -.6), (1.2, -.6), (.9, -.07), (.3, -.230), (-.5, -.270), (-1.0, -.100), (-1.5, -.02)]], a, bia, z - .0008, .0018, -.022)
    sagomato([poligono(24, .034)], .010, plastica("nero", .06, 1.), z, .004, -1.060, .070)
    sagomato([ovale(.040, .034, 20)], .030, ner, .050, .010, -1.410, .0)
    piatta("Volpe di Mare", OLEO, -.110, .060, z + .001, 1.60, .220, pittura("panna", .05))
    piatta("cucina salentina", OLEO, -.110, -.165, z + .002, .90, .095, pittura("cacao", .03))


@insegna("leuca_del_molo")
def f():
    """Bar: il pontile di legno sui pali, con l'acqua sotto."""
    strada((3.2, 1.05))
    pal = vero("wood_table_worn", .6, tinge=(.34, .22, .13), forza=.8, luce=1.2)
    for x in (-1.26, -.42, .42, 1.26):
        pannello(rett(.130, .860, .03), pal, .070, .010, x=x, y=.020, smusso=.024)
        scatola(.150, .050, .078, pittura("bianco", .10), x, .400, .010, .008)
    leg = [vero("oak_veneer_01", .8, tinge=c, forza=.7, luce=1.3) for c in ((.60, .44, .28), (.54, .39, .25))]
    for k in range(3):
        z = pannello(rett(2.88, .160, .01), leg[k % 2], .024, .084, y=.190 - .166 * k, smusso=.006)
    for k, (c, y, f) in enumerate((("petrolio", -.360, 0), ("acqua", -.430, 1.6))):
        pannello([(-1.44, -.500), (1.44, -.500)] + [(1.44 - 2.88 * j / 90, y + .032 * math.sin(.42 * j + f)) for j in range(91)], pittura(c, .10, lucido=.5), .020, .110 + .012 * k, smusso=.004)
    piatta("Del Molo", ALFA, 0, .090, z + .001, 1.56, .260, pittura("bianco", .10))
    piatta("caffè · aperitivi", ALFA, 0, -.165, z + .001, 1.12, .110, pittura("notte", .05))


@insegna("leuca_melisso")
def f():
    """Gelateria: il favo, con le api che sono venute a vedere."""
    strada((3.2, 1.45))
    cer = pittura("ocra", .10, lucido=.5)
    mie = [liscio(c, .07, 1., 0) for c in ((.86, .46, .045), (.90, .56, .09), (.78, .36, .025))]
    r = random.Random(14)
    q = .150
    for i in range(-5, 6):
        for j in range(-3, 4):
            x, y = i * q * 1.56, j * q * 1.80 + (q * .90 if i % 2 else 0)
            if (x / 1.36) ** 2 + (y / .62) ** 2 > 1.02 or abs(y) > .56:
                continue
            sagomato([poligono(6, q * 1.02), poligono(6, q * .80)[::-1]], .036, cer, .010, .006, x, y)
            sagomato([poligono(6, q * .81)], .012 + .010 * r.random(), mie[r.randrange(3)], .008, .003, x, y)
    z = pannello([(-.98, 0), (-.80, -.290), (.80, -.290), (.98, 0), (.80, .290), (-.80, .290)], pittura("panna", .08), .024, .054, filo=pittura("ocra", .04), dentro=.026, spesso=.012, smusso=.006)
    piatta("Melisso", PLAYBALL, 0, .050, z, 1.16, .270, pittura("cacao", .04), grasso=.004)
    piatta("gelato artigianale", JOSEFINO, 0, -.190, z, .96, .092, pittura("mattone", .02), peso=700)
    for x, y in ((-1.22, .560), (1.24, .540), (1.30, -.560)):
        for s in (-1, 1):
            sagomato([spostata(ovale(.060, .034, 20), s * .030, .050, s * 50)], .006, pittura("celeste", 0), .030 + .003 * s, .002, x, y)
        b = spostata(ovale(.080, .050, 26), x, y)
        zb = pannello(b, pittura("giallo", .06, lucido=.5), .026, .010, smusso=.012)
        for k in (-1, 0, 1):
            ritaglia([spostata(rett(.018, .2), x + .040 * k, y)], b, pittura("nero", .04), zb - .002 * abs(k), .002, -.006)


@insegna("leuca_del_cortiletto")
def f():
    """Pizzeria: il cancelletto del cortile, coi riccioli di ferro. È sempre accostato."""
    strada((3.2, 1.65))
    fe = pittura("bosco", .18, lucido=.3)
    for s in (-1, 1):
        scatola(.130, 1.34, .070, vero("sandstone_cracks", .8, tinge=(.80, .66, .46), forza=.5, luce=1.3), s * 1.360, -.060, .010, .012)
        sagomato([poligono(30, .100)], .070, vero("sandstone_cracks", .8, tinge=(.80, .66, .46), forza=.5, luce=1.3), .010, .030, s * 1.360, .670)
    su = lambda x: .360 + .300 * math.cos(x * 1.20)
    for k in range(23):
        x = -1.232 + .112 * k
        tubo([(x, -.640, .030), (x, su(x), .030)], .011, fe, morbido=False)
        sagomato([goccia(0, 0, .090, .044, 90)], .016, fe, .022, .004, x, su(x) - .01)
    for y in (-.620, -.380):
        scatola(2.60, .034, .024, fe, 0, y, .034, .004)
    tubo([(x, su(x) - .070, .044) for x in [-1.28 + .128 * k for k in range(21)]], .015, fe)
    z = pannello(ovale(1.02, .320, 90, .8), pittura("panna", .14), .024, .060, y=.030, filo=pittura("carminio", .05), dentro=.026, spesso=.011, smusso=.006)
    piatta("Del Cortiletto", OLEO, 0, .085, z, 1.52, .220, pittura("carminio", .06))
    piatta("pizze · rustici · panzerotti", OLEO, 0, -.130, z, 1.20, .085, pittura("bosco", .02))


@insegna("leuca_santa_chiara_enoteca_vino_ba")
def f():
    """Bar: l'uovo al tegamino. Santa è la chiara, il rosso ci sta in mezzo."""
    strada((3.2, 1.45))
    a = curva([(-1.40, .060), (-1.18, .440), (-.70, .520), (-.20, .640), (.40, .540), (.90, .600), (1.34, .300), (1.42, -.120), (1.10, -.460), (.50, -.520), (0, -.640), (-.60, -.520), (-1.16, -.460)])
    z = pannello(a, liscio((.90, .89, .84), .22, .8, .05), .040, .010, smusso=.026)
    zt = pannello(ovale(.330, .320, 60), liscio((.94, .46, .03), .07, 1., 0), .070, z - .004, x=.900, y=.030, smusso=.050)
    sagomato([spostata(ovale(.050, .022, 20), .800, .150, 40)], .0010, pittura("bianco", 0), zt - .001, .0002)
    piatta("Santa Chiara", BERK, -.350, .150, z, 1.56, .270, pittura("bordeaux", .03), grasso=.002)
    piatta("enoteca · vino bar", BERK, -.350, -.110, z, 1.24, .135, pittura("cacao", .02))
    piatta("caffè · aperitivi", BERK, -.350, -.320, z, .84, .095, pittura("mattone", .02))


@insegna("leuca_l_angolo_turchese")
def f():
    """Pescheria: l'acquario, coi pesci che fanno finta di niente."""
    strada((3.2, 1.55))
    pannello(rett(2.86, 1.30, .05), metallo("alluminio"), .070, .010, smusso=.012)
    v = rett(2.74, 1.18, .03)
    z = pannello(v, liscio((.06, .46, .50), .06, 1., 0), .004, .0785, smusso=.001)
    ritaglia([[(-1.5, .46), (1.5, .46), (1.5, .8), (-1.5, .8)]], v, liscio((.62, .84, .84), .06, 1., 0), z, .0006)
    r = random.Random(9)
    ritaglia([[(-1.5, -.8), (1.5, -.8)] + [(1.5 - .1 * k, -.450 + .03 * math.sin(k)) for k in range(31)]], v, granuloso((.84, .70, .44), (.70, .54, .30), 30, .003, .9), z, .006)
    for x in (-1.20, -1.08, 1.14, 1.26):
        sagomato([riga([(x + .035 * math.sin(.9 * k), -.50 + .075 * k) for k in range(int(r.uniform(7, 12)))], .034)], .003, pittura("bosco", .05), z + .0062, .001)
    for x, y, c, s, q in ((-.98, .280, "arancio", 1, 1), (.98, -.120, "giallo", -1, .9), (-.86, -.360, "fucsia", 1, .7), (.90, .330, "panna", -1, .7)):
        p = fusa(ovale(.130, .070, 30), [(-.09, 0), (-.21, .080), (-.18, 0), (-.21, -.080)], tondo=.004)
        p = [(s * u * q, w * q) for u, w in p]
        sagomato([p if s > 0 else p[::-1]], .012, pittura(c, .06, lucido=.5), z + .002, .004, x, y)
        sagomato([poligono(12, .012)], .001, pittura("nero", 0), z + .014, .0002, x + s * .080 * q, y + .018)
        for k in range(3):
            sagomato(sposta(anello(.014 + .004 * k, .014 + .004 * k, .004, 16), x + s * (.17 + .02 * k), y + .05 + .06 * k), .001, pittura("panna", 0), z + .001, .0002)
    piatta("L'Angolo", LOBSTER, 0, .220, z + .001, .96, .230, pittura("panna", .04))
    piatta("Turchese", LOBSTER, 0, -.040, z + .001, 1.16, .250, pittura("panna", .04))
    piatta("pesce fresco", LOBSTER, 0, -.300, z + .001, .74, .110, pittura("giallo", .02))


@insegna("leuca_pocca_puccie")
def f():
    """Rosticceria: la puccia con le olive, e manca un morso."""
    strada((3.2, 1.35))
    a0 = ovale(1.40, .580, 110, .86)
    morsi = [spostata(poligono(30, .150), x, y) for x, y in ((1.30, .42), (1.40, .18), (1.16, .60))]
    a = max(O.margine([a0], 0, .003, meno=morsi), key=len)
    pannello(a, granuloso((.92, .84, .66), (.84, .72, .48), 30, .004, .9), .060, .010, smusso=.014)
    b = max(O.margine([ovale(1.35, .540, 110, .86)], 0, .003, meno=[largo_(m, .030) for m in morsi]), key=len)
    z = pannello(b, granuloso((.76, .48, .20), (.58, .31, .10), 5, .003, .7), .022, .062, smusso=.016)
    r = random.Random(4)
    for x, y in ((-1.10, .12), (-.92, -.26), (-.70, .36), (-.98, .30), (.92, -.28), (1.06, -.06), (.70, .38), (-.30, -.42), (.36, -.43), (.10, .44)):
        sagomato([ovale(.060, .046, 22), ovale(.020, .016, 12)[::-1]], .014, liscio((.055, .035, .045), .12, .9, 0), z - .002, .006, x, y, r.uniform(0, 180))
    piatta("Pocca Puccia", PAYTONE, 0, .080, z, 1.56, .230, pittura("carminio", .04))
    piatta("pizze · rustici · panzerotti", PAYTONE, 0, -.180, z, 1.40, .092, pittura("cacao", .02))


@insegna("leuca_poca_baguette")
def f():
    """Paninoteca: il sacchetto lungo della baguette, e dentro n'è rimasto il culetto."""
    strada((3.2, 1.25))
    cr = granuloso((.78, .48, .18), (.60, .33, .09), 7, .004, .7)
    pannello(coricato([(.60, .200), (.94, .200), (1.24, .170), (1.40, .080), (1.43, .02)]), cr, .070, .012, smusso=.034)
    for k in range(2):
        sagomato([spostata(ovale(.030, .130, 22), .98 + .17 * k, 0, -24)], .004, granuloso((.92, .78, .52), (.84, .66, .38), 20, .001, .9), .076, .001)
    rr = random.Random(6)
    a = [(-1.42, -.400), (.76, -.320)] + [(.76 + .05 * (k % 2), -.320 + .640 * k / 14) for k in range(1, 14)] + [(.76, .320), (-1.42, .400)]
    z = pannello(a, pittura("sabbia", .08, lucido=0), .040, .050, smusso=.012)
    for y in (-.235, .235):
        ritaglia([spostata(rett(3, .034), 0, y)], a, pittura("carminio", .04, lucido=0), z, .0006)
    piatta("Poca", PLAYBALL, -.900, .015, z, .62, .250, pittura("blu", .03, lucido=0), grasso=.004)
    piatta("Baguette", PLAYBALL, .030, .015, z, 1.06, .250, pittura("carminio", .03, lucido=0), grasso=.004)
    sul_muro("panini · patatine", PLAYBALL, -.300, -.520, 1.20, .120, pittura("bordeaux", .04), grasso=.002)
    for k in range(15):
        q = rr.uniform(.008, .020)
        sagomato([poligono(6, q)], q, cr, .008, .003, rr.uniform(.90, 1.42), -.38 + rr.uniform(-.09, .06), rr.uniform(0, 60))


@insegna("leuca_hostelia_al_pardo")
def f():
    """Ristorante: la pelliccia finta, a macchie, che fa molto signora."""
    strada((3.2, 1.05))
    a = ovale(1.42, .470, 120, .62)
    z = pannello(a, granuloso((.80, .52, .20), (.72, .43, .14), 40, .003, .9), .050, .010, smusso=.026)
    r = random.Random(21)
    fatte = []
    for _ in range(900):
        x, y, q = r.uniform(-1.38, 1.38), r.uniform(-.43, .43), r.uniform(.038, .062)
        if any((x - u) ** 2 + (y - v) ** 2 < (q + w + .018) ** 2 for u, v, w in fatte) or not O.nel_pieno(x, y, [largo_(a, -.045)]):
            continue
        fatte.append((x, y, q))
        g0 = r.uniform(0, 360)
        sagomato([ovale(q * .62, q * .50, 14)], .0006, pittura("marrone", 0, lucido=0), z, .0001, x, y)
        for k in range(3):
            sagomato([riga([(q * math.cos(math.radians(g0 + 120 * k + h)), q * .86 * math.sin(math.radians(g0 + 120 * k + h))) for h in range(0, 86, 12)], .017)], .0008, pittura("nero", 0, lucido=0), z, .0001, x, y)
    zt = pannello(ovale(1.00, .290, 90, .8), pittura("nero", .10, lucido=.5), .020, z, filo=metallo("oro", .2, .1, .15), dentro=.024, spesso=.011, smusso=.006)
    piatta("Hosteria al Pardo", LIMELIGHT, 0, .045, zt, 1.60, .170, pittura("crema", .04))
    piatta("cucina salentina", LIMELIGHT, 0, -.140, zt, .90, .085, pittura("ocra", .02))


@insegna("leuca_bacio_di_pugria")
def f():
    """Ristorante: due pesci che si danno un bacio, e in mezzo ci scappa il cuore."""
    strada((3.2, 1.0))
    for s, c, c2 in ((-1, "petrolio", "acqua"), (1, "carminio", "salmone")):
        b = coricato([(-1.43, .010), (-1.30, .060), (-1.06, .280), (-.60, .380), (-.20, .290), (-.050, .090), (-.030, .060)])
        co = curva([(-1.20, .060), (-1.43, .340), (-1.36, 0), (-1.43, -.340), (-1.20, -.060)])
        f_ = (lambda p: p) if s < 0 else (lambda p: [(-x, y) for x, y in p[::-1]])
        pannello(f_(co), pittura(c2, .10, lucido=.5), .036, .010, smusso=.010)
        z = pannello(f_(b), pittura(c, .12, lucido=.5), .066, .014, smusso=.026)
        sagomato([poligono(20, .034)], .006, pittura("panna", 0), z, .002, s * .190, .110)
        sagomato([poligono(16, .017)], .004, pittura("nero", 0), z + .006, .001, s * .182, .110)
    cuo = fusa(spostata(poligono(26, .050), -.042, .030), spostata(poligono(26, .050), .042, .030), [(0, -.100), (.085, .004), (-.085, .004)], tondo=.003)
    pannello(cuo, pittura("fucsia", .05, lucido=.6), .030, .060, y=.400, smusso=.008)
    piatta("Bacio", LOBSTER, -.680, .050, z + .001, .72, .240, pittura("panna", .05))
    piatta("di Puglia", LOBSTER, .680, .050, z + .001, .80, .240, pittura("panna", .05))
    piatta("cucina", LOBSTER, -.680, -.190, z + .001, None, .100, pittura("giallo", .02))
    piatta("salentina", LOBSTER, .680, -.190, z + .001, None, .100, pittura("giallo", .02))


@insegna("leuca_da_leone")
def f():
    """Pizzeria: la criniera è di fuoco, e la faccia è il nome."""
    strada((3.2, 1.6))
    for j, (c, q, n, d) in enumerate((("carminio", 1.0, 26, 0), ("arancio", .90, 26, .5), ("giallo", .80, 26, 0))):
        m = pittura(c, .10, lucido=.4)
        for k in range(n):
            t = 2 * math.pi * (k + d) / n
            x, y = .98 * q * math.cos(t), .44 * q * math.sin(t)
            g = math.degrees(math.atan2(math.sin(t) * 1.25, math.cos(t)))
            sagomato([goccia(-.10, 0, .52 * (1.0 if k % 2 else .86) * (.46 + .54 * abs(math.cos(t)) ** .7), .210, g + 9 * (-1) ** k)], .012, m, .010 + .016 * j + .004 * (k % 3), .003, x, y)
    for s in (-1, 1):
        pannello(ovale(.120, .110, 30), pittura("ocra", .10), .030, .056, x=s * .720, y=.330, smusso=.008)
    z = pannello(ovale(.980, .400, 90, .86), pittura("ocra", .10, lucido=.3), .034, .066, smusso=.014)
    for s in (-1, 1):
        sagomato([ovale(.030, .038, 20)], .006, plastica("nero", .06, 1.), z, .002, s * .200, .270)
        for k in range(3):
            sagomato([poligono(8, .008)], .001, pittura("cacao", 0), z, .0002, s * (.16 + .05 * k), .145 + .02 * (k % 2))
    sagomato([curva([(-.060, .215), (.060, .215), (.030, .165), (0, .150), (-.030, .165)])], .010, pittura("cacao", .02), z, .004)
    piatta("Da Leone", CHANGO, 0, -.010, z, 1.34, .200, pittura("carminio", .05))
    piatta("forno a legna", CHANGO, 0, -.220, z, .92, .100, pittura("cacao", .03))


@insegna("leuca_l_applodo")
def f():
    """Ristorante: la fila di boe, e la cima che ti porta a riva."""
    strada((3.2, 1.35))
    cor = corda_()
    tubo([(-1.46, .20, .030), (-1.10, .08, .040), (-.60, .12, .040), (.60, .12, .040), (1.10, .08, .040), (1.46, .20, .030)], .024, cor)
    for x, c in ((-1.130, "arancio"), (1.130, "arancio")):
        b = curva([(-.130, .300), (.130, .300), (.270, .060), (.270, -.200), (.130, -.420), (-.130, -.420), (-.270, -.200), (-.270, .060)])
        zb = pannello(b, plastica(c, .15, .9), .090, .012, x=x, smusso=.044)
        for y, h in ((.090, .060), (-.060, .130), (-.210, .060)):
            ritaglia([spostata(rett(1, h), x, y)], spostata(b, x, 0), plastica("bianco", .15, .9), zb - .001, .0012, -.036)
        pannello(rett(.130, .120, .03), plastica("nero", .2, .7), .070, .012, x=x, y=.350, smusso=.018)
        sagomato(sposta(anello(.060, .060, .018, 26), x, .440), .024, metallo("ferro"), .030, .006)
    z = pannello(rett(1.66, .720, .05), pittura("notte", .18, legno=True), .036, .070, filo=pittura("panna", .05), dentro=.028, spesso=.011, smusso=.008)
    piatta("L'Approdo", SHRIK, 0, .080, z, 1.34, .250, pittura("panna", .06))
    piatta("cucina salentina", SHRIK, 0, -.180, z, 1.06, .105, pittura("giallo", .03))
    for k, c in enumerate(("azzurro", "petrolio")):
        sagomato([riga([(-1.44 + .032 * j, -.560 - .050 * k + .020 * math.sin(.42 * j + k)) for j in range(91)], .026)], .012, pittura(c, .05, lucido=.5), .010, .003)


@insegna("leuca_3_mari_e_mezzo")
def f():
    """Ristorante: tre mattonelle di mare, e una a metà."""
    strada((3.2, 1.25))
    cc = (("notte", "blu", "azzurro"), ("petrolio", "acqua", "menta"), ("blu", "azzurro", "celeste"), ("bosco", "petrolio", "acqua"))
    for k in range(4):
        w = .740 if k < 3 else .370
        x = -1.070 + .837 * k if k < 3 else 1.255
        a = spostata(rett(w, .740, .012), x, .170)
        z = pannello(a, liscio(col(cc[k][0]), .10, 1., .04), .040, .012, smusso=.007)
        for j in range(1, 3):
            y0 = .270 - .210 * j + .1
            o = [(x - .5, -.5), (x + .5, -.5)] + [(x + .5 - .02 * i, y0 + .045 * abs(math.sin(.22 * i + j))) for i in range(51)]
            ritaglia([o], a, liscio(col(cc[k][j]), .10, 1., .04), z + .0012 * (j - 1), .0012, -.006)
        piatta(("3", "Mari", "e", "1/2")[k], LOBSTER, x, .190, z + .0026, (None, .60, None, .270)[k], (.420, .300, .300, .210)[k], pittura("panna", .04))
    z = pannello(rett(2.88, .300, .03), pittura("panna", .12), .030, .012, y=-.420, smusso=.006)
    piatta("crudi · fritture di mare", LOBSTER, 0, -.415, z, 1.70, .150, pittura("blu", .04))


costruisci_tutte()
