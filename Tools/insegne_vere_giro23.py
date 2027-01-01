"""Le insegne di Corigliano (ventitreesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("corigliano_la_botteghina")
def f():
    """Trattoria: la botte piccola, che dentro c'è il vino buono."""
    strada((3.2, 1.3))
    leg = [vero("wood_table_worn", .9, tinge=c, forza=.6, luce=1.25) for c in ((.56, .33, .15), (.48, .27, .12), (.62, .38, .18))]
    fe = metallo("ferro")
    f_ = lambda x: .460 + .110 * (1 - (x / 1.32) ** 2)
    n = 8
    for k in range(n):
        g0, g1 = -math.pi / 2 + math.pi * k / n, -math.pi / 2 + math.pi * (k + 1) / n
        xs = [-1.32 + 2.64 * j / 24 for j in range(25)]
        a = [(x, f_(x) * math.sin(g0) + .003) for x in xs] + [(x, f_(x) * math.sin(g1) - .003) for x in xs[::-1]]
        pannello(a, leg[k % 3], .040 + .044 * math.cos((g0 + g1) / 2), .010, smusso=.006)
    for x in (-1.22, -.88, .88, 1.22):
        h = f_(x) + .006
        tubo([(x, h * math.sin(math.radians(g)), .020 + .078 * math.cos(math.radians(g))) for g in range(-90, 91, 10)], .020, fe)
    zt = pannello(rett(1.56, .560, .03), pittura("panna", .14, lucido=0), .010, .098, smusso=.002, filo=pittura("bordeaux", .04), dentro=.026, spesso=.010)
    piatta("La Botteghina", LOBSTER, 0, .060, zt, 1.36, .220, pittura("bordeaux", .05))
    piatta("cucina salentina", LOBSTER, 0, -.160, zt, .86, .098, pittura("cacao", .03))
    sagomato([poligono(24, .046)], .040, leg[1], .092, .010, 1.050, 0)


@insegna("corigliano_smania")
def f():
    """Caffè: sei lettere sulle molle, che ferme non ci stanno."""
    strada((3.2, 1.65))
    z = pannello(rett(2.86, .420, .04), pittura("petrolio", .14, lucido=.5), .060, .010, y=-.560, smusso=.010)
    acc = metallo("cromo", .18, .1, .2)
    cc = ("carminio", "arancio", "ocra", "verde", "azzurro", "fucsia")
    for k, t in enumerate("SMANIA"):
        x0, x1, y1, g = -1.180 + .472 * k, -1.180 + .472 * k + (.05, -.06, .04, -.03, .07, -.04)[k], (.330, .470, .260, .440, .300, .420)[k], (-12, 9, -7, 11, -14, 8)[k]
        n = 72
        tubo([(x0 + (x1 - x0) * j / n + .066 * math.cos(2 * math.pi * j / 12), -.360 + (y1 - .02 + .230) * j / n, .044 + .026 * math.sin(2 * math.pi * j / 12)) for j in range(n + 1)], .009, acc)
        zp = pannello(rett(.390, .390, .06), pittura(cc[k], .10, lucido=.5), .030, .070 + .012 * (k % 2), x=x1, y=y1, gradi=g, smusso=.007)
        piatta(t, BOWLBY, x1, y1, zp, None, .260, pittura("panna", .04), gradi=g)
    piatta("caffè in ghiaccio · latte di mandorla", OSWALD, 0, -.560, z, 2.30, .130, pittura("panna", .04), peso=600)


@insegna("corigliano_scaletta")
def f():
    """Ottica: la scaletta di legno, coricata, e il nome sale un piolo alla volta."""
    strada((3.2, 1.25))
    leg = vero("oak_veneer_01", 1., tinge=(.74, .52, .28), forza=.6, luce=1.4)
    for k in range(9):
        tubo([(-1.240 + .310 * k, -.310, .040), (-1.240 + .310 * k, .420, .040)], .024, leg, morbido=False)
    for y in (.410, -.300):
        scatola(2.88, .100, .060, leg, 0, y, .010, .010)
    cc = ("bordeaux", "petrolio")
    for k, t in enumerate("SCALETTA"):
        zz = pannello(rett(.270, .470, .02), pittura(cc[k % 2], .12), .016, .048, x=-1.085 + .310 * k, y=.055, smusso=.004)
        piatta(t, ALFA, -1.085 + .310 * k, -.040 + .026 * k, zz, None, .185, pittura("panna", .05))
    sul_muro("occhiali · lenti", ALFA, 0, -.490, 1.40, .130, pittura("bordeaux", .04))


