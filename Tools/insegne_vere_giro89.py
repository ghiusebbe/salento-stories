"""Le insegne di Nardò, quarta parte (ottantanovesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_bis")
def f():
    """Parrucchiere: il timbro di gomma, col manico di legno, e sotto la parola stampata due volte. La seconda è già più scarica."""
    strada((3.2, 1.6))
    le = vero("oak_veneer_01", .6, luce=1.1)
    sagomato([verso_su(curva([(-1.10, .22), (-1.06, .42), (-.92, .50), (-.86, .58), (-.98, .70), (-.72, .76), (-.46, .70), (-.58, .58), (-.52, .50), (-.38, .42), (-.34, .22)], False, 6))], .110, le, .050, .050)
    pannello(rett(1.36, .200, .04), le, .130, .040, x=-.720, y=.160, smusso=.020)
    pannello(rett(1.30, .060, .01), liscio(col("carminio"), .6, .3, .03), .110, .040, x=-.720, y=.030, smusso=.006)
    scritta("BIS", ALFA, -.720, -.300, .012, 1.30, .460, liscio(col("carminio"), .3, .6, .04), d=.034, smusso=.006)
    sul_muro("BIS", ALFA, .780, -.300, 1.30, .460, pittura("salmone", .30))
    sul_muro("taglio", JOSEFINO, .780, .480, .90, .240, pittura("notte", .05), peso=700)
    sul_muro("piega", JOSEFINO, .780, .200, .80, .220, pittura("notte", .05), peso=700)
    sagomato([rett(2.94, .030, .01)], .010, pittura("notte", .10), .010, .002, 0, -.620)


@insegna("nardo_manioca")
def f():
    """Abbigliamento: la manioca, sbucciata a metà. Sotto la giacca marrone c'è la camicia bianca: elegantissima."""
    strada((3.2, 1.4))
    bu, po = granuloso((.34, .19, .10), (.20, .10, .05), 22, .012, .9), liscio(tinta("#fbf5e6"), .6, .3, .02)
    a = curva([(-1.46, .0), (-1.30, .30), (-.80, .48), (-.10, .54), (.60, .46), (1.10, .28), (1.36, .08), (1.47, -.06), (1.30, -.14), (1.00, -.32), (.40, -.48), (-.40, -.54), (-1.00, -.46), (-1.36, -.26)], True, 9)
    z = pannello(verso_su(a), bu, .120, .012, smusso=.060)
    b = curva([(-1.06, .24), (-.50, .36), (.20, .38), (.80, .28), (1.00, .06), (.84, -.18), (.30, -.34), (-.40, -.40), (-1.00, -.30), (-1.14, -.02)], True, 9)
    zb = pannello(verso_su(b), po, .014, z - .004, smusso=.008)
    for x, y, g in ((-1.26, .10, 80), (-1.30, -.12, 100), (1.20, .02, 60), (-.1, .46, 5), (.5, -.43, 8)):
        sagomato([spostata(rett(.130, .016, .007), x, y, g)], .006, liscio(tinta("#1d0f08"), .9, 0, 0), z - .004, .002)
    piatta("MANIOCA", CHANGO, -.060, .070, zb + .001, 1.76, .300, pittura("bosco", .03))
    piatta("abiti · maglie · jeans", JOSEFINO, -.060, -.200, zb + .001, 1.40, .130, pittura("terracotta", .03), peso=700)
    for x, g, m in ((-.20, 62, "bosco"), (.10, 92, "oliva"), (.36, 120, "bosco")):
        sagomato([goccia(.06 + (x) * .15, .47, .22, .100, g)], .014, liscio(col(m), .4, .5, .02), .040, .004)


@insegna("nardo_hostaria_cortile_santa_lucia")
def f():
    """Ristorante: il cortile visto dal balcone di sopra: quattro tavoli, la pianta, il gatto che aspetta gli avanzi."""
    strada((3.2, 1.6))
    te = [liscio(tinta(c), .8, .2, .06) for c in ("#c0653a", "#a9532d", "#cf7a4a")]
    r = random.Random(3)
    sagomato([rett(2.96, 1.50, .01)], .030, liscio(tinta("#7a3a20"), .9, .1, .05), .012, .004)
    for s in (-1, 1):
        for k in range(28):
            sagomato([rett(.094, .190, .040)], .050, te[r.randrange(3)], .030, .024, -1.43 + .106 * k, s * .645)
        for k in range(11):
            sagomato([rett(.190, .094, .040)], .050, te[r.randrange(3)], .030, .024, s * 1.375, -.50 + .100 * k)
    z = pannello(rett(2.54, 1.08, .01), vero("sandstone_cracks", 1.2, luce=1.25), .010, .030, smusso=.002)
    for x, y, c in ((-1.02, .34, "carminio"), (1.02, .34, "petrolio"), (-1.02, -.34, "petrolio"), (1.02, -.34, "carminio")):
        for a, b in ((0, .165), (0, -.165), (.165, 0), (-.165, 0)):
            sagomato([cerchio(.050, 24)], .020, liscio(col("marrone"), .6, .3, .02), z, .008, x + a, y + b)
        pannello(rett(.230, .230, .01), liscio(col(c), .7, .2, .02), .030, z, x=x, y=y, smusso=.006)
        sagomato([cerchio(.070, 30)], .008, liscio(col("bianco"), .1, .9, 0), z + .030, .003, x, y)
    piatta("Hostaria", LOBSTER, 0, .360, z + .001, 1.00, .240, pittura("carminio", .04))
    piatta("CORTILE", ABRIL, 0, .100, z + .001, 1.50, .230, pittura("notte", .04))
    piatta("SANTA LUCIA", ABRIL, 0, -.160, z + .001, 1.56, .200, pittura("notte", .04))
    piatta("cucina salentina", JOSEFINO, 0, -.390, z + .001, 1.30, .140, pittura("bosco", .04), peso=700)


