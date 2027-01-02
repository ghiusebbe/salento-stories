"""Le insegne di Gallipoli rifatte, terza parte (sessantasettesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("gallipoli_la_frascela")
def f():
    """Macelleria: la fascina per il fornello, legata con lo spago, e il foglio giallo del macellaio attorno."""
    strada((3.2, 1.4))
    r = random.Random(5)
    for k in range(46):
        c = r.choice(((.30, .17, .08), (.22, .12, .06), (.40, .25, .13), (.26, .16, .10)))
        y = .520 * math.sin(math.pi * (k / 45 - .5))
        q = 1.20 + r.uniform(.02, .24)
        v = r.uniform(.02, .10) * (1 if y > 0 else -1)
        z = .030 + .050 * math.cos(y * 2.6) + r.uniform(0, .012)
        tubo([(-q, y * .86 + v, z), (-.7, y * .80, z + .01), (0, y * .78, z + .01), (.7, y * .80, z + .01), (q, y * .86 + v, z)], r.uniform(.014, .024), pittura(c, .2))
    ve = liscio((.07, .15, .05), .4, .4, .06)
    for k in range(34):
        s = 1 if k % 2 else -1
        x, y = s * r.uniform(1.12, 1.34), r.uniform(-.46, .46)
        sagomato([goccia(x, y, r.uniform(.17, .24), r.uniform(.07, .10), r.uniform(-60, 60) + (0 if s > 0 else 180))], .010, ve, .095 + .0012 * k, .003)
    z = pannello(rotta(1.96, .960, .008, .05, 3), pittura(tinta("#dfb24e"), .08), .014, .112, smusso=.003)
    for x in (-.820, .820):
        for q in (-.014, .014):
            tubo([(x + q, -.52, .060), (x + q, -.48, z + .010), (x + q * 1.4, .48, z + .010), (x + q, .52, .060)], .011, corda_((.80, .74, .62)), morbido=False)
    piatta("La Frasca", LOBSTER, 0, .110, z, 1.42, .400, pittura("carminio", .04))
    piatta("carne · fornello", LOBSTER, 0, -.270, z, 1.16, .160, pittura("bosco", .04))


@insegna("gallipoli_rupino_enoteca")
def f():
    """Enoteca: il collo della bottiglia coricata, sigillato con la ceralacca rossa ancora colante."""
    strada((3.2, 1.35))
    vt = liscio((.022, .055, .024), .05, 1., .02)
    a = verso_su(curva([(-1.46, .58), (-1.18, .575), (-.98, .50), (-.80, .35), (-.62, .29), (.9, .28), (.9, -.28), (-.62, -.29), (-.80, -.35), (-.98, -.50), (-1.18, -.575), (-1.46, -.58)], True, 8))
    pannello(a, vt, .120, .010, smusso=.060)
    sagomato([riga(curva([(-1.38, .40), (-1.05, .26), (-.72, .19)], False, 8), .030)], .002, pittura((.32, .46, .34), .03), .1285, .0006)
    ce = liscio((.44, .010, .030), .08, 1., .02)
    b = verso_su(curva([(-.50, .34), (-.10, .36), (.5, .355), (1.10, .355), (1.13, .39), (1.34, .39), (1.44, .30), (1.44, -.30), (1.34, -.39), (1.13, -.39), (1.10, -.355), (.86, -.36), (.80, -.52), (.72, -.52), (.66, -.37), (.30, -.37), (.24, -.60), (.15, -.60), (.10, -.37), (-.30, -.36), (-.52, -.30), (-.44, -.16), (-.66, -.05), (-.46, .08), (-.60, .22)], True, 6))
    z = pannello(b, ce, .150, .010, smusso=.048)
    for x in (1.120, 1.350):
        sagomato([rett(.030, .700, .012)], .012, ce, z - .012, .006, x, 0)
    piatta("RUBINO", CINZEL, .300, .070, z, 1.36, .310, pittura("crema", .03), peso=900)
    piatta("ENOTECA", CINZEL, .300, -.190, z, 1.00, .130, pittura("giallo", .03), peso=900, spazio=.05)
    sul_muro("vini del Salento", CINZEL, .300, .530, 1.50, .140, pittura("bordeaux", .05), peso=800)


@insegna("gallipoli_pubrrik")
def f():
    """Pub: un pezzo di muro, un mattone per lettera, e dalla cima cola la schiuma della birra."""
    strada((3.2, 1.55))
    r = random.Random(8)
    sagomato([rett(2.66, 1.28, .01)], .030, pittura("tortora", .2), .008, .004, 0, -.060)
    mt = [pittura(c, .25) for c in ((.34, .075, .035), (.42, .11, .05), (.29, .06, .035), (.38, .085, .04))]
    for y, w, sp in ((.460, .370, .185), (-.425, .370, 0), (-.600, .370, .185)):
        for k in range(9):
            x = -1.480 + sp + .370 * k
            if abs(x) < 1.34:
                sagomato([rett(.350, .150, .010)], .050 + r.uniform(0, .008), r.choice(mt), .030, .010, x, y)
    for k, c in enumerate("PUBRRIK"):
        x = -1.230 + .410 * k
        z = pannello(rett(.390, .660, .014), mt[(k * 3) % 4], .074, .030, x=x, y=.020, smusso=.014)
        piatta(c, ALFA, x, .020, z, .300, .430, pittura("crema", .06))
    zt = pannello(rett(1.50, .170, .01), pittura("nero", .08), .012, .090, y=-.510, smusso=.003)
    piatta("birre · panini", ALFA, 0, -.510, zt, 1.26, .125, pittura("giallo", .04))
    sc = liscio((.93, .90, .82), .4, .4, .02)
    g = [(-1.44, .56), (-1.43, .40), (-1.35, .24), (-1.27, .42), (-.95, .45), (-.84, .39), (-.72, .46), (-.30, .46), (-.23, .28), (-.15, .28), (-.08, .46), (.50, .46), (.58, .38), (.68, .46), (1.16, .45), (1.27, .37), (1.37, .37), (1.43, .44), (1.44, .56), (1.30, .64), (.7, .61), (.2, .66), (-.5, .62), (-1.0, .66), (-1.30, .63)]
    sagomato([verso_su(curva(g, True, 6))], .080, sc, .066, .034)
    for k in range(22):
        q = r.uniform(.045, .090)
        tornito([(0, 0), (q, .01), (q * .8, q * .6), (0, q)], sc, -1.34 + .127 * k, .610 + r.uniform(-.02, .03), .100, "Z", 22)


@insegna("gallipoli_argento")
def f():
    """Ristorante: l'astuccio delle posate buone: forchetta, coltello e cucchiaio nel velluto, e il nome sul raso."""
    strada((3.2, 1.55))
    cu, ve = vero("dark_wood", .6, forza=.4, luce=1.3), stoffa("blu", .1, .03)
    ar = metallo("alluminio", .10, .1, .15)
    a = rett(2.92, 1.40, .08)
    sagomato([a, largo_(a, -.070)[::-1]], .090, cu, .010, .016)
    sagomato([largo_(a, -.066)], .020, ve, .012, .002)
    z = .034
    sagomato([verso_su(curva([(-1.28, .55), (-1.28, .41), (-.2, .44), (.1, .425), (.1, .535), (-.2, .52)], True, 6))], .024, ar, z, .010)
    sagomato([verso_su(curva([(.08, .44), (.5, .40), (1.06, .38), (1.28, .43), (1.25, .50), (1.0, .56), (.5, .555), (.08, .53)], True, 6))], .012, ar, z + .004, .004)
    for s, tipo in ((-1, "f"), (1, "c")):
        y = -.540 if tipo == "c" else -.345
        m = verso_su(curva([(-1.28, y + .055), (-1.28, y - .055), (-.3, y - .020), (.60, y - .018), (.60, y + .018), (-.3, y + .020)], True, 6))
        sagomato([m], .018, ar, z, .006)
        if tipo == "c":
            sagomato([spostata(ovale(.290, .090, 50), .850, y)], .022, ar, z + .0007, .008)
            sagomato([spostata(ovale(.235, .062, 50), .860, y)], .003, metallo("alluminio", .25, .3, .3), z + .0222, .001)
        else:
            sagomato([spostata(rett(.300, .176, .07), .700, y)], .019, ar, z + .0007, .006)
            for q in (-.072, -.024, .024, .072):
                sagomato([spostata(rett(.440, .028, .013), 1.010, y + q)], .017, ar, z + .0003, .005)
    zt = pannello(rett(2.64, .560, .02), liscio(col("crema"), .35, .5, .03), .008, .034, y=.045, smusso=.003)
    piatta("ARGENTO", MARCELLUS, 0, .100, zt, 2.10, .310, pittura("blu", .03), grasso=.012, spazio=.05)
    piatta("cucina salentina", MARCELLUS, 0, -.155, zt, 1.30, .125, pittura("bordeaux", .03), grasso=.004)


