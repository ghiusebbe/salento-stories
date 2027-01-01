"""Le insegne di Aradeo, prima parte (trentasettesimo giro, gennaio 2027): una funzione per insegna.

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


def targa(x, y, w, h, fondo, filo, righe, legno=False, r=.05, z=.010, d=.034):
    """La targa col filo dipinto e le sue righe: (testo, carattere, quanto sta su, larghezza, altezza, colore)."""
    zt = pannello(rett(w, h, r), pittura(fondo, .13, lucido=.35, legno=legno), d, z, x=x, y=y, filo=pittura(filo, .05), dentro=.030, spesso=.012, smusso=.008)
    for t, c, dy, larg, alt, colore in righe:
        piatta(t, c, x, y + dy, zt, larg, alt, pittura(colore, .04))
    return zt


def stella(x, y, punte, r1, r2, gira=90):
    """Una stella a punte: r1 fuori, r2 nelle rientranze."""
    return [(x + (r1 if j % 2 == 0 else r2) * math.cos(math.radians(gira + 180 * j / punte)), y + (r1 if j % 2 == 0 else r2) * math.sin(math.radians(gira + 180 * j / punte))) for j in range(2 * punte)]


@insegna("aradeo_kiarissima")
def f():
    """Estetica: il vasetto della crema, aperto, col ricciolo bianco in cima e il coperchio di lato."""
    strada((3.2, 1.6))
    x = -.900
    cr = pittura("bianco", .02, lucido=.7)
    for k, (w, y) in enumerate(((.420, .210), (.320, .320), (.220, .420), (.120, .520))):
        pannello(spostata(ovale(w, .090, 40), x + .012 * k, y, 6), cr, .080 - .004 * k, .012 + .006 * k, smusso=.034)
    pannello(goccia(0, 0, .190, .110, 90), cr, .050, .040, x=x + .05, y=.620, smusso=.022)
    z = pannello(rett(1.020, .800, .14), liscio(col("cipria"), .10, .9, .02), .110, .014, x=x, y=-.260, smusso=.050)
    pannello(rett(1.060, .110, .04), metallo("oro", .15, .1, .1), .120, .012, x=x, y=.130, smusso=.036)
    figura_("daisy", x, -.280, z, .380, pittura("bordeaux", .03), d=.006)
    targa(.560, -.060, 1.74, .900, "bordeaux", "ocra", (("Kiarissima", PLAYBALL, .140, 1.44, .270, "crema"), ("bellezza · benessere", YESEVA, -.220, 1.34, .110, "ocra")))


@insegna("aradeo_brindisino")
def f():
    """Gioielleria: due calici che brindano, e a fare cin cin è il brillante in mezzo."""
    strada((3.2, 1.7))
    ve = liscio((.80, .88, .90), .05, 1., 0)
    vi = liscio(col("giallo"), .06, .95, .01)
    for s in (-1, 1):
        m = lambda p: gi([(s * u, v) for u, v in spostata(p, .440, .150, 24)])
        pannello(m([(-.030, -.760), (.030, -.760), (.030, -.250), (-.030, -.250)]), ve, .040, .020, smusso=.016)
        c = curva([(-.200, .440), (-.230, .100), (-.150, -.180), (0, -.280), (.150, -.180), (.230, .100), (.200, .440), (0, .450)])
        z = pannello(m(c), ve, .070, .014, smusso=.030)
        ritaglia([m([(-.5, .190), (.5, .190), (.5, -.5), (-.5, -.5)])], m(largo_(gi(c), -.035)), vi, z - .001, .003, 0)
        for u, v in ((-.06, .05), (.05, -.06), (.08, .10), (-.03, -.14)):
            sagomato([m(spostata(poligono(16, .016), u, v))], .003, pittura("bianco", 0), z + .002, .0005)
    pannello(gi([(-.150, .600), (-.085, .680), (.085, .680), (.150, .600), (0, .430)]), liscio(col("azzurro"), .02, 1., 0), .080, .100, smusso=.022)
    for g in (30, 60, 90, 120, 150):
        u = math.radians(g)
        tubo([(.17 * math.cos(u), .640 + .09 * math.sin(u), .110), (.25 * math.cos(u), .640 + .17 * math.sin(u), .110)], .010, metallo("oro", .1), morbido=False)
    targa(0, -.500, 2.60, .580, "notte", "ocra", (("Brindisino", PLAYBALL, .070, 1.80, .250, "crema"), ("gioielli · orologi", YESEVA, -.180, 1.10, .105, "ocra")), z=.110)


@insegna("aradeo_scarafone")
def f():
    """Giocattoli: lo scarafaggio di latta, con la chiavetta per caricarlo."""
    strada((3.2, 1.6))
    ne = pittura("nero", .07, lucido=.7)
    la = pittura("carminio", .10, lucido=.7)
    for s in (-1, 1):
        for x0, x1, x2 in ((-.60, -.72, -.86), (-.10, -.10, -.16), (.40, .52, .66)):
            tubo([(x0, s * .400, .040), (x1, s * .620, .060), (x2, s * .740, .030)], .024, ne)
        tubo([(-1.14, s * .120, .050), (-1.30, s * .260, .060), (-1.42, s * .420, .040)], .014, ne)
    pannello(ovale(.300, .300, 40), ne, .090, .012, x=-1.060, smusso=.040)
    for s in (-1, 1):
        pannello(poligono(24, .062), pittura("giallo", 0, lucido=.8), .030, .090, x=-1.180, y=s * .130, smusso=.012)
        sagomato([poligono(16, .028)], .004, pittura("nero", 0), .1185, .001, -1.196, s * .130)
    z = pannello(ovale(1.000, .520, 70, .9), la, .120, .014, x=-.060, smusso=.056)
    for s in (-1, 1):
        for x, q in ((-.62, .070), (.30, .080), (-.16, .085), (.64, .060)):
            sagomato([poligono(28, q)], .0016, pittura("nero", 0), z - .006 if abs(x) < .6 else z - .010, .003, x, s * .375 * (1 if abs(x) < .5 else .72))
    ot = metallo("ottone", .15, .1, .1)
    pannello(rett(.340, .070, .02), ot, .050, .040, x=1.060, smusso=.022)
    for s in (-1, 1):
        o = spostata(ovale(.130, .160, 40), 1.290, s * .150)
        sagomato([o, spostata(ovale(.060, .085, 40), 1.290, s * .150)[::-1]], .040, ot, .040, .016)
    piatta("Scarafone", CHANGO, -.060, .070, z + .0003, 1.50, .230, pittura("panna", .05))
    piatta("giochi · giocattoli", CHANGO, -.060, -.190, z + .0003, 1.20, .110, pittura("giallo", .03))


@insegna("aradeo_vetrina_dei_sonni")
def f():
    """Abbigliamento: le pecore che saltano lo steccato, una dopo l'altra. Chi le conta s'addormenta in vetrina."""
    strada((3.2, 1.75))
    bi = granuloso((.95, .93, .87), (.86, .83, .75), 26, .012, .95)
    ne = pittura("nero", .05, lucido=.2)
    le = pittura("bianco", .12, legno=True)
    for k, (x, y, g) in enumerate(((-1.060, .120, 14), (0, .420, 0), (1.060, .120, -14))):
        for dx in (-.16, .16):
            pannello(spostata(rett(.060, .240, .02), x + dx + .03, y - .220, g + (20 if dx > 0 else -20)), ne, .030, .012, smusso=.010)
        pannello(fusa(*[spostata(poligono(24, .125), x + u, y + v) for u, v in ((-.20, 0), (-.13, .12), (0, .16), (.13, .12), (.20, 0), (.12, -.11), (0, -.14), (-.12, -.11), (0, 0))], tondo=.02), bi, .070, .020, smusso=.028)
        pannello(spostata(ovale(.120, .085, 30), x + .300, y + .070, -24 + g), ne, .070, .040, smusso=.026)
        sagomato([gi(riga([(x + .270, y + .090), (x + .325, y + .078)], .012))], .003, pittura("bianco", 0), .109, .001)
    for k in range(7):
        x = -1.290 + .430 * k
        pannello(gi([(x - .060, -.200), (x + .060, -.200), (x + .060, .020), (x, .090), (x - .060, .020)]), le, .034, .034, smusso=.007)
    targa(0, -.470, 2.86, .700, "notte", "crema", (("Vetrina dei Sonni", OLEO, .090, 2.30, .250, "crema"), ("moda donna · uomo", OLEO, -.205, 1.36, .120, "giallo")), z=.050)


@insegna("aradeo_tagliati_x_tutto")
def f():
    """Parrucchiere: la barbetta del pettine con tutte le forme: un pettine che ha i denti tagliati come gli pare."""
    strada((3.2, 1.5))
    pl = plastica("giallo", .2, .85)
    a = [(-1.43, .640), (-1.43, -.300)]
    hh = (-.62, -.50, -.68, -.34, -.58, -.70, -.44, -.60, -.38, -.66, -.52, -.70, -.36, -.56, -.64, -.46, -.68, -.40, -.60, -.52)
    for k in range(20):
        x = -1.400 + .142 * k
        a += [(x, hh[k]), (x + .050, hh[k] - .03), (x + .085, hh[k]), (x + .085, -.140), (x + .142, -.140)] if k < 19 else [(x, -.52), (x + .102, -.52)]
    a += [(1.400, .640)]
    a = gi([(-1.43, .640), (-1.43, -.62)] + a[2:])
    z = pannello(a, pl, .070, .012, smusso=.016)
    piatta("Tagliati x Tutto", BOWLBY, 0, .370, z, 2.50, .250, pittura("nero", .05))
    piatta("taglio · piega", BOWLBY, 0, .040, z, 1.30, .140, pittura("carminio", .04))


@insegna("aradeo_atipiko")
def f():
    """Ristorante: la forchetta col rebbio che se ne va per conto suo."""
    strada((3.2, 1.3))
    ac = metallo("acciaio", .12, .1, .1)
    for y in (.180, .0, -.180):
        pannello(gi(curva([(-.820, y * 1.0 + .050), (-1.20, y + .040), (-1.420, y), (-1.20, y - .040), (-.820, y - .050)])), ac, .050, .012, smusso=.020)
    tubo([(-.82, .340, .045), (-1.06, .400, .060), (-1.28, .540, .060), (-1.20, .610, .060), (-1.10, .540, .060)], .038, ac)
    z = pannello(gi(curva([(-.860, .380), (-.500, .400), (-.100, .330), (1.20, .360), (1.42, .200), (1.43, -.060), (1.20, -.330), (-.100, -.330), (-.500, -.330), (-.860, -.260)])), ac, .060, .012, smusso=.026)
    zp = pannello(rett(1.84, .520, .24), pittura("bordeaux", .12, lucido=.5), .014, z - .002, x=.360, filo=pittura("ocra", .04), dentro=.026, spesso=.011, smusso=.004)
    piatta("Atipiko", KNEWAVE, .360, .070, zp, None, .250, pittura("crema", .05))
    piatta("ciceri e tria · orecchiette", OSWALD, .360, -.160, zp, 1.44, .095, pittura("giallo", .02), peso=700)


@insegna("aradeo_l_erba_del_vicino")
def f():
    """Giocattoli: di qua l'erba secca, di là quella del vicino. Più verde, e col pallone."""
    strada((3.2, 1.55))
    r = random.Random(19)
    se, ve = [pittura(c, .05) for c in ("ocra", "sabbia")], [pittura(c, .05, lucido=.3) for c in ("verde", "bosco")]
    for k in range(50):
        x = -1.38 + .0563 * k
        l = r.uniform(.14, .24) if x < .1 else r.uniform(.34, .52)
        b = gi([(x - .045, .0), (x + .045, .0), (x + r.uniform(-.07, .07), .10 + l)])
        pannello(b, (se if x < .1 else ve)[k % 2], .012, .012 + .006 * (k % 5), smusso=.003)
    z = pannello(poligono(50, .210), pittura("bianco", .04, lucido=.5), .070, .046, x=1.020, y=.400, smusso=.032)
    sagomato([poligono(5, .075)], .002, pittura("nero", 0), z, .0004, 1.020, .400)
    for j in range(5):
        u = math.radians(90 + 72 * j)
        sagomato([gi([(1.02 + .165 * math.cos(u + d), .400 + .165 * math.sin(u + d)) for d in (-.28, .28)] + [(1.02 + .125 * math.cos(u), .400 + .125 * math.sin(u))])], .002, pittura("nero", 0), z - .0045, .0004)
    le = pittura("bianco", .12, legno=True)
    for s in (-.06, .06):
        pannello(gi([(.1 + s - .055, .060), (.1 + s + .055, .060), (.1 + s + .055, .480), (.1 + s, .560), (.1 + s - .055, .480)]), le, .030, .050, smusso=.007)
    targa(0, -.330, 2.86, .760, "bosco", "crema", (("L'Erba del Vicino", LILITA, .090, 2.30, .260, "crema"), ("giochi · giocattoli", LILITA, -.220, 1.40, .130, "giallo")), z=.050)


