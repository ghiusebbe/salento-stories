"""Le insegne di Castro, seconda parte (ventottesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("castro_lu_piccinnu")
def f():
    """Rosticceria: la spilla da balia, di quelle grosse, con la testa di plastica azzurra."""
    strada((3.2, 1.3))
    acc = metallo("cromo", .14, .1, .1)
    tubo([(-1.06, .420, .040), (.90, .420, .040)], .026, acc, morbido=False)
    tubo([(.90, .420, .040)] + [(1.10 + .30 * math.cos(math.radians(g)), .120 + .300 * math.sin(math.radians(g)), .040) for g in range(90, -91, -15)] + [(-1.06, -.180, .040)], .026, acc, morbido=False)
    t = gi(curva([(-1.00, .530), (-.90, .120), (-1.00, -.290), (-1.26, -.260), (-1.42, .120), (-1.26, .500)]))
    pannello(t, plastica("celeste", .14, 1.), .100, .010, smusso=.044)
    for d, q in ((0, .060),):
        pannello(fusa(spostata(poligono(24, q), -.046, .024), spostata(poligono(24, q), .046, .024), [(0, -.110), (.098, -.004), (-.098, -.004)], tondo=.004), pittura("panna", .04), .004, .109, x=-1.170, y=.120, smusso=.001)
    z = pannello(rett(1.86, .840, .10), stoffa("panna"), .020, .050, x=.060, y=.080, smusso=.006)
    O.cuciti(spostata(rett(1.76, .740, .07), .060, .080), plastica("carminio", .6, 0), z, .044, .0034)
    piatta("Lu Piccinnu", LILITA, .060, .170, z + .001, 1.50, .250, pittura("blu", .03, lucido=0))
    piatta("pucce · rustici", LILITA, .060, -.110, z + .001, 1.06, .130, pittura("carminio", .02, lucido=0))


@insegna("castro_irios_cafe")
def f():
    """Caffè: l'occhio che si apre dopo il primo sorso, e l'iride è la tazzina."""
    strada((3.2, 1.35))
    a = [(-1.43, 0)] + [(x, -.600 * (1 - (x / 1.43) ** 2) ** .9) for x in [-1.36 + .068 * k for k in range(41)]] + [(1.43, 0)] + [(x, .600 * (1 - (x / 1.43) ** 2) ** .9) for x in [1.36 - .068 * k for k in range(41)]]
    pannello(a, pittura("notte", .10, lucido=.4), .034, .010, smusso=.008)
    z = pannello(largo_(a, -.050), pittura("panna", .08, lucido=.5), .012, .040, smusso=.003)
    pannello(poligono(70, .440), liscio((.90, .89, .85), .08, 1., .03), .030, z - .002, smusso=.012)
    zc = pannello(poligono(70, .390), granuloso((.46, .24, .09), (.34, .16, .05), 9, .0005, .3), .006, z + .024, smusso=.001)
    for k in range(40):
        g = 9 * k
        sagomato([spostata([(.215, -.005), (.350 - .03 * (k % 3), 0), (.215, .005)], 0, 0, g)], .0006, pittura("ocra", 0), zc, .0001)
    sagomato([poligono(50, .190)], .0016, liscio((.035, .016, .008), .05, 1., 0), zc + .0002, .0003)
    sagomato([ovale(.050, .036, 24)], .0006, pittura("bianco", 0), zc + .0018, .0001, -.080, .090)
    piatta("Irios", YESEVA, -.800, .020, z, .56, .200, pittura("petrolio", .04))
    piatta("Cafè", YESEVA, .790, .020, z, .54, .200, pittura("petrolio", .04))
    sul_muro("caffè · cornetti", YESEVA, -1.000, -.560, .84, .105, pittura("bordeaux", .03))
    sul_muro("pasticciotti", YESEVA, 1.060, -.560, .68, .105, pittura("bordeaux", .03))


@insegna("castro_lido_la_solgente")
def f():
    """Caffè: la spiaggia vista dall'alto, gli ombrelloni in fila e il mare col nome."""
    strada((3.2, 1.1))
    a = rett(2.88, 1.00, .04)
    z = pannello(a, granuloso((.88, .74, .48), (.80, .64, .38), 50, .002, .9), .030, .010, smusso=.008)
    for k, (c, d) in enumerate((("panna", .0), ("acqua", .022), ("azzurro", .060))):
        ritaglia([[(-1.5, 1), (-1.5, -.100 + d)] + [(-1.5 + .05 * j, -.100 + d + .030 * math.sin(.30 * j + .6 * k)) for j in range(61)] + [(1.5, 1)]], a, pittura(c, .05, lucido=.6), z + .0010 * k, .0010, -.006)
    cc = ("carminio", "ocra", "blu", "bosco")
    for k in range(9):
        x = -1.240 + .310 * k
        for s in range(8):
            sagomato([[(0, 0), (.115 * math.cos(math.radians(45 * s)), .115 * math.sin(math.radians(45 * s))), (.115 * math.cos(math.radians(45 * s + 45)), .115 * math.sin(math.radians(45 * s + 45)))]], .012, pittura("panna" if s % 2 else cc[k % 4], .05, lucido=.1), z + .020, .001, x, -.330, 8 * k)
        sagomato([poligono(10, .012)], .010, pittura("panna", 0), z + .030, .002, x, -.330)
    piatta("Lido La Sorgente", LOBSTER, 0, .250, z + .0035, 2.14, .260, pittura("panna", .05))
    piatta("caffè · cornetti · pasticciotti", LOBSTER, 0, .025, z + .0035, 1.44, .100, pittura("notte", .02))