@insegna("gallipoli_self_selvice_monia")
def f():
    """Lavanderia: il gettone d'ottone del self service, grande come una porta, che sta entrando nella fessura."""
    strada((3.2, 1.5))
    ot = metallo("ottone", .16, .2, .3)
    x, y = -.620, .0
    sagomato([verso_su([(x + .700 * math.cos(t), y + .700 * math.sin(t)) for t in [2 * math.pi * k / 120 for k in range(120)]])], .060, ot, .030, .016)
    for q, w in ((.640, .026), (.585, .010)):
        sagomato([cerchio(q, 100), cerchio(q - w, 100)[::-1]], .010, ot, .088, .004, x, y)
    ne = pittura((.10, .050, .015), .03)
    piatta("SELF", STAAT, x - .130, .300, .0905, .66, .200, ne)
    piatta("SERVICE", STAAT, x - .100, .020, .0905, .86, .260, ne)
    piatta("1 LAVAGGIO", STAAT, x - .120, -.270, .0905, .70, .110, ne)
    z = pannello(rett(1.62, 1.16, .10), liscio(col("bianco"), .15, .9, .05), .110, .010, x=.640, smusso=.022)
    sagomato([rett(.060, .860, .03)], .012, metallo("alluminio", .2, .2, .2), z - .002, .004, -.080, 0)
    sagomato([rett(.022, .760, .01)], .002, liscio((.01, .01, .012), .8, 0, 0), z + .010, .0004, -.080, 0)
    piatta("Monica", PACIFICO, .700, .160, z, 1.20, .400, pittura("blu", .03))
    piatta("lavanderia", JOSEFINO, .700, -.190, z, 1.00, .150, pittura("carminio", .03), peso=700)
    piatta("stireria", JOSEFINO, .700, -.380, z, .72, .130, pittura("carminio", .03), peso=700)


