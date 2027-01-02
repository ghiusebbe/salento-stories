"""Le insegne di Copertino rifatte, seconda parte (sessantanovesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("copertino_la_semidea")
def f():
    """Parrucchiera: il diadema d'oro della mezza dea, coi denti da pettine per tenerlo su."""
    strada((3.2, 1.55))
    oro = metallo("oro", .16, .15, .2)
    arco = lambda x: -.02 + .17 * (1 - (x / 1.40) ** 2)
    xs = [-1.40 + 2.80 * k / 60 for k in range(61)]
    sagomato([verso_su([(x, arco(x) + .060) for x in xs] + [(x, arco(x) - .060) for x in xs[::-1]])], .060, oro, .030, .018)
    for k in range(9):
        x = -1.12 + .28 * k
        h = .50 - .30 * (abs(x) / 1.12) ** 1.1
        y = arco(x) + .03
        b = [(x - .13, y), (x - .115, y + h * .45), (x, y + h), (x + .115, y + h * .45), (x + .13, y), (x + .085, y), (x + .075, y + h * .43), (x, y + h * .78), (x - .075, y + h * .43), (x - .085, y)]
        sagomato([verso_su(b)], .034, oro, .030, .010)
        borchia(x, y + h + .022, .040, .030, oro)
        sagomato([goccia(x, y + .02, h * .50, .085, 90)], .030, liscio(col("petrolio" if k % 2 else "carminio"), .04, 1., 0), .030, .014)
        sagomato([ovale(.050, .050, 20)], .024, liscio(col("bianco"), .1, .9, 0), .088, .012, x, arco(x))
    for s in (-1, 1):
        for k in range(8):
            x = s * (1.34 - .042 * k)
            sagomato([verso_su([(x - .010, arco(x) - .04), (x + .010, arco(x) - .04), (x + .004, arco(x) - .34), (x - .004, arco(x) - .34)])], .020, oro, .024, .004)
    scritta("La Semidea", CINZEL, 0, -.290, .012, 1.96, .300, liscio(col("bordeaux"), .25, .6, .05), d=.034, smusso=.005)
    sul_muro("taglio · colore · piega", JOSEFINO, 0, -.580, 1.80, .150, pittura("petrolio", .05), peso=700)


@insegna("copertino_i_glanai")
def f():
    """Trattoria: la sessola di legno, quella per il grano, piena fino all'orlo."""
    strada((3.2, 1.2))
    le = vero("stained_pine", .9, forza=.5, luce=1.1)
    a = verso_su(curva([(-1.00, .30), (-.4, .46), (.5, .50), (1.20, .50), (1.46, .46), (1.40, .20), (1.10, -.30), (.70, -.48), (-.2, -.48), (-.80, -.40), (-1.04, -.16)], True, 8))
    z = pannello(a, le, .090, .030, smusso=.040)
    b = verso_su(raccorda([(-1.46, .11), (-.90, .13), (-.90, -.11), (-1.46, -.13), (-1.46, .11)], .09)[:-1])
    sagomato([b], .080, le, .022, .034)
    r = random.Random(5)
    gr = [liscio(c, .4, .5, .04) for c in ((.74, .42, .09), (.62, .32, .06), (.82, .52, .15))]
    for k in range(330):
        x = r.uniform(-.84, 1.42)
        u = (x + .84) / 2.26
        y = .345 + .14 * min(1, u * 2.2) + r.uniform(-.10, .050) * (1 if u > .05 else .5)
        sagomato([ovale(.050, .024, 12)], .018, gr[k % 3], z - .012 + .00006 * k, .008, x, min(y, .540), r.uniform(0, 180))
    for x, y, g in ((1.30, -.34, 20), (1.38, -.44, 70), (1.22, -.48, -20), (1.44, -.30, 110), (1.10, -.52, 5), (1.34, -.53, 150)):
        sagomato([ovale(.054, .026, 12)], .018, gr[0], .012, .008, x, y, g)
    piatta("I GRANAI", ALFA, .160, .040, z, 1.64, .320, pittura("crema", .03))
    piatta("cucina salentina", YESTER, .120, -.260, z, 1.30, .170, pittura("giallo", .03), grasso=.004)


@insegna("copertino_tramontanina")
def f():
    """Borse: la tramontana ha rovesciato l'ombrello e si porta via la borsetta."""
    strada((3.2, 1.55))
    st, st2, fe = stoffa("carminio", .1, .04), stoffa("bordeaux", .1, .04), metallo("alluminio", .15, .2, .2)
    px = [(-1.40, -.02), (-1.30, .30), (-1.10, .62), (-1.00, .34), (-.86, .68), (-.74, .36), (-.52, .66), (-.46, .30), (-.34, -.02), (-.60, -.14), (-.86, -.18), (-1.12, -.14)]
    ce = (-.87, -.18)
    for k in range(8):
        a, b = px[k], px[k + 1]
        sagomato([verso_su([ce, a, b])], .020, st if k % 2 else st2, .030 + .002 * (k % 2), .005)
        tubo([(ce[0], ce[1], .062), (a[0], a[1], .062)], .007, fe, morbido=False)
    tubo([(-.87, .10, .070), (-.84, -.56, .070), (-.82, -.68, .070), (-.72, -.71, .070), (-.66, -.62, .070)], .018, vero("dark_wood", .4, forza=.4, luce=1.4))
    ce_ = liscio(col("celeste"), .35, .4, .04)
    for y, x0, x1 in ((.56, -.20, .70), (.40, -.10, .44), (-.34, -.46, .30), (-.50, -.34, .62)):
        tubo([(x0 + (x1 - x0) * j / 12, y + .026 * math.sin(j * .9 + y * 9), .026) for j in range(13)], .015, ce_)
    scritta("Tramontanina", PLAYBALL, .580, .060, .012, 1.80, .370, liscio(col("petrolio"), .25, .6, .05), d=.032, grasso=.010, smusso=.005, gradi=5)
    sul_muro("borse · cinture · portafogli", OSWALD, .420, -.640, 1.90, .140, pittura("bordeaux", .05), peso=700)
    z = pannello(spostata(raccorda([(-.19, -.13), (.19, -.13), (.15, .12), (-.15, .12), (-.19, -.13)], .03)[:-1], 1.220, .440, 14), stoffa("giallo", .1, .03), .050, .020, smusso=.014)
    tubo([(1.10, .55, .050), (1.08, .68, .050), (1.20, .73, .050), (1.30, .60, .050)], .014, stoffa("bordeaux", .08, .03))
    borchia(1.230, .400, z, .024, metallo("ottone", .15))