@insegna("nardo_la_guglia")
def f():
    """Caffetteria: la guglia della piazza, però in cima c'è la tazzina. Il caffè qui lo portano in processione."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", .9, luce=1.2)
    cx = -1.040
    Z = [(.84, .130, -.680), (.70, .100, -.570), (.56, .200, -.420), (.64, .060, -.290), (.44, .200, -.160), (.52, .060, -.030), (.34, .180, .090), (.42, .050, .205), (.24, .130, .295), (.34, .045, .380)]
    for w, h, y in Z:
        sagomato([rett(w, h, .012)], .060 + .09 * w, pi, .014, .014, cx, y)
    for s in (-1, 1):
        for x, y, q in ((.36, -.420, .060), (.28, -.160, .050), (.22, .090, .042)):
            borchia(cx + s * x, y + .02, .060, q, pi)
            borchia(cx + s * x, y - .06, .060, q * .7, pi)
    for y, q in ((-.42, .060), (-.16, .050), (.09, .040)):
        sagomato([ovale(q, q * 1.25, 30)], .012, liscio(col("petrolio"), .4, .4, .02), .124, .004, cx, y)
    bi = liscio(col("bianco"), .1, .95, .01)
    sagomato([ovale(.170, .020, 40)], .060, bi, .050, .012, cx, .420)
    tubo([(cx + .10, .62, .080), (cx + .19, .60, .080), (cx + .18, .52, .080), (cx + .08, .49, .080)], .016, bi)
    sagomato([verso_su(raccorda([(cx - .135, .650), (cx + .135, .650), (cx + .070, .430), (cx - .070, .430), (cx - .135, .650)], .02)[:-1])], .080, bi, .040, .022)
    scritta("La Guglia", OLEO, .480, .260, .012, 1.90, .440, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.006)
    sul_muro("caffè · cornetti", JOSEFINO, .480, -.220, 1.50, .190, pittura("bosco", .05), peso=700)
    sul_muro("pasticciotti", JOSEFINO, .480, -.500, 1.16, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_santi_e_furfanti")
def f():
    """Bar: le manette, ma uno dei due anelli è un'aureola. Dipende da chi dei due paga da bere."""
    strada((3.2, 1.6))
    ac, oro = metallo("alluminio", .15, .1, .2), acceso((1., .74, .20), .9)
    tubo([(-.920 + .400 * math.cos(t), .330 + .330 * math.sin(t), .080) for t in [2 * math.pi * k / 50 for k in range(50)]], .040, oro, True)
    e = [(.920 + a, .330 + b) for a, b in ovale(.420, .360, 70)]
    i = [(.920 + a, .330 + b) for a, b in ovale(.315, .255, 70)]
    sagomato([e, i[::-1]], .080, ac, .030, .020)
    for k in range(9):
        g = math.radians(200 + 11 * k)
        sagomato([spostata([(-.016, -.020), (.016, -.020), (0, .030)], .920 + .310 * math.cos(g), .330 + .250 * math.sin(g), math.degrees(g) + 90)], .060, ac, .034, .002)
    pannello(rett(.240, .300, .04), ac, .110, .024, x=.560, y=.330, smusso=.016)
    sagomato([cerchio(.030, 20)], .004, liscio((.02, .02, .02), .9, 0, 0), .134, .0005, .560, .360)
    sagomato([rett(.022, .070, .004)], .004, liscio((.02, .02, .02), .9, 0, 0), .134, .0005, .560, .315)
    for k in range(6):
        x = -.420 + .165 * k
        if k % 2:
            sagomato([rett(.200, .046, .022)], .030, ac, .070, .010, x, .330)
        else:
            sagomato([ovale(.105, .060, 40), ovale(.070, .028, 40)[::-1]], .030, ac, .050, .008, x, .330)
    scritta("Santi", LOBSTER, -.860, -.360, .012, 1.00, .340, liscio(tinta("#c98f12"), .2, .7, .04), d=.038, smusso=.006)
    scritta("e", LOBSTER, -.170, -.380, .012, .18, .200, liscio(col("bordeaux"), .2, .7, .04), d=.034, smusso=.004)
    scritta("Furfanti", LOBSTER, .720, -.360, .012, 1.44, .340, liscio(col("ardesia"), .2, .7, .04), d=.038, smusso=.006)
    sul_muro("aperitivi · musica", JOSEFINO, 0, -.680, 1.60, .150, pittura("bosco", .05), peso=700)