@insegna("gallipoli_divini_gusti")
def f():
    """Trattoria: il tempietto degli dèi, ma le colonne sono sei bottiglie di vino."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1.2, tinge=(.86, .78, .62), forza=.35, luce=1.3)
    z = pannello(verso_su([(-1.46, .43), (1.46, .43), (0, .76)]), pi, .080, .020, smusso=.008)
    sagomato([verso_su([(-1.10, .46), (1.10, .46), (0, .705)])], .003, pittura("carminio", .2), z, .001)
    figura_("grapes", 0, .555, z + .003, .150, pittura("crema", .05))
    zf = pannello(rett(2.88, .340, .006), pi, .100, .010, y=.250, smusso=.006)
    scatola(2.96, .050, .120, pi, 0, .430, .010, .008)
    piatta("DIVINI GUSTI", CINZEL, 0, .250, zf, 2.40, .240, pittura("carminio", .06), peso=900)
    sagomato([rett(2.66, .62, .002)], .006, pittura("notte", .2), .006, .001, 0, -.230)
    for k in range(6):
        x = -1.250 + .500 * k
        tornito([(0, 0), (.105, 0), (.112, .02), (.110, .30), (.085, .37), (.042, .43), (.040, .56), (.048, .565), (.048, .60), (0, .60)], liscio((.03, .10, .035) if k % 2 == 0 else (.16, .012, .03), .05, 1., .02), x, -.525, .100, "Y", 36)
        sagomato([rett(.150, .150, .006)], .004, pittura("crema", .06), .206, .001, x, -.370)
        sagomato([rett(.100, .012, .002), spostata(rett(.070, .012, .002), 0, -.030)], .0006, pittura("bordeaux", 0), .2102, .0001, x, -.355)
    for j, w in enumerate((2.80, 2.94)):
        scatola(w, .090, .140 + .03 * j, pi, 0, -.570 - .090 * j, .010, .008)
    piatta("cucina salentina", CINZEL, 0, -.662, .1802, 1.20, .066, pittura("carminio", .04), peso=900)


@insegna("gallipoli_i_gusti_dei_borgo_antico")
def f():
    """Alimentari: i tre barattoli di latta smaltata della cucina, in fila dal più grande al più piccolo."""
    strada((3.2, 1.6))
    le = vero("dark_wood", .8, forza=.4, luce=1.5)
    scatola(2.96, .080, .160, le, 0, -.690, .010, .012)
    for x, w, h, c, t, al, cc in ((-.920, 1.04, 1.16, "crema", ("I", "Gusti"), (.190, .300), "carminio"), (.160, .98, .98, "carminio", ("del", "Borgo"), (.170, .270), "crema"), (1.050, .76, .80, "petrolio", ("Antico",), (.230,), "crema")):
        y = -.650 + h / 2
        sm = liscio(col(c), .08, 1., .10)
        z = pannello(rett(w, h, .05), sm, .110, .020, x=x, y=y, smusso=.040)
        co = plastica("blu" if c == "crema" else "crema", .1, .9, .05)
        sagomato([rett(w + .05, .100, .03)], .130, sm, .014, .030, x, y + h / 2 + .030)
        tornito([(0, 0), (.060, 0), (.034, .03), (.062, .07), (0, .095)], metallo("ottone", .2), x, y + h / 2 + .078, .080, "Y", 26)
        for v in (h / 2 - .075, -h / 2 + .045):
            sagomato([rett(w - .05, .016, .004)], .001, co, z - .0005, .0002, x, y + v)
        m = y + (.14 if len(t) > 1 else .060)
        for j, s in enumerate(t):
            piatta(s, LOBSTER, x, m - .270 * j, z, w * .80, al[j], pittura(cc, .05))
        piatta(("alimentari", "casa", "sale")[("crema", "carminio", "petrolio").index(c)], JOSEFINO, x, y - h / 2 + .130, z, w * .62, .100, pittura(cc if c != "crema" else "blu", .05), peso=700)


@insegna("gallipoli_matdra")
def f():
    """Regali: il foglio di carta da pacchi a stelline mezzo piegato, tenuto dal nastro adesivo."""
    strada((3.2, 1.45))
    ca = pittura("petrolio", .05)
    a = verso_su([(-1.44, .62), (1.10, .62), (1.44, .28), (1.44, -.62), (-1.44, -.62)])
    z = pannello(a, ca, .012, .010, smusso=.002)
    st = []
    for j in range(7):
        for k in range(15):
            x, y = -1.36 + .20 * k + .10 * (j % 2), .52 - .175 * j
            if not (abs(x) < 1.12 and abs(y + .02) < .44) and (x - 1.02) + (y - .20) < .30:
                st.append([(x + .055 * (1 if h % 2 == 0 else .42) * math.cos(math.pi * (h / 5 + .5)), y + .055 * (1 if h % 2 == 0 else .42) * math.sin(math.pi * (h / 5 + .5))) for h in range(10)])
    ritaglia(st, a, pittura("giallo", .04), z, d=.0006, bordo=-.01)
    sagomato([verso_su([(1.10, .62), (1.44, .28), (1.06, .24)])], .008, pittura("crema", .04), z + .002, .002)
    for k, (c, q) in enumerate((("carminio", 1.02), ("crema", .94))):
        zt = pannello(smerlata(2.20 * q, .80 * q, .05), pittura(c, .05), .006, z + .001 + .007 * k, smusso=.002)
    piatta("MATDRA", SHRIK, 0, .080, zt, 1.74, .320, pittura("carminio", .03))
    piatta("idee regalo", JOSEFINO, 0, -.220, zt, 1.04, .150, pittura("petrolio", .03), peso=700)
    na = liscio((.86, .80, .58), .1, .8, 0)
    for x, y, g in ((-1.10, .46, 40), (-1.10, -.48, -38), (1.12, -.48, 40)):
        sagomato([rotta(.420, .120, .004, .03, 2)], .002, na, zt + .002, .0005, x, y, g)


@insegna("gallipoli_la_spulidate")
def f():
    """Trattoria: la spugna dei piatti, gialla sopra e verde sotto, con la schiuma e le bolle."""
    strada((3.2, 1.5))
    gi = granuloso((.94, .70, .12), (.84, .54, .05), 14, .010, .9)
    b = rett(2.84, .860, .08)
    z = pannello(spostata(b, 0, .100), gi, .100, .012, smusso=.022)
    r = random.Random(6)
    fo = []
    for _ in range(160):
        x, y = r.uniform(-1.36, 1.36), r.uniform(-.30, .49)
        if not (abs(x) < 1.16 and -.18 < y < .40):
            fo.append(spostata(ovale(r.uniform(.010, .032), r.uniform(.008, .022), 14), x, y, r.uniform(0, 90)))
    for k in range(3):
        sagomato(fo[k::3], .0008, liscio((.48, .27, .02), .9, 0, 0), z - .0002 + .0002 * k, .0001)
    zv = pannello(rett(2.88, .250, .03), granuloso((.07, .26, .10), (.03, .14, .05), 70, .010, .95), .110, .010, y=-.420, smusso=.012)
    sc = liscio((.86, .91, .94), .08, 1., 0)
    for x0, n in ((-1.16, 15), (1.14, 15)):
        for k in range(n):
            q = r.uniform(.040, .120)
            tornito([(0, 0), (q, .01), (q * .92, q * .4), (q * .5, q * .84), (0, q * .96)], sc, x0 + r.uniform(-.22, .22), -.52 + r.uniform(-.07, .13), .070 + .002 * k, "Z", 26)
    for x, y, q in ((1.28, .62, .070), (1.06, .66, .040), (-1.34, .62, .050)):
        tornito([(0, 0), (q, .01), (q * .92, q * .4), (q * .5, q * .84), (0, q * .96)], sc, x, y, .020, "Z", 26)
    piatta("La Spulidate", TITAN, 0, .130, z + .001, 2.20, .370, pittura("blu", .03))
    piatta("cucina salentina", TITAN, 0, -.420, zv, 1.50, .140, pittura("crema", .03))


@insegna("gallipoli_il_cantone_blu")
def f():
    """Ristorante: lo spigolo del palazzo visto dalla strada, tutto blu, con le due facciate che scappano."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1., tinge=(.86, .76, .58), forza=.35, luce=1.2)
    for s, c in ((-1, "blu"), (1, "azzurro")):
        a = verso_su([(0, .70), (0, -.74), (s * 1.44, -.46), (s * 1.44, .42)])
        z = pannello(a, pittura(c, .2), .060, .012, smusso=.004)
        for v, h in ((.655, .075), (-.700, .070)):
            sagomato([verso_su([(0, v + h / 2), (0, v - h / 2), (s * 1.46, (v - h / 2) * .62), (s * 1.46, (v + h / 2) * .62)])], .030, pi, z - .004, .006)
        for x0 in (.42, .80, 1.14):
            w = .17 - .05 * x0
            p = [(s * x0, .520 * (1 - .262 * x0)), (s * x0, .250 * (1 - .262 * x0)), (s * (x0 + w), .250 * (1 - .262 * (x0 + w))), (s * (x0 + w), .520 * (1 - .262 * (x0 + w)))]
            sagomato([largo_(verso_su(p), .018)], .010, pi, z - .002, .003)
            sagomato([verso_su(p)], .002, acceso((1., .74, .34), .7), z + .0085, .0005)
    for k in range(8):
        y, w = .560 - .172 * k, .100 if k % 2 else .145
        scatola(2 * w, .150, .050, pi, 0, y, .050, .012)
    piatta("IL", ABRIL, -1.190, -.050, .0722, .190, .190, pittura("crema", .04))
    piatta("CANTONE", ABRIL, -.620, -.040, .0722, .84, .230, pittura("crema", .04), spazio=.01)
    piatta("BLU", ABRIL, .750, -.050, .0722, .90, .330, pittura("crema", .04))
    piatta("cucina", ABRIL, -.700, -.320, .0722, .62, .130, pittura("giallo", .04), gradi=-8)
    piatta("salentina", ABRIL, .700, -.320, .0722, .74, .130, pittura("crema", .04), gradi=8)