@insegna("copertino_anaelle")
def f():
    """Estetica: la piuma che fa il solletico: il nome sta sulle barbe, il calamo esce in fondo."""
    strada((3.2, 1.35))
    nu = ("rosa", "cipria", "salmone")
    asse = lambda u: (-1.00 + 2.16 * u, -.10 + .24 * math.sin(u * 2.3) - .06 * u)
    r = random.Random(8)
    for s in (-1, 1):
        for k in range(64):
            u = k / 63
            x, y = asse(u)
            l = (.14 + .42 * math.sin(math.pi * (.08 + .88 * u)) ** .7) * r.uniform(.92, 1.06)
            g = math.radians(s * (58 - 30 * u) + 6)
            tip = (min(1.48, x + l * math.cos(g)), y + l * math.sin(g))
            n = (-math.sin(g) * .032, math.cos(g) * .032)
            mx, my = x + l * .6 * math.cos(g - s * .10), y + l * .6 * math.sin(g - s * .10)
            sagomato([verso_su(curva([(x - n[0], y - n[1]), (mx - n[0] * 1.2, my - n[1] * 1.2), tip, (mx + n[0] * 1.2, my + n[1] * 1.2), (x + n[0], y + n[1])], True, 3))], .010, liscio(col(nu[k % 3]), .6, .2, .03), .020 + .0011 * (63 - k) * .5, .003)
    tubo([(-1.46, -.30, .050), (-1.24, -.20, .064), *[(asse(u)[0], asse(u)[1], .068) for u in (0, .25, .5, .75, .92)]], .012, liscio((.80, .74, .62), .3, .6, .03))
    piatta("Anaelle", DMSERIF, .160, .100, .0820, 1.50, .400, liscio(col("bordeaux"), .4, .4, .02))
    sul_muro("bellezza · benessere", DMSERIF, .100, -.560, 1.80, .160, pittura("bordeaux", .05))


@insegna("copertino_storico_130")
def f():
    """Caffè storico: il tram della linea 130, giallo e bianco, coi tavolini che si vedono dai finestrini."""
    strada((3.2, 1.55))
    a = verso_su(raccorda([(-1.40, -.48), (1.40, -.48), (1.46, -.10), (1.42, .44), (1.20, .56), (-1.20, .56), (-1.42, .44), (-1.46, -.10), (-1.40, -.48)], .05)[:-1])
    z = pannello(a, liscio(col("crema"), .25, .6, .05), .090, .014, smusso=.020)
    ritaglia([[(-2, -.080), (2, -.080), (2, -1), (-2, -1)]], a, liscio(col("arancio"), .25, .6, .05), z - .001, d=.004, bordo=-.014)
    scatola(1.90, .090, .080, liscio(col("crema"), .3, .5, .05), 0, .600, .014, .020)
    sc, ca = liscio((.02, .05, .07), .06, 1., 0), liscio((.90, .56, .20), .6, .2, 0)
    for k in range(7):
        x = -1.110 + .370 * k
        sagomato([rett(.310, .340, .05)], .006, liscio(col("bordeaux"), .3, .5, .04), z, .002, x, .240)
        sagomato([rett(.270, .300, .035)], .003, acceso((1., .62, .26), .55), z + .006, .001, x, .240)
        if k in (1, 3, 5):
            sagomato([rett(.200, .016, .004)], .003, sc, z + .009, .001, x, .140)
            figura_("coffee-cup", x, .205, z + .009, .120, sc)
        elif k in (2, 4):
            sagomato([cerchio(.046, 24)], .003, sc, z + .009, .001, x, .235)
            sagomato([rett(.150, .110, .04)], .003, sc, z + .009, .001, x, .140)
    for s in (-1, 1):
        for d in (-.18, .18):
            sagomato([cerchio(.125, 40)], .050, metallo("ferro", .3, .3, .3), .020, .010, s * .860 + d, -.560)
            sagomato([cerchio(.085, 36)], .010, liscio(col("arancio"), .3, .5, .05), .070, .004, s * .860 + d, -.560)
            borchia(s * .860 + d, -.560, .080, .028, metallo("ferro"))
        borchia(s * 1.360, -.280, z, .046, acceso((1., .85, .5), 1.4))
    scatola(2.96, .030, .050, metallo("ferro", .3, .3, .4), 0, -.700, .010, .006)
    tubo([(-.20, .62, .060), (.20, .74, .060)], .014, metallo("ferro"), morbido=False)
    tubo([(-1.46, .745, .060), (1.46, .745, .060)], .006, metallo("ferro"), morbido=False)
    bo = pittura("bordeaux", .03)
    piatta("STORICO", LIMELIGHT, -.300, -.215, z + .003, 1.34, .230, bo)
    zt = pannello(cerchio(.170, 60), pittura("crema", .04), .012, z + .002, x=.780, y=-.240, smusso=.003)
    piatta("130", OSWALD, .780, -.240, zt, .26, .150, bo, peso=700)
    piatta("caffè · aperitivi", LIMELIGHT, -.300, -.400, z + .003, 1.20, .105, bo)