@insegna("aradeo_tarateu")
def f():
    """Caffè: il suono che esce dalla cornetta di latta, e più va lontano e più è grosso."""
    strada((3.2, 1.45))
    ot = metallo("ottone", .2, .12, .1)
    pannello(gi(curva([(-1.42, .075), (-1.20, .060), (-.90, .110), (-.620, .360), (-.560, .400), (-.560, -.400), (-.620, -.360), (-.90, -.110), (-1.20, -.060), (-1.42, -.075)], True, 8)), ot, .090, .012, smusso=.036)
    tubo([(-1.18, -.070, .050), (-1.14, -.290, .050), (-.98, -.330, .050), (-.86, -.140, .050)], .026, ot)
    for k, (t, x, a, w) in enumerate((("ta", -.330, .200, .36), ("ra", .110, .260, .46), ("tèu", .890, .420, 1.00))):
        sul_muro(t, CHANGO, x, .060, w, a, pittura(("mattone", "carminio", "bordeaux")[k], .05))
    sul_muro("caffè · aperitivi", CHANGO, .420, -.480, 1.70, .150, pittura("notte", .04))


@insegna("aradeo_oro_zecchino")
def f():
    """Gioielleria: lo zecchino d'oro, morso a un lato per vedere se era vero."""
    strada((3.2, 1.6))
    x = -.860
    oro_ = metallo("oro", .22, .12, .1)
    a = []
    for k in range(240):                                                  # il tondo, e dove i denti sono entrati il raggio si accorcia
        g, d = math.radians(1.5 * k), .640
        for dente, q in ((62, .135), (43, .150), (24, .135)):
            v = g - math.radians(dente)
            if math.cos(v) > 0 and .640 * abs(math.sin(v)) < q:
                d = min(d, .640 * math.cos(v) - math.sqrt(q * q - (.640 * math.sin(v)) ** 2))
        a.append((x + d * math.cos(g), d * math.sin(g)))
    z = pannello(gi(a), oro_, .060, .012, smusso=.016)
    figura_("fleur-de-lys", x - .060, -.080, z - .002, .620, oro_, d=.022)
    targa(.650, -.060, 1.60, .860, "bordeaux", "ocra", (("Oro", CINZEL, .210, None, .210, "giallo"), ("Zecchino", CINZEL, -.050, 1.34, .230, "crema"), ("gioielli · orologi", CINZEL, -.300, 1.26, .095, "ocra")))