@insegna("gallipoli_del_mer")
def f():
    """Ristorante: le bandiere da segnalazione tirate su fra due alberi, una lettera per bandiera."""
    strada((3.2, 1.45))
    le, co = vero("coated_pine_02", .5, 90, tinge=(.50, .32, .16), forza=.5), corda_((.84, .80, .70))
    for s in (-1, 1):
        scatola(.060, 1.34, .060, le, s * 1.440, 0, .010, .012)
        tornito([(0, 0), (.046, .01), (.050, .05), (0, .08)], metallo("ottone", .2), s * 1.440, .640, .040, "Y", 24)
    yc = lambda x: .560 - .090 * math.cos(math.pi * x / 2.9)
    tubo([(x, yc(x), .060) for x in [-1.44 + .24 * k for k in range(13)]], .012, co)
    sc = (("giallo", "blu", "bande"), ("blu", "carminio", "bordo"), ("giallo", "nero", "mezza"), ("blu", "crema", "bande"), ("crema", "blu", "bordo"), ("carminio", "giallo", "bande"))
    for k, c in enumerate("DELMAR"):
        x = (-1.170 + .420 * k) if k < 3 else (.100 + .420 * (k - 3)) + .10
        y = yc(x) - .330
        a = spostata(onda(.400, .580, .012, 1, 40, k), 0, 0)
        g = (x / 1.5) * 4
        z = pannello(a, stoffa(sc[k][0], .1, .04), .012, .050 + .002 * (k % 2), x=x, y=y, gradi=g, smusso=.003)
        m = pittura(sc[k][1], .05)
        f2 = {"bande": [spostata(rett(.5, .080, 0), 0, v) for v in (.245, -.245)], "bordo": [a, largo_(a, -.050)[::-1]], "mezza": [spostata(rett(.5, .290, 0), 0, -.150)]}[sc[k][2]]
        if sc[k][2] == "bordo":
            sagomato(f2, .0006, m, z, .0001, x, y, g)
        else:
            sagomato([spostata(largo_(verso_su([(max(-.197, min(.197, px)), max(-.285, min(.285, py))) for px, py in q]), -.001), x, y, g) for q in f2], .0006, m, z, .0001)
        piatta(c, ANTON, x, y, z + .0008, .260, .350, pittura({0: "blu", 1: "crema", 2: "carminio", 3: "crema", 4: "carminio", 5: "giallo"}[k], .03), gradi=g)
    sul_muro("cucina salentina", OSWALD, 0, -.430, 2.10, .210, pittura("blu", .05), peso=700)