@insegna("corigliano_esdia")
def f():
    """Ristorante: la grattugia di latta, coricata, coi buchi e il formaggio che cade."""
    strada((3.2, 1.4))
    acc = metallo("alluminio")
    a = [(-1.12, -.500), (1.20, -.380), (1.20, .380), (-1.12, .500)]
    z = pannello(largo_(a, .004), acc, .060, .012, smusso=.012)
    for x in (-1.10, 1.18):
        scatola(.060, 1.08 if x < 0 else .840, .080, metallo("acciaio"), x, 0, .010, .010)
    tubo([(1.20, .240, .050), (1.42, .200, .060), (1.42, -.200, .060), (1.20, -.240, .050)], .030, pittura("carminio", .1, lucido=.5))
    scu = liscio((.035, .035, .04), .8, .1, 0)
    for i in range(27):
        for j in range(9):
            x, y = -.980 + .080 * i, -.360 + .090 * j + (.045 if i % 2 else 0)
            if abs(y) < .445 - .050 * (x + 1.1) / 1.1 and not (abs(x - .040) < .870 and abs(y) < .265):
                sagomato([poligono(12, .019)], .0010, scu, z, .0001, x, y)
                sagomato([[(-.022, .004), (.022, .004), (.012, .026), (-.012, .026)]], .006, acc, z, .002, x, y)
    zt = pannello(rett(1.68, .500, .03), pittura("panna", .10), .006, z + .003, x=.040, smusso=.002, filo=pittura("carminio", .03), dentro=.024, spesso=.010)
    piatta("Esdia", YESEVA, .040, .060, zt, 1.06, .250, pittura("carminio", .05))
    piatta("cucina salentina", YESEVA, .040, -.155, zt, .92, .090, pittura("notte", .03))
    r = random.Random(4)
    for k in range(26):
        x = r.uniform(-1.0, .6)
        y = -.585 + r.uniform(-.050, .045)
        tubo([(x - .040, y, .014), (x, y + r.uniform(-.02, .03), .020), (x + .040, y + r.uniform(-.02, .02), .014)], .008, granuloso((.92, .82, .56), (.88, .74, .44), 10, 0, .7))


@insegna("corigliano_lucs")
def f():
    """Bar: la luminaria della festa patronale, quattro archi bianchi e le lampadine colorate."""
    strada((3.2, 1.7), sole=.75, cielo=.8, alone=.12)
    leg = pittura("bianco", .16, legno=True)
    cc = ("rosso", "verde", "giallo", "azzurro")
    for y in (-.420, .080):
        scatola(2.88, .050, .030, leg, 0, y, .010, .005)
    for k, t in enumerate("LUCS"):
        x = -1.080 + .720 * k
        for r_, w in ((.330, .040), (.240, .026)):
            sagomato([riga([(x + r_ * math.cos(math.radians(g)), .105 + r_ * 1.55 * math.sin(math.radians(g))) for g in range(0, 181, 6)], w)], .026, leg, .012 + .001 * k, .004)
        for j in range(8):
            g = math.radians(11 + 22.6 * j)
            sagomato([poligono(16, .026)], .024, acceso(col(cc[(j + k) % 4]), 1.1), .038, .010, x + .330 * math.cos(g), .105 + .5115 * math.sin(g))
        for g in (45, 90, 135):
            tubo([(x + .03 * math.cos(math.radians(g)), .105, .024), (x + .230 * math.cos(math.radians(g)), .105 + .355 * math.sin(math.radians(g)), .024)], .010, leg, morbido=False)
        zz = pannello(rett(.600, .440, .03), pittura(("carminio", "bosco", "ocra", "blu")[k], .10, lucido=.4), .024, .044, x=x, y=-.170, smusso=.006)
        piatta(t, LIMELIGHT, x, -.170, zz, None, .300, pittura("panna", .04))
    for j in range(25):
        sagomato([poligono(14, .020)], .022, acceso(col(cc[j % 4]), 1.1), .036, .008, -1.38 + .115 * j, -.440)
    z = pannello(rett(1.90, .210, .03), leg, .024, .012, y=-.620, smusso=.005)
    piatta("caffè · aperitivi", LIMELIGHT, 0, -.618, z, 1.40, .115, pittura("carminio", .03))


@insegna("corigliano_osteria_del_buomuomo")
def f():
    """Trattoria: la coppola del brav'uomo, posata sull'insegna perché dentro ci si scopre il capo."""
    strada((3.2, 1.1))
    twe = vero("rough_linen", .18, tinge=(.27, .22, .16), forza=.95, luce=.42)
    c = curva([(.30, .130), (1.02, .110), (1.30, .080), (1.42, .110), (1.34, .200), (1.10, .270), (.98, .400), (.74, .490), (.46, .480), (.28, .360), (.24, .220)])
    z = pannello(rett(2.86, .620, .03), vero("wood_table_worn", 1.1, tinge=(.38, .21, .10), forza=.7, luce=1.3), .040, .010, y=-.210, smusso=.009)
    zc = pannello(c, twe, .070, .024, smusso=.030)
    sagomato([poligono(16, .026)], .016, twe, zc - .004, .006, .660, .455)
    ritaglia([riga([(.34, .200), (.80, .215), (1.20, .190)], .010)], c, liscio((.10, .08, .06), .9, 0, 0), zc, .001, -.004)
    piatta("Osteria del", OLEO, -.660, .000, z, .90, .125, pittura("ocra", .05))
    piatta("Brav'Uomo", OLEO, 0, -.215, z, 1.70, .240, pittura("crema", .07))
    piatta("cucina salentina", OLEO, 0, -.430, z, .90, .092, pittura("ocra", .03))