@insegna("aradeo_artigiano_e_mezzo")
def f():
    """Abbigliamento: un manichino da sarta, e un altro che ne hanno fatto solo metà."""
    strada((3.2, 1.75))
    st = stoffa("sabbia")
    le = vero("lacquered_cherry_wood", .5, tinge=(.50, .22, .08), lucido=.5)
    d = curva([(.070, .600), (.110, .500), (.300, .420), (.290, .200), (.190, -.040), (.270, -.300), (.240, -.420)], False, 8)
    for k, x in enumerate((-1.110, -.480)):
        tubo([(x if k == 0 else x + .03, -.420, .040), (x if k == 0 else x + .03, -.740, .040)], .024, le, morbido=False)
        pannello(rett(.340, .060, .025), le, .060, .010, x=x + (0 if k == 0 else .03), y=-.760, smusso=.020)
        pannello(rett(.110 if k == 0 else .070, .080, .02), le, .060, .030, x=x + (0 if k == 0 else .030), y=.650, smusso=.020)
        p = [(x + u, v) for u, v in d] + ([(x - u, v) for u, v in d[::-1]] if k == 0 else [(x, -.420), (x, .600)])
        z = pannello(gi(p), st, .100, .014, smusso=.040 if k == 0 else .024)
        if k == 0:
            tubo([(x, .560, z + .001), (x, -.390, z + .001)], .005, pittura("carminio", 0), morbido=False)
    targa(.660, -.020, 1.50, 1.040, "petrolio", "crema", (("Artigiano", YESEVA, .280, 1.24, .210, "crema"), ("e Mezzo", YESEVA, .030, None, .210, "crema"), ("abiti · maglie", YESEVA, -.235, .90, .110, "giallo"), ("jeans", YESEVA, -.380, None, .100, "giallo")))


@insegna("aradeo_overla")
def f():
    """Abbigliamento: le tre spolette della tagliacuci, coi fili che scendono a cucire il bordo."""
    strada((3.2, 1.7))
    co = ("carminio", "giallo", "petrolio")
    z = pannello(rett(2.86, .900, .03), stoffa("crema"), .024, .012, y=-.340, smusso=.006)
    for k, c in enumerate(co):
        x = -.960 + .960 * k
        fi = granuloso(col(c), tuple(v * .72 for v in col(c)), 60, .006, .8)
        pannello(gi([(x - .230, .300), (x + .230, .300), (x + .110, .760), (x - .110, .760)]), fi, .090, .012, smusso=.036)
        pannello(rett(.540, .060, .025), plastica("bianco", .2, .8), .070, .010, x=x, y=.275, smusso=.024)
        for j in range(5):
            y = .360 + .080 * j
            w = .215 - .024 * j
            tubo([(x - w + .01, y, .070), (x - w * .6, y + .02, .1035), (x + w * .6, y + .03, .1035), (x + w - .01, y + .035, .070)], .005, fi)
        tubo([(x + .10, .720, .080), (x + .30, .560, .050), (x + .36, .250, .040), (x + .36 - .10 * k, .080, z)], .008, pittura(c, 0))
    for k in range(47):
        x = -1.38 + .060 * k
        tubo([(x, .100, z - .004), (x + .03, -.020, z + .004), (x + .06, .100, z - .004)], .007, pittura(co[k % 3], 0), morbido=False)
    piatta("Overlà", SHRIK, 0, -.270, z, 1.40, .310, pittura("bordeaux", .05, lucido=0))
    piatta("moda donna · uomo", SHRIK, 0, -.600, z, 1.60, .130, pittura("petrolio", .03, lucido=0))