@insegna("castro_la_grotta_del_marchese")
def f():
    """Ristorante: la bocca della grotta con le stalattiti, e sopra la corona del marchese."""
    strada((3.2, 1.55))
    e = gi(curva([(-1.43, -.620), (-1.40, -.100), (-1.10, .300), (-.60, .460), (0, .500), (.60, .460), (1.10, .300), (1.40, -.100), (1.43, -.620), (.70, -.660), (0, -.650), (-.70, -.660)]))
    pannello(e, vero("sandstone_cracks", 1.2, tinge=(.68, .55, .38), forza=.8, luce=1.3), .070, .010, smusso=.030)
    su = [(1.20, -.120), (1.08, .100), (1.00, -.060), (.93, .180), (.80, .020), (.72, .250), (.54, .300), (.47, .130), (.40, .320), (0, .340), (-.30, .330), (-.38, .110), (-.47, .310), (-.66, .270), (-.74, -.010), (-.84, .210), (-.98, .140), (-1.06, -.080), (-1.14, .030), (-1.20, -.120)]
    b = [(-1.24, -.540), (1.24, -.540)] + su
    z = pannello(gi(b), pittura((.035, .030, .045), .10, lucido=.1), .003, .0805, smusso=.0006)
    piatta("La Grotta", YESEVA, 0, .010, z, 1.10, .200, pittura("giallo", .05))
    piatta("del Marchese", YESEVA, 0, -.210, z, 1.56, .200, pittura("giallo", .05))
    piatta("cucina salentina", YESEVA, 0, -.425, z, 1.10, .105, pittura("panna", .02))
    oro_ = metallo("oro", .2, .1, .15)
    c = [(-.260, .450), (.260, .450), (.330, .660), (.190, .570), (.110, .700), (0, .580), (-.110, .700), (-.190, .570), (-.330, .660)]
    pannello(gi(c), oro_, .030, .084, smusso=.008)
    for x, y, t in ((-.33, .675, "panna"), (.33, .675, "panna"), (-.11, .715, "carminio"), (.11, .715, "carminio")):
        pannello(poligono(20, .026), liscio(col(t), .1, 1., 0), .030, .088, x=x, y=y, smusso=.012)


@insegna("castro_le_curlenti")
def f():
    """Rosticceria: le correnti della carta nautica, a frecce, che portano tutte al nome."""
    strada((3.2, 1.4))
    a = rett(2.86, 1.20, .02)
    z = pannello(a, pittura("celeste", .10, lucido=.3), .026, .010, smusso=.005)
    for k in range(5):
        y0, c = .470 - .235 * k, ("blu", "petrolio", "azzurro", "petrolio", "blu")[k]
        for x0 in (-1.36, .30) if k in (0, 4) else (-1.36,):
            l = 1.30 if k in (0, 4) else .30
            if x0 > 0: l = .92
            p = [(x0 + l * j / 16, y0 + .035 * math.sin(6.5 * (x0 + l * j / 16) + k)) for j in range(17)]
            t = [riga(p, .050), [(p[-1][0] - .02, p[-1][1] - .075), (p[-1][0] + .130, p[-1][1] + .01), (p[-1][0] - .02, p[-1][1] + .075)]]
            ritaglia([gi(q) for q in t][:1], a, pittura(c, .04, lucido=.4), z, .0014, -.01)
            ritaglia([gi(t[1])], a, pittura(c, .04, lucido=.4), z + .0002, .0014, -.01)
    zt = pannello(rett(2.00, .620, .30), pittura("notte", .12, lucido=.5), .020, z, x=.240, filo=pittura("panna", .04), dentro=.026, spesso=.011, smusso=.005)
    piatta("Le Currenti", SHRIK, .240, .070, zt, 1.60, .250, pittura("panna", .05))
    piatta("pizze · rustici · panzerotti", SHRIK, .240, -.180, zt, 1.48, .098, pittura("giallo", .02))