@insegna("corigliano_franchina")
def f():
    """Fiori: il balcone di Franchina, con la ringhiera panciuta e i gerani."""
    strada((3.2, 1.75))
    fe = pittura("nero", .16, lucido=.3)
    r = random.Random(23)
    for k in range(9):
        x = -1.200 + .300 * k
        pannello([(x - .080, .250), (x + .080, .250), (x + .110, .420), (x - .110, .420)], pittura("terracotta", .14), .050, .016, smusso=.012)
        for j in range(7):
            sagomato([goccia(0, 0, r.uniform(.12, .20), .070, r.uniform(20, 160))], .008, pittura(("bosco", "verde")[j % 2], .08), .030 + .005 * j, .002, x + r.uniform(-.05, .05), .400)
        for j in range(4):
            fx, fy = x + r.uniform(-.105, .105), .520 + r.uniform(0, .170)
            for p in range(5):
                sagomato([spostata(poligono(12, .024), .026 * math.cos(1.257 * p), .026 * math.sin(1.257 * p))], .010, pittura(("carminio", "fucsia", "salmone")[k % 3], .04), .070 + .0025 * j + .0004 * p, .003, fx, fy)
    for y in (.240, -.640):
        scatola(2.88, .050, .040, fe, 0, y, .020, .008)
    for k in range(27):
        x = -1.400 + .1077 * k
        tubo([(x, .230, .030), (x, -.05, .036), (x, -.36, .070), (x, -.640, .030)], .010, fe)
    z = pannello(ovale(1.12, .330, 90, .8), pittura("panna", .10), .020, .092, y=-.200, filo=pittura("bosco", .04), dentro=.026, spesso=.011, smusso=.005)
    piatta("Franchina", PARISIENNE, 0, -.135, z, 1.50, .280, pittura("bosco", .03), grasso=.006)
    piatta("fiori · piante", JOSEFINO, 0, -.385, z, .84, .090, pittura("carminio", .02), peso=700)


@insegna("corigliano_golden_times")
def f():
    """Pub: la clessidra coricata, piena di birra: qui il tempo non cola."""
    strada((3.2, 1.35))
    leg = vero("smoked_walnut_veneer", .7, tinge=(.40, .21, .09), forza=.6, luce=1.3, lucido=.4)
    vet = liscio((.60, .66, .64), .06, 1., 0)
    a = coricato([(-1.24, .420), (-.90, .450), (-.44, .380), (-.10, .110), (0, .070), (.10, .110), (.44, .380), (.90, .450), (1.24, .420)])
    z = pannello(a, vet, .064, .012, smusso=.026)
    bir = liscio((.80, .40, .035), .08, 1., 0)
    ritaglia([rett(2.44, 1.2)], a, bir, z - .0004, .0010, -.045)
    ritaglia([[(-1.3, .30), (1.3, .30), (1.3, .6), (-1.3, .6)]], a, pittura("panna", .02, lucido=.3), z + .0008, .0010, -.045)
    for x in (-1.330, 1.330):
        scatola(.140, 1.08, .110, leg, x, 0, .010, .020)
    for y in (-.500, .500):
        tubo([(-1.30, y, .050), (1.30, y, .050)], .022, leg, morbido=False)
    r = random.Random(2)
    for k in range(26):
        x = r.choice((-1, 1)) * r.uniform(.25, 1.18)
        ritaglia([spostata(poligono(12, r.uniform(.006, .014)), x, r.uniform(-.36, .20))], a, pittura("panna", 0), z + .0009, .0008, -.05)
    piatta("Golden", BERK, -.720, .070, z + .001, .86, .230, pittura("cacao", .04), grasso=.003)
    piatta("Times", BERK, .720, .070, z + .001, .74, .230, pittura("cacao", .04), grasso=.003)
    piatta("birre", BERK, -.740, -.200, z + .001, None, .110, pittura("bordeaux", .02))
    piatta("artigianali", BERK, .740, -.200, z + .001, .66, .110, pittura("bordeaux", .02))


@insegna("corigliano_fior_di_martedi")
def f():
    """Fiori: la settimana in sette caselle, e il martedì è sbocciato."""
    strada((3.2, 1.3))
    z = pannello(rett(2.88, 1.06, .05), pittura("salvia", .14, lucido=.3), .030, .010, smusso=.007)
    for k, t in enumerate("LMMGVSD"):
        x = -1.170 + .390 * k
        if k == 1:
            for i in range(9):
                sagomato([goccia(0, 0, .270, .150, 40 * i)], .010, pittura("fucsia" if i % 2 else "salmone", .05), z + .0165 + .0022 * i, .003, x, .270)
            zz = pannello(poligono(30, .110), pittura("giallo", .06), .012, z + .042, x=x, y=.270, smusso=.004)
        else:
            zz = pannello(rett(.320, .320, .05), pittura("panna", .10), .014, z, x=x, y=.270, smusso=.004)
        piatta(t, JOSEFINO, x, .268, zz, None, .150, pittura("bordeaux" if k == 6 else "bosco", .02), peso=700)
    piatta("Fior di Martedì", LECKERLI, .100, -.135, z, 2.10, .280, pittura("bordeaux", .05))
    piatta("fiori · piante", LECKERLI, .100, -.400, z, .86, .110, pittura("bosco", .03))