@insegna("gallipoli_caro")
def f():
    """Bar: il borsellino della nonna col clic-clac, aperto, e tre monete che se ne vanno."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .18, .2, .25)
    ve = stoffa("bordeaux", .1, .03)
    a = verso_su(curva([(-1.20, .24), (-1.42, -.06), (-1.38, -.44), (-1.0, -.68), (0, -.74), (1.0, -.68), (1.38, -.44), (1.42, -.06), (1.20, .24), (.6, .27), (-.6, .27)], True, 8))
    z = pannello(a, ve, .110, .012, smusso=.070)
    for k in range(13):
        x = -1.08 + .18 * k
        sagomato([riga([(x, .22), (x * 1.03, .12 - .03 * (k % 2))], .012)], .003, pittura((.16, .012, .025), .05), z - .0005, .0006)
    for j, (h, zz) in enumerate(((.66, .030), (.30, .110))):
        p = [(-1.24, .24, zz), (-1.10, .24 + h * .55, zz), (-.60, .24 + h * .62, zz), (.60, .24 + h * .62, zz), (1.10, .24 + h * .55, zz), (1.24, .24, zz)]
        tubo(p, .034, ot, morbido=False)
    for s in (-1, 1):
        borchia(s * 1.240, .240, .110, .050, ot)
    borchia(-.060, .450, .140, .052, ot)
    borchia(.070, .670, .060, .052, ot)
    for x, y, q, g in ((-.56, .51, .120, 0), (.46, .53, .130, 0), (.80, .52, .100, 0)):
        sagomato([cerchio(q, 50)], .020, metallo("oro", .2, .1, .2), .056, .005, x, y)
        sagomato([cerchio(q - .020, 50), cerchio(q - .028, 50)[::-1]], .004, metallo("oro", .2), .076, .001, x, y)
        piatta("1", ABRIL, x, y, .0765, q, q, pittura((.30, .17, .03), .02))
    piatta("Carò", PACIFICO, 0, -.150, z, 1.50, .440, pittura("giallo", .03))
    piatta("caffè · aperitivi", PACIFICO, 0, -.520, z, 1.10, .140, pittura("crema", .03))


@insegna("gallipoli_la_vinaiglette")
def f():
    """Ristorante: l'insalatiera di legno, colma fin sopra, con le due posate infilate."""
    strada((3.2, 1.6))
    r = random.Random(12)
    le = vero("coated_pine_02", .9, tinge=(.62, .38, .18), forza=.6)
    for x, g, t in ((-.92, 118, "c"), (.98, 58, "f")):
        p = verso_su(curva([(0, .030), (.50, .036), (.62, .110), (.82, .100), (.88, 0), (.82, -.100), (.62, -.110), (.50, -.036), (0, -.030)], True, 6))
        sagomato([spostata(p, x, -.02, g)], .030, le, .020, .010)
        if t == "f":
            sagomato([spostata(rett(.200, .022, .01), x + .80 * math.cos(math.radians(g)), -.02 + .80 * math.sin(math.radians(g)), g)], .003, liscio((.10, .05, .02), .7, 0, 0), .0502, .001)
    co = ("verde", "salvia", "bosco", "oliva")
    for k in range(40):
        x = r.uniform(-1.10, 1.10)
        y = .14 + r.uniform(.0, .28) * (1 - (x / 1.3) ** 2)
        q = r.uniform(.20, .32)
        n = 22
        b = [(q * (1 + .12 * (j % 2)) * math.cos(2 * math.pi * j / n), q * .72 * (1 + .12 * (j % 2)) * math.sin(2 * math.pi * j / n)) for j in range(n)]
        sagomato([verso_su(b)], .012, liscio(col(co[k % 4]), .35, .5, .05), .024 + .0022 * k, .004, x, y, r.uniform(0, 180))
    for x, y in ((-.70, .36), (-.14, .47), (.42, .40), (.80, .24), (-1.0, .22)):
        tornito([(0, 0), (.090, .01), (.100, .05), (.060, .10), (0, .115)], liscio((.66, .03, .02), .06, 1., .02), x, y, .100, "Z", 30)
    for x, y in ((-.42, .36), (.16, .36), (.62, .46)):
        sagomato([cerchio(.085, 30), cerchio(.060, 30)[::-1]], .012, liscio(col("viola"), .2, .8, .02), .118, .004, x, y)
    a = verso_su(curva([(-1.46, .14), (-1.34, -.26), (-1.04, -.58), (-.60, -.73), (.60, -.73), (1.04, -.58), (1.34, -.26), (1.46, .14), (.7, .09), (0, .08), (-.7, .09)], True, 8))
    z = pannello(a, le, .120, .030, smusso=.050)
    piatta("La Vinaigrette", LOBSTER, 0, -.210, z, 2.10, .350, pittura("crema", .04))
    piatta("cucina salentina", LOBSTER, 0, -.520, z, 1.20, .140, pittura("giallo", .04))


@insegna("gallipoli_matle")
def f():
    """Ristorante: il tatuaggio del marinaio: il cuore rosso, le due rondini e il nastro con scritto il nome."""
    strada((3.2, 1.6))
    ne, ro = pittura("notte", .05), pittura("rosso", .05)
    h = [(16 * math.sin(t) ** 3, 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) for t in [2 * math.pi * k / 90 for k in range(90)]]
    h = verso_su([(x * .0430, .02 + y * .0410) for x, y in h])
    sagomato([h], .030, ne, .010, .006)
    zc = pannello(largo_(h, -.032), ro, .010, .032, smusso=.003)
    sagomato([riga(curva([(-.48, .30), (-.42, .42), (-.28, .46)], False, 8), .034)], .0008, pittura("cipria", .03), zc, .0001)
    for s in (-1, 1):
        ro_ = verso_su(curva([(.34, .05), (.20, .10), (.08, .08), (-.06, .34), (-.10, .32), (-.08, .05), (-.30, .10), (-.16, .00), (-.34, -.08), (-.06, -.06), (.04, -.10), (.02, -.34), (.10, -.32), (.16, -.05), (.24, -.02)], True, 5))
        b = spostata(verso_su([(px * -s, py) for px, py in ro_]), s * 1.090, .380, s * 8)
        sagomato([b], .024, ne, .010, .005)
        sagomato([largo_(b, -.018)], .006, pittura("blu", .05), .033, .002)
        sagomato([spostata(ovale(.055, .032, 20), s * (1.090 - .235), .385)], .004, pittura("rosso", .03), .0385, .001)
    a = nastro(2.90, .440, .20, .10)
    sagomato([spostata(a, 0, -.120)], .040, ne, .048, .006)
    z = pannello(largo_(a, -.020), pittura("crema", .05), .008, .086, y=-.120, smusso=.002)
    piatta("MATRE", RYE, 0, -.075, z, 1.60, .290, ne, spazio=.05)
    zt = pannello(rett(1.50, .190, .08), ne, .020, .048, y=-.560, smusso=.005)
    piatta("cucina salentina", RYE, 0, -.560, zt, 1.26, .120, pittura("crema", .03))