@insegna("copertino_ge_ne_rel")
def f():
    """Elettronica: il quadro dei salvavita. Tre levette per tre sillabe, e una è appena saltata."""
    strada((3.2, 1.3))
    z = pannello(rett(2.90, 1.18, .05), plastica("grigio", .35, .4, .08), .060, .010, smusso=.016)
    scatola(2.76, .220, .016, metallo("alluminio", .25, .2, .2), 0, .020, z - .004, .003)
    for k, (t, su) in enumerate((("GE", 1), ("NE", 1), ("REL", 0))):
        x = -.910 + .910 * k
        zb = pannello(rett(.860, .960, .02), plastica("crema", .3, .5, .06), .060, z, x=x, smusso=.010)
        sagomato([rett(.300, .310, .02)], .003, liscio((.04, .04, .045), .5, .3, 0), zb, .001, x, .245)
        m = liscio(col("petrolio" if su else "carminio"), .2, .7, .03)
        sagomato([rett(.220, .150, .02)], .090 if su else .070, m, zb, .016, x, .310 if su else .180)
        piatta("I ON" if su else "O OFF", OVERPASS, x + .285, .245, zb, .17, .062, pittura("petrolio" if su else "carminio", .02))
        piatta(t, ARCHIVO, x, -.100, zb, .68, .270, pittura("notte" if su else "carminio", .03))
        for s in (-1, 1):
            bullone(x + s * .340, .410, zb, .026, metallo("alluminio"))
        if k < 2:
            sagomato([cerchio(.030, 20)], .010, pittura("notte", .02), zb, .003, x + .400, -.215)
    zt = pannello(rett(2.60, .170, .02), pittura("giallo", .04), .010, zb, y=-.350, smusso=.002)
    piatta("elettronica · casa", ARCHIVO, 0, -.350, zt, 1.60, .115, pittura("notte", .03))


@insegna("copertino_oro_matto")
def f():
    """Gioielleria: la scatola a sorpresa: scatta la molla d'oro, e in punta c'è il diamante."""
    strada((3.2, 1.55))
    oro = metallo("oro", .14, .1, .2)
    z = pannello(rett(.640, .640, .03), liscio(col("viola"), .3, .5, .05), .110, .010, x=-1.140, y=-.300, smusso=.016)
    for k in range(4):
        for j in range(4):
            if (k + j) % 2 == 0:
                q = .150
                sagomato([verso_su([(0, q / 2), (-q / 2, 0), (0, -q / 2), (q / 2, 0)])], .004, oro, z, .001, -1.365 + .150 * k, -.525 + .150 * j)
    p = []
    for j in range(150):
        u = j / 149
        cx, cy = -1.14 + 2.18 * u, .10 + .46 * math.sin(math.pi * u * .78) ** 1.0
        t = 2 * math.pi * 13 * u
        p.append((cx + .060 * math.cos(t), cy + .135 * math.sin(t), .070 + .034 * math.cos(t)))
    tubo(p, .015, oro)
    x, y = 1.220, .380
    di = liscio((.62, .84, .92), .03, 1., 0)
    b = [(-.150, .13), (.150, .13), (.245, .02), (0, -.25), (-.245, .02)]
    zt = pannello(spostata(verso_su(b), x, y, -12), di, .050, .030, smusso=.012)
    for q in ([(-.245, .02), (.245, .02)], [(-.10, .02), (0, -.25)], [(.10, .02), (0, -.25)], [(-.15, .13), (-.10, .02)], [(.15, .13), (.10, .02)], [(0, .13), (-.10, .02)], [(0, .13), (.10, .02)]):
        sagomato([spostata(verso_su(riga(q, .010)), x, y, -12)], .002, pittura("petrolio", 0), zt, .0005)
    scritta("Oro Matto", SHRIK, .360, -.160, .012, 2.10, .400, liscio(col("viola"), .25, .6, .05), d=.040, smusso=.006)
    sul_muro("gioielli · orologi", SHRIK, .360, -.540, 1.70, .180, pittura("bordeaux", .05))


@insegna("copertino_la_yogurderia")
def f():
    """Yogurteria: la mucca vista da vicinissimo: solo le macchie, e il nome in quella più grande."""
    strada((3.2, 1.45))
    a = verso_su(curva([(-1.46, .30), (-1.20, .62), (-.5, .66), (.4, .62), (1.16, .66), (1.47, .30), (1.42, -.34), (1.14, -.64), (.3, -.62), (-.6, -.66), (-1.24, -.60), (-1.46, -.28)], True, 9))
    z = pannello(a, liscio(col("bianco"), .2, .7, .03), .090, .012, smusso=.050)
    ne = liscio((.035, .033, .036), .3, .5, .05)
    g = [(-1.08, .22), (-.78, .44), (-.20, .40), (.20, .46), (.72, .38), (1.06, .30), (1.12, -.02), (.92, -.36), (.40, -.38), (-.04, -.44), (-.60, -.36), (-1.00, -.32), (-1.14, -.06)]
    ritaglia([verso_su(curva(g, True, 8))], a, ne, z - .0005, d=.003)
    for x, y, q, w in ((-1.34, .52, .22, .16), (.62, .64, .24, .10), (1.42, .40, .14, .20), (-.36, -.64, .30, .10), (1.20, -.56, .20, .13), (-1.44, -.40, .16, .16)):
        ritaglia([spostata(curva([(q * .9, 0), (q * .5, w), (-q * .3, w * .8), (-q, .1 * w), (-q * .6, -w), (q * .3, -w * .8)], True, 7), x, y)], a, ne, z - .0005, d=.003)
    piatta("La Yogurteria", LILITA, 0, .060, z + .003, 1.84, .320, pittura("bianco", .02))
    piatta("caffè · cornetti · pasticciotti", LILITA, 0, -.215, z + .003, 1.64, .115, pittura("rosa", .02))