@insegna("nardo_tega")
def f():
    """Calzature: lo zoccolo di legno, con la fascia di cuoio e le borchie. In casa si sente arrivare da tre stanze prima."""
    strada((3.2, 1.5))
    le, sc = vero("oak_veneer_01", .9, luce=1.05), vero("dark_wood", .6, luce=1.2)
    a = raccorda([(-1.44, -.18), (-1.10, -.02), (-.20, .0), (.60, .18), (1.20, .34), (1.42, .30), (1.40, -.68), (.72, -.68), (.60, -.34), (-.20, -.44), (-.50, -.68), (-1.16, -.68), (-1.42, -.44), (-1.44, -.18)], .07)[:-1]
    z = pannello(verso_su(a), le, .130, .012, smusso=.035)
    b = curva([(-1.20, -.14), (-1.10, .34), (-.74, .66), (-.20, .70), (.30, .54), (.46, .30), (.40, .02), (-.10, -.12), (-.70, -.14)], True, 9)
    zb = pannello(verso_su(b), vero("brown_leather", .8, luce=1.2), .160, .014, smusso=.050)
    cuciti(largo_(verso_su(b), -.050), liscio(col("crema"), .6, .3, 0), zb - .002, .055, .005)
    for k in range(8):
        borchia(-1.06 + .20 * k, -.150 + (.0 if k < 5 else .07 * (k - 4)), .146, .028, metallo("ottone", .12))
    piatta("TEGA", ALFA, -.380, .270, zb + .002, 1.18, .360, pittura("crema", .03))
    sul_muro("scarpe", JOSEFINO, 1.060, .620, .72, .190, pittura("bosco", .05), peso=700)
    piatta("borse", JOSEFINO, .960, .0, z + .002, .60, .190, pittura("nero", .06), peso=700)


@insegna("nardo_senzafretta")
def f():
    """Bar: la tartaruga. Il cocktail arriva quando arriva, e comunque prima di lei."""
    strada((3.2, 1.6))
    pe, gu, sc = liscio(tinta("#8fb35a"), .5, .4, .03), liscio(tinta("#6d4a22"), .25, .75, .03), liscio(tinta("#97692f"), .25, .75, .03)
    for x, g in ((-.86, 10), (-.50, -6), (.52, 8), (.90, -10)):
        sagomato([spostata(rett(.290, .330, .09), x, -.560, g)], .070, pe, .014, .030)
    sagomato([goccia(-1.06, -.36, .40, .150, 196)], .050, pe, .014, .020)
    sagomato([verso_su(curva([(.94, -.40), (1.10, .0), (1.12, .26), (1.28, .38), (1.44, .30), (1.47, .10), (1.38, -.06), (1.30, -.30), (1.16, -.50)], True, 8))], .080, pe, .012, .034)
    borchia(1.340, .210, .096, .026, liscio((.02, .02, .02), .05, 1., 0))
    a = [(-.06 + 1.16 * math.cos(t), -.440 + 1.16 * math.sin(t) ** .9) for t in [math.pi * k / 70 for k in range(71)]]
    z = pannello(verso_su(a), gu, .140, .020, smusso=.070)
    for p in (poligono(6, .250, 30), ):
        for x, y, w in ((-.06, .470, 1.0), (-.58, .300, .8), (.46, .300, .8)):
            sagomato([[(x + u * w, y + v * w * .74) for u, v in p]], .010, sc, z - .002, .004)
    sagomato([rett(2.46, .130, .06)], .170, sc, .016, .030, -.060, -.430)
    piatta("Senzafretta", LILITA, -.060, -.010, z + .002, 1.84, .300, pittura("crema", .03))
    piatta("cocktail · stuzzichini", JOSEFINO, -.060, -.270, z + .002, 1.50, .140, pittura("giallo", .03), peso=700)


@insegna("nardo_bronzo_oro")
def f():
    """Gioielleria: la moneta di due metalli, l'anello di bronzo e il cuore d'oro. Testa vinci tu, croce paga chi sposi."""
    strada((3.2, 1.6))
    br, oro = metallo("rame", .30, .3, .3), metallo("oro", .10, .1, .1)
    cx = 0
    e, m, i = ovale(1.47, .750, 110), ovale(1.08, .500, 100), ovale(1.38, .690, 110)
    sagomato([e, m[::-1]], .090, br, .012, .016)
    sagomato([e, i[::-1]], .020, br, .100, .008)
    z = pannello(m, liscio(tinta("#6a1a2c"), .3, .6, .03), .084, .012, smusso=.006)
    sagomato([ovale(1.08, .500, 100), ovale(1.02, .450, 100)[::-1]], .024, oro, z, .010)
    for k in range(72):
        g = 2 * math.pi * k / 72
        sagomato([spostata(rett(.060, .012, .004), 1.425 * math.cos(g), .720 * math.sin(g), math.degrees(g))], .006, br, .118, .002)
    for s in (-1, 1):
        figura_("laurels", s * 1.230, 0, .102, .170, oro, d=.012)
    scritta("Bronzo & Oro", ABRIL, 0, .110, z, 1.70, .300, oro, d=.020, smusso=.004)
    piatta("gioielli · orologi", JOSEFINO, 0, -.180, z + .001, 1.40, .150, pittura("crema", .03), peso=700)