@insegna("aradeo_polo_sud")
def f():
    """Surgelati: il cartello di legno piantato nella neve: il polo è da quella parte, il resto pure."""
    strada((3.2, 1.75))
    le = [pittura(c, .15, legno=True) for c in ("azzurro", "crema", "carminio")]
    tubo([(0, -.760, .030), (0, .800, .030)], .060, vero("wood_table_worn", 1., tinge=(.50, .33, .19)), morbido=False)
    def fr(s, y, w, h, m, z0): return pannello(gi([(s * (-w * .42), y - h / 2), (s * (w * .48), y - h / 2), (s * (w * .48 + .17), y), (s * (w * .48), y + h / 2), (s * (-w * .42), y + h / 2)]), m, .034, z0, smusso=.010)
    z1 = fr(1, .480, 2.30, .400, le[0], .080)
    z2 = fr(-1, .050, 2.30, .330, le[1], .084)
    z3 = fr(1, -.310, 1.90, .250, le[2], .088)
    piatta("Polo Sud", LILITA, .060, .480, z1, 1.70, .270, pittura("panna", .05))
    piatta("pesce · verdure", LILITA, -.060, .050, z2, 1.70, .170, pittura("blu", .04))
    piatta("gelati", LILITA, .060, -.310, z3, None, .150, pittura("panna", .04))
    ne = granuloso((.94, .96, .98), (.86, .91, .95), 30, .006, .8)
    for y, x0, x1, zt in ((.680, -.88, 1.02, .085), (.215, -1.02, .88, .089), (-.185, -.72, .84, .093)):
        p = [(x0, y)]
        n = 9
        for k in range(n + 1):
            p.append((x0 + (x1 - x0) * k / n, y + .035 + .030 * (k % 2)))
        p += [(x1, y), (x1 - .2, y - .03), ((x0 + x1) / 2, y - .015), (x0 + .2, y - .035)]
        pannello(gi(curva(p, True, 4)), ne, .044, zt, smusso=.016)
    pannello(gi(curva([(-1.30, -.780), (-1.10, -.620), (-.50, -.560), (0, -.500), (.60, -.580), (1.10, -.640), (1.30, -.780), (0, -.800)])), ne, .100, .040, smusso=.040)


@insegna("aradeo_your_library")
def f():
    """Libreria: il libro chiuso, e dal bordo spunta il verme che l'ha già finito."""
    strada((3.2, 1.55))
    pannello(rett(2.50, 1.24, .02), pittura("sabbia", .04), .060, .014, x=-.060, y=-.040, smusso=.004)
    for k in range(6):
        scatola(.010, 1.20, .004, pittura("tortora", 0), 1.140 + .008 * k, -.040, .030 + .008 * k, 0)
    cu = vero("lacquered_cherry_wood", .5, tinge=(.07, .24, .20), forza=.3, luce=1.2, lucido=.3)
    z = pannello(rett(2.40, 1.32, .03), cu, .020, .074, x=-.180, y=-.040, smusso=.008)
    pannello(rett(.200, 1.32, .02), pittura("bordeaux", .08), .014, z, x=-1.280, y=-.040, smusso=.005)
    for y in (-.50, .42):
        pannello(rett(.190, .024, .004), metallo("oro", .2), .006, z + .014, x=-1.280, y=y, smusso=.002)
    sagomato([spostata(rett(2.02, 1.14, .05), -.090, -.040), spostata(rett(1.98, 1.10, .04), -.090, -.040)[::-1]], .003, metallo("oro", .2), z, .0005)
    piatta("Your", YESEVA, -.090, .290, z, None, .240, pittura("crema", .04))
    piatta("Library", YESEVA, -.090, .0, z, 1.24, .260, pittura("crema", .04))
    piatta("libri · eventi", YESEVA, -.090, -.360, z, 1.10, .125, pittura("ocra", .03))
    ve = pittura("verde", .05, lucido=.6)
    for k, (x, y, q) in enumerate(((1.10, .180, .070), (1.18, .250, .080), (1.28, .310, .086), (1.33, .410, .094))):
        pannello(poligono(36, q), ve, .070, .040 + .006 * k, x=x, y=y, smusso=.032)
    for s in (-1, 1):
        sagomato(sposta(anello(.042, .042, .010, 24), 1.335 + s * .044, .425), .008, pittura("nero", 0), .126, .002)
        sagomato([poligono(12, .012)], .004, pittura("nero", 0), .126, .001, 1.335 + s * .044, .420)


@insegna("aradeo_mente_locale")
def f():
    """Copisteria: il cervello rosa, con la puntina che segna il punto esatto."""
    strada((3.2, 1.55))
    x = -.880
    ro = liscio(col("salmone"), .25, .7, .03)
    a = fusa(*[spostata(poligono(30, q), x + u, v) for u, v, q in ((-.40, .06, .24), (-.24, .30, .25), (.06, .40, .25), (.34, .26, .25), (.46, .0, .20), (.28, -.20, .22), (-.06, -.16, .28), (-.34, -.16, .20), (0, .1, .30))], tondo=.03)
    pannello(gi(curva([(x + .10, -.20), (x + .32, -.26), (x + .22, -.50), (x + .24, -.70), (x + .10, -.70), (x + .06, -.46)])), ro, .060, .010, smusso=.026)
    z = pannello(a, ro, .100, .016, smusso=.046)
    sc = pittura("mattone", .0, lucido=.4)
    for p in ([(-.50, .20), (-.36, .10), (-.42, -.04), (-.26, -.06)], [(-.30, .44), (-.22, .28), (-.34, .20), (-.16, .10), (-.20, -.06)], [(.04, .58), (.0, .42), (.14, .34), (.02, .22), (.08, .08)], [(.34, .44), (.28, .30), (.42, .22), (.30, .10), (.40, -.02)], [(-.46, -.18), (-.20, -.24), (.0, -.18), (.14, -.26), (.34, -.18)]):
        tubo([(x + u, v, z + .001) for u, v in p], .013, sc)
    px, py = x + .200, .330
    tubo([(px, py, z), (px + .05, py + .10, z + .080)], .010, metallo("acciaio", .1), morbido=False)
    pannello(poligono(30, .085), plastica("blu", .1, .95), .060, z + .040, x=px + .06, y=py + .140, smusso=.028)
    targa(.600, -.040, 1.66, .920, "blu", "crema", (("Mente", FREDOKA, .220, None, .240, "crema"), ("Locale", FREDOKA, -.040, None, .250, "giallo"), ("stampe · fotocopie", FREDOKA, -.310, 1.30, .115, "crema")))