@insegna("copertino_er_meno")
def f():
    """Bar: la calcolatrice col meno premuto. Er più, l'hanno finito."""
    strada((3.2, 1.45))
    z = pannello(rett(2.92, 1.32, .12), plastica("crema", .3, .5, .06), .080, .010, smusso=.030)
    zd = pannello(rett(1.86, .520, .04), liscio((.33, .40, .24), .25, .6, .03), .006, z - .002, x=-.400, y=.270, orlo=liscio((.05, .05, .055), .4, .4, .03), largo=.030, smusso=.002)
    piatta("ER MENO", PIXEL, -.400, .270, zd, 1.66, .300, liscio((.03, .045, .02), .5, .2, 0))
    c = {"÷": "grigio", "×": "grigio", "+": "grigio", "=": "petrolio"}
    for x, y, t in ((.800, .400, "÷"), (1.160, .400, "×"), (.800, .100, "+"), (1.160, .100, "=")):
        zt = pannello(rett(.290, .230, .05), plastica(c[t], .25, .6, .04), .050, z, x=x, y=y, smusso=.018)
        piatta(t, ARCHIVO, x, y, zt, .15, .130 if t != "=" else .080, pittura("crema", .02))
    zt = pannello(rett(2.60, .360, .07), plastica("carminio", .2, .7, .04), .070, z, y=-.360, smusso=.024)
    sagomato([rett(.300, .070, .01)], .004, pittura("crema", .02), zt, .001, -1.060, -.360)
    piatta("caffè · cornetti · pasticciotti", ARCHIVO, .180, -.360, zt, 1.96, .130, pittura("crema", .02))


@insegna("copertino_la_caffettiera")
def f():
    """Caffetteria: la cuccumella di latta coricata, quella che si gira: un becco, due corpi e due manici."""
    strada((3.2, 1.1))
    al = metallo("alluminio", .18, .25, .35)
    z = pannello(rett(1.20, .840, .04), al, .100, .012, x=-.620, smusso=.046)
    pannello(rett(1.10, .760, .04), al, .096, .012, x=.540, smusso=.046)
    for x, h in ((-1.210, .90), (-.010, .90), (1.090, .82)):
        sagomato([rett(.070, h, .02)], .120, al, .010, .024, x, 0)
    sagomato([verso_su(raccorda([(1.11, .22), (1.34, .14), (1.34, -.14), (1.11, -.22), (1.11, .22)], .03)[:-1])], .090, al, .012, .030)
    sagomato([cerchio(.058, 30)], .100, liscio((.03, .025, .02), .4, .5, .03), .012, .030, 1.400, 0)
    le = liscio((.03, .025, .02), .35, .5, .04)
    sagomato([verso_su(curva([(.20, .36), (.32, .52), (.50, .53), (.54, .47), (.40, .44), (.34, .36)], True, 5))], .050, al, .020, .012)
    tubo([(-.92, -.40, .060), (-.90, -.50, .060), (-.34, -.50, .060), (-.30, -.40, .060)], .030, le)
    piatta("La", PACIFICO, -.960, .050, z, .30, .250, pittura("bordeaux", .03))
    zt = pannello(ovale(.980, .285, 90, .7), liscio(col("crema"), .25, .6, .05), .014, .126, x=-.060, orlo=liscio(col("bordeaux"), .3, .5, .04), largo=.022, smusso=.004)
    piatta("La Caffettiera", PACIFICO, -.060, .060, zt, 1.60, .290, pittura("bordeaux", .03))
    piatta("caffè leccese · dolci", JOSEFINO, -.060, -.160, zt, 1.24, .110, pittura("bosco", .03), peso=700)