@insegna("corigliano_aquorina")
def f():
    """Pub: il bavaglino, che con certi panini serve."""
    strada((3.2, 1.45))
    a = curva([(-.36, .660), (-.40, .420), (0, .250), (.40, .420), (.36, .660), (.70, .620), (1.20, .420), (1.42, .000), (1.20, -.440), (.60, -.640), (0, -.670), (-.60, -.640), (-1.20, -.440), (-1.42, .000), (-1.20, .420), (-.70, .620)])
    z = pannello(a, stoffa("panna", .25), .028, .010, smusso=.010)
    q = max(margine([a], -.030, .004), key=len)
    tubo([(x, y, .036) for x, y in largo_(a, -.002)], .018, stoffa("carminio"), chiuso=True, morbido=False)
    for s in (-1, 1):
        tubo([(s * .34, .650, .036), (s * .16, .690, .040), (s * .06, .640, .040)], .014, stoffa("carminio"))
    O.cuciti(q, plastica("carminio", .7, 0), z, .044, .0035)
    piatta("Acquolina", LILITA, 0, .000, z, 1.86, .310, pittura("carminio", .03, lucido=0))
    piatta("birre · panini", LILITA, 0, -.330, z, 1.06, .130, pittura("cacao", .02, lucido=0))
    for x, y, w, h in ((1.06, .200, .070, .050), (.93, .270, .034, .028), (-.98, .250, .055, .042), (1.10, -.200, .040, .032)):
        ritaglia([spostata(ovale(w, h, 20), x, y, 20)], a, liscio((.52, .20, .030), .2, .8, 0), z, .0012, -.03)
    pannello(goccia(0, 0, .190, .130, 90), liscio(col("celeste"), .04, 1., 0), .024, z, x=-1.020, y=-.260, smusso=.009)


@insegna("corigliano_colosso")
def f():
    """Copisteria: il timbro più grande del paese, coricato, e a destra quello che ha timbrato."""
    strada((3.2, 1.4))
    leg = vero("lacquered_cherry_wood", .8, tinge=(.54, .20, .08), forza=.5, lucido=.6, luce=1.3)
    tornio_x([(0, -1.44), (.150, -1.42), (.220, -1.30), (.200, -1.16), (.090, -1.02), (.080, -.90), (.180, -.80), (.200, -.78)], leg, 0, 0, .060, .5)
    pannello(rett(.150, 1.10, .02), leg, .110, .010, x=-.720, smusso=.014)
    pannello(rett(.060, 1.02, .01), plastica("carminio", .5, .2), .100, .010, x=-.620, smusso=.006)
    z = pannello(rotta(1.90, 1.16, .004, .06, 3), pittura("panna", .08, lucido=0), .010, .010, x=.480, smusso=.002)
    ros = sbiadito(col("carminio"), (.86, .80, .68), .20, 16)
    a = spostata(rett(1.68, .900, .05), .500, 0, 3)
    sagomato([a, largo_(a, -.022)[::-1]], .0008, ros, z, .0001)
    piatta("Colosso", ALFA, .500, .110, z, 1.46, .330, ros, gradi=3)
    piatta("stampe · fotocopie", ALFA, .515, -.215, z, 1.30, .125, ros, gradi=3)


@insegna("corigliano_un_mondo_per_nonni")
def f():
    """Giocattoli: le tessere del domino in fila, che ai nonni non si vince mai."""
    strada((3.2, 1.55))
    av = liscio((.84, .80, .70), .20, .9, .1)
    ner = pittura("nero", .02)
    pos = {1: ((0, 0),), 2: ((-1, 1), (1, -1)), 3: ((-1, 1), (0, 0), (1, -1)), 4: ((-1, 1), (1, 1), (-1, -1), (1, -1)), 5: ((-1, 1), (1, 1), (-1, -1), (1, -1), (0, 0)), 6: ((-1, 1), (1, 1), (-1, -1), (1, -1), (-1, 0), (1, 0))}
    for k, (a, b) in enumerate(((6, 4), (4, 5), (5, 5), (5, 2), (2, 3), (3, 1))):
        x = -1.200 + .480 * k
        y = .470 + (.022 if k % 2 else -.022)
        zz = pannello(rett(.460, .250, .03), av, .040, .012, x=x, y=y, smusso=.009)
        scatola(.010, .200, .0008, ner, x, y, zz, 0)
        for s, n in ((-1, a), (1, b)):
            for u, v in pos[n]:
                sagomato([poligono(14, .020)], .0008, ner, zz, .0001, x + s * .115 + .062 * u, y + .066 * v)
    z = pannello(rett(2.86, .880, .04), pittura("bosco", .16, lucido=.3), .034, .010, y=-.220, orlo=vero("oak_veneer_01", .8, tinge=(.60, .36, .16), luce=1.2), smusso=.006)
    piatta("Un Mondo", LILITA, 0, -.030, z, 1.36, .240, pittura("panna", .05))
    piatta("per Nonni", LILITA, 0, -.300, z, 1.30, .220, pittura("giallo", .05))
    piatta("giochi · giocattoli", LILITA, 0, -.510, z, 1.00, .100, pittura("panna", .03))