@insegna("nardo_infometa")
def f():
    """Elettronica: la barra del caricamento, ferma a metà dal 2011. Il signore ha detto di non toccare niente."""
    strada((3.2, 1.5))
    z = pannello(rett(2.92, 1.40, .05), liscio(tinta("#d9dbe0"), .4, .5, .04), .080, .012, smusso=.016)
    zt = pannello(rett(2.84, .220, .02), liscio(col("blu"), .3, .6, .03), .008, z, y=.550, smusso=.002)
    piatta("attendere...", PIXEL, -.800, .550, zt + .0006, 1.10, .110, pittura("bianco", .02))
    for k, c in enumerate(("#c8cad0", "#c8cad0", "#d9402f")):
        pannello(rett(.150, .140, .01), liscio(tinta(c), .4, .5, .02), .008, zt, x=.960 + .170 * k, y=.550, smusso=.003)
    piatta("InfoMetà", AUDIO, 0, .170, z + .001, 2.40, .320, pittura("notte", .03))
    zb = pannello(rett(2.60, .300, .02), liscio(col("bianco"), .4, .5, .02), .006, z, y=-.220, smusso=.002)
    sagomato([rett(2.60, .300, .02), rett(2.56, .260, .01)[::-1]], .014, liscio(tinta("#8b8f99"), .4, .5, .02), z, .003, 0, -.220)
    for k in range(8):
        sagomato([rett(.130, .220, .01)], .010, liscio(col("verde"), .2, .7, .02), zb, .003, -1.190 + .155 * k, -.220)
    piatta("50%", OSWALD, .640, -.225, zb + .001, .50, .180, pittura("notte", .03), peso=700)
    piatta("elettronica · casa", JOSEFINO, 0, -.540, z + .001, 1.70, .160, pittura("carminio", .03), peso=700)


@insegna("nardo_la_volpe_spelacchiata")
def f():
    """Ristorante: la coda della volpe, con le chiazze senza pelo. Anche lei ha avuto i suoi anni, e i suoi pollai."""
    strada((3.2, 1.6))
    r = random.Random(8)
    a = curva([(-1.46, -.56), (-1.20, -.30), (-.80, .18), (-.20, .58), (.50, .68), (1.06, .50), (1.34, .22), (1.47, -.10), (1.20, -.34), (.70, -.52), (.0, -.58), (-.60, -.60), (-1.10, -.66)], True, 9)
    ro = [granuloso(p, q, 70, .008, .95) for p, q in (((.84, .36, .10), (.68, .26, .06)), ((.74, .28, .07), (.58, .20, .05)), ((.97, .93, .84), (.88, .82, .72)))]
    z = pannello(verso_su(a), ro[0], .110, .012, smusso=.050)
    n = len(a)
    for k in range(0, n, 1):
        x, y = a[k]
        u, v = a[(k + 1) % n], a[k - 1]
        t = math.atan2(v[1] - u[1], v[0] - u[0])
        nx, ny = -math.sin(t), math.cos(t)
        if x < -1.2:
            continue
        g = math.degrees(math.atan2(ny, nx))
        cx_, cy_ = x - .07 * nx, y - .07 * ny
        g2 = (g if abs(g) < 90 else g) * .55
        l = .13
        if abs(cx_ + l * math.cos(math.radians(g2))) < 1.50 and abs(cy_ + l * math.sin(math.radians(g2))) < .77:
            sagomato([goccia(cx_, cy_, l, .080, g2)], .060, ro[2] if x > 1.0 else ro[k % 2], .020 + .002 * (k % 5), .014)
    for x, y, w, h in ((.66, .48, .150, .070), (-.72, -.48, .130, .060), (1.00, .02, .110, .150), (-.98, -.30, .090, .070)):
        sagomato([verso_su(curva([(x + w * (1 + .18 * math.sin(5 * t)) * math.cos(t), y + h * (1 + .15 * math.cos(4 * t)) * math.sin(t)) for t in [2 * math.pi * k / 14 for k in range(14)]], True, 4))], .008, liscio(tinta("#efbfa0"), .6, .3, .02), z - .004, .003)
        for k in range(3):
            tubo([(x - .04 + .04 * k, y - .02, z + .004), (x - .03 + .05 * k, y + .05, z + .020)], .004, ro[1], morbido=False)
    piatta("La Volpe", LOBSTER, .060, .240, z + .004, 1.20, .330, pittura("crema", .03))
    piatta("Spelacchiata", LOBSTER, .060, -.110, z + .004, 1.50, .290, pittura("crema", .03))
    piatta("cucina di casa", JOSEFINO, .060, -.380, z + .004, 1.10, .140, pittura("notte", .03), peso=700)


