"""Le insegne di Tricase rifatte, quinta parte (ottantaduesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_paora_riva")
def f():
    """Abbigliamento: il pattino del bagnino, visto dall'alto. Si noleggia a mezz'ora, e si torna dopo due."""
    strada((3.2, 1.6))
    ro, le = liscio(col("carminio"), .2, .8, .05), vero("oak_veneer_01", .6, forza=.4, luce=1.3)
    for x in (-.88, .88):
        sagomato([rett(.120, 1.00, .02)], .080, le, .040, .014, x, .060)
    zf = []
    for y in (.500, -.380):
        a = verso_su(curva([(-1.47, y), (-1.20, y + .150), (-.50, y + .190), (.50, y + .190), (1.20, y + .150), (1.47, y), (1.20, y - .150), (.50, y - .190), (-.50, y - .190), (-1.20, y - .150)], True, 8))
        zf.append(pannello(a, ro, .110, .012, smusso=.045))
    piatta("Paola Riva", LOBSTER, 0, .500, zf[0] + .002, 1.50, .250, pittura("crema", .03))
    piatta("moda donna · uomo", JOSEFINO, 0, -.380, zf[1] + .002, 1.66, .150, pittura("crema", .03), peso=700)
    for s in (-1, 1):
        tubo([(s * .30, .060, .050), (s * 1.10, .060, .080)], .016, le, morbido=False)
        sagomato([ovale(.200, .060, 40)], .030, liscio(col("giallo"), .2, .7, .04), .070, .010, s * 1.26, .060)
    sagomato([rett(.300, .380, .03)], .060, le, .014, .012, 0, .060)
    for s in (-1, 1):
        sagomato([rett(.380, .030, .01)], .012, liscio(tinta("#4fb4d8"), .2, .8, 0), .012, .004, s * .58, -.655)


@insegna("tricase_la_zuccherino_vita")
def f():
    """Caffè: il dondolo del giardino, col tettuccio a righe. La bella vita è quella degli altri, seduti lì."""
    strada((3.2, 1.6))
    fe, cr, ro = metallo("ferro", .3, .1), stoffa("crema", .08, .03), stoffa("carminio", .08, .03)
    for s in (-1, 1):
        tubo([(s * 1.20, .30, .040), (s * 1.42, -.740, .040)], .026, fe, morbido=False)
        tubo([(s * 1.20, .30, .040), (s * 1.02, -.740, .040)], .026, fe, morbido=False)
        for d in (-.02, .0):
            tubo([(s * (1.02 + d), .30, .050), (s * (.96 + d), -.36, .060)], .008, fe, morbido=False)
    n = 14
    for k in range(n):
        x = -1.46 + 2.92 * k / n
        w = 2.92 / n
        sagomato([verso_su([(x, .30), (x + w, .30), (x * .92 + w * .92, .74), (x * .92, .74)])], .110, (ro, cr)[k % 2], .012, .004)
        sagomato([verso_su([(x, .31), (x + w, .31), (x + w, .20)] + [(x + w / 2 + w / 2 * math.cos(math.radians(-15 * j)), .20 + .060 * math.sin(math.radians(-15 * j))) for j in range(1, 12)] + [(x, .20)])], .126, (ro, cr)[k % 2], .012, .004)
    z = pannello(rett(1.96, .480, .10), stoffa("petrolio", .08, .03), .090, .020, y=-.190, smusso=.040)
    piatta("La Bella Vita", LOBSTER, 0, -.170, z + .002, 1.62, .300, pittura("crema", .03))
    z2 = pannello(rett(2.10, .200, .08), stoffa("petrolio", .08, .03), .150, .020, y=-.510, smusso=.050)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, 0, -.510, z2 + .002, 1.70, .115, pittura("giallo", .03), peso=700)


@insegna("tricase_tlicks")
def f():
    """Abbigliamento: i tre bicchieri e la pallina. Sotto quale sta la maglia che volevi?"""
    strada((3.2, 1.5))
    C = ("carminio", "petrolio", "viola")
    for k, t in enumerate(("TR", "IC", "KS")):
        x = -.940 + .940 * k
        y = .060 if k != 1 else .130
        m = liscio(col(C[k]), .12, .9, .03)
        z = pannello(verso_su(raccorda([(x - .420, y - .480), (x + .420, y - .480), (x + .300, y + .480), (x - .300, y + .480), (x - .420, y - .480)], .05)[:-1]), m, .130, .012, smusso=.055)
        for d, w in ((-.455, .900), (.300, .700)):
            sagomato([rett(w, .070, .03)], .160, m, .011, .026, x, y + d)
        piatta(t, ALFA, x, y - .070, z + .002, .54, .330, pittura("crema" if k != 1 else "giallo", .03))
    sagomato([cerchio(.075, 40)], .120, liscio(col("arancio"), .2, .8, .02), .100, .050, .0, -.440)
    z = pannello(rett(2.94, .190, .03), vero("dark_wood", .6, luce=1.5), .120, .012, y=-.600, smusso=.020)
    piatta("moda donna · uomo", JOSEFINO, 0, -.600, z, 1.60, .125, pittura("crema", .03), peso=700)


@insegna("tricase_a_velace")
def f():
    """Pizzeria: il pomodoro lungo, quello vero, coricato col picciolo. Il resto è ketchup."""
    strada((3.2, 1.4))
    ro = liscio(tinta("#c8261c"), .1, .95, .02)
    a = verso_su(curva([(-1.16, .30), (-.70, .54), (.0, .56), (.70, .50), (1.20, .30), (1.44, .04), (1.47, -.02), (1.42, -.10), (1.16, -.32), (.66, -.50), (0, -.54), (-.70, -.52), (-1.14, -.28), (-1.20, .0)], True, 9))
    z = pannello(a, ro, .160, .012, smusso=.075)
    ve = liscio(tinta("#3f8f35"), .4, .5, .03)
    for k, g in enumerate((62, 24, -14, -48, -74)):
        sagomato([goccia(-1.18, .0, .42, .100, g)], .020, ve, z - .012 + .003 * k, .008)
    tubo([(-1.17, .0, z + .016), (-1.34, .04, z), (-1.46, .18, .120)], .034, ve)
    piatta("A' Verace", LOBSTER, .200, .100, z + .002, 1.62, .440, pittura("crema", .02))
    piatta("cucina salentina", JOSEFINO, .200, -.260, z + .002, 1.34, .140, pittura("giallo", .02), peso=700)


@insegna("tricase_dorry")
def f():
    """Borse: il carrello del cinema sulle sue rotaie. Dolly si chiama così, e infatti la borsa buona passa sempre in carrellata."""
    strada((3.2, 1.1))
    fe, go = metallo("alluminio", .22, .1, .3), liscio((.05, .05, .055), .5, .4, .05)
    sagomato([rett(2.94, .040, .01)], .060, fe, .030, .008, 0, -.480)
    for k in range(9):
        sagomato([rett(.110, .060, .01)], .050, vero("rough_wood", .5, luce=.8), .010, .008, -1.32 + .33 * k, -.500)
    for x in (-1.02, -.74, .74, 1.02):
        sagomato([cerchio(.090, 50)], .060, go, .050, .016, x, -.368)
        borchia(x, -.368, .110, .034, fe)
    for s in (-1, 1):
        sagomato([rett(.460, .050, .02)], .030, fe, .096, .008, s * .88, -.300)
    z = pannello(rett(2.50, .440, .05), liscio(col("bordeaux"), .2, .8, .05), .120, .030, x=-.140, y=-.050, smusso=.020)
    tubo([(1.10, -.10, .080), (1.24, .16, .080), (1.30, .42, .080), (1.42, .47, .080)], .020, fe)
    tubo([(1.38, .47, .080), (1.47, .47, .080)], .030, go, morbido=False)
    piatta("DOLLY", LIMELIGHT, -.500, -.045, z + .001, 1.30, .310, pittura("crema", .03), grasso=.004)
    piatta("borse", JOSEFINO, .640, .040, z + .001, .70, .135, pittura("giallo", .03), peso=700)
    piatta("accessori", JOSEFINO, .640, -.140, z + .001, .70, .135, pittura("giallo", .03), peso=700)
    pe = vero("brown_leather", .4, luce=1.2)
    tubo([(-.92, .36, .070), (-.84, .50, .080), (-.56, .50, .080), (-.48, .36, .070)], .018, pe)
    zb = pannello(verso_su(raccorda([(-1.10, .180), (-.30, .180), (-.38, .410), (-1.02, .410), (-1.10, .180)], .04)[:-1]), pe, .090, .034, smusso=.022)
    sagomato([rett(.110, .070, .015)], .012, metallo("oro", .12), zb - .002, .004, -.700, .340)
    for s in (-1, 1):
        sagomato([rett(.040, .200, .01)], .006, liscio(tinta("#5a2f17"), .5, .4, .03), zb - .002, .002, -.700 + s * .220, .296)
    for x, w, h, c in ((.16, .44, .170, "ocra"), (.66, .36, .230, "petrolio")):
        tubo([(x - .09, .18 + h, .070), (x, .26 + h, .080), (x + .09, .18 + h, .070)], .013, pe)
        zc = pannello([(a + x, b + .175 + h / 2) for a, b in rett(w, h, .04)], liscio(col(c), .35, .6, .04), .080, .034, smusso=.020)
        borchia(x, .175 + h * .62, zc - .004, .022, metallo("oro", .12))


@insegna("tricase_ferloigienica_nicolardi_luig")
def f():
    """Ferramenta: lo sciacquone alto con la catenella. Uno strattone solo, deciso, e non ci si volta."""
    strada((3.2, 1.6))
    ce = liscio(col("bianco"), .05, .95, .05)
    sagomato([rett(2.50, .110, .04)], .160, ce, .012, .030, -.200, .660)
    z = pannello(verso_su(raccorda([(-1.40, .62), (1.00, .62), (.90, -.34), (-1.30, -.34), (-1.40, .62)], .10)[:-1]), ce, .130, .012, smusso=.045)
    piatta("FERROIGIENICA", ALFA, -.200, .330, z + .002, 1.84, .200, pittura("blu", .03))
    piatta("Nicorardi", LOBSTER, -.200, .010, z + .002, 1.10, .270, pittura("carminio", .03))
    ot = metallo("ottone", .18, .2, .3)
    tubo([(-.200, -.30, .060), (-.200, -.74, .060)], .070, ot, morbido=False)
    sagomato([rett(.220, .060, .02)], .150, ot, .012, .016, -.200, -.370)
    tubo([(1.00, .560, .090), (1.36, .640, .090)], .024, ot, morbido=False)
    catena((1.34, .610, .090), (1.34, -.260, .090), ot, .050, .008)
    sagomato([verso_su(raccorda([(1.28, -.28), (1.40, -.28), (1.45, -.66), (1.23, -.66), (1.28, -.28)], .05)[:-1])], .080, liscio(col("carminio"), .1, .9, .03), .050, .034)
    sul_muro("ferramenta", JOSEFINO, -.840, -.560, .94, .145, pittura("bordeaux", .05), peso=700)
    sul_muro("casalinghi", JOSEFINO, .480, -.560, .94, .145, pittura("bordeaux", .05), peso=700)


@insegna("tricase_trobical")
def f():
    """Caffè: la collana di fiori che ti mettono all'arrivo. Qui te la danno col macchiato."""
    strada((3.2, 1.6))
    C = ("fucsia", "giallo", "bianco", "arancio", "fucsia", "crema")
    z = pannello(ovale(1.20, .500, 90), liscio(col("petrolio"), .25, .6, .04), .030, .012, smusso=.010)
    n = 26
    for k in range(n):
        t = 2 * math.pi * k / n
        x, y = 1.290 * math.cos(t), .580 * math.sin(t)
        m = liscio(col(C[k % 6]), .5, .4, .02)
        for j in range(5):
            g = 72 * j + 31 * k
            sagomato([ovale(.066, .044, 20)], .016, m, .040 + .010 * (k % 3) + .0012 * j, .006, x + .052 * math.cos(math.radians(g)), y + .052 * math.sin(math.radians(g)), g)
        borchia(x, y, .058 + .010 * (k % 3), .020, liscio(col("giallo" if C[k % 6] != "giallo" else "carminio"), .3, .6, 0))
    piatta("Tropical", PACIFICO, 0, .110, z, 1.56, .400, pittura("giallo", .03))
    piatta("caffè · cornetti", JOSEFINO, 0, -.180, z, 1.20, .125, pittura("crema", .03), peso=700)
    piatta("pasticciotti", JOSEFINO, 0, -.330, z, .84, .115, pittura("crema", .03), peso=700)