@insegna("aradeo_pozzi_dolci")
def f():
    """Pasticceria: il pozzo di pietra col suo tettuccio, e il secchio risale pieno di crema."""
    strada((3.2, 1.8))
    le = vero("wood_table_worn", 1., tinge=(.50, .32, .18), forza=.6, luce=1.3)
    for s in (-1, 1):
        pannello(rett(.110, .900, .02), le, .070, .012, x=s * .860, y=.200, smusso=.014)
    tornio_x([(0, -1.00), (.050, -1.00), (.050, 1.00), (0, 1.00)], le, 0, .440, .050, .9)
    for k in range(9):
        tubo([(-.09 + .022 * k, .390, .100), (-.085 + .022 * k, .490, .100)], .013, corda_(), morbido=False)
    tubo([(0, .400, .100), (0, .280, .080)], .013, corda_(), morbido=False)
    pannello(gi([(-1.14, .560), (1.14, .560), (.96, .810), (-.96, .810)]), pittura("mattone", .16), .090, .020, smusso=.016)
    for k in range(13):
        tubo([(-1.08 + .18 * k, .565, .112), (-.93 + .155 * k, .805, .112)], .010, pittura("carminio", .1), morbido=False)
    pannello(gi(curva([(-.190, .160), (-.120, .260), (0, .290), (.120, .260), (.190, .160), (0, .120)])), pittura("crema", .03, lucido=.7), .070, .040, smusso=.030)
    pannello(gi([(-.170, -.100), (.170, -.100), (.210, .180), (-.210, .180)]), metallo("acciaio", .4, .25, .2), .090, .034, smusso=.030)
    r = random.Random(21)
    pi = [vero("sandstone_cracks", .8, tinge=c, forza=.4, luce=1.3) for c in ((.88, .78, .60), (.80, .69, .52), (.92, .83, .67))]
    for j in range(4):
        y = -.720 + .180 * j
        x = -1.24 - (.10 if j % 2 else 0)
        while x < 1.20:
            w = min(r.uniform(.28, .44), 1.26 - x)
            if w > .10:
                pannello(rett(w - .014, .168, .022), pi[r.randrange(3)], .110, .016, x=x + w / 2, y=y, smusso=.016)
            x += w
    targa(0, -.450, 2.16, .600, "bordeaux", "ocra", (("Pozzi Dolci", LECKERLI, .070, 1.66, .250, "crema"), ("pasticciotti · dolci", LECKERLI, -.180, 1.24, .115, "giallo")), z=.126)


@insegna("aradeo_l_antiquata")
def f():
    """Lavanderia: la strizzatrice a manovella, e in mezzo ai rulli passa il panno col nome."""
    strada((3.2, 1.7))
    fe = pittura("bosco", .12, lucido=.5)
    le = vero("oak_veneer_01", .5, tinge=(.84, .64, .40), luce=1.3)
    for s in (-1, 1):
        pannello(rett(.170, .760, .05), fe, .110, .012, x=s * 1.130, y=.400, smusso=.030)
    for y in (.610, .270):
        tornio_x([(0, -1.04), (.140, -1.04), (.155, -1.02), (.155, 1.02), (.140, 1.04), (0, 1.04)], le, 0, y, .060, .7)
    tubo([(1.16, .610, .110), (1.36, .610, .110), (1.38, .400, .110)], .026, fe)
    tubo([(1.38, .400, .100), (1.38, .400, .190)], .040, le, morbido=False)
    o = [(-.960, .420), (.960, .420)] + [(.960 + .020 * math.sin(k * .9), .420 - .115 * k) for k in range(1, 11)] + [(.960 - .0960 * k, -.740 + .030 * math.sin(k * 1.3)) for k in range(21)] + [(-.960 + .020 * math.sin(k * .9), .420 - .115 * k) for k in range(10, 0, -1)]
    z = pannello(gi(o), stoffa("bianco"), .014, .172, smusso=.004)
    for k in range(2):
        ritaglia([spostata(rett(3, .030), 0, -.600 - .060 * k)], gi(o), stoffa("azzurro"), z - .0004, .0012, -.004)
    piatta("L'Antiquata", SANSITA, 0, .060, z + .0002, 1.62, .270, pittura("blu", .05, lucido=0))
    piatta("lavaggio · stiro", SANSITA, 0, -.290, z + .0002, 1.30, .140, pittura("carminio", .03, lucido=0))