@insegna("copertino_teutonico")
def f():
    """Gelateria: la lancia da torneo del cavaliere teutonico: a guardarla bene è un cono, con la panna in fondo."""
    strada((3.2, 1.35))
    wa = granuloso((.80, .50, .20), (.62, .34, .11), 26, .006, .7)
    a = verso_su([(-1.46, .012), (-1.46, -.012), (.62, -.40), (.62, .40)])
    z = pannello(a, wa, .090, .012, smusso=.030)
    li = pittura((.42, .20, .06), .04)
    for k in range(-26, 30):
        x = .11 * k
        for s in (-1, 1):
            ritaglia([riga([(x - .5, -s * .5), (x + .5, s * .5)], .012)], a, li, z - .001, d=.002, bordo=-.030)
    for x, h, c in ((.680, .96, "bianco"), (.760, .84, "bianco")):
        sagomato([rett(.110, h, .05)], .130, liscio(col(c), .25, .6, .03), .010, .030, x, 0)
    for k, (x, y, q, c) in enumerate(((1.00, .20, .250, "rosa"), (1.00, -.20, .250, "menta"), (1.240, 0, .240, "crema"))):
        tornito([(0, 0), (q, .0), (q * .97, .06), (q * .78, .15), (q * .45, .21), (0, .235)], granuloso(tuple(min(1, v * 1.05) for v in col(c)), tuple(v * .84 for v in col(c)), 20, .012, .6), x, y, .012 + .01 * (k == 2), "Z", 50)
    z2 = pannello(verso_su([(-.86, .088), (.55, .330), (.55, -.330), (-.86, -.088)]), liscio(col("bianco"), .3, .5, .04), .010, z, smusso=.003)
    piatta("Teutonico", GOTICO, -.020, .010, z2, 1.06, .330, pittura("notte", .03), grasso=.006)
    sul_muro("granite · gelati", GOTICO, -.640, -.500, 1.44, .190, pittura("bordeaux", .05))
    st = stoffa("notte", .1, .03)
    sagomato([verso_su([(-1.20, .07), (-.70, .16), (-.60, .56), (-.84, .46), (-1.06, .60), (-1.10, .36)])], .012, st, .016, .004)


@insegna("copertino_origamo")
def f():
    """Pizzeria: la gru di carta piegata, ma il foglio era quello rosso e bianco delle pizze."""
    strada((3.2, 1.55))
    c = lambda n, k: liscio(tuple(v * k for v in col(n)), .6, .2, .04)
    pz = [([(.34, .02), (.52, -.20), (1.40, .18), (1.16, .20)], "arancio", .80, 0), ([(1.40, .18), (1.16, .20), (1.46, .02)], "carminio", .75, .006),
          ([(-.34, .02), (-.52, -.20), (-1.46, .24)], "arancio", 1., 0),
          ([(0, -.02), (-1.30, .70), (-.56, -.06)], "carminio", .80, .012), ([(0, -.02), (-1.30, .70), (-.16, .40)], "rosso", 1.25, .018),
          ([(0, -.02), (1.30, .70), (.56, -.06)], "carminio", .62, .012), ([(0, -.02), (1.30, .70), (.16, .40)], "rosso", .95, .018),
          ([(-.62, .0), (.62, .0), (0, -.24)], "panna", .82, .030), ([(0, .44), (-.34, .10), (-.62, .0), (0, -.24)], "panna", 1., .036), ([(0, .44), (.34, .10), (.62, .0), (0, -.24)], "panna", .88, .036)]
    for p, n, k, z in pz:
        sagomato([verso_su(p)], .012, c(n, k), .014 + z, .002)
    zt = .0625
    for x, y, q in ((-.14, .17, .040), (.13, .20, .034), (-.10, -.05, .042), (.20, .02, .040), (-.34, .01, .036), (.38, -.04, .028), (.03, -.14, .028)):
        sagomato([cerchio(q, 24)], .004, pittura("carminio", .03), zt, .001, x, y)
    scritta("ORIGAMO", POIRET, 0, -.440, .012, 1.96, .310, liscio(col("bordeaux"), .3, .5, .05), d=.030, grasso=.012, smusso=.004)
    sul_muro("pizze", JOSEFINO, -1.270, -.440, .36, .150, pittura("bosco", .05), peso=700)
    sul_muro("calzoni", JOSEFINO, 1.270, -.440, .42, .150, pittura("bosco", .05), peso=700)


@insegna("copertino_bonta")
def f():
    """Estetica: il flaconcino dello smalto coricato, e la pennellata rosa che è diventata il nome."""
    strada((3.2, 1.35))
    fu = liscio(col("fucsia"), .06, 1., .02)
    a = verso_su(curva([(-.62, .42), (-.2, .47), (.3, .43), (.8, .46), (1.30, .38), (1.46, .30), (1.30, .22), (1.46, .10), (1.34, .0), (1.47, -.12), (1.28, -.22), (1.40, -.34), (1.0, -.40), (.4, -.38), (-.2, -.43), (-.60, -.38), (-.72, 0)], True, 5))
    z = pannello(a, fu, .022, .008, smusso=.012)
    for y in (-.28, -.18, .16, .27):
        ritaglia([riga([(-.6, y), (1.5, y + .02)], .008)], a, liscio(tuple(v * .72 for v in col("fucsia")), .1, .9, 0), z - .001, d=.0015, bordo=-.02)
    sagomato([rett(.480, .640, .10)], .110, fu, .012, .036, -1.220, 0)
    sagomato([rett(.120, .300, .02)], .100, fu, .014, .020, -.930, 0)
    sagomato([rett(.060, .320, .02)], .106, metallo("oro", .15), .012, .016, -.880, 0)
    sagomato([rett(.300, .060, .02)], .010, liscio((.95, .60, .76), .1, .9, 0), .120, .003, -1.220, .200)
    piatta("Bontà", MOLLE, .380, .090, z, 1.34, .440, pittura("bianco", .02))
    piatta("bellezza · benessere", JOSEFINO, .360, -.270, z, 1.40, .130, pittura("bianco", .02), peso=700)