@insegna("corigliano_pik_man")
def f():
    """Pizzeria: il metro di pizza sul tagliere, misurato, con la bandierina piantata sopra."""
    strada((3.2, 1.55))
    leg = vero("oak_veneer_01", 1.1, tinge=(.74, .50, .26), forza=.55, luce=1.4)
    z = pannello(rett(2.88, .900, .04), leg, .030, .010, y=-.200, smusso=.008)
    ner = pittura("cacao", .05)
    for k in range(51):
        h = .090 if k % 10 == 0 else .060 if k % 5 == 0 else .036
        scatola(.005, h, .0008, ner, -1.350 + .054 * k, -.640 + h / 2, z, 0)
    for k, t in enumerate(("0", "20", "40", "60", "80", "100")):
        piatta(t, OSWALD, -1.350 + .540 * k + (.030 if k == 0 else -.040 if k == 5 else 0), -.500, z, None, .056, ner, peso=600)
    pz = rotta(2.66, .580, .014, .09, 6)
    zp = pannello(pz, granuloso((.76, .48, .18), (.58, .31, .09), 9, .003, .8), .040, z, y=-.120, smusso=.016)
    b = spostata(largo_(rotta(2.50, .440, .012, .08, 7), 0), 0, -.120)
    zs = pannello(b, granuloso((.60, .085, .025), (.48, .05, .015), 14, .002, .5), .004, zp - .001, smusso=.001)
    r = random.Random(11)
    for k in range(16):
        x = r.choice((-1, 1)) * r.uniform(.93, 1.20) if k < 12 else r.uniform(-.8, .8)
        y = r.uniform(-.29, .05) if k < 12 else r.choice((-.315, .078))
        ritaglia([spostata(ovale(r.uniform(.036, .058), r.uniform(.026, .040), 16), x, y)], b, pittura("panna", .04, lucido=.4), zs + .0003 * k, .0020, -.01)
    for x, y, g in ((-1.08, -.05, 30), (1.02, -.20, 200), (1.14, .02, 80), (-1.0, -.25, 300)):
        sagomato([goccia(0, 0, .110, .060, g)], .006, pittura("bosco", .04), zs + .006, .002, x, y)
    piatta("Pik-Man", BOWLBY, 0, -.120, zs + .001, 1.60, .270, pittura("panna", .03))
    tubo([(.990, .060, .070), (.990, .700, .070)], .010, pittura("crema", 0), morbido=False)
    zb = pannello([(.99, .400), (.99, .700), (-.62, .700), (-.52, .550), (-.62, .400)][::-1], pittura("carminio", .10), .010, .064, smusso=.002)
    piatta("pizza al metro · asporto", OSWALD, .260, .550, zb, 1.24, .125, pittura("panna", .02), peso=600)


@insegna("corigliano_burzum")
def f():
    """Paninoteca: la paletta della piastra, con gli hamburger che ancora sfrigolano."""
    strada((3.2, 1.35))
    acc = metallo("acciaio", .24, .12, .3)
    leg = plastica("nero", .3, .5)
    a = raccorda([(-.70, -.520), (.10, -.520), (.10, .520), (-1.42, .520), (-1.42, -.520), (-.70, -.520)], .06)
    z = pannello(a, acc, .024, .030, smusso=.006)
    pannello([(.08, -.120), (.40, -.060), (.40, .060), (.08, .120)], acc, .030, .030, smusso=.006)
    zm = pannello(coricato([(.36, .120), (.60, .165), (1.10, .160), (1.36, .175), (1.43, .110)]), leg, .070, .012, smusso=.028)
    piatta("hamburger", BOWLBY, .860, .045, zm, .74, .092, pittura("arancio", .03))
    piatta("panini", BOWLBY, .860, -.075, zm, None, .080, pittura("panna", .03))
    ham = granuloso((.26, .10, .045), (.15, .05, .02), 14, .005, .7)
    zh = pannello(ovale(.700, .420, 70, .9), ham, .040, z, x=-.660, smusso=.022)
    gri = liscio((.045, .022, .012), .8, .1, 0)
    ritaglia([spostata(rett(2, .034), -.660, .30 - .600 * k) for k in (0, 1)], spostata(ovale(.700, .420, 70, .9), -.660, 0), gri, zh, .001, -.03)
    piatta("Burzum", BOWLBY, -.660, .000, zh, 1.14, .270, pittura("giallo", .05))


@insegna("corigliano_401_il_ristorantino")
def f():
    """Ristorante: la chiave della camera 401, col suo ciondolo pesante che nessuno si porta via."""
    strada((3.2, 1.25))
    ott = metallo("ottone", .18, .14, .22)
    a = fusa(spostata(poligono(40, .240), -1.180, .0), spostata(rett(.760, .080, .01), -.700, 0), spostata(rett(.070, .200, .01), -.460, -.110), spostata(rett(.060, .150, .01), -.600, -.090), tondo=.006)
    sagomato([a, spostata(poligono(40, .150), -1.180, 0)[::-1]], .040, ott, .020, .012)
    tubo([(-1.18, -.180, .060), (-1.05, -.420, .050), (-.60, -.480, .050), (-.34, -.330, .060), (-.300, -.120, .060)], .016, metallo("cromo", .15, .1, .1))
    z = pannello(coricato([(-.36, .10), (-.26, .300), (.10, .440), (.70, .460), (1.20, .420), (1.40, .240), (1.43, .06)]), pittura("bordeaux", .12, lucido=.6), .070, .040, smusso=.034, filo=pittura("oro", .03), dentro=.050, spesso=.011)
    piatta("401", CINZEL, .560, .220, z, .62, .230, metallo("oro", .2, .1, .15), peso=900)
    piatta("Il Ristorantino", PARISIENNE, .560, -.030, z, 1.30, .200, pittura("panna", .02), grasso=.004)
    piatta("cucina salentina", JOSEFINO, .560, -.245, z, .84, .085, pittura("ocra", .02), peso=700)