@insegna("nardo_jazzy_town")
def f():
    """Ristorante: il contrabbasso coricato, che fa da bancone. Quando attacca l'assolo, la pasta è già scotta."""
    strada((3.2, 1.5))
    le, sc = vero("lacquered_cherry_wood", .9, luce=1.2), liscio((.05, .035, .03), .3, .7, .03)
    a = curva([(-1.44, .0), (-1.40, .42), (-1.10, .66), (-.70, .62), (-.46, .44), (-.20, .42), (.02, .54), (.34, .52), (.56, .30), (.72, .09), (.72, -.09), (.56, -.30), (.34, -.52), (.02, -.54), (-.20, -.42), (-.46, -.44), (-.70, -.62), (-1.10, -.66), (-1.40, -.42)], True, 8)
    z = pannello(verso_su(a), le, .110, .012, smusso=.030)
    sagomato([largo_(verso_su(a), -.035), largo_(verso_su(a), -.047)[::-1]], .002, pittura("nero", .05), z - .002, .0004)
    sagomato([rett(.700, .120, .01)], .110, sc, .030, .010, 1.000, 0)
    tubo([(1.34, 0, .085), (1.44, .06, .085), (1.47, -.02, .085), (1.42, -.07, .085)], .040, le)
    for s in (-1, 1):
        for x in (1.22, 1.34):
            sagomato([rett(.030, .170, .01)], .030, sc, .070, .008, x, s * .130)
            borchia(x, s * .230, .085, .032, metallo("ottone", .12))
        tubo([(-.66, s * .50, z + .002), (-.56, s * .44, z + .002), (-.40, s * .40, z + .002), (-.30, s * .33, z + .002)], .014, sc)
    for k in range(4):
        y = -.036 + .024 * k
        tubo([(.62, y, .145), (1.34, y, .145)], .0045, metallo("alluminio", .1), morbido=False)
    piatta("JAZZY", RIGHTEOUS, -.480, .190, z + .002, 1.30, .280, pittura("crema", .03))
    piatta("TOWN", RIGHTEOUS, -.480, -.110, z + .002, 1.10, .260, pittura("giallo", .03))
    sul_muro("cucina", JOSEFINO, 1.060, -.440, .66, .170, pittura("bordeaux", .05), peso=700)
    sul_muro("salentina", JOSEFINO, 1.060, -.650, .76, .160, pittura("bordeaux", .05), peso=700)


@insegna("nardo_la_guglia_2")
def f():
    """Pizzeria: la guglia fatta di spicchi, uno sull'altro, che per finirla ci hanno messo un secolo e duecento margherite."""
    strada((3.2, 1.6))
    cr, po, mo = liscio(tinta("#c98a42"), .6, .4, .03), liscio(col("carminio"), .3, .6, .02), liscio(tinta("#fff3cf"), .4, .5, .02)
    cx = 1.020
    for k, (w, h, y) in enumerate(((.90, .62, -.740), (.72, .56, -.400), (.54, .50, -.080), (.36, .46, .230))):
        zz = .012 + .014 * k
        sagomato([verso_su(raccorda([(cx - w / 2, y), (cx + w / 2, y), (cx, y + h), (cx - w / 2, y)], .02)[:-1])], .050, mo, zz, .010)
        sagomato([rett(w + .07, .100, .045)], .090, cr, zz, .030, cx, y + .050)
        for u, v in ((-.18, .22), (.16, .24), (0, .45)):
            sagomato([cerchio(.050 * (w + .3), 24)], .010, po, zz + .050, .003, cx + u * w, y + v * h + .04)
        sagomato([goccia(cx + .02 * w, y + .33 * h, .11 * (w + .3), .055 * (w + .3), 30 + 50 * k)], .008, liscio(col("verde"), .4, .5, 0), zz + .052, .002)
    borchia(cx, .700, .060, .045, metallo("oro", .1))
    scritta("La Guglia", RYE, -.540, .280, .012, 1.86, .420, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.005)
    sul_muro("cucina", JOSEFINO, -.540, -.180, 1.00, .230, pittura("bosco", .05), peso=700)
    sul_muro("salentina", JOSEFINO, -.540, -.480, 1.24, .230, pittura("bosco", .05), peso=700)