@insegna("copertino_da_peppina")
def f():
    """Alimentari: il cestino di vimini di Peppina, calato dal balcone con la corda, e dentro la spesa."""
    strada((3.2, 1.6))
    vi = [liscio(c, .6, .3, .06) for c in ((.52, .29, .10), (.42, .22, .07), (.60, .36, .14))]
    sagomato([verso_su([(-1.16, .02), (1.16, .02), (.98, -.70), (-.98, -.70)])], .060, vi[1], .010, .020)
    for j in range(9):
        y = -.655 + .078 * j
        w = .98 + .18 * (y + .70) / .72
        for k in range(20):
            x = -w + (k + .5) * 2 * w / 20
            sagomato([rett(2 * w / 20 + .012, .066, .028)], .026, vi[(j + k) % 2 * 2], .066 if (j + k) % 2 else .056, .012, x, y)
    for y, h in ((.035, .085), (-.715, .060)):
        sagomato([rett(2.40 if y > 0 else 2.02, h, .036)], .100, vi[0], .020, .024, 0, y)
    co = corda_((.62, .48, .28))
    tubo([(-1.10, .05, .070), (-.60, .50, .070), (0, .74, .070)], .018, co)
    tubo([(1.10, .05, .070), (.60, .50, .070), (0, .74, .070)], .018, co)
    pa = granuloso((.74, .44, .17), (.54, .28, .08), 14, .010, .8)
    sagomato([spostata(rett(.900, .190, .09), -.420, .170, 24)], .070, pa, .020, .034)
    for x, y, q, c in ((.10, .16, .125, "carminio"), (.33, .15, .115, "rosso"), (.56, .14, .120, "arancio")):
        tornito([(0, 0), (q, 0), (q * .92, .05), (q * .6, .10), (0, .12)], liscio(col(c), .15, .8, .03), x, y, .012, "Z", 36)
    for k in range(9):
        sagomato([goccia(.84, .06, .36, .09, 60 + 8 * k)], .014, liscio((.07, .26 + .02 * (k % 3), .07), .5, .3, .04), .012 + .006 * (k % 3), .005)
    zt = pannello(cartiglio(1.84, .520), pittura("crema", .06), .016, .094, y=-.330, orlo=pittura("carminio", .04), largo=.018, smusso=.004)
    piatta("da Peppina", LECKERLI, 0, -.270, zt, 1.60, .290, pittura("carminio", .03))
    piatta("alimentari · casa", JOSEFINO, 0, -.500, zt, 1.16, .115, pittura("bosco", .03), peso=700)


@insegna("copertino_anticaglia")
def f():
    """Bar: l'orologio a cucù di famiglia, e allo scoccare esce la tazzina."""
    strada((3.2, 1.6))
    le, sc = vero("dark_wood", .9, forza=.45, luce=1.3), vero("smoked_walnut_veneer", .8, forza=.4, luce=1.0)
    z = pannello(verso_su([(-1.06, -.62), (1.06, -.62), (1.06, .16), (0, .66), (-1.06, .16)]), le, .080, .010, smusso=.012)
    for s in (-1, 1):
        sagomato([verso_su([(0, .76), (0, .62), (s * 1.34, -.01), (s * 1.38, .12)])], .130, sc, .010, .014)
        for k in range(6):
            sagomato([goccia(s * (.18 + .20 * k), .62 - .094 * k, .150, .080, 90 - s * 40)], .018, liscio((.10, .20, .06), .5, .3, .05), .138, .006)
        tubo([(s * 1.22, .0, .05), (s * 1.22, -.36, .05)], .007, metallo("ottone"), morbido=False)
        tornito([(0, 0), (.05, .02), (.065, .10), (.05, .22), (.065, .28), (0, .31)], metallo("ottone", .2, .3, .3), s * 1.22, -.66, .060, "Y", 24)
    sagomato([arcata(.420, .330)], .004, liscio((.02, .012, .01), .8, 0, 0), z, .001, 0, .260)
    sagomato([rett(.300, .030, .006)], .090, sc, z, .006, 0, .135)
    figura_("coffee-cup", 0, .262, z + .060, .300, liscio(col("crema"), .2, .8, .03), d=.030)
    for s in (-1, 1):
        sagomato([rett(.130, .330, .01)], .020, liscio(col("carminio"), .4, .4, .05), z, .005, s * .285, .255)
    zt = pannello(rett(1.90, .600, .06), pittura("crema", .08), .014, z, y=-.260, orlo=metallo("ottone", .2), largo=.020, smusso=.004)
    piatta("Anticaglia", YESTER, 0, -.170, zt, 1.60, .310, pittura("bordeaux", .03), grasso=.008)
    piatta("caffè in ghiaccio · latte di mandorla", JOSEFINO, 0, -.430, zt, 1.74, .100, pittura("bosco", .03), peso=700)


@insegna("copertino_main_tail")
def f():
    """Pub: la coda della balena che torna giù, con il nome sulle pinne e gli schizzi attorno."""
    strada((3.2, 1.6))
    bl = liscio(col("petrolio"), .2, .7, .05)
    m = [(.14, -.50), (.13, -.16), (.30, .04), (.72, .16), (1.16, .34), (1.46, .68), (1.00, .64), (.50, .56), (.18, .48), (0, .34)]
    a = curva(m + [(-x, y) for x, y in m[:-1][::-1]], True, 8)
    z = pannello(verso_su(a), bl, .100, .016, smusso=.040)
    on = [liscio(col("celeste"), .12, .9, .02), liscio(col("azzurro"), .12, .9, .02)]
    for j in range(2):
        t = [(-1.44 + 2.88 * k / 90, -.500 - .11 * j + .046 * abs(math.sin(k * .22 + j))) for k in range(91)]
        sagomato([verso_su(t + [(1.44, -.72), (-1.44, -.72)])], .020, on[j], .100 + .020 * j, .006)
    for s in (-1, 1):
        for x, y, q in ((.34, -.30, .05), (.44, -.14, .035), (.52, -.34, .040), (.27, -.16, .028), (.64, -.22, .028)):
            sagomato([goccia(s * x, y, q * 2.2, q * 1.3, 90)], .030, on[0], .014, .012)
    piatta("MAIN", KNEWAVE, -.660, .375, z, .76, .250, pittura("crema", .03), gradi=-11)
    piatta("TAIL", KNEWAVE, .660, .375, z, .70, .250, pittura("crema", .03), gradi=11)
    piatta("birre alla spina · musica", KNEWAVE, 0, -.650, .1405, 1.90, .120, pittura("notte", .03))