@insegna("corigliano_carrefur_express")
def f():
    """Market: il direttissimo delle provviste: locomotiva, e il vagone è pieno di spesa."""
    strada((3.2, 1.7))
    ner, fe = pittura("nero", .16, lucido=.4), metallo("ferro")
    ros = pittura("carminio", .16, lucido=.4)
    scatola(2.88, .030, .040, fe, 0, -.690, .010, .004)
    for k, (x, q) in enumerate(((-1.26, .100), (-.98, .100), (-.60, .165), (-.02, .130), (.50, .130), (.98, .130), (1.28, .130))):
        zz = pannello(poligono(36, q), ner, .040, .060, x=x, y=-.675 + q, smusso=.006)
        sagomato(sposta(anello(q * .78, q * .78, q * .16, 36), x, -.675 + q), .004, ros, zz, .001)
    pannello(rett(.800, .360, .05), ner, .070, .012, x=-.960, y=-.220, smusso=.030)
    pannello(rett(.420, .760, .02), ros, .060, .014, x=-.480, y=-.060, smusso=.010)
    pannello(rett(.500, .060, .02), ner, .080, .012, x=-.480, y=.340, smusso=.010)
    pannello(rett(.260, .230, .02), pittura("celeste", .02, lucido=.8), .002, .0735, x=-.480, y=.130, smusso=.0005)
    pannello([(-1.27, -.06), (-1.15, -.06), (-1.13, .180), (-1.29, .180)], ner, .050, .014, smusso=.010)
    pannello(rett(.200, .050, .01), ros, .060, .012, x=-1.210, y=.190, smusso=.008)
    for x, y, a, b in ((-1.08, .350, .100, .075), (-.88, .480, .130, .095), (-.58, .600, .160, .100)):
        sagomato([ovale(a, b, 30)], .024, pittura("bianco", .10, lucido=0), .008, .010, x, y)
    pannello([(-1.42, -.62), (-1.30, -.62), (-1.30, -.40)], ros, .050, .020, smusso=.004)
    scatola(.120, .040, .040, fe, -.240, -.440, .020, .006)
    r = random.Random(5)
    for k, (x, y, c, q) in enumerate(((-.02, .140, "arancio", .10), (.16, .180, "giallo", .09), (.84, .160, "verde", .11), (1.06, .150, "arancio", .10), (1.26, .140, "carminio", .09))):
        sagomato([poligono(26, q)], .040, pittura(c, .06, lucido=.4), .010 + .002 * k, .018, x, y)
    for x, g in ((.36, 82), (.50, 96), (.64, 78)):
        pannello(rett(.520, .080, .04), granuloso((.76, .48, .18), (.58, .31, .09), 9, .003, .8), .036, .010 + .003 * abs(g - 80) / 4, x=x, y=.200, gradi=g, smusso=.014)
    z = pannello(rett(1.64, .600, .03), ros, .070, .024, x=.600, y=-.170, filo=pittura("ocra", .04), dentro=.028, spesso=.010, smusso=.010)
    piatta("Carrefur", SANCREEK, .600, -.030, z, 1.30, .210, pittura("panna", .05))
    piatta("Express", SANCREEK, .600, -.235, z, .74, .125, pittura("ocra", .04))
    piatta("alimentari · casa", OSWALD, .600, -.380, z, .80, .078, pittura("panna", .02), peso=600)


@insegna("corigliano_fratacchione")
def f():
    """Arredamento: la pancia del frate, col cordone e i tre nodi."""
    strada((3.2, 1.98))
    pel = pittura("salmone", .06)
    pannello(ovale(.200, .215, 40), pittura("cacao", .10), .040, .008, y=.740, smusso=.014)
    zf = pannello(ovale(.165, .190, 40), pel, .010, .046, y=.725, smusso=.005)
    pannello(ovale(.120, .050, 30), pel, .012, .0465, y=.895, smusso=.005)
    for s in (-1, 1):
        sagomato([poligono(14, .017)], .002, pittura("nero", 0), zf, .0005, s * .066, .790)
    sa = stoffa((.30, .165, .075), .22)
    a = curva([(-1.20, .640), (-.40, .680), (.40, .680), (1.20, .640), (1.36, .300), (1.42, -.060), (1.30, -.440), (1.04, -.660), (0, -.690), (-1.04, -.660), (-1.30, -.440), (-1.42, -.060), (-1.36, .300)])
    z = pannello(a, sa, .090, .010, smusso=.046)
    cor = corda_((.80, .72, .54))
    for d in (0, .034):
        tubo([(x, -.225 - .055 * math.cos(1.1 * x) - d, .070 + .046 * math.cos(1.05 * x)) for x in [-1.345 + .0961 * k for k in range(29)]], .019, cor)
    tubo([(.86, -.270, z + .020), (.90, -.44, z + .018), (.88, -.640, z + .016)], .018, cor)
    tubo([(.94, -.270, z + .024), (1.02, -.42, z + .018), (1.04, -.560, z + .010)], .018, cor)
    for y in (-.370, -.470, -.570):
        sagomato([ovale(.044, .034, 20)], .042, cor, z + .002, .014, .890, y)
    piatta("Fratacchione", OLEO, 0, .240, z, 2.06, .290, pittura("crema", .05, lucido=0))
    piatta("mobili · arredo", OLEO, 0, -.030, z, .98, .120, pittura("ocra", .03, lucido=0))