@insegna("nardo_chiara_e_tonda")
def f():
    """Estetica: il pompelmo, tondo e chiaro: dicono che faccia miracoli sulla pelle."""
    strada((3.2, 1.6))
    for s in (-1, 1):
        x = s * 1.040
        sagomato([cerchio(.440, 80)], .080, liscio(tinta("#f4b942"), .4, .5, .03), .012, .030, x, .0)
        sagomato([cerchio(.405, 80)], .006, liscio(tinta("#fdf2d6"), .5, .4, .01), .090, .002, x, .0)
        for k in range(10):
            g = 36 * k
            p = raccorda([(.060, 0), (.350, .100), (.370, 0), (.350, -.100), (.060, 0)], .020)[:-1]
            sagomato([spostata(verso_su(p), x, 0, g)], .016, liscio(tinta("#f28f84" if k % 2 else "#ee7f78"), .1, .9, .01), .095, .007)
    z = pannello(cerchio(.740, 110), liscio(tinta("#fbe3e6"), .15, .85, .02), .130, .020, smusso=.050)
    sagomato([cerchio(.650, 110), cerchio(.635, 110)[::-1]], .002, pittura("rosa", .03), z - .001, .0005)
    piatta("Chiara", PACIFICO, 0, .270, z + .002, .90, .300, pittura("bordeaux", .02))
    piatta("e Tonda", PACIFICO, 0, -.060, z + .002, 1.06, .290, pittura("bordeaux", .02))
    piatta("bellezza", JOSEFINO, 0, -.310, z + .002, .70, .120, pittura("fucsia", .02), peso=700)
    piatta("benessere", JOSEFINO, 0, -.450, z + .002, .66, .105, pittura("fucsia", .02), peso=700)


@insegna("nardo_mocassino")
def f():
    """Calzature: il mocassino del nonno, di profilo, con la frangia. Niente lacci: si entra, si esce, e via."""
    strada((3.2, 1.5))
    pe, su = vero("brown_leather", .8, luce=1.25), liscio((.07, .045, .035), .5, .4, .04)
    sagomato([verso_su(raccorda([(-1.46, -.52), (1.20, -.52), (1.47, -.42), (1.44, -.58), (1.10, -.66), (-.70, -.66), (-.80, -.70), (-1.44, -.70), (-1.46, -.52)], .03)[:-1])], .150, su, .012, .010)
    a = curva([(-1.44, -.54), (-1.46, -.10), (-1.38, .30), (-1.20, .34), (-.80, .14), (-.20, .12), (.10, .34), (.34, .40), (.70, .16), (1.16, -.06), (1.42, -.24), (1.46, -.44), (1.30, -.54), (.2, -.56), (-.9, -.56)], True, 9)
    z = pannello(verso_su(a), pe, .130, .012, smusso=.045)
    for k in range(9):
        x = -.02 + .066 * k
        y = .30 - .018 * k
        sagomato([verso_su([(x - .030, y), (x + .030, y), (x + .050 + .03, y - .24), (x + .005 + .02, y - .24)])], .014, vero("brown_leather", .5, luce=.8), z - .010 + .001 * (k % 2), .003)
    tubo([(-.02, .31, z + .004), (.24, .30, z + .010), (.56, .15, z + .004)], .024, vero("brown_leather", .5, luce=.8))
    tubo([(-1.30, .22, z - .014), (-.84, .06, z - .004), (-.30, .02, z - .004)], .007, liscio(col("crema"), .6, .3, 0))
    piatta("Mocassino", LOBSTER, -.140, -.220, z + .002, 1.90, .340, pittura("crema", .03))
    sul_muro("scarpe · sandali", JOSEFINO, -.560, .560, 1.70, .200, pittura("bordeaux", .05), peso=700)


@insegna("nardo_umbria_group")
def f():
    """Abbigliamento: l'ombrello chiuso, lungo tre metri, col manico di bambù. Se lo porti non piove: è provato."""
    strada((3.2, 1.2))
    st = [stoffa(c, .05, .03) for c in ("bosco", "verde")]
    a = raccorda([(-1.10, .0), (-1.00, .16), (.62, .44), (.74, .36), (.74, -.36), (.62, -.44), (-1.00, -.16), (-1.10, .0)], .04)[:-1]
    z = pannello(verso_su(a), st[0], .110, .014, smusso=.040)
    for s in (-1, 1):
        sagomato([verso_su([(-.96, s * .125), (.66, s * .40), (.66, s * .25), (-.96, s * .07)])], .010, st[1], z - .010, .004)
    for y in (-.36, -.18, 0, .18, .36):
        tubo([(.72, y, .070), (.84, y * .96, .070)], .012, metallo("alluminio", .12), morbido=False)
    tubo([(-1.06, 0, .070), (-1.47, 0, .070)], .020, metallo("ottone", .15), morbido=False)
    le = vero("oak_veneer_01", .4, luce=1.05)
    tubo([(.74, 0, .070), (1.10, 0, .070), (1.28, .02, .070), (1.42, .14, .070), (1.44, .32, .070), (1.32, .44, .070), (1.18, .38, .070)], .045, le)
    for x in (.88, 1.04, 1.18):
        sagomato([rett(.022, .110, .008)], .020, le, .090, .006, x, .005)
    piatta("UMBRIA", ABRIL, .010, .095, z + .002, 1.20, .250, pittura("crema", .03))
    piatta("Group", LOBSTER, .200, -.140, z + .002, .66, .190, pittura("giallo", .03))
    sul_muro("abiti · maglie · jeans", JOSEFINO, -.120, -.510, 1.60, .140, pittura("bordeaux", .05), peso=700)