@insegna("tricase_l_indimo")
def f():
    """Abbigliamento: il cassetto del comò rimasto un po' aperto. Quello di sopra, che non si apre davanti agli ospiti."""
    strada((3.2, 1.5))
    le = vero("lacquered_cherry_wood", .9, forza=.5, luce=1.3)
    sagomato([rett(2.94, 1.38, .03)], .024, liscio(tinta("#3a1d12"), .6, .3, .05), .010, .008)
    bi, ro = stoffa("bianco", .05, .02), stoffa("rosa", .05, .02)
    for m, x0, n, d in ((ro, -1.10, 7, .050), (bi, -.10, 8, .058)):
        p = [(x0, .30)] + [(x0 + .150 * j + .075 * (1 - math.cos(math.pi * i / 6)), .580 + .030 * math.sin(j * 2.1) + .060 * math.sin(math.pi * i / 6)) for j in range(n) for i in range(6)] + [(x0 + .150 * n, .30)]
        sagomato([verso_su(p)], d, m, .030, .014)
        for j in range(n):
            sagomato([cerchio(.016, 12)], .002, liscio((.25, .1, .08), .8, 0, 0), .030 + d - .0008, .0004, x0 + .075 + .150 * j, .585 + .030 * math.sin(j * 2.1))
    z = pannello(rett(2.80, .980, .03), le, .120, .034, y=-.140, smusso=.018)
    sagomato([rett(2.60, .800, .02), rett(2.54, .740, .01)[::-1]], .010, le, z - .002, .004, 0, -.140)
    piatta("L'Intimo", PLAYBALL, 0, -.020, z, 1.50, .420, pittura("crema", .03), grasso=.012)
    piatta("moda donna · uomo", JOSEFINO, 0, -.370, z, 1.44, .130, pittura("giallo", .03), peso=700)
    for s in (-1, 1):
        tornito([(0, 0), (.040, 0), (.034, .03), (.070, .06), (.060, .09), (0, .10)], metallo("ottone", .13), s * 1.060, -.140, z, "Z", 30)