@insegna("corigliano_il_birichino")
def f():
    """Bar: la fionda, col vetro del vicino già rotto."""
    strada((3.2, 1.35))
    ram = vero("wood_table_worn", .5, tinge=(.44, .25, .11), forza=.8, luce=1.25)
    tubo([(-1.42, 0, .050), (-1.10, .01, .054), (-.94, 0, .056)], .070, ram)
    tubo([(-.96, 0, .056), (-.80, .16, .056), (-.70, .36, .050), (-.42, .46, .050)], .054, ram)
    tubo([(-.96, 0, .056), (-.80, -.16, .056), (-.70, -.36, .050), (-.42, -.46, .050)], .054, ram)
    gom = plastica("carminio", .5, .3)
    for s in (-1, 1):
        tubo([(-.46, s * .46, .100), (.40, s * .490, .040), (1.26, s * .16, .050)], .020, gom)
    pannello(ovale(.110, .200, 30), pittura("cacao", .12, lucido=.2), .040, .050, x=1.300, smusso=.012)
    pannello(poligono(24, .075), pittura("tortora", .2), .050, .080, x=1.300, smusso=.030)
    z = pannello(rett(1.66, .660, .05), pittura("azzurro", .16, lucido=.3), .030, .050, x=.300, filo=pittura("panna", .04), dentro=.026, spesso=.011, smusso=.007)
    piatta("Il Birichino", CHANGO, .300, .085, z, 1.40, .200, pittura("panna", .05))
    piatta("caffè in ghiaccio · panini", CHANGO, .300, -.150, z, 1.32, .098, pittura("giallo", .03))


@insegna("corigliano_pausa_lunga")
def f():
    """Arredamento: l'amaca tesa fra due ganci, col nome che ci dorme dentro."""
    strada((3.2, 1.45))
    fe = metallo("ferro")
    for s in (-1, 1):
        sagomato(sposta(anello(.060, .060, .020, 26), s * 1.410, .540), .030, fe, .016, .008)
        for k in range(9):
            t = k / 8
            tubo([(s * 1.390, .530, .036), (s * 1.10, .330 - .42 * t, .046)], .006, corda_())
        tubo([(s * 1.100, .360, .046), (s * 1.120, .100, .056), (s * 1.080, -.120, .046)], .026, vero("oak_veneer_01", .5, tinge=(.62, .40, .20), luce=1.2))
    n = 60
    xs = [-1.10 + 2.20 * k / n for k in range(n + 1)]
    su = lambda x: .160 + .190 * (x / 1.10) ** 2
    giu = lambda x: -.500 + .400 * (x / 1.10) ** 2
    a = [(x, giu(x)) for x in xs] + [(x, su(x)) for x in xs[::-1]]
    z = pannello(a, stoffa("panna"), .050, .030, smusso=.018)
    for k, c in enumerate(("carminio", "ocra", "petrolio")):
        for q in (.040 + .055 * k, .960 - .055 * k):
            ritaglia([riga([(x, giu(x) + (su(x) - giu(x)) * q) for x in xs], .026)], a, stoffa(c), z - .001, .002, -.004)
    for k in range(37):
        x = -1.06 + .0589 * k
        tubo([(x, giu(x) + .01, .040), (x, giu(x) - .080, .024)], .006, plastica("crema", .7, 0))
    arco = lambda x, y: (x, y + .230 * (x / 1.10) ** 2)
    piatta("Pausa Lunga", LOBSTER, 0, -.135, z, 1.60, .230, pittura("notte", .04, lucido=0), piega=arco)
    sul_muro("mobili · arredo", LOBSTER, 0, .400, 1.20, .140, pittura("bordeaux", .04))