@insegna("nardo_brutti_monelli")
def f():
    """Giocattoli: la scatola a sorpresa, e dal coperchio è saltato fuori un guantone. Sono stati loro, tutti e due."""
    strada((3.2, 1.6))
    r = random.Random(1)
    sc = vero("lacquered_cherry_wood", .8, luce=1.25)
    z = pannello(rett(1.90, .780, .03), sc, .130, .012, x=-.500, y=-.340, smusso=.016)
    for y in (.030, -.710):
        sagomato([rett(1.98, .070, .02)], .150, liscio(col("giallo"), .25, .7, .03), .012, .012, -.500, y)
    sagomato([verso_su([(-1.44, .080), (.44, .080), (.30, .34), (-1.30, .34)])], .050, liscio(col("petrolio"), .3, .6, .03), .012, .010)
    for k in range(7):
        sagomato([ovale(.250, .055, 50), ovale(.205, .025, 50)[::-1]], .030, liscio(tinta("#e2571f"), .2, .8, .02), .066 + .006 * k, .010, .56 + .062 * k, .20 + .052 * k)
    gu = liscio(col("carminio"), .2, .85, .03)
    pannello(rett(.400, .400, .16), gu, .100, .110, x=1.200, y=.520, smusso=.060)
    pannello(spostata(rett(.130, .250, .06), 1.030, .480, -24), gu, .070, .190, smusso=.040)
    pannello(spostata(rett(.110, .300, .03), 1.010, .440, -50), liscio(col("crema"), .3, .6, .02), .070, .100, smusso=.020)
    sul_muro("giochi", JOSEFINO, 1.060, -.260, .74, .220, pittura("bosco", .05), peso=700)
    sul_muro("giocattoli", JOSEFINO, 1.060, -.530, .82, .190, pittura("bosco", .05), peso=700)
    piatta("Brutti &", LILITA, -.500, -.160, z + .002, 1.40, .280, pittura("giallo", .03))
    piatta("Monelli", LILITA, -.500, -.500, z + .002, 1.50, .300, pittura("crema", .03))


@insegna("nardo_chiara_di_porimeno")
def f():
    """Panificio: la frusta con la chiara montata a neve. Se la giri a testa in giù e non cade, Chiara ti sposa."""
    strada((3.2, 1.05))
    ac = metallo("alluminio", .10, .05, .1)
    ma = liscio(col("petrolio"), .3, .7, .03)
    for k, w in enumerate((.420, .300, .180, .060)):
        for s in (-1, 1):
            tubo([(-.30, s * .030, .070), (-.62, s * w * .80, .070 + .01 * k), (-1.06, s * w, .070 + .01 * k), (-1.38, s * w * .60, .070 + .01 * k), (-1.47, 0, .070 + .01 * k)], .011, ac)
    ne = liscio(tinta("#fffdf6"), .5, .5, 0)
    sagomato([verso_su(curva([(-1.44, .02), (-1.36, .28), (-1.10, .38), (-.86, .30), (-.70, .10), (-.74, -.14), (-.92, -.32), (-1.20, -.36), (-1.40, -.20)], True, 8))], .080, ne, .040, .040)
    for x, y, q in ((-1.20, .18, .15), (-.96, .10, .14), (-1.14, -.14, .16), (-1.34, -.02, .10), (-.90, -.12, .11)):
        borchia(x, y, .120, q, ne)
    z = pannello(rett(1.80, .560, .22), ma, .110, .014, x=.560, y=.020, smusso=.040)
    sagomato([rett(.120, .330, .03)], .130, ac, .014, .020, -.330, .020)
    piatta("Chiara", LOBSTER, .020, .070, z + .002, .74, .280, pittura("crema", .03))
    piatta("di Porimeno", LOBSTER, .900, .060, z + .002, .94, .240, pittura("crema", .03))
    piatta("pane · friselle · pizzi", JOSEFINO, .540, -.170, z + .002, 1.36, .105, pittura("giallo", .03), peso=700)