@insegna("tricase_wawsdore")
def f():
    """Regali: un punto esclamativo lungo tre metri. La meraviglia è compresa nel prezzo."""
    strada((3.2, 1.3))
    ro = liscio(col("carminio"), .1, .95, .03)
    a = verso_su(raccorda([(-1.46, -.56), (-1.46, .56), (.62, .34), (.62, -.34), (-1.46, -.56)], .12)[:-1])
    z = pannello(a, ro, .110, .012, smusso=.035)
    piatta("WOW", BANGERS, -.880, .0, z + .002, .94, .560, pittura("giallo", .02))
    piatta("STORE", BANGERS, .060, .0, z + .002, .84, .330, pittura("crema", .02))
    z = pannello([(x + 1.110, y) for x, y in cerchio(.360, 80)], liscio(col("giallo"), .1, .95, .03), .110, .012, smusso=.035)
    piatta("idee", FREDOKA, 1.110, .090, z + .002, .44, .160, pittura("carminio", .02))
    piatta("regalo", FREDOKA, 1.110, -.110, z + .002, .54, .160, pittura("carminio", .02))


@insegna("tricase_ligiuy")
def f():
    """Abbigliamento: il campionario delle stoffe, tagliato a zigzag. Il sarto consiglia sempre quella più cara."""
    strada((3.2, 1.5))
    C = ("bordeaux", "crema", "petrolio", "giallo", "viola", "salvia")
    sagomato([rett(2.94, .200, .03)], .100, vero("dark_wood", .6, luce=1.5), .012, .016, 0, .610)
    for k, t in enumerate("LIGIUY"):
        x = -1.210 + .484 * k
        w, y0, y1, n = .490, -.470 - .050 * (k % 2), .560, 10
        p = [(x - w / 2, y1)]
        for j in range(20):
            p.append((x - w / 2 + (.022 if j % 2 == 0 else 0), y1 - (y1 - y0) * (j + 1) / 21))
        for j in range(n + 1):
            p.append((x - w / 2 + w * j / n, y0 - (.030 if j % 2 else 0)))
        for j in range(20):
            p.append((x + w / 2 - (.022 if j % 2 == 0 else 0), y0 + (y1 - y0) * (j + 1) / 21))
        p.append((x + w / 2, y1))
        z = pannello(verso_su(p), stoffa(C[k], .05, .03), .014, .020 + .010 * (k % 2), smusso=.003)
        if k in (0, 3, 4):
            for j in (0, 3.8):
                sagomato([rett(.008, .960, .002)], .0008, pittura("crema" if k != 3 else "bordeaux", .1), z, .0002, x - .19 + .10 * j, .040)
        piatta(t, ABRIL, x, .100, z + .001, .36, .420, pittura("bordeaux" if C[k] in ("crema", "giallo", "salvia") else "crema", .02))
    sul_muro("moda donna · uomo", JOSEFINO, 0, -.640, 1.90, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_fraterri_pispero")
def f():
    """Macelleria: l'arrosto legato con lo spago, e il rosmarino infilato. Il nodo lo sa fare solo il fratello grande."""
    strada((3.2, 1.5))
    ca = granuloso((.62, .20, .15), (.44, .10, .08), 14, .012, .5)
    a = verso_su([(1.40 * math.copysign(abs(math.cos(t)) ** .55, math.cos(t)), .58 * math.copysign(abs(math.sin(t)) ** .62, math.sin(t))) for t in [2 * math.pi * k / 120 for k in range(120)]])
    z = pannello(a, ca, .170, .012, smusso=.075)
    for x, y, w, h, s in ((-1.00, .30, .34, .050, 1), (.90, -.34, .40, .055, 2), (.20, .40, .44, .045, 3), (-.50, -.43, .36, .045, 4)):
        sagomato([ovale(w / 2, h / 2, 30)], .004, liscio(tinta("#efc9b4"), .5, .4, .02), z - .002, .001, x, y, 8 * s - 20)
    sp = corda_((.94, .88, .72))
    for k in range(6):
        x = -1.14 + .456 * k
        h = .58 * (1 - (abs(x) / 1.40) ** 3.6) ** .34
        tubo([(x, h + .010, .050), (x + .010, h - .08, z + .004), (x + .020, 0, z + .012), (x + .010, -h + .08, z + .004), (x, -h - .010, .050)], .015, sp)
    ro = [liscio(tinta(c), .5, .3, .03) for c in ("#3c6b3a", "#588a4a")]
    for s, (x0, y0, x1, y1) in enumerate(((-1.10, .46, -.20, .64), (.40, -.62, 1.24, -.44))):
        tubo([(x0, y0, z), (x1, y1, z)], .010, ro[0], morbido=False)
        for k in range(22):
            q = k / 21
            g = math.degrees(math.atan2(y1 - y0, x1 - x0)) + (40 if k % 2 else -40)
            sagomato([goccia(x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, .100, .022, g)], .008, ro[k % 2], z + .002, .002)
    zt = pannello(rett(2.00, .620, .03), liscio(col("crema"), .7, .2, .04), .008, z + .022, smusso=.002)
    piatta("FRATELLI", OSWALD, 0, .190, zt, 1.00, .150, pittura("bosco", .03), peso=700)
    piatta("PISPELO", ALFA, 0, -.030, zt, 1.70, .240, pittura("bordeaux", .03))
    piatta("carne · fornello", JOSEFINO, 0, -.230, zt, 1.20, .110, pittura("bosco", .03), peso=700)


@insegna("tricase_non_solo_carze")
def f():
    """Abbigliamento: la calza della Befana, piena. Dentro non solo calze: pure il carbone, per chi sa lui."""
    strada((3.2, 1.6))
    st = stoffa("carminio", .07, .04)
    a = verso_su(curva([(-1.10, .60), (-1.12, -.30), (-1.06, -.62), (-.70, -.72), (.20, -.72), (1.10, -.70), (1.44, -.52), (1.46, -.20), (1.16, .02), (.40, .10), (.06, .20), (-.02, .60)], True, 9))
    z = pannello(a, st, .110, .012, smusso=.045)
    for x, y, c, g, w, h in ((-.92, .650, "giallo", 12, .24, .20), (-.66, .660, "azzurro", -10, .22, .18), (-.36, .650, "viola", 16, .24, .20)):
        sagomato([rett(w, h, .03)], .070, liscio(col(c), .2, .8, .03), .020, .016, x, y, g)
    for x, y, q in ((-.10, .655, .070), (-.52, .680, .050)):
        sagomato([poligono(7, q, 12)], .080, liscio((.05, .048, .05), .6, .5, 0), .024, .024, x, y)
    sagomato([rett(1.20, .190, .07)], .140, stoffa("bianco", .04, .02), .011, .050, -.560, .560)
    for x, y, w, h, g, c in ((1.20, -.34, .26, .24, 14, "verde"), (-.98, -.50, .22, .22, -8, "giallo")):
        pannello(spostata(rett(w, h, .01), x, y, g), stoffa(c, .05, .03), .006, z, smusso=.002)
    tubo([(-1.10, .62, .080), (-1.24, .68, .070), (-1.20, .74, .070), (-1.08, .68, .080)], .016, corda_((.95, .9, .8)))
    piatta("NON SOLO", LILITA, -.520, .260, z + .002, .90, .190, pittura("crema", .03))
    piatta("CALZE", LILITA, -.300, -.060, z + .002, 1.24, .330, pittura("giallo", .03))
    piatta("moda donna · uomo", JOSEFINO, .130, -.430, z + .002, 1.50, .140, pittura("crema", .03), peso=700)


@insegna("tricase_machia_gioierri")
def f():
    """Gioielleria: una macchia d'oro colato, con gli schizzi. È l'unica macchia che nessuno vuole smacchiare."""
    strada((3.2, 1.5))
    oro = metallo("oro", .1, .05, .08)
    r = random.Random(14)
    p = []
    for k in range(22):
        t = 2 * math.pi * k / 22
        q = 1 + (.17 if k % 2 else -.05) * r.uniform(.5, 1.)
        p.append((1.16 * q * math.cos(t), .54 * q * math.sin(t)))
    a = verso_su(curva(p, True, 7))
    z = pannello(a, oro, .080, .012, smusso=.034)
    for k in range(20):
        t = r.uniform(0, 2 * math.pi)
        q = r.uniform(1.10, 1.24)
        x, y = 1.18 * q * math.cos(t), .56 * q * math.sin(t)
        if abs(x) < 1.44 and abs(y) < .69:
            b = r.uniform(.014, .034)
            sagomato([ovale(b * 1.3, b, 20)], .034, oro, .012, b * .45, x, y, math.degrees(t))
    zt = pannello(ovale(1.02, .440, 90), liscio(col("notte"), .1, .9, .03), .006, z - .002, smusso=.002)
    piatta("MACCHIA", CINZEL, 0, .155, zt, 1.50, .250, pittura("crema", .02), peso=900)
    piatta("gioielli", PLAYBALL, 0, -.095, zt, .80, .200, pittura("giallo", .02), grasso=.006)
    piatta("oro · argento", JOSEFINO, 0, -.275, zt, .90, .105, pittura("crema", .02), peso=700)
    di = liscio((.75, .92, 1.), .02, 1., 0)
    for x, y, q in ((-1.08, .30, .052), (1.12, -.24, .060)):
        sagomato([poligono(8, q, 22)], .050, di, z - .006, .022, x, y)


@insegna("tricase_djampe")
def f():
    """Rosticceria: il tamburo africano, coricato coi suoi tiranti. Quando il fritto è pronto, si suona."""
    strada((3.2, 1.5))
    le = vero("smoked_walnut_veneer", .7, forza=.5, luce=1.1)
    su = [(-1.30, .66), (-.96, .60), (-.54, .44), (-.16, .30), (.10, .27), (.50, .32), (1.00, .46), (1.40, .54)]
    c = curva(su, False, 8)
    a = verso_su(c + [(x, -y) for x, y in c[::-1]])
    z = pannello(a, le, .140, .012, smusso=.055)
    sagomato([rett(.160, 1.400, .06)], .170, liscio(tinta("#efe0c0"), .7, .2, .05), .010, .040, -1.370, 0)
    fe = metallo("ferro", .3, .1)
    for x, h in ((-1.24, 1.380), (-.52, .900)):
        sagomato([rett(.034, h, .014)], .170, fe, .010, .014, x, 0)
    sp = corda_((.94, .88, .72))
    for k in range(9):
        y0 = -.60 + .150 * k
        y1 = y0 * .62
        tubo([(-1.24, y0, z + .012), (-.52, y1 + (.046 if k < 8 else 0), z + .008)], .011, sp, morbido=False)
        if k < 8:
            tubo([(-.52, y1 + .046, z + .008), (-1.24, y0 + .150, z + .012)], .011, sp, morbido=False)
    zt = pannello(verso_su([(-.40, .330), (-.16, .245), (.10, .225), (.50, .270), (1.00, .400), (1.26, .450), (1.26, -.450), (1.00, -.400), (.50, -.270), (.10, -.225), (-.16, -.245), (-.40, -.330)]), liscio(col("carminio"), .5, .4, .04), .008, z, smusso=.002)
    piatta("DJEMBÉ", SHRIK, .440, .060, zt, 1.40, .270, pittura("giallo", .03))
    piatta("pizze · rustici", JOSEFINO, .480, -.150, zt, 1.00, .110, pittura("crema", .03), peso=700)
    sul_muro("panzerotti", JOSEFINO, .480, -.630, 1.00, .160, pittura("bordeaux", .05), peso=700)


@insegna("tricase_sogmo")
def f():
    """Regali: il letto col piumone e quattro piedi che escono. La sveglia è nel cassetto."""
    strada((3.2, 1.1))
    le = vero("oak_veneer_01", .6, forza=.4, luce=1.2)
    sagomato([rett(.110, 1.02, .04)], .130, le, .012, .020, -1.415, 0)
    sagomato([rett(.100, .700, .04)], .110, le, .012, .020, 1.415, -.160)
    for y in (.200, -.240):
        sagomato([rett(.420, .380, .12)], .110, stoffa("bianco", .06, .02), .012, .050, -1.120, y)
    pe = liscio(tinta("#d9a07c"), .6, .3, .02)
    for k, y in enumerate((.290, .110, -.150, -.330)):
        sagomato([ovale(.110, .058, 30)], .060, pe, .040, .024, 1.190, y)
        for j in range(5):
            borchia(1.285 + .010 * (2 - abs(j - 1.4)), y - .044 + .022 * j, .062, .014 if (j if k % 2 else 4 - j) else .020, pe)
    pi = stoffa("notte", .08, .03)
    z = pannello(verso_su(curva([(-.90, .46), (-.20, .49), (.60, .47), (1.12, .46), (1.14, 0), (1.12, -.47), (.50, -.49), (-.30, -.47), (-.90, -.49), (-.92, 0)], True, 8)), pi, .120, .014, smusso=.050)
    sagomato([rett(.200, .960, .05)], .140, stoffa("crema", .06, .02), .012, .050, -.840, -.010)
    figura_("falling-star", .930, .260, z, .260, pittura("giallo", .03))
    piatta("Sogno", LOBSTER, .100, .080, z + .002, 1.20, .390, pittura("crema", .03))
    piatta("idee regalo", JOSEFINO, .160, -.300, z + .002, 1.10, .140, pittura("giallo", .03), peso=700)


@insegna("tricase_le_idee_di_alchimede")
def f():
    """Giocattoli: l'altalena: da una parte il mondo, dall'altra un orsetto. Datemi un punto d'appoggio, e ho vinto io."""
    strada((3.2, 1.6))
    t = math.radians(7)
    q = lambda x, y: (x * math.cos(t) - y * math.sin(t), -.300 + x * math.sin(t) + y * math.cos(t))
    z = pannello(verso_su([q(-1.44, -.100), q(1.44, -.100), q(1.44, .100), q(-1.44, .100)]), liscio(col("carminio"), .2, .8, .05), .070, .050, smusso=.014)
    piatta("giochi · giocattoli", JOSEFINO, *q(0, 0), z, 1.80, .135, pittura("crema", .03), gradi=7, peso=700)
    sagomato([verso_su(raccorda([(-.24, -.74), (.24, -.74), (0, -.36), (-.24, -.74)], .04)[:-1])], .110, liscio(col("giallo"), .2, .8, .04), .012, .020)
    ac, te = liscio(tinta("#2c7fa8"), .1, .9, .02), liscio(tinta("#4f9a48"), .3, .7, .03)
    gx, gy = q(-1.12, .380)
    zg = pannello([(x + gx, y + gy) for x, y in cerchio(.280, 70)], ac, .120, .030, smusso=.055)
    for b in ([(-.20, .05), (-.10, .18), (.04, .17), (.02, .04), (-.08, -.04)], [(-.04, -.06), (.07, -.05), (.05, -.20), (-.03, -.16)], [(.10, .12), (.20, .08), (.18, -.06), (.11, -.01)]):
        sagomato([verso_su(curva([(gx + x, gy + y) for x, y in b], True, 7))], .008, te, zg - .002, .002)
    or_, ch = liscio(tinta("#a8703c"), .9, .1, .04), liscio(tinta("#e0b884"), .9, .1, .04)
    bx, by = q(1.20, .270)
    for dx in (-.085, .085):
        sagomato([cerchio(.060, 30)], .070, or_, .050, .022, bx + dx, by + .250)
        sagomato([ovale(.070, .050, 30)], .100, or_, .050, .022, bx + dx * 1.4, by - .120)
    sagomato([ovale(.150, .160, 40)], .090, or_, .045, .036, bx, by - .020)
    sagomato([ovale(.090, .100, 40)], .096, ch, .046, .030, bx, by - .030)
    sagomato([cerchio(.120, 40)], .110, or_, .050, .044, bx, by + .190)
    sagomato([ovale(.052, .040, 30)], .116, ch, .052, .016, bx, by + .165)
    borchia(bx, by + .180, .168, .014, liscio((.05, .04, .04), .3, .6, 0))
    for dx in (-.045, .045):
        borchia(bx + dx, by + .225, .158, .011, liscio((.05, .04, .04), .2, .8, 0))
    scritta("LE IDEE DI", LILITA, .020, .620, .012, 1.10, .190, liscio(col("petrolio"), .2, .7, .04), d=.034, smusso=.005)
    scritta("ARCHIMEDE", LILITA, .020, .300, .012, 1.60, .270, liscio(col("blu"), .2, .7, .04), d=.034, smusso=.005)


@insegna("tricase_just_outret")
def f():
    """Abbigliamento: la pistola dei prezzi, che spara solo ribassi. L'ultimo clic l'ha sentito tutta la via."""
    strada((3.2, 1.6))
    bl, ne = liscio(col("blu"), .2, .8, .05), liscio((.06, .06, .065), .4, .5, .05)
    z = pannello(verso_su(raccorda([(-1.44, .66), (.62, .66), (.98, .44), (.98, .14), (.50, .06), (-.62, .06), (-.90, -.70), (-1.34, -.70), (-1.20, .0), (-1.44, .20), (-1.44, .66)], .08)[:-1]), bl, .130, .012, smusso=.040)
    tubo([(-.50, .06, .070), (-.44, -.16, .070), (-.62, -.34, .070)], .034, ne)
    sagomato([rett(.420, .120, .03)], .150, ne, .010, .020, .820, .120)
    sagomato([cerchio(.170, 60)], .150, ne, .012, .030, -1.120, .430)
    sagomato([cerchio(.120, 60)], .012, liscio(col("bianco"), .5, .4, .03), .158, .003, -1.120, .430)
    piatta("JUST", BUNGEE, -.160, .380, z + .002, 1.10, .290, pittura("crema", .03))
    for k, (x, y, g, t, c, tc) in enumerate(((.560, -.240, 3, "OUTLET", "giallo", "carminio"), (.420, -.560, -4, "moda donna · uomo", "bianco", "notte"))):
        w = (1.60, 1.90)[k]
        h = (.360, .230)[k]
        zt = pannello(spostata(rett(w, h, .03), x, y, g), liscio(col(c), .5, .4, .03), .012, .012 + .014 * (1 - k), smusso=.003)
        piatta(t, BUNGEE if k == 0 else JOSEFINO, x, y, zt, w - .22, (.250, .130)[k], pittura(tc, .03), gradi=g, peso=700 if k else None)
    sagomato([spostata(rett(.300, .170, .02), 1.22, .100, -28)], .010, liscio(col("giallo"), .5, .4, .03), .060, .002)


@insegna("tricase_molciano")
def f():
    """Ottica: l'astuccio degli occhiali, aperto come una cozza. Gli occhiali, naturalmente, non ci sono."""
    strada((3.2, 1.6))
    cu, ve = vero("brown_leather", .7, tinge=(.55, .20, .10), forza=.5, luce=1.4), stoffa("bordeaux", .05, .03)
    def guscio(y0, s):
        p = [(-1.40, y0), (-1.34, y0 + s * .40), (-1.00, y0 + s * .62), (1.00, y0 + s * .62), (1.34, y0 + s * .40), (1.40, y0)]
        return verso_su(raccorda(p + [p[0]], .16)[:-1])
    a, b = guscio(.060, 1), guscio(-.060, -1)
    z = pannello(a, cu, .060, .012, smusso=.026)
    z1 = pannello(largo_(a, -.075), ve, .006, z - .002, smusso=.002)
    z2 = pannello(b, cu, .120, .012, smusso=.045)
    z3 = pannello(largo_(b, -.075), ve, .006, z2 - .002, smusso=.002)
    for x in (-.90, .90):
        sagomato([rett(.300, .100, .02)], .100, metallo("ottone", .15), .020, .012, x, 0)
    piatta("Molciano", YESEVA, 0, .360, z1, 1.80, .310, pittura("crema", .03))
    sagomato([rotta(1.90, .300, .012, .07, 2)], .010, liscio(tinta("#bcd8e4"), .8, .2, .03), z3, .003, -.100, -.370, -2)
    piatta("occhiali · lenti", JOSEFINO, -.100, -.370, z3 + .010, 1.50, .140, pittura("notte", .03), gradi=-2, peso=700)


@insegna("tricase_grida_cafe")
def f():
    """Bar: la tromba da stadio, quella col gas. Chi urla 'un caffè' più forte viene servito per ultimo."""
    strada((3.2, 1.5))
    ro, bl = liscio(col("carminio"), .1, .95, .03), liscio(col("blu"), .15, .9, .04)
    su = curva([(-.76, .10), (-.30, .12), (.30, .18), (.80, .32), (1.16, .52), (1.40, .68)], False, 8)
    z = pannello(verso_su(su + [(x, .10 - (y - .10) * .92) for x, y in su[::-1]]), ro, .130, .012, smusso=.030)
    sagomato([rett(.100, 1.200, .04)], .160, ro, .012, .034, 1.420, .100)
    sagomato([verso_su(raccorda([(-1.40, -.70), (-.76, -.70), (-.76, .02), (-.90, .16), (-1.26, .16), (-1.40, .02), (-1.40, -.70)], .07)[:-1])], .130, bl, .014, .050)
    sagomato([rett(.420, .130, .04)], .140, liscio(col("bianco"), .2, .8, .03), .012, .030, -1.080, .210)
    sagomato([rett(.480, .190, .06)], .150, ro, .010, .040, -.960, .330)
    tubo([(-.78, .22, .080), (-.66, .12, .080)], .050, ro, morbido=False)
    piatta("bar", LILITA, -1.080, -.300, .1445, .44, .220, pittura("giallo", .03))
    sul_muro("caffè · aperitivi", JOSEFINO, .050, .560, 1.30, .160, pittura("bordeaux", .05), peso=700)
    zt = pannello(rett(1.90, .400, .04), liscio(col("giallo"), .2, .8, .03), .040, .020, x=.340, y=-.400, smusso=.010)
    piatta("Grida Cafè", KNEWAVE, .300, -.400, zt, 1.60, .290, pittura("carminio", .03))


@insegna("tricase_sat_sysdem")
def f():
    """Elettronica: l'antenna del tetto, quella con le stecche. Ancora un po' a destra. Lì. No, prima si vedeva."""
    strada((3.2, 1.1))
    al = metallo("alluminio", .15, .2, .2)
    tubo([(-1.46, .360, .060), (1.46, .360, .060)], .022, al, morbido=False)
    for k in range(13):
        x = -1.36 + .226 * k
        h = .150 - .0060 * k
        tubo([(x, .360 - h, .070), (x, .360 + h, .070)], .011, al, morbido=False)
        sagomato([rett(.046, .050, .01)], .034, liscio(col("carminio"), .3, .6, .03), .056, .008, x, .360)
    for x in (-1.10, 1.10):
        tubo([(x, .36, .050), (x, .10, .050)], .016, al, morbido=False)
    z = pannello(rett(2.90, .640, .05), liscio(col("viola"), .2, .8, .04), .050, .012, y=-.200, smusso=.014)
    piatta("SAT SYSTEM", AUDIO, 0, -.110, z, 2.40, .250, pittura("crema", .03), grasso=.008)
    piatta("elettronica · casa", JOSEFINO, 0, -.395, z, 1.70, .145, pittura("giallo", .03), peso=700)


costruisci_tutte()