@insegna("castro_bonta_in_contea")
def f():
    """Bar: il castello della contea, coi merli, due torri e le bandierine."""
    strada((3.2, 1.55))
    pie = vero("sandstone_cracks", .9, tinge=(.80, .68, .48), forza=.6, luce=1.3)
    def merli(x0, x1, y0, y1, n):
        w = (x1 - x0) / (2 * n - 1)
        p = [(x0, y0), (x1, y0)]
        for k in range(2 * n - 1):
            xa, xb = x1 - w * k, x1 - w * (k + 1)
            yy = y1 if k % 2 == 0 else y1 - .090
            p += [(xa, yy), (xb, yy)]
        return p
    z = pannello(merli(-1.00, 1.00, -.700, .360, 8), pie, .050, .010, smusso=.008)
    for s in (-1, 1):
        x = s * 1.170
        pannello(merli(x - .260, x + .260, -.700, .480, 3), pie, .084, .012, smusso=.012)
        sagomato([spostata(arcata(.090, .220, .045), x, .120)], .002, pittura("nero", .05), .0955, .0004)
        tubo([(x, .46, .040), (x, .740, .040)], .008, pittura("nero", .05), morbido=False)
        sagomato([gi([(x, .735), (x - s * .230, .670), (x, .600)])], .008, pittura("carminio", .05), .036, .002)
    zt = pannello(rett(1.76, .720, .03), pittura("bordeaux", .14, lucido=.2), .012, z, y=-.200, smusso=.003, filo=pittura("ocra", .04), dentro=.026, spesso=.011)
    piatta("Bontà", BERK, 0, -.030, zt, None, .230, pittura("crema", .05), grasso=.002)
    piatta("in Contea", BERK, 0, -.245, zt, None, .200, pittura("crema", .05), grasso=.002)
    piatta("caffè · aperitivi", BERK, 0, -.450, zt, 1.10, .105, pittura("ocra", .02))


@insegna("castro_pedit_bazar")
def f():
    """Regali: il tappeto del bazar, con le frange, appeso per il lungo."""
    strada((3.2, 1.45))
    r = random.Random(6)
    fr = liscio((.84, .76, .58), .8, .1, 0)
    for s in (-1, 1):
        for k in range(38):
            y = -.560 + .0303 * k
            tubo([(s * 1.28, y, .020), (s * 1.36, y + r.uniform(-.01, .01), .018), (s * 1.43, y + r.uniform(-.018, .018), .014)], .007, fr)
    strati = ((2.60, 1.16, "bordeaux"), (2.46, 1.02, "ocra"), (2.42, .98, "notte"), (2.16, .72, "ocra"), (2.12, .68, "carminio"))
    z = .010
    for w, h, c in strati:
        z = pannello(rett(w, h, .004), stoffa(c), .018 if c == "bordeaux" else .0012, z, smusso=.0004)
    zf = .010 + .018 + .0012 * 2
    for k in range(17):
        x = -1.128 + .141 * k
        for s in (-1, 1):
            sagomato([poligono(4, .050)], .0010, stoffa("crema" if k % 2 else "mattone"), zf, .0001, x, s * .425)
    for k in range(5):
        for s in (-1, 1):
            sagomato([poligono(4, .050)], .0010, stoffa("crema" if k % 2 else "mattone"), zf, .0001, s * 1.145, -.282 + .141 * k)
    for s in (-1, 1):
        sagomato([[(s * 1.04, -.300), (s * .80, -.300), (s * 1.04, 0)][::s]], .0010, stoffa("ocra"), z, .0001)
        sagomato([[(s * 1.04, .300), (s * 1.04, 0), (s * .80, .300)][::s]], .0010, stoffa("ocra"), z + .0003, .0001)
    piatta("Petit Bazar", BERK, 0, .060, z, 1.60, .260, pittura("crema", .02, lucido=0), grasso=.003)
    piatta("idee regalo", BERK, 0, -.190, z, .80, .120, pittura("ocra", .0, lucido=0))