@insegna("corigliano_grazie_mille")
def f():
    """Parrucchiere: la banconota da «grazie mille», pagabile a vista alla cassa."""
    strada((3.2, 1.5))
    z = pannello(rett(2.86, 1.26, .01), pittura((.72, .76, .62), .10, lucido=0), .014, .010, smusso=.002)
    ink, ink2 = pittura((.10, .22, .20), .05, lucido=0), pittura((.42, .54, .44), .05, lucido=0)
    sagomato([rett(2.70, 1.10, .01), rett(2.67, 1.07, .01)[::-1]], .0008, ink, z, .0001)
    for k in range(12):
        for s in (-1, 1):
            sagomato([ovale(.215, .075, 40), ovale(.208, .068, 40)[::-1]], .0006, ink2, z + .00012 * k, .0001, s * 1.060, 0, 15 * k)
    for k in range(7):
        ritaglia([riga([(-.80 + .02 * j, .06 * math.sin(.20 * j + .45 * k) + .30 - .10 * k) for j in range(81)], .004)], rett(1.60, .90), ink2, z + .0002 * k, .0005)
    for sx, sy in ((-1, 1), (1, 1), (-1, -1), (1, -1)):
        piatta("1000", CINZEL, sx * 1.090, sy * .430, z, None, .115, ink, peso=900)
    figura_("comb", -1.060, 0, z + .003, .250, pittura("bordeaux", .02))
    figura_("comb", 1.060, 0, z + .003, .250, pittura("bordeaux", .02))
    piatta("BANCA DEL CIUFFO", CINZEL, 0, .420, z, 1.10, .075, ink, peso=800)
    piatta("Grazie", PLAYBALL, 0, .190, z + .002, .90, .270, pittura("bordeaux", .03), grasso=.004)
    piatta("MILLE", CINZEL, 0, -.100, z + .002, 1.10, .240, ink, peso=900)
    piatta("taglio · piega", CINZEL, 0, -.300, z, .86, .088, pittura("bordeaux", .02), peso=800)
    piatta("pagabili a vista alla cassa", CAVEAT, 0, -.430, z, 1.16, .090, ink)


@insegna("corigliano_grin_garden")
def f():
    """Fiori: lo steccato bianco del giardino, col prato davanti e una talpa che ha da ridire."""
    strada((3.2, 1.6))
    leg = pittura("bianco", .18, legno=True)
    for y in (.330, -.330):
        scatola(2.88, .090, .024, leg, 0, y, .010, .006)
    for k in range(13):
        x = -1.320 + .220 * k
        pannello([(x - .078, -.640), (x + .078, -.640), (x + .078, .470), (x, .600), (x - .078, .470)], leg, .024, .032, smusso=.006)
    z = pannello(rett(2.36, .620, .06), pittura("bosco", .14), .028, .062, y=.050, filo=pittura("panna", .05), dentro=.026, spesso=.011, smusso=.007)
    piatta("Grin Garden", CHANGO, 0, .115, z, 1.98, .230, pittura("panna", .05))
    piatta("fiori · piante", CHANGO, 0, -.125, z, .92, .100, pittura("giallo", .03))
    r = random.Random(41)
    for j in range(3):
        for k in range(76):
            sagomato([goccia(0, 0, r.uniform(.13, .25), .034, r.uniform(62, 118))], .006, pittura(("bosco", "verde", "salvia")[(j + k) % 3], .08), .058 + .012 * j + .0002 * k, .001, -1.42 + .0378 * k, -.690)
    for k in range(9):
        x = -1.22 + .305 * k + r.uniform(-.06, .06)
        figura_("daisy", x, -.440 + r.uniform(-.05, .05), .112, .120, pittura(("fucsia", "giallo", "arancio")[k % 3], .04), d=.004)


@insegna("corigliano_trovabili")
def f():
    """Elettronica: la calamita, che le cose perse le trova da sola."""
    strada((3.2, 1.1))
    a = [(.20, -.460)] + [(-.94 + .460 * math.cos(math.radians(g)), .460 * math.sin(math.radians(g))) for g in range(270, 89, -6)] + [(.20, .460), (.20, .200)] + [(-.94 + .200 * math.cos(math.radians(g)), .200 * math.sin(math.radians(g))) for g in range(90, 271, 6)] + [(.20, -.200)]
    ros = pittura("carminio", .12, lucido=.6)
    pannello(largo_(a, -.002), ros, .070, .012, smusso=.016)
    for s in (-1, 1):
        pannello(rett(.240, .264, .01), metallo("cromo", .16, .1, .15), .078, .010, x=.310, y=s * .330, smusso=.012)
    r = random.Random(31)
    acc = metallo("acciaio")
    for k in range(11):
        s = 1 if k % 2 else -1
        x, y, g = .52 + r.uniform(0, .17), s * .330 + r.uniform(-.13, .13), r.uniform(-40, 40)
        if k % 3 == 0:
            sagomato([poligono(6, .042), poligono(16, .020)[::-1]], .018, acc, .014 + .013 * (k // 2), .004, x, y, g)
        elif k % 3 == 1:
            pannello(fusa(rett(.120, .018, .002), spostata(rett(.018, .056, .004), -.055, 0), tondo=.001), acc, .010, .014 + .013 * (k // 2), x=x, y=y, gradi=g, smusso=.003)
        else:
            pannello(rett(.090, .050, .008), plastica("carminio"), .010, .014 + .013 * (k // 2), x=x, y=y, gradi=g, smusso=.003)
    z = pannello(rett(1.96, .330, .04), pittura("notte", .12, lucido=.5), .024, .012, x=.440, smusso=.006)
    piatta("Trovabili", AUDIO, .420, .000, z, 1.70, .190, pittura("panna", .04))
    sul_muro("elettronica", AUDIO, 1.110, .330, .60, .090, pittura("notte", .04))
    sul_muro("casa", AUDIO, 1.060, -.330, None, .090, pittura("notte", .04))


costruisci_tutte()