@insegna("copertino_salvatemi")
def f():
    """Abbigliamento: il messaggio nella bottiglia. Dice una parola sola."""
    strada((3.2, 1.3))
    ve = liscio((.16, .42, .30), .05, 1., .02)
    a = verso_su(raccorda([(-1.44, .46), (.52, .46), (.80, .36), (.98, .16), (1.28, .14), (1.28, -.14), (.98, -.16), (.80, -.36), (.52, -.46), (-1.44, -.46), (-1.44, .46)], .07)[:-1])
    z = pannello(a, ve, .070, .012, smusso=.040)
    sagomato([rett(.070, .330, .02)], .086, ve, .012, .024, 1.250, 0)
    sagomato([rett(.180, .240, .02)], .080, granuloso((.66, .44, .24), (.46, .28, .13), 30, .006, .9), .014, .020, 1.380, 0)
    b = [(-1.22, .28), (.56, .30), (.60, .14), (.55, -.04), (.59, -.18), (.54, -.30), (-1.20, -.28), (-1.25, -.10), (-1.19, .06)]
    zt = pannello(verso_su(b), granuloso((.88, .78, .56), (.74, .61, .38), 20, .004, .9), .008, z, smusso=.002)
    for s in (-1, 1):
        sagomato([rett(.050, .600, .024)], .030, granuloso((.84, .72, .48), (.70, .56, .33), 20, .004, .9), z, .012, -1.225 if s < 0 else .575, 0)
    piatta("Salvatemi", CAVEAT, -.330, .070, zt, 1.54, .360, pittura("carminio", .02), peso=700, grasso=.006)
    piatta("moda · accessori", CAVEAT, -.330, -.195, zt, 1.10, .130, pittura("notte", .02), peso=700)
    sagomato([rett(1.90, .030, .014)], .004, liscio((.62, .86, .76), .05, 1., 0), z + .0005, .001, -.440, .385)
    ac = liscio(col("celeste"), .1, .9, .02)
    for x0 in (-1.40, -.36, .68):
        tubo([(x0 + .07 * k, -.560 + .030 * math.sin(k * 1.2), .024) for k in range(12)], .018, ac)


@insegna("copertino_pizzeria_la_ruoda")
def f():
    """Pizzeria: la ruota della fortuna: gli spicchi sono tutti pizza, così si vince sempre."""
    strada((3.2, 1.6))
    cx, cy, q = 0, -.56, 1.26
    cl = ("carminio", "giallo", "bosco", "crema")
    for k in range(12):
        t0, t1 = math.pi * k / 12, math.pi * (k + 1) / 12
        arco = [(cx + q * 1.13 * math.cos(t0 + (t1 - t0) * j / 8), cy + q * math.sin(t0 + (t1 - t0) * j / 8)) for j in range(9)]
        sagomato([verso_su([(cx, cy)] + arco)], .030, pittura(cl[k % 4], .05), .020, .003)
        g = (t0 + t1) / 2
        x, y = cx + q * .93 * math.cos(g), cy + q * .82 * math.sin(g)
        sagomato([ovale(.170, .150, 30)], .010, liscio((.80, .50, .16), .6, .2, .05), .050, .003, x, y)
        sagomato([ovale(.136, .116, 30)], .004, liscio(col("crema"), .4, .4, .03), .060, .001, x, y)
        for dx, dy in ((-.03, .02), (.035, .0), (-.005, -.035)):
            sagomato([cerchio(.017, 14)], .003, pittura("carminio", .02), .064, .001, x + dx, y + dy)
    b = [(1.13 * math.cos(math.pi * j / 60), math.sin(math.pi * j / 60)) for j in range(61)]
    sagomato([verso_su([(x * (q + .05), cy + y * (q + .05)) for x, y in b] + [(x * (q - .02), cy + y * (q - .02)) for x, y in b[::-1]])], .050, metallo("oro", .2, .1, .2), .020, .014)
    for j in range(13):
        t = math.pi * j / 12
        borchia(1.13 * (q + .015) * math.cos(t), cy + (q + .015) * math.sin(t), .068, .026, acceso((1., .80, .42), 1.6))
    sagomato([verso_su([(-.075, .775), (.075, .775), (0, .60)])], .030, liscio(col("blu"), .2, .7, .03), .084, .008)
    z = pannello(verso_su([(.80 * 1.13 * x, cy + .74 * y) for x, y in b]), liscio(col("crema"), .25, .6, .05), .020, .056, orlo=metallo("oro", .2), largo=.018, smusso=.004)
    piatta("Pizzeria", LOBSTER, 0, -.110, z, .80, .190, pittura("bosco", .03))
    piatta("LA RUOTA", ALFA, 0, -.370, z, 1.36, .250, pittura("carminio", .03))
    z = pannello(rett(2.90, .180, .03), liscio(col("bosco"), .3, .5, .05), .070, .016, y=-.660, smusso=.014)
    piatta("cucina salentina", ALFA, 0, -.660, z, 1.50, .120, pittura("crema", .03))