@insegna("gallipoli_il_ghioddone")
def f():
    """Trattoria: la pila dei piatti già finiti, uno sull'altro, e il conto infilato in mezzo col nome."""
    strada((3.2, 1.6))
    bi = liscio(col("bianco"), .06, 1., .05)
    r = random.Random(4)
    fi = ("carminio", "blu", "bosco", "carminio", "ocra", "blu", "bosco")
    def piatto(y, x, c, m=1.):
        w = 1.36 * m
        a = verso_su(curva([(x - w, y + .075), (x - w + .05, y + .020), (x - w * .58, y - .050), (x - w * .50, y - .075), (x + w * .50, y - .075), (x + w * .58, y - .050), (x + w - .05, y + .020), (x + w, y + .075), (x + w - .07, y + .070), (x - w + .07, y + .070)], True, 5))
        sagomato([a], .120, bi, .012, .020)
        sagomato([riga([(x - w + .06, y + .050), (x + w - .06, y + .050)], .022)], .004, pittura(c, .04), .1305, .001)
    for k, y in enumerate((-.640, -.520, -.400)):
        piatto(y, r.uniform(-.06, .06), fi[k])
    for k, y in enumerate((.300, .420)):
        piatto(y, r.uniform(-.08, .08), fi[3 + k], .94 - .06 * k)
    z = pannello(rett(2.52, .530, .03), granuloso((.88, .80, .64), (.78, .68, .50), 60, .004, .95), .110, .014, y=-.050, smusso=.030)
    for y in (-.270, .170):
        sagomato([rett(2.44, .024, .004)], .001, pittura("carminio", .05), z - .0006, .0002, 0, y)
    piatta("Il Ghiottone", YESTER, 0, -.010, z, 2.06, .300, pittura("carminio", .04), grasso=.008)
    piatta("cucina salentina", JOSEFINO, 0, -.215, z, 1.10, .076, pittura("bosco", .03), peso=700)
    os_ = liscio((.90, .84, .70), .3, .5, .05)
    o = fusa(rett(.420, .060, .02), *[spostata(cerchio(.055, 24), s * .22, v * .042) for s in (-1, 1) for v in (-1, 1)], tondo=.01)
    sagomato([spostata(o, .300, .560, 8)], .050, os_, .060, .018)
    sagomato([spostata(o, -.420, .565, -12)], .050, os_, .070, .018)


@insegna("gallipoli_il_pettorino")
def f():
    """Ristorante: la padella dell'olio con le pettole dorate, una lettera per pettola."""
    strada((3.2, 1.55))
    ne = metallo("ferro", .35, .3, .3)
    sagomato([verso_su(curva([(1.02, .10), (1.30, .065), (1.47, .075), (1.47, -.075), (1.30, -.065), (1.02, -.10)], True, 6))], .050, ne, .030, .018)
    a = spostata(ovale(1.240, .680, 120, .72), -.230, 0)
    sagomato([a], .060, ne, .010, .014)
    sagomato([a, largo_(a, -.050)[::-1]], .050, ne, .060, .014)
    zo = pannello(largo_(a, -.052), liscio((.72, .40, .04), .05, 1., 0), .010, .070, smusso=.002)
    r = random.Random(3)
    pe = granuloso((.90, .58, .20), (.72, .36, .08), 16, .012, .55)
    for k, c in enumerate("PETTOLA"):
        x, y = -1.190 + .320 * k, .070 + (.045 if k % 2 else -.035)
        q = .168
        b = [(q * (1 + .05 * math.sin(3 * t + k) + .035 * math.sin(5 * t + 2 * k)) * math.cos(t), q * 1.16 * (1 + .05 * math.sin(4 * t + k)) * math.sin(t)) for t in [2 * math.pi * j / 50 for j in range(50)]]
        z = pannello(b, pe, .070, zo - .004, x=x, y=y, smusso=.036)
        piatta(c, LILITA, x, y, z + .001, .200, .230, pittura("bordeaux", .03))
    piatta("La", LOBSTER, -.230, .430, zo, .36, .220, pittura("bordeaux", .03))
    piatta("cucina salentina", LOBSTER, -.230, -.380, zo, 1.30, .160, pittura("bordeaux", .03))
    for _ in range(40):
        x, y = -.230 + r.uniform(-1.1, 1.1), r.uniform(-.56, .56)
        if -.30 < y < .31 or (abs(x + .23) < .78 and y < 0) or (abs(x + .23) < .26 and y > 0) or abs(x + .23) > .95:
            continue
        sagomato([cerchio(r.uniform(.012, .030), 16)], .008, liscio((.90, .66, .16), .04, 1., 0), zo, .003, x, y)


@insegna("gallipoli_sandave_by_tequila")
def f():
    """Ristorante: il poncho a righe piegato sulla stecca, con le frange che penzolano."""
    strada((3.2, 1.6))
    le = vero("dark_wood", .6, forza=.4, luce=1.5)
    tubo([(-1.46, .600, .050), (1.46, .600, .050)], .034, le, morbido=False)
    a = rett(2.64, 1.10, .006)
    zz = .020
    pannello(a, stoffa("bordeaux", .1, .05), .040, zz, y=.060, smusso=.006)
    z = zz + .040
    ri = (("arancio", .070), ("giallo", .050), ("petrolio", .080), ("crema", .030), ("fucsia", .060))
    y = .590
    for c, h in ri:
        sagomato([rett(2.62, h, .002)], .0012, stoffa(c, .1, .04), z, .0003, 0, y - h / 2)
        y -= h
    y = -.480
    for c, h in ri[::-1]:
        sagomato([rett(2.62, h, .002)], .0012, stoffa(c, .1, .04), z, .0003, 0, y + h / 2)
        y += h
    ro = [spostata(poligono(4, .060, 0, 1.), -1.20 + .16 * k, v) for k in range(16) for v in (.445, -.335)]
    sagomato(ro, .0008, pittura("crema", .04), z + .0014, .0001)
    for k in range(66):
        c = ("bordeaux", "arancio", "giallo", "petrolio", "fucsia")[k % 5]
        x = -1.300 + .040 * k
        tubo([(x, -.480, .044), (x + .008 * math.sin(k * 2.), -.600, .046), (x + .014 * math.sin(k * 1.3), -.710, .036)], .010, pittura(c, .1))
    piatta("SANDAVÈ", RYE, 0, .110, z + .0015, 2.20, .330, pittura("giallo", .04))
    piatta("by Tequila", LOBSTER, 0, -.170, z + .0015, 1.16, .190, pittura("crema", .04))