@insegna("castro_la_pescelia")
def f():
    """Ristorante: lo stivalone di gomma del pescivendolo, verde, coricato ad asciugare."""
    strada((3.2, 1.45))
    a = raccorda([(-.60, -.060), (.60, -.120), (.66, -.620), (1.00, -.670), (1.20, -.500), (1.22, -.060), (1.20, .360), (1.02, .500), (.50, .500), (-1.40, .520), (-1.40, -.020), (-.60, -.060)], .10)
    go = plastica((.055, .17, .085), .2, .8)
    z = pannello(gi(a), go, .090, .010, smusso=.044)
    pannello(rett(.130, .600, .03), plastica("nero", .3, .6), .100, .010, x=-1.350, y=.250, smusso=.022)
    pannello(raccorda([(1.28, -.1), (1.28, -.560), (1.40, -.520), (1.41, .420), (1.28, .480), (1.28, -.1)], .03), plastica((.50, .36, .16), .3, .5), .096, .010, smusso=.018)
    for k in range(7):
        scatola(.040, .070, .100, plastica((.50, .36, .16), .3, .5), 1.412, -.460 + .140 * k, .010, .008)
    piatta("La Pescheria", LILITA, -.130, .280, z + .001, 1.90, .270, pittura("panna", .05))
    piatta("cucina salentina", LILITA, -.300, .070, z + .001, 1.20, .110, pittura("giallo", .02))
    for x, y, q in ((-.80, -.450, .30), (-.10, -.500, .24)):
        p = gi([(x + u * q, y + v * q) for u, v in curva([(1.1, 0), (.55, .30), (-.20, .26), (-.62, .05), (-1.0, .34), (-.90, 0), (-1.0, -.34), (-.62, -.05), (-.20, -.26), (.55, -.30)])])
        zp = pannello(p, liscio((.42, .54, .62), .14, 1., .04), .030, .010, smusso=.010)
        sagomato([poligono(12, .014)], .001, pittura("nero", 0), zp, .0002, x + .74 * q, y + .06 * q)


@insegna("castro_carypso")
def f():
    """Gioielleria: la conchiglia spalancata, e al posto del dito c'è la perla."""
    strada((3.2, 1.6))
    def valva(su):
        p = []
        for k in range(73):
            g = math.radians(8 + 164 * k / 72)
            q = 1 + .045 * abs(math.sin(9 * (g - math.radians(8)) * 180 / 164))
            p.append((1.30 * q * math.cos(g), su * .640 * q * math.sin(g)))
        return p + [(-.30, -su * .020), (.30, -su * .020)]
    ro = liscio(col("cipria"), .18, .9, .10)
    for su, y in ((1, -.060),):
        z = pannello(gi(spostata(valva(su), 0, y)), ro, .060, .010, smusso=.022)
        for k in range(1, 9):
            g = math.radians(8 + 164 * k / 9)
            tubo([(.20 * math.cos(g), y + .06 * math.sin(g), z - .002), (1.27 * math.cos(g), y + .625 * math.sin(g), z - .008)], .007, liscio((.72, .44, .40), .3, .6, 0), morbido=False)
    zt = pannello(rett(2.66, .560, .24), liscio(col("petrolio"), .12, .9, .06), .060, .040, y=-.400, smusso=.022, filo=metallo("oro", .2, .1, .1), dentro=.034, spesso=.011)
    piatta("Calipso", PLAYBALL, 0, -.330, zt, 1.40, .300, metallo("oro", .2, .1, .1), grasso=.005)
    piatta("oro · argento", JOSEFINO, 0, -.570, zt, .90, .095, pittura("panna", .0), peso=700)
    pannello(poligono(60, .170), liscio((.90, .88, .84), .08, 1., 0), .110, .070, y=.080, smusso=.096)


@insegna("castro_hostalia_vecchie_maniere")
def f():
    """Ristorante: il portone antico, con due anelli di ferro per bussare, alla vecchia maniera."""
    strada((3.2, 1.45))
    le = [vero("wood_table_worn", .9, tinge=c, forza=.9, luce=1.25) for c in ((.28, .17, .095), (.24, .14, .08))]
    for k in range(9):
        pannello(rett(.316, 1.28, .010), le[k % 2], .040, .010, x=-1.272 + .318 * k, smusso=.010)
    fe = pittura((.045, .042, .040), .25, lucido=.4)
    for y in (-.520, .520):
        pannello(rett(2.86, .090, .01), fe, .012, .048, y=y, smusso=.004)
        for k in range(15):
            sagomato([poligono(4, .030)], .016, fe, .060, .010, -1.330 + .190 * k, y)
    for s in (-1, 1):
        x = s * 1.170
        pannello(poligono(8, .120, 22.5), fe, .020, .050, x=x, y=.120, smusso=.008)
        sagomato(sposta(anello(.180, .200, .034, 50), x, -.050), .034, fe, .064, .014)
        sagomato([poligono(24, .046)], .050, fe, .060, .020, x, .130)
    z = pannello(rett(1.80, .760, .03), pittura("crema", .18), .014, .052, smusso=.004)
    piatta("Hostaria", SANCREEK, 0, .210, z, 1.20, .200, pittura("bordeaux", .05))
    piatta("alla Vecchia Maniera", SANCREEK, 0, -.020, z, 1.60, .150, pittura("bordeaux", .04))
    piatta("cucina salentina", SANCREEK, 0, -.240, z, 1.14, .105, pittura("bosco", .02))