@insegna("aradeo_crudo_mangiato")
def f():
    """Ristorante: un pesce metà crudo e metà già mangiato."""
    strada((3.2, 1.45))
    az = pittura("petrolio", .08, lucido=.7)
    bi = pittura("crema", .06, lucido=.2)
    # mezzo intero
    c = gi(curva([(-1.43, .0), (-1.20, .310), (-.80, .480), (-.30, .520)], False, 8) + [(-.20, .520), (-.10, .300), (-.20, .100), (-.08, -.100), (-.18, -.300), (-.10, -.520)] + curva([(-.30, -.520), (-.80, -.480), (-1.20, -.310), (-1.43, .0)], False, 8)[:-1])
    z = pannello(c, az, .080, .014, smusso=.024)
    tubo([(-1.02, .340, z + .001), (-.92, .10, z + .001), (-.94, -.15, z + .001), (-1.04, -.340, z + .001)], .012, pittura("notte", 0))
    sagomato([poligono(28, .060)], .006, pittura("bianco", 0), z, .001, -1.170, .090)
    sagomato([poligono(18, .030)], .004, pittura("nero", 0), z + .006, .001, -1.170, .090)
    piatta("Crudo", OLEO, -.560, .030, z, .60, .210, pittura("panna", .05))
    # l'altra metà
    pannello(rett(1.36, .060, .02), bi, .040, .020, x=.540, smusso=.016)
    for k in range(5):
        x = .020 + .235 * k
        h = .470 - .065 * k
        for s in (-1, 1):
            pannello(gi(curva([(x - .025, 0), (x + .025, 0), (x + .10, s * h * .6), (x + .17, s * h), (x + .07, s * h * .6)])), bi, .034, .022, smusso=.012)
    pannello(gi([(1.14, .030), (1.42, .340), (1.34, 0), (1.42, -.340), (1.14, -.030)]), bi, .040, .018, smusso=.012)
    zp = pannello(rett(1.30, .300, .04), pittura("bordeaux", .10, lucido=.4), .024, .066, x=.500, smusso=.008)
    piatta("& Mangiato", OLEO, .500, .0, zp, 1.14, .190, pittura("panna", .05))
    sul_muro("cucina salentina", OLEO, .300, -.610, 1.30, .135, pittura("notte", .04))


@insegna("aradeo_fa_azzurro")
def f():
    """Regali: la nota fa sul suo rigo, tutta azzurra, col fiocco al posto della codina."""
    strada((3.2, 1.6))
    ne = pittura("notte", .04)
    for k in range(5):
        pannello(rett(2.88, .022, .008), ne, .020, .010, y=.560 - .220 * k, smusso=.006)
    az = pittura("azzurro", .06, lucido=.8)
    x = -.960
    pannello(spostata(ovale(.230, .165, 40), x, -.250, 20), az, .080, .034, smusso=.036)
    pannello(rett(.060, .860, .02), az, .050, .040, x=x + .190, y=.220, smusso=.018)
    st = stoffa("azzurro")
    for s in (-1, 1):
        pannello(gi(curva([(x + .19, .600), (x + .19 + s * .14, .740), (x + .19 + s * .34, .720), (x + .19 + s * .34, .500), (x + .19 + s * .14, .480)])), st, .036, .080, smusso=.014)
        pannello(gi([(x + .17, .580), (x + .21, .600), (x + .19 + s * .22, .300), (x + .19 + s * .15, .330), (x + .19 + s * .08, .290)]), st, .016, .070 + (.003 if s > 0 else 0), smusso=.004)
    pannello(rett(.090, .110, .03), st, .060, .080, x=x + .190, y=.600, smusso=.022)
    targa(.480, .0, 1.86, .900, "azzurro", "panna", (("Fa Azzurro", PLAYBALL, .120, 1.50, .290, "panna"), ("idee regalo", YESEVA, -.240, 1.00, .130, "notte")), z=.032)


@insegna("aradeo_il_troiano")
def f():
    """Macelleria: il cavallo di Troia, che ad Aradeo però è una mucca, di assi e su ruote."""
    strada((3.2, 1.75))
    le = vero("wood_table_worn", 1., tinge=(.62, .42, .24), forza=.7, luce=1.4)
    sc = vero("wood_table_worn", 1., tinge=(.38, .24, .13), forza=.6, luce=1.2)
    x = -.800
    figura_("cow", x, .020, .014, 1.260, le, d=.080)
    pannello(rett(1.24, .110, .02), sc, .100, .010, x=x, y=-.480, smusso=.016)
    for dx in (-.420, .420):
        pannello(poligono(50, .190), sc, .060, .060, x=x + dx, y=-.610, smusso=.018)
        pannello(poligono(24, .050), metallo("acciaio", .5, .3, .3), .030, .112, x=x + dx, y=-.610, smusso=.012)
    targa(.700, -.060, 1.44, .960, "bordeaux", "ocra", (("Il", SANCREEK, .310, None, .140, "crema"), ("Troiano", SANCREEK, .060, 1.18, .300, "crema"), ("bombette", SANCREEK, -.190, None, .120, "giallo"), ("salsiccia", SANCREEK, -.340, None, .120, "giallo")), legno=True)


@insegna("aradeo_al_percorso")
def f():
    """Caffè: la strada che ci gira intorno ma alla fine arriva qua."""
    strada((3.2, 1.6))
    p = [(-1.34, -.680, .0), (-1.28, -.200, .0), (-1.16, .480, .0), (-.70, .600, .0), (-.44, .180, .0), (-.56, -.240, .0), (-.30, -.600, .0), (.20, -.600, .0)]
    q = curva([(u, v) for u, v, _ in p], False, 14)
    z = pannello(gi(riga(q, .250)), pittura("ardesia", .12, lucido=.1), .030, .012, smusso=.006)
    zb = pittura("bianco", .04)
    n = len(q)
    for k in range(3, n - 4, 5):
        sagomato([gi(riga(q[k:k + 3], .024))], .0014, zb, z, .0003)
    pannello(poligono(40, .110), pittura("carminio", .05, lucido=.6), .034, z - .004, x=-1.335, y=-.620, smusso=.012)
    targa(.480, .080, 1.86, .900, "ocra", "nero", (("Al Percorso", LILITA, .130, 1.52, .260, "nero"), ("espressino", LILITA, -.140, None, .130, "bordeaux"), ("cornetti", LILITA, -.300, None, .120, "bordeaux")), z=.044)