@insegna("gallipoli_karis")
def f():
    """Bar: cinque zollette di zucchero, una lettera l'una, che cominciano a bere il caffè."""
    strada((3.2, 1.35))
    ca = liscio((.10, .038, .012), .05, 1., 0)
    sagomato([verso_su(curva([(-1.46, -.47), (-1.30, -.33), (-.7, -.28), (0, -.31), (.7, -.27), (1.32, -.34), (1.46, -.47), (1.2, -.62), (.4, -.58), (-.3, -.64), (-1.1, -.60)], True, 8))], .030, ca, .010, .014)
    zu, mo = granuloso((.94, .93, .89), (.82, .80, .75), 60, .010, .9), granuloso((.46, .24, .10), (.32, .14, .05), 60, .010, .7)
    for k, (c, g) in enumerate(zip("KARIS", (3, -4, 2, -3, 5))):
        x, y = -1.150 + .575 * k, .100
        b = rett(.520, .760, .03)
        z = pannello(b, zu, .150, .020, x=x, y=y, gradi=g, smusso=.022)
        h = (.13, .20, .10, .24, .16)[k]
        m = [(-.255, -.375), (.255, -.375), (.255, -.375 + h)] + [(.255 - .51 * j / 10, -.375 + h + .018 * math.sin(j * 1.9 + k)) for j in range(1, 11)]
        sagomato([spostata(largo_(verso_su(m), -.004), x, y, g)], .0020, mo, z - .0005, .0006)
        piatta(c, CHANGO, x, y + .070, z + .001, .400, .430, pittura((.20, .07, .025), .03), gradi=g)
    piatta("caffè · aperitivi", CHANGO, 0, -.455, .0402, 1.90, .140, pittura("crema", .02))


@insegna("gallipoli_brigandi")
def f():
    """Ristorante: il manifesto della taglia, bruciato ai bordi, inchiodato al muro con due coltelli."""
    strada((3.2, 1.6))
    ca = granuloso((.84, .70, .44), (.72, .54, .28), 9, .002, .95)
    a = rotta(2.84, 1.40, .030, .06, 9)
    sagomato([a], .008, pittura((.14, .065, .022), .1), .010, .002)
    z = pannello(largo_(a, -.030), ca, .004, .018, smusso=.001)
    ne = pittura((.10, .045, .020), .10)
    piatta("RICERCATI", SANCREEK, 0, .440, z, 1.70, .230, ne)
    for s in (-1, 1):
        sagomato([rett(2.40, .014, .002)], .0006, ne, z, .0001, 0, .290 if s > 0 else -.290)
    piatta("BRIGANTI", RYE, 0, .010, z, 2.44, .400, pittura((.42, .020, .020), .12))
    piatta("vivi o morti di fame", SANCREEK, 0, -.395, z, 1.70, .130, ne)
    piatta("cucina salentina", SANCREEK, 0, -.570, z, 1.24, .110, ne)
    ac, le = metallo("alluminio", .15, .2, .2), vero("dark_wood", .4, forza=.4, luce=1.3)
    for s in (-1, 1):
        t = lambda p: spostata(verso_su(p), s * 1.210, .470, 90 + s * 24)
        sagomato([t([(-.10, 0), (0, .050), (.06, .050), (.06, -.050), (0, -.050)])], .020, ac, .040, .004)
        sagomato([t(raccorda([(.06, .046), (.27, .040), (.30, 0), (.27, -.040), (.06, -.046), (.06, .046)], .02)[:-1])], .050, le, .040, .014)


@insegna("gallipoli_saponelia")
def f():
    """Pub: la saponetta nel portasapone di latta, con la schiuma in testa come una birra bionda."""
    strada((3.2, 1.55))
    sa = liscio(tinta("#e39a2c"), .18, .9, .02)
    al = metallo("alluminio", .22, .3, .4)
    b = spostata(ovale(1.320, .500, 120, .55), 0, .030)
    z = pannello(b, sa, .130, .020, smusso=.070)
    sagomato([largo_(b, -.110), largo_(b, -.130)[::-1]], .006, sa, z - .002, .003)
    r = random.Random(9)
    sc = liscio((.93, .91, .85), .4, .5, .02)
    g = [(-1.20, .46), (-1.10, .34), (-.98, .40), (-.80, .38), (-.70, .30), (-.60, .40), (.10, .42), (.60, .40), (.70, .30), (.80, .33), (.90, .39), (1.06, .36), (1.16, .24), (1.24, .40), (1.20, .54), (.9, .62), (0, .64), (-.9, .62)]
    sagomato([verso_su(curva(g, True, 6))], .100, sc, .080, .040)
    for k in range(24):
        q = r.uniform(.050, .100)
        tornito([(0, 0), (q, .01), (q * .8, q * .6), (0, q)], sc, -1.12 + .098 * k, .580 + r.uniform(-.04, .05), .110, "Z", 22)
    d = verso_su(curva([(-1.46, -.36), (-1.38, -.56), (-1.0, -.70), (0, -.72), (1.0, -.70), (1.38, -.56), (1.46, -.36), (.7, -.40), (0, -.41), (-.7, -.40)], True, 8))
    zd = pannello(d, al, .170, .010, smusso=.030)
    piatta("SAPONERIA", PAYTONE, 0, .070, z, 2.00, .290, pittura("bordeaux", .03), spazio=.02)
    piatta("birre · panini", PAYTONE, 0, -.550, zd, 1.40, .155, pittura("notte", .03))