@insegna("copertino_le_foglie")
def f():
    """Braceria: sei foglie d'autunno sullo spiedo, una per lettera, rosse come la brace."""
    strada((3.2, 1.3))
    fe = metallo("alluminio", .15, .2, .2)
    tubo([(-1.46, -.02, .040), (1.30, -.02, .040)], .016, fe, morbido=False)
    sagomato([cerchio(.085, 36), cerchio(.055, 36)[::-1]], .020, fe, .030, .006, 1.380, -.02)
    cl = ("carminio", "arancio", "mattone", "giallo", "bordeaux", "ocra")
    lo = [(0, -.34), (.05, -.22), (.17, -.24), (.14, -.14), (.27, -.08), (.20, 0), (.27, .11), (.16, .12), (.17, .24), (.08, .22), (0, .35)]
    fo = curva(lo + [(-x, y) for x, y in lo[1:-1][::-1]], True, 4)
    for k, t in enumerate("FOGLIE"):
        x, g = -1.160 + .440 * k, (-7, 5, -4, 8, -6, 4)[k]
        z = pannello(spostata(verso_su([(px * 1.0, py) for px, py in fo]), x, -.02, g), liscio(col(cl[k]), .4, .4, .06), .030, .030 + .010 * (k % 2), smusso=.012)
        for s in (-1, 1):
            for v in (-.10, .02, .14):
                sagomato([spostata(verso_su(riga([(0, v - .04), (s * .15, v + .05)], .008)), x, -.02, g)], .001, pittura((.20, .03, .01), 0), z, .0003)
        piatta(t, ALFA, x, -.02, z + .002, .25, .290, pittura("crema" if t not in "L" else "bordeaux", .02), gradi=g)
    scritta("Le", LOBSTER, -1.200, .480, .012, None, .250, liscio(col("bosco"), .3, .5, .05), d=.026, smusso=.004)
    sul_muro("bombette · carne alla brace", LOBSTER, .100, -.500, 2.10, .190, pittura("bosco", .05))


@insegna("copertino_brillo")
def f():
    """Barbiere: lo spruzzatore dell'acqua coricato, che fa la nuvoletta. Brillo, ma solo d'acqua."""
    strada((3.2, 1.35))
    ot = metallo("ottone", .15, .15, .25)
    a = verso_su(raccorda([(-1.44, .46), (-.16, .46), (.10, .22), (.10, -.22), (-.16, -.46), (-1.44, -.46), (-1.44, .46)], .10)[:-1])
    z = pannello(a, liscio(col("petrolio"), .07, 1., .03), .100, .012, smusso=.050)
    sagomato([rett(.110, .480, .02)], .110, ot, .012, .024, .140, 0)
    sagomato([rett(.220, .200, .03)], .090, ot, .014, .020, .290, 0)
    sagomato([rett(.120, .420, .03)], .080, ot, .016, .018, .400, .100)
    tubo([(.34, -.06, .060), (.24, -.30, .060), (.22, -.52, .060)], .026, ot)
    tornito([(0, 0), (.050, .0), (.050, .05), (.028, .07), (0, .07)], ot, .440, .250, .056, "X", 24)
    zt = pannello(rett(1.10, .660, .04), pittura("crema", .06), .008, z, x=-.780, orlo=ot, largo=.014, smusso=.002)
    piatta("barba", LOBSTER, -.780, .130, zt, .74, .210, pittura("petrolio", .03))
    piatta("capelli", LOBSTER, -.780, -.140, zt, .84, .230, pittura("petrolio", .03))
    r = random.Random(12)
    ac = liscio((.62, .84, .92), .05, 1., 0)
    for k in range(70):
        u = r.random() ** .7
        x = .54 + .92 * u
        y = .25 + (r.random() * 2 - 1) * (.04 + .34 * u)
        q = r.uniform(.010, .030)
        tornito([(0, 0), (q, 0), (q * .8, q * .5), (0, q * .8)], ac, min(x, 1.45), max(-.02, min(.60, y)), .010, "Z", 14)
    scritta("Brillo", KAUSHAN, .880, -.240, .030, 1.12, .400, liscio(col("bordeaux"), .2, .7, .04), d=.036, smusso=.006)


@insegna("copertino_principe_led")
def f():
    """Lampadari: la corona del principe, fatta di strisce a led e lampadine."""
    strada((3.2, 1.5), sole=.35, alone=(1., .72, .36))
    sf = [(-1.40, -.60), (-1.46, .30), (-.94, -.02), (-.72, .44), (-.34, .04), (0, .58), (.34, .04), (.72, .44), (.94, -.02), (1.46, .30), (1.40, -.60)]
    a = verso_su(sf)
    z = pannello(a, liscio(col("notte"), .3, .5, .05), .050, .020, smusso=.012)
    b = largo_(a, -.065)
    tubo([(x, y, z + .012) for x, y in b], .016, acceso((1., .62, .22), 3.2), True, morbido=False)
    for x, y in ((-1.43, .355), (-.72, .500), (0, .640), (.72, .500), (1.43, .355)):
        tornito([(0, 0), (.050, .0), (.060, .03), (.045, .07), (0, .085)], acceso((1., .84, .55), 3.), x, y, .030, "Z", 26)
    piatta("PRINCIPE LED", RIGHTEOUS, 0, -.225, z, 2.00, .240, acceso((1., .93, .78), 1.5))
    piatta("lampadari · lampade", RIGHTEOUS, 0, -.430, z, 1.44, .105, acceso((1., .62, .22), 1.3))


costruisci_tutte()