@insegna("aradeo_pizza_ripizza")
def f():
    """Pizzeria: la pizza, e subito dietro la ripizza."""
    strada((3.2, 1.6))
    cr = granuloso((.86, .58, .26), (.60, .32, .10), 7, .008, .8)
    po = granuloso((.72, .13, .05), (.58, .09, .03), 14, .003, .4)
    r = random.Random(33)
    for k, x in enumerate((.690, -.690)):
        pannello(poligono(80, .730), cr, .070, .010 + .030 * k, x=x, smusso=.032)
        zs = pannello(poligono(70, .600), po, .008, .076 + .030 * k, x=x, smusso=.003)
        for j in range(15):
            g, d = 2.4 * j, .160 + .380 * (j / 15) ** .6
            u, v = x + d * math.cos(g), d * math.sin(g)
            if abs(v) < .23:
                continue
            m = [(u + .085 * r.uniform(.75, 1.25) * math.cos(2 * math.pi * i / 9), v + .070 * r.uniform(.75, 1.25) * math.sin(2 * math.pi * i / 9)) for i in range(9)]
            pannello(gi(curva(m)), liscio((.94, .91, .84), .3, .6, 0), .012, zs - .001, smusso=.005)
        for u, v, g in ((-.16, .40, 20), (.22, -.38, 120), (.30, .36, 70), (-.30, -.34, 160)):
            pannello(spostata(ovale(.080, .036, 20), x + u, v, g), pittura("bosco", .05), .014, zs + .004, smusso=.004)
    z = pannello(rett(2.76, .400, .05), pittura("bosco", .13, lucido=.4), .030, .124, filo=pittura("crema", .05), dentro=.026, spesso=.011, smusso=.008)
    piatta("Pizza & Ripizza", LOBSTER, 0, .050, z, 2.20, .220, pittura("crema", .05))
    piatta("forno a legna", LOBSTER, 0, -.130, z, None, .085, pittura("giallo", .03))


@insegna("aradeo_mille_e_due_torte")
def f():
    """Pasticceria: la torta col numero sopra: mille e due candeline, riassunte in quattro."""
    strada((3.2, 1.85))
    pa = pittura("panna", .04, lucido=.6)
    for k, c in enumerate("1002"):
        x = -.540 + .360 * k
        piatta(c, PAYTONE, x, .470, .030, None, .330, pittura("carminio" if k % 2 else "azzurro", .05, lucido=.7), peso=900)
        tubo([(x, .620, .050), (x, .680, .050)], .008, pittura("nero", 0), morbido=False)
        LUCI.append(sagomato([goccia(0, 0, .120, .066, 90)], .014, acceso((1., .56, .14), 1.), .044, .006, x, .735))
    b = pannello(rett(2.70, .760, .04), granuloso((.93, .74, .50), (.84, .62, .38), 20, .004, .7), .090, .012, y=-.130, smusso=.026)
    pannello(rett(2.71, .060, .02), pittura("carminio", .03, lucido=.7), .098, .010, y=-.420, smusso=.020)
    g = [(-1.36, .300), (-1.36, .020)]
    for k in range(10):
        x = -1.215 + .270 * k
        l = (.10, .02, .12, .05, .0, .09, .03, .12, .05, .01)[k]
        g += [(x - .085, .150), (x - .06, l + .04), (x, l), (x + .06, l + .04), (x + .085, .150), (x + .135, .175)]
    g = g[:-1] + [(1.36, .020), (1.36, .300)]
    pannello(gi(raccorda(g + g[:1], .03)), pa, .060, .068, smusso=.024)
    pannello(rett(2.88, .080, .03), pittura("celeste", .05, lucido=.8), .120, .010, y=-.560, smusso=.026)
    z = pannello(rett(2.20, .440, .22), pittura("bordeaux", .10, lucido=.4), .024, .104, y=-.200, filo=pittura("ocra", .05), dentro=.024, spesso=.010, smusso=.006)
    piatta("Mille e Due Torte", LOBSTER, 0, -.140, z, 1.80, .190, pittura("crema", .05))
    piatta("pasticciotti · dolci salentini", LOBSTER, 0, -.325, z, 1.36, .085, pittura("giallo", .02))


@insegna("aradeo_cocco_locco")
def f():
    """Caffè: il cocco spaccato, con la cannuccia, e un'aria poco raccomandabile."""
    strada((3.2, 1.65))
    x = -.860
    gu = granuloso((.36, .20, .10), (.20, .10, .05), 70, .016, .95)
    tubo([(x + .16, .300, .060), (x + .34, .660, .060), (x + .52, .740, .060)], .030, pittura("carminio", .04, lucido=.7))
    z = pannello(ovale(.640, .610, 60), gu, .090, .012, x=x, y=-.060, smusso=.040)
    zb = pannello(ovale(.520, .490, 60), liscio((.94, .94, .90), .2, .8, .02), .012, z - .004, x=x, y=-.060, smusso=.005)
    for s, q, p in ((-1, .130, .055), (1, .095, .030)):
        sagomato([poligono(40, q)], .004, pittura("nero", 0), zb, .001, x + s * .190, .060)
        sagomato([poligono(40, q * .84)], .004, pittura("bianco", 0), zb + .004, .001, x + s * .190, .060)
        sagomato([poligono(24, p)], .004, pittura("nero", 0), zb + .008, .001, x + s * .190 + .02, .050)
    sagomato([gi(riga(curva([(x - .26, -.240), (x - .13, -.180), (x, -.260), (x + .13, -.190), (x + .26, -.260)], False, 6), .034))], .004, pittura("nero", 0), zb, .001)
    targa(.600, -.040, 1.66, .920, "verde", "giallo", (("Cocco", CHANGO, .210, 1.14, .230, "panna"), ("Locco", CHANGO, -.050, 1.14, .230, "giallo"), ("espressino · cornetti", LILITA, -.310, 1.36, .110, "panna")))


@insegna("aradeo_minerva")
def f():
    """Macelleria: la civetta di Minerva, appollaiata sul ramo d'ulivo. La saggezza sta nella cottura."""
    strada((3.2, 1.7))
    figura_("owl", -.960, .120, .030, 1.000, pittura("bordeaux", .06, lucido=.4), d=.050)
    tubo([(-1.42, -.420, .040), (-1.00, -.440, .050), (-.50, -.400, .040)], .034, vero("wood_table_worn", 1., tinge=(.46, .30, .17)))
    fo = [pittura(c, .06, lucido=.4) for c in ("oliva", "salvia")]
    for k, (x, y, g) in enumerate(((-1.38, -.420, 205), (-1.26, -.44, 250), (-1.10, -.45, 290), (-.84, -.44, 240), (-.66, -.42, 300), (-.52, -.40, 20), (-.54, -.41, 330))):
        pannello(gi(spostata(curva([(0, 0), (.10, .042), (.24, 0), (.10, -.042)]), x, y, g)), fo[k % 2], .016, .050 + .003 * k, smusso=.006)
    targa(.560, -.020, 1.74, 1.000, "bordeaux", "ocra", (("Minerva", CINZEL, .170, 1.44, .280, "crema"), ("bombette · salsiccia", CINZEL, -.230, 1.44, .120, "ocra")))