@insegna("castro_fersa")
def f():
    """Rosticceria: la fersa è la canicola, e il termometro è arrivato in fondo."""
    strada((3.2, 1.35))
    z = pannello(rett(2.86, 1.16, .10), pittura("panna", .14, legno=True), .030, .010, smusso=.008)
    ve = liscio((.84, .90, .92), .05, 1., 0)
    pannello(fusa(spostata(rett(2.30, .130, .065), .120, .330), spostata(poligono(40, .140), -1.100, .330), tondo=.02), ve, .020, z, smusso=.008)
    ro = liscio((.72, .025, .015), .08, 1., 0)
    pannello(fusa(spostata(rett(2.22, .060, .03), .060, .330), spostata(poligono(40, .105), -1.100, .330), tondo=.01), ro, .010, z + .0196, smusso=.004)
    for k in range(25):
        l = .080 if k % 5 == 0 else .045
        scatola(.008, l, .0008, pittura("nero", 0), -.860 + .0880 * k, .235 - l / 2, z, 0)
    for k, t in enumerate(("0", "10", "20", "30", "40")):
        piatta(t, OSWALD, -.860 + .440 * k, .105, z, None, .070, pittura("carminio" if k > 3 else "nero", 0), peso=600)
    piatta("Fersa", CHANGO, -.380, -.160, z, 1.36, .330, pittura("carminio", .05))
    piatta("pucce", CHANGO, .860, -.100, z, None, .150, pittura("arancio", .03))
    piatta("rustici", CHANGO, .860, -.310, z, None, .150, pittura("arancio", .03))