@insegna("nardo_naiade")
def f():
    """Profumeria: l'anfora della ninfa, coricata, che versa. Nelle fonti esce acqua: qui esce acqua di colonia."""
    strada((3.2, 1.1))
    te = liscio(tinta("#c9693c"), .5, .4, .05)
    ne = pittura("nero", .05)
    a = curva([(-.98, .0), (-.90, .20), (-.40, .42), (.10, .44), (.56, .30), (.80, .14), (1.10, .13), (1.16, .20), (1.16, -.20), (1.10, -.13), (.80, -.14), (.56, -.30), (.10, -.44), (-.40, -.42), (-.90, -.20)], True, 9)
    a = [(-x - .30, y) for x, y in a]
    z = pannello(verso_su(a), te, .120, .012, smusso=.050)
    for s in (-1, 1):
        tubo([(-1.36, s * .14, .070), (-1.26, s * .36, .070), (-1.02, s * .42, .070), (-.84, s * .32, .070)], .030, te)
    sagomato([rett(.070, .300, .02)], .120, te, .014, .020, .700, 0)
    for x in (.46, .54):
        sagomato([rett(.022, .50 if x < .5 else .40, .002)], .001, ne, z, .0002, x, 0)
    piatta("NAIADE", MARCELLUS, -.300, .070, z + .002, 1.24, .260, ne, grasso=.008)
    piatta("profumi", JOSEFINO, -.300, -.200, z + .002, .66, .130, pittura("crema", .03), peso=700)
    ac = [liscio(tinta(c), .03, 1., 0) for c in ("#6fc2dc", "#a9dfec")]
    sagomato([verso_su(curva([(-1.44, .12), (-1.47, .0), (-1.46, -.20), (-1.40, -.46), (-1.30, -.50), (-1.26, -.30), (-1.34, -.06), (-1.38, .10)], True, 7))], .030, ac[0], .020, .012)
    sagomato([verso_su(curva([(-1.44, -.44), (-1.0, -.48), (-.3, -.455), (.3, -.49), (.9, -.455), (1.20, -.49), (.9, -.525), (-.9, -.525), (-1.40, -.52)], True, 7))], .030, ac[0], .020, .010)
    sul_muro("cosmesi", JOSEFINO, 1.100, .0, .66, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_risto_pinsa_di_marulli_giova")
def f():
    """Ristorante: la pala del forno, di legno, con sopra la pinsa. Il manico è lungo, così il pizzaiolo resta fresco."""
    strada((3.2, 1.05))
    le = vero("wood_table", .9, luce=1.25)
    a = raccorda([(-1.46, .0), (-1.38, .30), (-1.10, .48), (.50, .48), (.72, .26), (.86, .080), (1.47, .070), (1.47, -.070), (.86, -.080), (.72, -.26), (.50, -.48), (-1.10, -.48), (-1.38, -.30), (-1.46, .0)], .06)[:-1]
    z = pannello(verso_su(a), le, .060, .012, smusso=.014)
    cr = granuloso((.90, .68, .38), (.68, .42, .18), 16, .012, .8)
    p = curva([(-1.30, .0), (-1.20, .28), (-.80, .38), (-.30, .35), (.20, .39), (.50, .26), (.60, .0), (.48, -.28), (.10, -.38), (-.40, -.35), (-.90, -.39), (-1.22, -.26)], True, 9)
    zp = pannello(verso_su(p), cr, .050, z, smusso=.026)
    zs = pannello(largo_(verso_su(p), -.075), liscio(col("carminio"), .3, .6, .02), .008, zp - .004, smusso=.003)
    for x, y, g in ((-1.08, .14, 40), (.38, .16, 120), (.34, -.20, 30), (-1.02, -.20, 150)):
        sagomato([goccia(x, y, .15, .080, g)], .006, liscio(col("verde"), .4, .5, 0), zs, .002)
    piatta("RISTO", LILITA, -.360, .140, zs + .001, .80, .200, pittura("crema", .02))
    piatta("PINSA", LILITA, -.360, -.110, zs + .001, 1.16, .250, pittura("giallo", .02))
    sul_muro("cucina", JOSEFINO, 1.140, .290, .60, .170, pittura("bordeaux", .05), peso=700)
    sul_muro("salentina", JOSEFINO, 1.130, -.270, .66, .150, pittura("bordeaux", .05), peso=700)
    sagomato([cerchio(.026, 20)], .002, liscio((.05, .03, .02), .9, 0, 0), z - .001, .0005, 1.390, 0)


@insegna("nardo_spegni_e_riaccendi")
def f():
    """Elettronica: il martello da tecnico, con scritto sopra il metodo. Prima si spegne e si riaccende. Poi, semmai, il martello."""
    strada((3.2, 1.1))
    le, ac = vero("coated_pine_02", .8, luce=1.15), metallo("ferro", .25, .2, .4)
    a = raccorda([(-.80, .250), (1.20, .250), (1.46, .190), (1.46, -.190), (1.20, -.250), (-.80, -.250), (-.80, .250)], .06)[:-1]
    z = pannello(verso_su(a), liscio(col("carminio"), .3, .6, .04), .110, .014, smusso=.040)
    sagomato([verso_su(raccorda([(-1.22, .50), (-.84, .50), (-.80, .34), (-.80, -.20), (-.86, -.44), (-1.00, -.52), (-1.10, -.50), (-1.20, -.20), (-1.22, .50)], .03)[:-1])], .150, ac, .012, .020)
    sagomato([rett(.460, .110, .03)], .170, ac, .012, .020, -1.030, .470)
    piatta("SPEGNI", OSWALD, -.040, .085, z + .002, .94, .210, pittura("crema", .03), peso=700)
    piatta("E", OSWALD, .560, .085, z + .002, None, .130, pittura("giallo", .03), peso=700)
    piatta("RIACCENDI", OSWALD, .330, -.120, z + .002, None, .180, pittura("crema", .03), peso=700)
    sul_muro("computer", JOSEFINO, -.060, .400, 1.00, .160, pittura("notte", .05), peso=700)
    sul_muro("riparazioni", JOSEFINO, .500, -.400, 1.20, .160, pittura("notte", .05), peso=700)


costruisci_tutte()