@insegna("aradeo_palazzo_magro")
def f():
    """Bistrot: il palazzo più stretto di Aradeo: un piano, una finestra, e non ci passa il divano."""
    strada((3.2, 1.8))
    x = -1.120
    pi = vero("sandstone_cracks", .8, tinge=(.90, .80, .60), forza=.3, luce=1.35)
    pannello(rett(.460, 1.560, .01), pi, .070, .010, x=x, y=-.060, smusso=.014)
    pannello(rett(.560, .070, .01), pi, .110, .010, x=x, y=.750, smusso=.020)
    pannello(rett(.520, .040, .01), pi, .096, .010, x=x, y=.700, smusso=.014)
    for y in (.450, .020):
        pannello(rett(.290, .330, .006), pi, .010, .080, x=x, y=y + .010, smusso=.004)
        LUCI.append(sagomato([rett(.130, .260, .004)], .003, acceso((1., .66, .26), .75), .090, .0006, x, y))
        for s in (-1, 1):
            pannello(rett(.062, .270, .006), pittura("bosco", .10), .014, .090, x=x + s * .100, y=y, smusso=.004)
        pannello(rett(.400, .036, .006), pi, .110, .010, x=x, y=y - .170, smusso=.012)
        for k in range(8):
            tubo([(x - .175 + .050 * k, y - .150, .116), (x - .175 + .050 * k, y - .040, .116)], .005, pittura("nero", 0), morbido=False)
        tubo([(x - .190, y - .040, .116), (x + .190, y - .040, .116)], .008, pittura("nero", 0), morbido=False)
    pannello(gi([(x - .110, -.830), (x + .110, -.830), (x + .110, -.480)] + [(x + .110 * math.cos(math.radians(g)), -.480 + .110 * math.sin(math.radians(g))) for g in range(10, 171, 10)] + [(x - .110, -.480)]), pittura("bordeaux", .12, legno=True), .016, .078, smusso=.005)
    targa(.320, .0, 2.10, .920, "bordeaux", "ocra", (("Palazzo", CINZEL, .210, 1.50, .230, "crema"), ("Magro", CINZEL, -.050, None, .230, "crema"), ("cucina salentina", CINZEL, -.310, 1.40, .105, "ocra")))


@insegna("aradeo_sciapo")
def f():
    """Abbigliamento: la bombetta appoggiata sul bastone da passeggio."""
    strada((3.2, 1.55))
    ne = stoffa("nero")
    tubo([(-1.36, -.640, .030), (1.20, -.640, .030), (1.38, -.560, .030), (1.40, -.380, .030), (1.28, -.300, .030)], .034, vero("lacquered_cherry_wood", .5, tinge=(.50, .22, .08), lucido=.6))
    z = pannello(gi([(-.920, -.160)] + [(.920 * math.copysign(abs(math.cos(math.radians(g))) ** .8, math.cos(math.radians(g))), -.160 + .820 * math.sin(math.radians(g)) ** .85) for g in range(180, -1, -5)]), ne, .110, .014, smusso=.052)
    pannello(gi(curva([(-1.34, -.120), (-1.10, -.290), (-.60, -.350), (0, -.365), (.60, -.350), (1.10, -.290), (1.34, -.120), (1.20, -.130), (.94, -.190), (0, -.230), (-.94, -.190), (-1.20, -.130)])), ne, .140, .012, smusso=.030)
    zf = pannello(rett(1.820, .170, .02), stoffa("carminio"), .012, z - .004, y=-.100, smusso=.004)
    piatta("abiti · maglie · jeans", OLEO, 0, -.100, zf, 1.40, .105, pittura("crema", .02, lucido=0))
    piatta("Sciapò", OLEO, 0, .270, z, 1.10, .320, pittura("crema", .05, lucido=0))
    figura_("daisy", .880, .060, z + .004, .230, pittura("giallo", .02), d=.016)


@insegna("aradeo_budino_cafe")
def f():
    """Ristorante: il budino appena sformato, che ancora trema."""
    strada((3.2, 1.65))
    x = -.860
    pannello(ovale(.620, .110, 50), pittura("bianco", .03, lucido=.9), .100, .010, x=x, y=-.640, smusso=.040)
    bu = liscio((.88, .60, .22), .16, .9, .03)
    a = gi(raccorda([(x, -.610), (x + .500, -.610), (x + .340, .360), (x - .340, .360), (x - .500, -.610), (x, -.610)], .12))
    z = pannello(a, bu, .110, .020, smusso=.050)
    for dx in (-.24, -.08, .08, .24):
        tubo([(x + dx * 1.32, -.540, z - .012), (x + dx * 1.1, -.100, z + .001), (x + dx, .250, z - .004)], .008, liscio((.74, .46, .13), .16, .9, 0))
    ca = liscio((.30, .095, .020), .06, 1., .02)
    g = [(x - .370, .300), (x - .385, .150), (x - .330, .060), (x - .270, .150), (x - .200, .180), (x - .130, -.080), (x - .060, -.160), (x + .010, -.060), (x + .060, .160), (x + .140, .180), (x + .200, .040), (x + .260, -.030), (x + .320, .060), (x + .370, .170), (x + .365, .300), (x + .300, .400), (x, .430), (x - .300, .400)]
    pannello(gi(curva(g, True, 5)), ca, .040, z - .018, smusso=.018)
    pannello(poligono(30, .090), pittura("rosso", .03, lucido=.9), .080, .060, x=x, y=.470, smusso=.036)
    tubo([(x, .540, .100), (x + .06, .680, .100), (x + .15, .720, .090)], .010, pittura("bosco", 0))
    for s in (-1, 1):
        for k in (0, 1):
            tubo([(x + s * (.560 + .07 * k), .180, .020), (x + s * (.600 + .07 * k), .020, .020), (x + s * (.560 + .07 * k) + s * .03, -.140, .020)], .012, pittura("bordeaux", 0))
    targa(.700, -.040, 1.44, .960, "petrolio", "crema", (("Budino", OLEO, .230, 1.10, .250, "crema"), ("Cafè", OLEO, -.040, None, .250, "giallo"), ("antipasti · primi · dolci", OLEO, -.330, 1.26, .100, "crema")))


costruisci_tutte()