@insegna("castro_levande")
def f():
    """Caffè: la bussola, con l'ago fermo a levante, dove c'è il bar."""
    strada((3.2, 1.55))
    ott = metallo("ottone", .18, .12, .2)
    x0 = -.760
    zt = pannello(rett(1.96, .680, .05), pittura("notte", .16, legno=True), .036, .010, x=.440, filo=pittura("ocra", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Levante", CINZEL, .640, .080, zt, 1.30, .230, pittura("panna", .06), peso=900)
    piatta("caffè · cornetti · pasticciotti", CINZEL, .640, -.170, zt, 1.34, .085, pittura("giallo", .02), peso=800)
    pannello(poligono(90, .660), ott, .080, .012, x=x0, smusso=.026)
    z = pannello(poligono(90, .575), pittura("crema", .14, lucido=.4), .004, .091, x=x0, smusso=.001)
    sagomato([spostata(poligono(80, .540), x0, 0), spostata(poligono(80, .530), x0, 0)[::-1]], .0008, pittura("nero", 0), z, .0001)
    for k in range(32):
        g = 11.25 * k
        l = .05 if k % 4 else .0
        if l:
            sagomato([spostata([(.480, -.004), (.528, -.004), (.528, .004), (.480, .004)], x0, 0, g)], .0008, pittura("nero", 0), z, .0001)
    for k in range(8):
        q = .370 if k % 2 == 0 else .250
        g = 45 * k
        sagomato([spostata([(0, 0), (.062, -.062), (q, 0)], x0, 0, g)], .0016, pittura("petrolio", .04), z + .0002 * (k % 2), .0002)
        sagomato([spostata([(0, 0), (q, 0), (.062, .062)], x0, 0, g)], .0016, pittura("celeste", .04), z + .0002 * (k % 2) + .0001, .0002)
    for t, x, y in (("N", 0, .445), ("E", .445, 0), ("S", 0, -.445), ("O", -.445, 0)):
        piatta(t, YESEVA, x0 + x, y, z, None, .100, pittura("carminio" if t == "E" else "nero", 0))
    sagomato([[(x0 - .340, 0), (x0, -.034), (x0 + .380, 0), (x0, .034)]], .010, liscio((.72, .03, .02), .1, 1., 0), z + .010, .003)
    sagomato([poligono(24, .034)], .012, ott, z + .016, .004, x0, 0)


@insegna("castro_tuma")
def f():
    """Ristorante: la tuma appena uscita dalla fiscella, coi segni dei giunchi."""
    strada((3.2, 1.35))
    lat = liscio((.90, .87, .78), .35, .5, .06)
    a = ovale(1.42, .610, 140, .9)
    n = 44
    b = [(x * (1 + .014 * math.cos(n * 2 * math.pi * k / 140 * 1.0)), y * (1 + .022 * math.cos(n * 2 * math.pi * k / 140 * 1.0))) for k, (x, y) in enumerate(a)]
    pannello(b, lat, .080, .010, smusso=.026)
    for k in range(n):
        t = 2 * math.pi * k / n
        p = lambda q: (1.42 * q * math.copysign(abs(math.cos(t)) ** .9, math.cos(t)), .610 * q * math.copysign(abs(math.sin(t)) ** .9, math.sin(t)))
        tubo([(*p(.800), .088), (*p(.90), .090), (*p(.965), .082)], .014, lat)
    z = pannello(ovale(1.10, .455, 100, .9), lat, .012, .084, smusso=.006)
    piatta("Tuma", CHANGO, 0, .080, z, 1.40, .340, pittura("bosco", .05))
    piatta("cucina salentina", CHANGO, 0, -.235, z, 1.30, .115, pittura("carminio", .03))


@insegna("castro_la_roccie")
def f():
    """Ristorante: la parete di roccia, coi chiodi e la corda di chi è salito a tavola."""
    strada((3.2, 1.2))
    a = [(-1.42, -.480), (-.70, -.540), (.20, -.500), (1.10, -.540), (1.43, -.380), (1.38, .080), (1.18, .300), (.80, .340), (.52, .500), (.06, .430), (-.34, .530), (-.80, .440), (-1.10, .250), (-1.36, .120)]
    z = pannello(a, vero("sandstone_cracks", 1.5, tinge=(.40, .38, .36), forza=.9, luce=1.15), .100, .010, smusso=.034)
    piatta("La Roccia", KNEWAVE, 0, .060, z + .001, 1.90, .340, pittura("panna", .06))
    piatta("cucina salentina", KNEWAVE, 0, -.260, z + .001, 1.20, .130, pittura("giallo", .03))
    co = plastica("arancio", .6, .2)
    tubo([(-1.46, -.300, .080), (-1.20, .020, .118), (-1.02, .210, .122), (-.40, .360, .122), (.20, .330, .122), (.66, .290, .122), (1.10, .120, .118), (1.24, -.20, .114), (1.18, -.60, .050)], .015, co)
    for x, y in ((-1.02, .225), (.20, .345), (1.10, .135)):
        sagomato(sposta(anello(.050, .066, .012, 30), x, y), .016, metallo("cromo", .15, .1, .1), .112, .005)
        pannello(rett(.040, .090, .01), metallo("acciaio"), .020, .106, x=x, y=y + .060, smusso=.005)


@insegna("castro_i_gusti_della_tradizione")
def f():
    """Ristorante: la zuppiera buona, quella della domenica, coi fiori blu e il coperchio."""
    strada((3.2, 1.6))
    por = liscio((.90, .89, .85), .10, 1., .05)
    bl = pittura("blu", .05, lucido=.8)
    for s in (-1, 1):
        tubo([(s * 1.16, .160, .050), (s * 1.38, .180, .050), (s * 1.42, .020, .050), (s * 1.30, -.110, .050), (s * 1.12, -.100, .050)], .034, por)
    pannello(rett(.84, .110, .03), por, .080, .010, y=-.700, smusso=.020)
    v = gi(curva([(-1.24, .220), (-1.22, -.060), (-.96, -.440), (-.46, -.660), (0, -.690), (.46, -.660), (.96, -.440), (1.22, -.060), (1.24, .220), (.6, .235), (0, .240), (-.6, .235)]))
    z = pannello(v, por, .100, .012, smusso=.044)
    c = gi(curva([(-1.20, .290), (-1.02, .440), (-.50, .560), (0, .590), (.50, .560), (1.02, .440), (1.20, .290), (0, .270)]))
    zc = pannello(c, por, .086, .012, smusso=.030)
    pannello(rett(2.56, .060, .03), bl, .104, .012, y=.256, smusso=.018)
    pannello(poligono(40, .075), bl, .090, .012, y=.650, smusso=.034)
    for s in (-1, 1):
        for k in range(6):
            sagomato([goccia(.020, 0, .100, .056, 60 * k)], .0012, bl, zc, .0002, s * .520, .430)
        for l, g in ((.16, 20), (.16, 160)):
            sagomato([goccia(.10, 0, l, .050, g)], .0012, pittura("verde", 0, lucido=.8), zc + .0002, .0002, s * .520, .430)
    piatta("I Gusti", LOBSTER, 0, .070, z + .001, None, .200, pittura("blu", .04))
    piatta("della Tradizione", LOBSTER, 0, -.160, z + .001, 1.70, .230, pittura("blu", .04))
    piatta("cucina salentina", LOBSTER, 0, -.400, z + .001, 1.00, .115, pittura("carminio", .02))


@insegna("castro_fonte_dei_messabi")
def f():
    """Caffè: la fontana di pietra, coi suoi getti, e il nome scolpito sulla vasca."""
    strada((3.2, 1.55))
    pi = vero("sandstone_cracks", 1.1, tinge=(.82, .74, .58), forza=.5, luce=1.35)
    ac = liscio((.36, .66, .80), .05, 1., 0)
    for k, s in enumerate((-1, 1)):
        for j, (l, h) in enumerate(((1.14, .34), (.82, .50), (.46, .62))):
            tubo([(s * l * t, .020 + 4 * h * t * (1 - t) * 1.0 + .10 * (1 - t), .036 + .006 * j) for t in [i / 14 for i in range(15)]], .016, ac)
    tubo([(0, .05, .040), (0, .700, .040)], .018, ac, morbido=False)
    sagomato([goccia(0, 0, .12, .07, 90)], .030, ac, .030, .010, 0, .640)
    pannello(gi([(-.09, 0), (.09, 0), (.05, .17), (-.05, .17)]), pi, .060, .020, smusso=.012)
    v = gi(curva([(-1.36, .020), (-1.30, -.260), (-1.04, -.520), (-.50, -.600), (0, -.610), (.50, -.600), (1.04, -.520), (1.30, -.260), (1.36, .020), (.70, .030), (0, .034), (-.70, .030)]))
    z = pannello(v, pi, .096, .012, smusso=.040)
    pannello(rett(2.86, .090, .04), pi, .116, .010, y=.010, smusso=.024)
    pannello(rett(1.10, .110, .02), pi, .110, .010, y=-.670, smusso=.020)
    piatta("Fontana dei Messapi", CINZEL, 0, -.190, z + .001, 2.16, .180, pittura("bordeaux", .06, lucido=0), peso=900)
    piatta("caffè · cornetti · pasticciotti", CINZEL, 0, -.400, z + .001, 1.60, .095, pittura("cacao", .03, lucido=0), peso=800)


@insegna("castro_polleria_sarumi")
def f():
    """Macelleria: il cartone delle uova, aperto, e ce n'è una che non ha voluto aspettare."""
    strada((3.2, 1.6))
    ca = vero("rough_linen", .12, tinge=(.46, .48, .46), forza=.5, luce=1.2)
    gu = [liscio(c, .35, .5, .06) for c in ((.84, .62, .42), (.88, .72, .54), (.80, .55, .36))]
    for k in range(8):
        x = -1.225 + .350 * k
        if k == 5:
            p = gi([(x - .130, .230), (x - .120, .330), (x - .070, .290), (x - .030, .370), (x + .020, .300), (x + .070, .380), (x + .120, .300), (x + .130, .230), (x + .09, .1), (x - .09, .1)])
            pannello(poligono(30, .095), pittura("giallo", .05, lucido=.1), .070, .012, x=x, y=.400, smusso=.030)
            for s in (-1, 1):
                sagomato([poligono(10, .012)], .002, pittura("nero", 0), .082, .0004, x + s * .034, .425)
            sagomato([[(x - .024, .398), (x + .024, .398), (x, .360)][::-1]], .010, pittura("arancio", 0), .081, .002)
            pannello(p, gu[0], .080, .014, smusso=.012)
            continue
        pannello(gi(curva([(x, .600), (x + .100, .470), (x + .130, .300), (x + .070, .170), (x, .140), (x - .070, .170), (x - .130, .300), (x - .100, .470)])), gu[k % 3], .084, .012, smusso=.044)
    bo = [(1.43, -.120)] + [(1.43 - 2.86 * j / 128, .250 + .050 * math.cos(2 * math.pi * 8 * j / 128)) for j in range(129)] + [(-1.43, -.120)]
    pannello(gi(bo), ca, .100, .012, smusso=.014)
    z = pannello(rett(2.88, .720, .04), ca, .110, .010, y=-.400, smusso=.018)
    zt = pannello(rett(2.64, .560, .02), pittura("giallo", .10, lucido=.1), .003, z, y=-.400, smusso=.0006)
    piatta("Polleria Salumi", PAYTONE, 0, -.320, zt, 2.20, .230, pittura("carminio", .04))
    piatta("carne · fornello", PAYTONE, 0, -.555, zt, 1.30, .120, pittura("cacao", .02))


@insegna("castro_fetel_bar")
def f():
    """Caffè: l'osso del cane di casa, perché fedele come lui c'è solo il bar."""
    strada((3.2, 1.3))
    o = fusa(rett(2.10, .560, .05), *[spostata(poligono(44, .270), sx * 1.130, sy * .240) for sx in (-1, 1) for sy in (-1, 1)], tondo=.040)
    z = pannello(o, granuloso((.92, .88, .76), (.86, .79, .62), 7, .002, .5), .090, .012, smusso=.044)
    piatta("Fetel Bar", CHANGO, 0, .070, z + .001, 1.86, .290, pittura("bordeaux", .04))
    piatta("caffè · cornetti · pasticciotti", CHANGO, 0, -.155, z + .001, 1.84, .096, pittura("cacao", .02))


@insegna("castro_maulizio")
def f():
    """Parrucchiere: la macchinetta per la sfumatura, coricata, ancora attaccata alla corrente."""
    strada((3.2, 1.3))
    ner = plastica("nero", .2, .8)
    tubo([(1.02, 0, .050), (1.24, -.040, .050), (1.34, -.300, .040), (1.20, -.520, .034), (.60, -.540, .030), (-.20, -.570, .030), (-1.46, -.540, .030)], .020, ner)
    a = raccorda([(-.50, -.380), (.60, -.330), (1.04, -.200), (1.08, .200), (.60, .380), (-.50, .440), (-1.02, .440), (-1.02, -.380), (-.50, -.380)], .09)
    z = pannello(gi(a), plastica("carminio", .14, .9), .100, .012, smusso=.044)
    acc = metallo("acciaio", .2, .14, .2)
    pannello(gi([(-1.02, -.370), (-1.20, -.430), (-1.20, .490), (-1.02, .430)]), acc, .084, .014, smusso=.014)
    for k in range(19):
        sagomato([gi([(-1.19, -.420 + .049 * k), (-1.40, -.408 + .049 * k), (-1.40, -.398 + .049 * k), (-1.19, -.386 + .049 * k)])], .040, acc, .030, .004)
    for k in range(5):
        scatola(.020, .260, .012, ner, .760 + .050 * k, .020, z - .004, .004)
    piatta("Maulizio", AUDIO, -.150, .110, z + .001, 1.42, .230, pittura("panna", .04))
    piatta("taglio · piega", AUDIO, -.150, -.160, z + .001, 1.10, .115, pittura("giallo", .02))


@insegna("castro_da_pibbo_e_ale")
def f():
    """Rosticceria: il tavolo da ping pong visto da sopra: Pibbo di qua, Ale di là, uno pari."""
    strada((3.2, 1.1))
    z = pannello(rett(2.84, .960, .02), pittura("bosco", .14, lucido=.3), .034, .010, smusso=.006)
    bi = pittura("panna", .04)
    sagomato([rett(2.76, .880, .004), rett(2.72, .840, .002)[::-1]], .0008, bi, z, .0001)
    scatola(2.72, .012, .0008, bi, 0, -.130, z, 0)
    for s in (-1, 1):
        scatola(.030, .100, .060, metallo("ferro"), 0, s * .490, .010, .006)
    scatola(.012, .980, .050, bi, 0, 0, z, .003)
    for k in range(18):
        scatola(.060, .006, .0010, bi, 0, -.460 + .054 * k, z, 0)
    for s, t, n in ((-1, "Da Pibbo", "1"), (1, "e Ale", "1")):
        piatta(t, LILITA, s * .660, .130, z + .001, 1.00 if s < 0 else .70, .230, bi)
        piatta("pizze · rustici" if s < 0 else "panzerotti", LILITA, s * .700, -.300, z + .001, None, .125, pittura("giallo", .02))
        c = pittura("carminio" if s < 0 else "nero", .06, lucido=.2)
        pannello(rett(.070, .200, .02), vero("oak_veneer_01", .3, tinge=(.80, .58, .32), luce=1.3), .016, z + .001, x=s * 1.300, y=-.080, gradi=s * 24, smusso=.004)
        pannello(spostata(ovale(.120, .135, 40), s * 1.240, .070), c, .018, z + .002, smusso=.004)
    pannello(poligono(24, .034), pittura("arancio", .02, lucido=.5), .034, z + .01, x=.180, y=-.020, smusso=.014)


costruisci_tutte()