@insegna("gallipoli_amu_pesce_restaurant_store")
def f():
    """Pescheria: il pesce incartato nel giornale, legato con lo spago: da una parte la testa, dall'altra la coda."""
    strada((3.2, 1.4))
    pe = metallo("alluminio", .16, .3, .3)
    sagomato([verso_su(curva([(-1.00, .36), (-1.28, .22), (-1.46, .0), (-1.28, -.22), (-1.00, -.36)], True, 8))], .080, pe, .016, .034)
    sagomato([verso_su(curva([(1.00, .20), (1.24, .11), (1.44, .42), (1.47, .38), (1.36, 0), (1.47, -.38), (1.44, -.42), (1.24, -.11), (1.00, -.20)], True, 5))], .040, pe, .026, .014)
    tornito([(0, 0), (.060, 0), (.052, .018), (0, .024)], liscio(col("giallo"), .05, 1., 0), -1.250, .060, .090, "Z", 30)
    tornito([(0, 0), (.032, 0), (.028, .010), (0, .012)], liscio((.01, .01, .01), .05, 1., 0), -1.250, .060, .112, "Z", 24)
    ca = pittura(tinta("#ded6c4"), .08)
    a = verso_su([(-1.10, .46), (-.4, .60), (.5, .57), (1.12, .34), (1.06, .0), (1.12, -.34), (.5, -.57), (-.4, -.60), (-1.10, -.46), (-1.02, 0)])
    z = pannello(a, ca, .110, .012, smusso=.036)
    ne = pittura((.34, .33, .32), .1)
    r = random.Random(2)
    ri = []
    for j in range(14):
        y = .46 - .0705 * j
        for k in range(5):
            x = -.80 + .40 * k
            if not (-.36 < y < .35 and abs(x) < .95):
                w = r.uniform(.24, .34)
                ri.append(spostata(rett(w, .018, .001), x, y))
    ritaglia(ri, a, ne, z, d=.0006, bordo=-.03)
    zt = pannello(rett(1.84, .660, .01), ca, .002, z, x=-.010, y=-.005, smusso=.0005)
    piatta("AMU PESCE", ABRIL, 0, .130, zt, 1.68, .270, pittura("blu", .03))
    piatta("RESTAURANT & STORE", ABRIL, 0, -.085, zt, 1.60, .120, pittura("nero", .03))
    piatta("cucina salentina", ABRIL, 0, -.250, zt, 1.06, .110, pittura("carminio", .03))
    co = corda_((.74, .58, .36))
    for x, h in ((-.965, .475), (.925, .385)):
        tubo([(x, -h, .050), (x, -h + .04, z + .008), (x, h - .04, z + .008), (x, h, .050)], .013, co, morbido=False)


@insegna("gallipoli_amo")
def f():
    """Ristorante: l'esca finta dipinta a mano, a pesciolino, coi due ami a tre punte che ballano sotto."""
    strada((3.2, 1.5))
    ac = metallo("alluminio", .12, .1, .15)
    a = verso_su(curva([(-1.34, .16), (-1.10, .42), (-.5, .57), (.2, .54), (.9, .36), (1.34, .20), (1.34, .10), (.9, -.02), (.2, -.16), (-.5, -.18), (-1.10, -.08)], True, 8))
    z = pannello(a, liscio(col("crema"), .05, 1., .02), .130, .016, smusso=.070)
    s = verso_su(curva([(-1.34, .17), (-1.10, .42), (-.5, .57), (.2, .54), (.9, .36), (1.34, .20), (1.34, .15), (.8, .28), (.1, .42), (-.6, .43), (-1.1, .30)], True, 8))
    ritaglia([largo_(s, .04)], a, liscio(col("petrolio"), .05, 1., .02), z - .0005, d=.0012, bordo=-.066)
    ritaglia([spostata(cerchio(.34, 50), -1.36, .12)], a, liscio(col("rosso"), .05, 1., .02), z + .0008, d=.0010, bordo=-.066)
    sagomato([cerchio(.085, 40)], .006, liscio(col("giallo"), .05, 1., 0), z + .002, .002, -1.050, .230)
    sagomato([cerchio(.046, 30)], .004, liscio((.01, .01, .012), .05, 1., 0), z + .008, .001, -1.050, .230)
    piatta("AMO", LILITA, .070, .150, z + .0015, 1.16, .420, pittura("rosso", .03), spazio=.05)
    sagomato([cerchio(.060, 30), cerchio(.040, 30)[::-1]], .016, ac, .070, .005, -1.400, .160)
    sagomato([cerchio(.050, 30), cerchio(.034, 30)[::-1]], .016, ac, .070, .005, 1.385, .150)
    for x in (-.62, .86):
        y = -.17 if x < 0 else -.03
        sagomato([cerchio(.045, 30), cerchio(.030, 30)[::-1]], .014, ac, .070, .004, x, y - .030)
        tubo([(x, y - .07, .070), (x, y - .30, .070)], .016, ac, morbido=False)
        for s in (-1, 1):
            tubo([(x, y - .24, .070), (x + s * .03, y - .37, .070), (x + s * .11, y - .41, .070), (x + s * .18, y - .34, .070), (x + s * .185, y - .25, .070)], .013, ac)
            sagomato([verso_su([(x + s * .155, y - .27), (x + s * .215, y - .27), (x + s * .188, y - .20)])], .016, ac, .062, .003)
    sul_muro("cucina salentina", LILITA, .130, -.420, .96, .140, pittura("petrolio", .05))


@insegna("gallipoli_ritlo_restaurant")
def f():
    """Ristorante: il frigorifero bombato degli anni Cinquanta, verde menta, con le cromature e le calamite."""
    strada((3.2, 1.6))
    me, cr = liscio(col("menta"), .08, 1., .04), metallo("alluminio", .08, .1, .1)
    sagomato([rett(2.92, 1.46, .28)], .060, me, .010, .016)
    zt = pannello(rett(2.86, .380, .17), me, .080, .050, y=.510, smusso=.040)
    z = pannello(rett(2.86, .990, .22), me, .100, .050, y=-.200, smusso=.050)
    for y, h, zz in ((.510, .22, zt), (-.060, .46, z)):
        sagomato([rett(.070, h, .03)], .050, cr, zz, .018, 1.230, y)
    piatta("RESTAURANT", AUDIO, -.060, .510, zt, 1.70, .150, pittura("bordeaux", .03))
    scritta("Retrò", MOLLE, -.240, -.120, z, 1.80, .450, cr, d=.024, smusso=.004)
    sagomato([riga([(-1.10, -.430), (.76, -.400)], .022)], .014, cr, z, .004)
    piatta("cucina salentina", JOSEFINO, -.180, -.540, z, 1.30, .125, pittura("bordeaux", .03), peso=700)
    for x, y, n_, c in ((1.00, -.40, "tomato", "carminio"), (1.16, -.52, "lemon", "giallo"), (.96, .06, "cherry", "fucsia")):
        if n_ == "lemon":
            sagomato([ovale(.075, .055, 26)], .020, liscio(col(c), .15, .8, .02), z, .008, x, y)
        else:
            figura_(n_, x, y, z, .170, liscio(col(c), .15, .8, .02), d=.016)


costruisci_tutte()
