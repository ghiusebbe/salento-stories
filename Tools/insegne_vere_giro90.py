"""Le insegne di Nardò, quinta parte (novantesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("nardo_giuquattro")
def f():
    """Pub: la pulsantiera dell'ascensore, che va solo giù. Quarto piano sotto terra: birra a dodici gradi e niente campo."""
    strada((3.2, 1.6))
    ac = metallo("alluminio", .28, .15, .3)
    z = pannello(rett(2.94, 1.52, .08), ac, .060, .012, smusso=.016)
    zd = pannello(rett(1.84, .660, .03), liscio((.03, .03, .035), .15, .9, .02), .012, z, x=-.460, y=.330, smusso=.004)
    lu = acceso((1., .22, .06), 1.6)
    piatta("GIUQUATTRO", OSWALD, -.300, .330, zd + .001, 1.36, .330, lu, peso=700)
    for k in range(3):
        y = .46 - .13 * k
        sagomato([verso_su([(-1.290, y), (-1.190, y - .10), (-1.090, y), (-1.090, y - .045), (-1.190, y - .145), (-1.290, y - .045)])], .002, lu, zd, .0003)
    for k, t in enumerate(("0", "-1", "-2", "-3", "-4", "!")):
        x, y = .735 + .280 * (k % 3), (.460, .140)[k // 3]
        sagomato([cerchio(.125, 40), cerchio(.100, 40)[::-1]], .030, metallo("ottone", .15), z, .006, x, y)
        sagomato([cerchio(.098, 40)], .022, acceso((1., .55, .12), .9) if t == "-4" else liscio(col("bianco"), .2, .8, .03), z, .006, x, y)
        piatta(t, OSWALD, x, y, z + .023, None, .100, pittura("nero", .03), peso=700)
    zt = pannello(rett(2.66, .430, .02), liscio(col("bordeaux"), .3, .6, .04), .008, z, y=-.440, smusso=.002)
    piatta("birre artigianali", JOSEFINO, 0, -.440, zt + .001, 2.20, .230, pittura("crema", .03), peso=700)
    for x in (-1.38, 1.38):
        for y in (-.67, .67):
            bullone(x, y, z, .026, ac)


@insegna("nardo_capitello")
def f():
    """Arredamento: il tavolino di vetro appoggiato su un capitello corinzio. L'originale del tempio, dicono. Il tempio no."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", 1.0, luce=1.3)
    zt = pannello(rett(2.94, .330, .03), liscio(tinta("#1f4a46"), .06, .98, .02), .210, .012, y=.580, smusso=.016)
    piatta("CAPITELLO", CINZEL, 0, .580, zt + .001, 2.00, .220, pittura("crema", .02), grasso=.008)
    sagomato([verso_su(curva([(-.86, .575), (-.80, .44), (0, .47), (.80, .44), (.86, .575)], False, 8))], .150, pi, .012, .014)
    sagomato([verso_su(curva([(-.70, .44), (-.52, .10), (-.44, -.34), (.44, -.34), (.52, .10), (.70, .44)], False, 7))], .100, pi, .012, .030)
    for s in (-1, 1):
        sp = [(s * (.690 + .0) + .135 * math.exp(-.16 * t) * math.cos(t) * s, .330 + .135 * math.exp(-.16 * t) * math.sin(t), .130) for t in [.35 * k for k in range(26)]]
        tubo(sp, .030, pi)
    for riga, y, n, w in ((0, -.04, 4, .270), (1, -.26, 5, .225)):
        for k in range(n):
            x = (k - (n - 1) / 2) * (1.04 - .16 * riga) / n * 1.05
            sagomato([verso_su(curva([(x - w * .42, y - .14), (x - w * .52, y + .04), (x - w * .30, y + .14), (x, y + .24), (x + w * .30, y + .14), (x + w * .52, y + .04), (x + w * .42, y - .14)], False, 5))], .050, pi, .090 + .030 * riga + .004 * (k % 2), .022)
            tubo([(x, y - .12, .142 + .034 * riga), (x, y + .17, .142 + .034 * riga)], .010, pi, morbido=False)
    sagomato([rett(1.04, .090, .03)], .150, pi, .012, .024, 0, -.380)
    for k in range(7):
        sagomato([rett(.110, .320, .04)], .120, pi, .012, .030, -.384 + .128 * k, -.580)
    for s, u in ((-1, "mobili"), (1, "arredo")):
        sul_muro(u, JOSEFINO, s * 1.060, .020, .80, .230, pittura("notte", .05), peso=700)


@insegna("nardo_la_sete")
def f():
    """Abbigliamento: la borraccia, col fodero di jeans e i bottoni. L'acqua è finita, lo stile no."""
    strada((3.2, 1.5))
    al = metallo("alluminio", .25, .2, .3)
    je = granuloso((.16, .28, .48), (.09, .17, .33), 120, .004, .95)
    sagomato([rett(.340, .300, .04)], .100, al, .030, .030, 1.220, 0)
    sagomato([rett(.160, .380, .05)], .120, liscio(col("nero"), .3, .7, .03), .024, .030, 1.390, 0)
    for k in range(4):
        sagomato([ovale(.030, .020, 20), ovale(.018, .010, 20)[::-1]], .010, al, .100, .003, 1.27 - .05 * k, .20 + .03 * k)
    tubo([(1.06, .27, .100), (.96, .42, .090), (.70, .56, .060)], .018, al)
    a = curva([(-1.46, .0), (-1.34, .46), (-.90, .68), (-.10, .70), (.60, .62), (1.00, .34), (1.10, .0), (1.00, -.34), (.60, -.62), (-.10, -.70), (-.90, -.68), (-1.34, -.46)], True, 9)
    z = pannello(verso_su(a), je, .140, .012, smusso=.060)
    gi = liscio(col("arancio"), .6, .3, 0)
    cuciti(largo_(verso_su(a), -.085), gi, z - .002, .050, .006)
    cuciti(largo_(verso_su(a), -.115), gi, z - .002, .050, .006)
    for y in (-.34, .34):
        borchia(.840, y * .8, z - .004, .038, metallo("rame", .2))
    piatta("La Sete", LOBSTER, -.200, .100, z + .002, 1.66, .420, pittura("crema", .03))
    piatta("abiti · maglie · jeans", JOSEFINO, -.200, -.300, z + .002, 1.50, .150, pittura("giallo", .03), peso=700)


@insegna("nardo_prestigio")
def f():
    """Caffetteria: il castello di carte, con la tazzina piena in cima. Il prestigio è servirla senza respirare."""
    strada((3.2, 1.6))
    bi, ro = liscio(tinta("#fbf8ef"), .3, .6, .02), pittura("carminio", .03)
    cx = -.860

    def carta(x, y, g, k):
        zz = .030 + .004 * k
        sagomato([spostata(rett(.060, .440, .010), x, y, g)], .110, liscio(col("carminio"), .3, .6, .02) if k % 2 else bi, zz, .006)
    k = 0
    for riga, n in enumerate((3, 2, 1)):
        y = -.520 + .440 * riga
        for j in range(n):
            x = cx + (j - (n - 1) / 2) * .420
            carta(x - .100, y, -22, k)
            carta(x + .100, y, 22, k + 1)
            k += 2
        if n > 1:
            sagomato([rett(.420 * (n - 1) + .10, .036, .006)], .130, bi, .026, .006, cx, y + .218)
    sagomato([ovale(.130, .016, 30)], .050, bi, .060, .006, cx, .590)
    sagomato([verso_su(raccorda([(cx - .100, .740), (cx + .100, .740), (cx + .060, .600), (cx - .060, .600), (cx - .100, .740)], .015)[:-1])], .060, liscio(col("petrolio"), .1, .9, .01), .055, .016)
    tubo([(cx + .09, .72, .085), (cx + .15, .70, .085), (cx + .14, .65, .085), (cx + .07, .63, .085)], .010, liscio(col("petrolio"), .1, .9, .01))
    scritta("Prestigio", PLAYBALL, .640, .270, .012, 1.56, .440, liscio(col("viola"), .2, .7, .04), d=.038, grasso=.010, smusso=.003)
    sul_muro("colazioni", JOSEFINO, .680, -.200, 1.10, .210, pittura("bordeaux", .05), peso=700)
    sul_muro("merende", JOSEFINO, .680, -.480, 1.00, .190, pittura("bordeaux", .05), peso=700)


@insegna("nardo_lafabblica_nardo")
def f():
    """Ristorante: il bullone di ferro, e il dado è quello da brodo. In fabbrica si arrangiano così, e viene pure buono."""
    strada((3.2, 1.05))
    fe = metallo("alluminio", .30, .25, .4)
    sagomato([verso_su(raccorda([(-1.46, .30), (-1.36, .48), (-1.10, .48), (-1.10, -.48), (-1.36, -.48), (-1.46, -.30), (-1.46, .30)], .02)[:-1])], .150, fe, .012, .020)
    for y in (-.17, .17):
        sagomato([rett(.340, .020, .004)], .004, liscio((.05, .05, .06), .8, .1, 0), .160, .001, -1.27, y)
    z = pannello(rett(2.56, .520, .05), fe, .110, .012, x=.190, smusso=.040)
    for k in range(13):
        x = .570 + .072 * k
        if x < 1.44:
            tubo([(x - .016, -.255, .070), (x - .004, -.13, .115), (x + .010, .13, .115), (x + .022, .255, .070)], .020, fe, morbido=False)
    zt = pannello(rett(1.40, .400, .03), liscio(col("bordeaux"), .3, .6, .03), .010, z, x=-.340, smusso=.003)
    piatta("La Fabbrica", LILITA, -.340, .0, zt + .001, 1.24, .290, pittura("crema", .03))
    br = granuloso((.72, .48, .18), (.52, .32, .10), 60, .010, .8)
    zb = pannello(rett(.560, .860, .02), br, .190, .012, x=.900, smusso=.030)
    sagomato([rett(.400, .660, .02)], .002, pittura("giallo", .20), zb - .001, .0005, .900, 0)
    piatta("DADO", OSWALD, .900, .170, zb + .002, .36, .140, pittura("carminio", .04), peso=700)
    piatta("da", JOSEFINO, .900, .0, zb + .002, None, .090, pittura("carminio", .04), peso=700)
    piatta("brodo", JOSEFINO, .900, -.170, zb + .002, .36, .120, pittura("carminio", .04), peso=700)
    sul_muro("cucina salentina", JOSEFINO, -.220, -.400, 1.56, .160, pittura("bosco", .05), peso=700)


@insegna("nardo_napori_da_ciro")
def f():
    """Pizzeria: la maschera nera di Pulcinella, col nasone. Ciro giura che la fame sotto è la sua."""
    strada((3.2, 1.6))
    cx = -.960
    ne = liscio((.035, .032, .038), .18, .85, .03)
    sagomato([verso_su(curva([(cx - .30, .30), (cx - .22, .62), (cx + .12, .76), (cx + .40, .70), (cx + .30, .52), (cx + .32, .28)], True, 7))], .070, liscio(col("bianco"), .8, .2, .03), .012, .040)
    e = verso_su(curva([(cx - .44, .30), (cx - .46, .0), (cx - .38, -.30), (cx - .18, -.34), (cx - .12, -.16), (cx, -.10), (cx + .12, -.16), (cx + .18, -.34), (cx + .38, -.30), (cx + .46, .0), (cx + .44, .30), (cx + .20, .38), (cx, .34), (cx - .20, .38)], True, 7))
    oc = [spostata(ovale(.095, .060, 40), cx + s * .215, .080, s * -12)[::-1] for s in (-1, 1)]
    sagomato([e] + oc, .080, ne, .050, .030)
    sagomato([verso_su(curva([(cx - .07, .16), (cx + .07, .16), (cx + .13, -.20), (cx + .09, -.50), (cx + .01, -.64), (cx - .06, -.46), (cx - .12, -.20)], True, 7))], .100, ne, .100, .050)
    borchia(cx - .20, .260, .124, .040, ne)
    for s in (-1, 1):
        sagomato([goccia(cx + s * .18, .215, .24, .060, 90 - s * 82)], .030, ne, .120, .012)
    scritta("Napoli", LOBSTER, .540, .330, .012, 1.60, .480, liscio(col("petrolio"), .2, .7, .04), d=.042, smusso=.007)
    scritta("da Ciro", LOBSTER, .540, -.160, .012, 1.40, .370, liscio(col("carminio"), .2, .7, .04), d=.042, smusso=.006)
    sul_muro("cucina salentina", JOSEFINO, .540, -.580, 1.66, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_la_regina_madre")
def f():
    """Caffè: il cappello della regina madre, coi fiori e il velo. Lei dice che il gin è per la pressione; qui le danno il latte di mandorla."""
    strada((3.2, 1.1))
    st = granuloso((.56, .72, .86), (.44, .60, .76), 110, .004, .95)
    b = curva([(-1.44, -.12), (-1.10, .02), (-.5, -.04), (.4, -.04), (1.1, .06), (1.46, -.06), (1.30, -.20), (.70, -.28), (-.30, -.30), (-1.14, -.24)], True, 9)
    a = curva([(-.86, -.10), (-.88, .24), (-.66, .44), (-.10, .50), (.48, .46), (.74, .26), (.76, -.10)], False, 9)
    z = pannello(verso_su(a), st, .110, .012, smusso=.050)
    sagomato([rett(1.64, .120, .02)], .116, liscio(col("blu"), .5, .4, .02), .012, .006, -.055, -.020)
    sagomato([verso_su(b)], .150, st, .012, .040)
    for x, y, q, c in ((.56, .10, .150, "rosa"), (.84, .06, .120, "crema"), (.72, .28, .120, "fucsia")):
        for j in range(7):
            g = 360 / 7 * j
            sagomato([goccia(x + .03 * math.cos(math.radians(g)), y + .03 * math.sin(math.radians(g)), q, q * .75, g)], .030, liscio(col(c), .5, .4, .01), .150 + .004 * (j % 2), .010)
        borchia(x, y, .176, q * .30, liscio(col("giallo"), .4, .5, 0))
    piatta("La Regina", LOBSTER, -.180, .240, z + .002, 1.04, .260, pittura("notte", .03))
    piatta("Madre", LOBSTER, -.240, -.165, .164, .76, .150, pittura("notte", .03))
    sul_muro("caffè in ghiaccio · latte di mandorla", JOSEFINO, 0, -.460, 2.60, .120, pittura("bordeaux", .05), peso=700)


@insegna("nardo_la_valletta")
def f():
    """Parrucchiere: la uno, la due o la tre? La valletta porge le buste: in una c'è la piega, in una il colore, nell'altra la frangetta."""
    strada((3.2, 1.05))
    for k, (x, g, c) in enumerate(((-1.000, 3, "carminio"), (0, -2, "blu"), (1.000, 2, "bosco"))):
        m = liscio(tinta(("#f6c9cf", "#c8d9f2", "#cfe6c4")[k]), .6, .3, .03)
        zz = .012 + .012 * k
        sagomato([spostata(rett(.920, .600, .02), x, .180, g)], .040, m, zz, .006)
        t = [(-.455, .295), (.455, .295), (.06, -.02), (-.06, -.02)]
        sagomato([verso_su(spostata(raccorda(t + [t[0]], .03)[:-1], x, .180, g))], .012, m, zz + .040, .005)
        sagomato([cerchio(.130, 40)], .010, liscio(col(c), .2, .8, .02), zz + .052, .004, x, .150)
        piatta(str(k + 1), ALFA, x, .150, zz + .063, None, .150, pittura("crema", .02))
    sul_muro("La Valletta", LOBSTER, -.480, -.350, 1.80, .270, pittura("viola", .04))
    sul_muro("taglio · piega", JOSEFINO, 1.000, -.350, .92, .150, pittura("bordeaux", .05), peso=700)


@insegna("nardo_pila_scarica_76")
def f():
    """Caffè: la batteria del motorino, morta dal '76, attaccata coi cavi alla tazzina. Parte al secondo espresso."""
    strada((3.2, 1.6))
    z = pannello(rett(2.00, 1.06, .04), liscio((.06, .065, .07), .35, .6, .05), .130, .012, x=-.440, y=-.220, smusso=.020)
    pannello(rett(2.06, .170, .02), liscio(tinta("#c9ccd0"), .4, .5, .05), .146, .012, x=-.440, y=.300, smusso=.014)
    for x, c, t in ((-1.120, "blu", "-"), (.240, "carminio", "+")):
        sagomato([rett(.150, .130, .02)], .090, metallo("alluminio", .3, .2, .4), .030, .012, x, .430)
        sagomato([rett(.230, .150, .03)], .070, liscio(col(c), .25, .75, .02), .070, .016, x, .540)
        piatta(t, ALFA, x, .295, .162, None, .100 if t == "+" else .030, pittura(c, .03))
    tubo([(.240, .60, .120), (.50, .74, .100), (.84, .66, .090), (1.00, .40, .100), (.98, .16, .120)], .026, liscio(col("carminio"), .3, .7, .02))
    tubo([(-1.120, .60, .120), (-.80, .74, .060), (.30, .72, .040), (1.10, .70, .060), (1.40, .40, .100), (1.36, .06, .110)], .026, liscio(col("blu"), .3, .7, .02))
    bi = liscio(col("crema"), .1, .95, .01)
    for x, c in ((.98, "carminio"), (1.36, "blu")):
        sagomato([rett(.070, .170, .02)], .050, liscio(col(c), .3, .7, .02), .110, .010, x, .10)
    pannello(verso_su(raccorda([(.800, .05), (1.400, .05), (1.300, -.38), (.900, -.38), (.800, .05)], .06)[:-1]), bi, .110, .012, smusso=.040)
    sagomato([ovale(.380, .040, 50)], .100, bi, .012, .016, 1.100, -.420)
    zl = pannello(rett(1.80, .760, .02), liscio(col("giallo"), .4, .5, .06), .006, z, x=-.440, y=-.280, smusso=.001)
    piatta("PILA SCARICA", ANTON, -.440, -.110, zl + .001, 1.64, .260, pittura("nero", .05))
    piatta("76", ANTON, -1.060, -.470, zl + .001, None, .230, pittura("carminio", .05))
    piatta("espressino · cornetti", JOSEFINO, -.190, -.470, zl + .001, 1.16, .130, pittura("nero", .05), peso=700)
    sul_muro("0%", OSWALD, 1.100, -.630, None, .170, pittura("carminio", .05), peso=700)


@insegna("nardo_effetto_domino")
def f():
    """Regali: i pacchi in fila che cadono uno sull'altro. Il primo l'ha spinto il gatto, l'ultimo era quello di cristallo."""
    strada((3.2, 1.6))
    C = (("carminio", "crema"), ("petrolio", "giallo"), ("viola", "rosa"), ("verde", "crema"), ("arancio", "blu"), ("blu", "limone"), ("fucsia", "crema"))
    sagomato([rett(2.94, .050, .01)], .120, vero("dark_wood", .7, luce=1.3), .012, .010, 0, -.730)
    G = (-78, -56, -42, -30, -18, -6, 0)
    xb = -1.18
    for k, (g, (a, b)) in enumerate(zip(G, C)):
        x = (-.960, -.800, -.560, -.240, .180, .640, 1.120)[k]
        h, w = .660, .250
        t = math.radians(g)
        y = -.705 + (abs(h / 2 * math.cos(t)) + abs(w / 2 * math.sin(t)))
        if k == 0:
            y = -.705 + w / 2 + .07
        sagomato([spostata(rett(w, h, .02), x, y, g)], .100, liscio(col(a), .3, .6, .02), .020 + .007 * k, .012)
        sagomato([spostata(rett(.050, h + .006, .004), x, y, g)], .104, liscio(col(b), .3, .6, .01), .020 + .007 * k, .003)
        sagomato([spostata(rett(w + .006, .050, .004), x, y, g)], .104, liscio(col(b), .3, .6, .01), .0204 + .007 * k, .003)
        tx, ty = x - (h / 2 + .02) * math.sin(t), y + (h / 2 + .02) * math.cos(t)
        for s in (-1, 1):
            sagomato([goccia(tx, ty, .130, .080, g + 90 + s * 48)], .030, liscio(col(b), .3, .6, .01), .060 + .007 * k + .002 * s, .008)
    scritta("Effetto", LOBSTER, -.760, .530, .012, 1.30, .380, liscio(col("viola"), .2, .7, .04), d=.040, smusso=.006)
    scritta("Domino", LOBSTER, .700, .480, .012, 1.34, .360, liscio(col("carminio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("idee regalo", JOSEFINO, -.620, .140, 1.20, .190, pittura("bosco", .05), peso=700)


@insegna("nardo_autogol")
def f():
    """Sport: la porta col pallone dentro, e la rete che si gonfia. Peccato per la porta: era la nostra."""
    strada((3.2, 1.6))
    bi = liscio(col("bianco"), .25, .8, .04)
    for s in (-1, 1):
        sagomato([rett(.090, 1.46, .03)], .110, bi, .030, .020, s * 1.410, -.010)
    pannello(rett(2.94, .460, .03), bi, .130, .030, y=.520, smusso=.016)
    re = liscio(tinta("#f4f4f0"), .7, .3, 0)
    bx, by = .640, -.260
    def gonfia(x, y):
        d = math.hypot(x - bx, (y - by) * 1.1)
        q = math.exp(-(d / .42) ** 2)
        return (x + (x - bx) * .45 * q, y + (y - by) * .45 * q - .03 * math.cos(x * 1.1), .034 + .03 * q)
    for k in range(19):
        x = -1.34 + .149 * k
        tubo([gonfia(x, .28 - .05 * j) for j in range(21)], .006, re)
    for k in range(7):
        y = .22 - .149 * k
        tubo([gonfia(-1.36 + .068 * j, y) for j in range(41)], .006, re)
    sagomato([cerchio(.270, 70)], .130, liscio(col("bianco"), .25, .8, .03), .050, .100, bx, by)
    ne = pittura("nero", .03)
    sagomato([poligono(5, .100, 90)], .002, ne, .180, .0005, bx, by)
    for k in range(5):
        g = math.radians(90 + 72 * k)
        tubo([(bx + .10 * math.cos(g), by + .10 * math.sin(g), .180), (bx + .175 * math.cos(g), by + .175 * math.sin(g), .168)], .006, ne, morbido=False)
        sagomato([[(bx + a, by + b) for a, b in spostata([(0, .045), (.045, .0), (.03, -.045), (-.03, -.045), (-.045, 0)], .205 * math.cos(g), .205 * math.sin(g), math.degrees(g) - 90)][::-1]], .020, ne, .140, .004)
    piatta("AUTOGOL", BOWLBY, 0, .520, .161, 2.20, .320, pittura("carminio", .04))
    zt = pannello(rett(1.16, .640, .03), liscio(col("crema"), .7, .2, .03), .012, .090, x=-.700, y=-.300, smusso=.003)
    piatta("articoli", JOSEFINO, -.700, -.170, zt + .001, .96, .230, pittura("bosco", .03), peso=700)
    piatta("sportivi", JOSEFINO, -.700, -.450, zt + .001, .96, .230, pittura("bosco", .03), peso=700)


@insegna("nardo_la_baronessa")
def f():
    """Frutta e verdura: il cavolfiore, che è la parrucca della baronessa, col fiocco dietro. Incipriata stamattina, due euro al chilo."""
    strada((3.2, 1.1))
    r = random.Random(6)
    bi = [liscio(tinta(c), .85, .15, .02) for c in ("#fbf5e2", "#f3ead0")]
    for s in (-1, 1):
        for k, (x, g, l) in enumerate(((1.02, 24, .46), (.90, 52, .44), (1.10, 2, .36))):
            sagomato([goccia(s * (x - .05), -.28 + .05 * k, l, .300, g if s > 0 else 180 - g)], .030, liscio(col("salvia" if k % 2 else "verde"), .5, .4, .03), .014 + .008 * k, .010)
    for riga, (n, y, q) in enumerate(((9, .16, .17), (8, .30, .16), (6, .40, .12))):
        for k in range(n):
            x = (k - (n - 1) / 2) * (2.0 - .34 * riga) / (n - 1)
            borchia(x, y - .10 * (x / 1.1) ** 2 + r.uniform(-.02, .02), .050, q * r.uniform(.85, 1.), bi[k % 2])
    for k in range(60):
        x = r.uniform(-1.0, 1.0)
        borchia(x, r.uniform(.08, .44) - .12 * x * x, .130 + r.uniform(0, .04), r.uniform(.040, .070), bi[k % 2])
    a = curva([(-1.26, .16), (-.70, .02), (0, .05), (.70, .02), (1.26, .16), (1.10, -.24), (.60, -.49), (0, -.52), (-.60, -.49), (-1.10, -.24)], True, 8)
    z = pannello(verso_su(a), liscio(col("bosco"), .45, .5, .03), .190, .014, smusso=.040)
    for s in (-1, 1):
        sagomato([goccia(1.20, .30, .230, .190, 90 + s * 78)], .050, liscio(col("viola"), .4, .5, .02), .190, .014)
    borchia(1.20, .30, .230, .045, liscio(col("viola"), .4, .5, .02))
    piatta("La Baronessa", LOBSTER, 0, -.135, z + .002, 1.74, .270, pittura("crema", .03))
    piatta("verdure di stagione", JOSEFINO, 0, -.380, z + .002, 1.20, .120, pittura("giallo", .03), peso=700)


@insegna("nardo_coltone")
def f():
    """Abbigliamento: la balla di cotone, legata col ferro e già mezza scoppiata. Camicie, prima o poi."""
    strada((3.2, 1.5))
    bi = liscio(tinta("#fdfaf2"), .95, .1, 0)
    r = random.Random(12)
    for k in range(34):
        t = 2 * math.pi * k / 34
        x, y = 1.30 * max(-1, min(1, 1.3 * math.cos(t))), .56 * max(-1, min(1, 1.3 * math.sin(t)))
        borchia(x, y, .020, r.uniform(.090, .140), bi)
    ju = granuloso((.72, .58, .38), (.56, .42, .25), 130, .005, .98)
    z = pannello(verso_su(curva([(-1.32, -.56), (-1.38, 0), (-1.32, .56), (-.44, .59), (.44, .59), (1.32, .56), (1.38, 0), (1.32, -.56), (.44, -.59), (-.44, -.59)], True, 7)), ju, .150, .012, smusso=.045)
    fe = metallo("ferro", .5, .3, .5)
    for x in (-1.06, 1.06):
        sagomato([rett(.060, 1.24, .006)], .012, fe, z - .004, .003, x, 0)
        sagomato([rett(.110, .130, .01)], .024, fe, z - .004, .006, x, .30)
    for x, y, g in ((-.56, .50, 12), (.66, -.46, -8)):
        sagomato([verso_su(spostata(curva([(-.24, .0), (-.08, .06), (.10, .05), (.24, 0), (.08, -.05), (-.1, -.06)], True, 4), x, y, g))], .003, liscio((.12, .08, .05), .9, 0, 0), z - .002, .0008)
        for j in range(4):
            borchia(x - .12 + .08 * j, y + .01 * (j % 2), z, .052, bi)
    piatta("COLTONE", ALFA, 0, .100, z + .002, 1.90, .340, pittura("blu", .10))
    piatta("moda donna · uomo", JOSEFINO, 0, -.230, z + .002, 1.50, .160, pittura("carminio", .10), peso=700)


@insegna("nardo_sacgo")
def f():
    """Borse: la sacca del marinaio, coricata, con la corda passata negli occhielli. Ci stava tutto, tranne il ritorno."""
    strada((3.2, 1.3))
    te = granuloso((.84, .78, .64), (.72, .64, .50), 130, .005, .98)
    a = curva([(-1.42, -.40), (-1.46, 0), (-1.42, .40), (-.90, .50), (.0, .52), (.70, .46), (1.02, .26), (1.10, .18), (1.34, .40), (1.46, .20), (1.47, -.20), (1.34, -.40), (1.10, -.18), (1.02, -.26), (.70, -.46), (.0, -.52), (-.90, -.50)], True, 8)
    z = pannello(verso_su(a), te, .140, .012, smusso=.055)
    for x in (-1.14, .60):
        sagomato([rett(.070, .96, .01)], .006, liscio(col("blu"), .8, .1, .05), z - .006, .002, x, 0)
    co = corda_((.84, .74, .52))
    tubo([(1.08, .20, .120), (1.13, .08, z + .012), (1.13, -.08, z + .012), (1.08, -.20, .120)], .032, co)
    tubo([(1.12, .10, z), (.96, .50, .100), (.50, .60, .060), (-.60, .60, .050), (-1.20, .56, .050), (-1.40, .40, .080)], .024, co)
    for y in (.27, .09, -.09, -.27):
        sagomato([[(u, v + y) for u, v in cerchio(.036, 24)], [(u, v + y) for u, v in cerchio(.018, 24)][::-1]], .010, metallo("ottone", .15), z - .060 + .02 * (abs(y) < .2), .003, 1.300, 0)
    piatta("SACGO", BLACKOPS, -.270, .100, z + .002, 1.46, .350, pittura("blu", .12))
    piatta("borse · accessori", JOSEFINO, -.270, -.240, z + .002, 1.36, .150, pittura("carminio", .12), peso=700)


@insegna("nardo_le_parigin")
def f():
    """Bistrot: l'ingresso della metropolitana di Parigi, coi lampioni a bocciolo. Prossima fermata: Santa Maria al Bagno."""
    strada((3.2, 1.6))
    fe = liscio(tinta("#2f6b55"), .35, .6, .12)
    for s in (-1, 1):
        tubo([(s * 1.30, -.76, .060), (s * 1.28, -.30, .060), (s * 1.38, .10, .060), (s * 1.30, .46, .070), (s * 1.06, .60, .090), (s * .96, .50, .100)], .036, fe)
        tubo([(s * 1.30, -.30, .060), (s * 1.10, -.10, .060), (s * 1.04, .16, .050)], .022, fe)
        sagomato([goccia(s * .955, .530, .250, .150, 270)], .070, acceso((1., .48, .10), 1.0), .060, .040)
        sagomato([goccia(s * 1.000, .575, .150, .110, 270)], .050, fe, .110, .016)
        sagomato([goccia(s * 1.30, -.40, .20, .100, 90 + s * 40)], .030, fe, .080, .010)
    tubo([(-1.06, .60, .070), (-.60, .70, .060), (0, .74, .060), (.60, .70, .060), (1.06, .60, .070)], .026, fe)
    za = verso_su(curva([(-.84, .0), (-.80, .30), (-.40, .42), (0, .45), (.40, .42), (.80, .30), (.84, .0), (.40, -.10), (0, -.12), (-.40, -.10)], True, 8))
    sagomato([largo_(za, .030)], .040, fe, .030, .012)
    z = pannello(za, liscio(tinta("#f4e3ac"), .3, .6, .05), .020, .066, smusso=.005)
    piatta("Le Parigin", OLEO, 0, .165, z + .001, 1.40, .290, pittura("bosco", .04))
    zc = pannello(rett(2.36, .300, .03), fe, .050, .030, y=-.420, smusso=.010)
    piatta("cucina salentina", JOSEFINO, 0, -.420, zc + .001, 1.90, .190, pittura("crema", .04), peso=700)
    for k in range(9):
        sagomato([rett(.030, .170, .008)], .040, fe, .024, .006, -1.00 + .25 * k, -.650)


@insegna("nardo_il_pub_e_basta")
def f():
    """Pub: il sottobicchiere di cartone, col cerchio bagnato del boccale. Il nome l'hanno deciso lì sopra, in un minuto."""
    strada((3.2, 1.6))
    ca = liscio(tinta("#e9dcc0"), .9, .1, .06)
    pannello(rett(1.20, 1.20, .16), liscio(tinta("#c9b68f"), .9, .1, .08), .016, .012, x=.79, y=.0, gradi=9, smusso=.003)
    pannello(rett(1.30, 1.34, .18), ca, .018, .030, x=.66, y=.0, gradi=-4, smusso=.003)
    z = pannello(rett(2.16, 1.46, .18), ca, .022, .052, x=-.390, smusso=.004)
    sagomato([largo_(rett(2.16, 1.46, .18), -.045), largo_(rett(2.16, 1.46, .18), -.065)[::-1]], .001, pittura("bosco", .05), z, .0002, -.390, 0)
    for rr, x, y in ((.300, .340, -.300), ):
        sagomato([[(x + (rr + .008 * math.sin(7 * t)) * math.cos(t), y + (rr + .008 * math.sin(5 * t)) * math.sin(t)) for t in [2 * math.pi * k / 80 for k in range(80)]], [(x + (rr - .030) * math.cos(t), y + (rr - .030) * math.sin(t)) for t in [2 * math.pi * k / 80 for k in range(80)]][::-1]], .0008, liscio(tinta("#b98d4a"), .3, .6, 0), z, .0002)
    piatta("IL PUB", BEBAS, -.440, .330, z + .0015, 1.60, .440, pittura("bosco", .06))
    piatta("E BASTA.", BEBAS, -.440, -.110, z + .0015, 1.50, .300, pittura("carminio", .06))
    piatta("birre artigianali", JOSEFINO, -.530, -.480, z + .0015, 1.24, .150, pittura("nero", .06), peso=700)
    for k in range(3):
        sagomato([spostata(rett(.140, .030, .012), 1.02, .40 - .22 * k, -4)], .002, pittura("verde", .2), .049, .0005)


@insegna("nardo_pandimalket")
def f():
    """Supermercato: il mazzo di bambù fresco, legato con l'elastico come gli asparagi. In offerta, per un cliente solo ma affezionato."""
    strada((3.2, 1.5))
    ve = [liscio(tinta(c), .3, .65, .04) for c in ("#7fae3f", "#6a9a36", "#93bd52", "#5b8a30")]
    r = random.Random(9)
    for k in range(7):
        y = -.510 + .170 * k
        x0, x1 = -1.46 + r.uniform(0, .12), 1.46 - r.uniform(0, .14)
        zz = .070 + .022 * (k % 2)
        sagomato([rett(x1 - x0, .158, .03)], .110, ve[k % 4], zz - .05, .050, (x0 + x1) / 2, y)
        x = x0 + r.uniform(.2, .4)
        while x < x1 - .1:
            sagomato([rett(.030, .172, .012)], .120, ve[(k + 1) % 4], zz - .052, .050, x, y)
            x += r.uniform(.42, .58)
    for x, y, g in ((-1.20, .56, 24), (1.16, .58, 160), (-1.28, -.58, -14), (1.24, -.58, 192), (-.86, .58, 12)):
        sagomato([goccia(x, y, .30 if abs(x) < 1.28 else .24, .070, g)], .010, ve[1], .150, .003)
    ca = liscio(col("bianco"), .5, .4, .03)
    for x in (-1.06, 1.06):
        sagomato([rett(.110, 1.26, .03)], .160, liscio(col("carminio"), .5, .4, .02), .012, .020, x, 0)
    z = pannello(rett(1.86, .900, .03), ca, .016, .160, smusso=.003)
    piatta("PANDA", LILITA, 0, .200, z + .001, 1.40, .330, pittura("nero", .04))
    piatta("MARKET", LILITA, 0, -.110, z + .001, 1.10, .210, pittura("bosco", .04))
    piatta("spesa di tutti i giorni", JOSEFINO, 0, -.330, z + .001, 1.56, .130, pittura("carminio", .04), peso=700)


@insegna("nardo_della_villetta")
def f():
    """Caffè: il nano da giardino ha lasciato il cappello e gli stivali, ed è entrato a bere. La carriola è ancora col motore acceso."""
    strada((3.2, 1.6))
    ve, fe = liscio(col("verde"), .3, .65, .06), metallo("ferro", .4, .2, .3)
    a = raccorda([(-1.20, .30), (.70, .30), (.44, -.42), (-.76, -.42), (-1.20, .30)], .07)[:-1]
    for x in (-1.10,):
        sagomato([cerchio(.230, 50), cerchio(.130, 50)[::-1]], .070, liscio((.05, .05, .055), .7, .2, .03), .030, .020, x, -.520)
        sagomato([cerchio(.135, 40)], .050, liscio(col("giallo"), .3, .6, .03), .034, .010, x, -.520)
        borchia(x, -.520, .084, .034, fe)
    tubo([(-1.10, -.52, .100), (-.60, -.42, .100), (.50, -.10, .100), (1.46, .16, .100)], .030, vero("oak_veneer_01", .5, luce=1.1))
    tubo([(.10, -.36, .060), (.20, -.72, .060), (.44, -.72, .060)], .026, fe, morbido=False)
    r = random.Random(4)
    for k in range(13):
        x = -1.02 + .125 * k
        sagomato([goccia(x, .28, .24 + .06 * (k % 3), .080, 90 + r.uniform(-28, 28))], .012, liscio(col("bosco" if k % 2 else "verde"), .5, .4, .02), .050 + .002 * k, .004)
        if k % 2:
            for j in range(6):
                g = math.radians(60 * j)
                borchia(x + .050 * math.cos(g), .47 + .05 * (k % 4 > 1) + .050 * math.sin(g), .080, .032, liscio(col(("carminio", "giallo", "rosa")[k % 3]), .4, .5, .01))
            borchia(x, .47 + .05 * (k % 4 > 1), .094, .030, liscio(col("crema"), .4, .5, 0))
    z = pannello(verso_su(a), ve, .140, .020, smusso=.030)
    piatta("Della Villetta", LOBSTER, -.240, .080, z + .002, 1.50, .290, pittura("crema", .03))
    piatta("caffè in ghiaccio", JOSEFINO, -.200, -.200, z + .002, 1.10, .140, pittura("giallo", .03), peso=700)
    sagomato([verso_su(curva([(.94, .36), (1.02, .60), (1.26, .76), (1.30, .56), (1.42, .36)], False, 7))], .070, liscio(col("carminio"), .6, .3, .03), .030, .034)
    sagomato([rett(.560, .070, .03)], .090, liscio(col("carminio"), .6, .3, .03), .026, .020, 1.180, .350)
    sul_muro("latte di", JOSEFINO, 1.040, -.400, .76, .160, pittura("bordeaux", .05), peso=700)
    sul_muro("mandorla", JOSEFINO, 1.040, -.600, .80, .150, pittura("bordeaux", .05), peso=700)


@insegna("nardo_illusion")
def f():
    """Ottica: il triangolo impossibile. Con gli occhiali nuovi lo vedi benissimo, e continui a non capirlo."""
    strada((3.2, 1.6))
    cx, cy = -.960, -.130
    M = [liscio(tinta(c), .4, .5, .02) for c in ("#e0492f", "#f4b73a", "#2f6fa3")]
    h, w = .130, .135
    N = [(math.cos(math.radians(g)), math.sin(math.radians(g))) for g in (270, 30, 150)]

    def inc(k, a, m, b):
        # incrocio fra il lato k spostato di a passi e il lato m spostato di b
        (p, q), (r, s), c, d = N[k], N[m], h + a * w, h + b * w
        t = p * s - q * r
        return ((c * s - q * d) / t, (p * d - c * r) / t)

    for k in range(3):
        a, b, c = (k + 2) % 3, k, (k + 1) % 3
        i, pu, e = inc(b, 1, a, 2), inc(b, 2, a, 2), inc(b, 2, c, 2)
        q = math.dist(i, pu) / math.dist(pu, e)
        p = [i, (pu[0] + (e[0] - pu[0]) * q, pu[1] + (e[1] - pu[1]) * q), inc(b, 2, c, 1), inc(c, 1, a, 0), inc(c, 0, a, 0), inc(c, 0, b, 1)]
        sagomato([verso_su([(cx + x, cy + y) for x, y in p])], .070, M[k], .030, .004)
    scritta("Illusion", FREDOKA, .600, .250, .012, 1.56, .400, liscio(col("notte"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("occhiali da vista", JOSEFINO, .600, -.170, 1.50, .180, pittura("carminio", .05), peso=700)
    sul_muro("da sole", JOSEFINO, .600, -.440, .80, .180, pittura("carminio", .05), peso=700)


@insegna("nardo_vista_cosi_cosi")
def f():
    """Ristorante: la finestra con vista, spalancata sul muro del palazzo davanti. Sul dépliant c'era scritto "scorcio"."""
    strada((3.2, 1.6))
    r = random.Random(5)
    sagomato([rett(1.90, 1.36, .01)], .012, liscio(tinta("#cdbfa8"), .95, 0, .05), .012, .002)
    mt = [liscio(tinta(c), .9, .1, .08) for c in ("#a8503a", "#97452f", "#b65f45", "#8c3f2e")]
    for riga in range(10):
        y = -.600 + .133 * riga
        for k in range(-1, 8):
            x0, x1 = -.94 + .262 * k + (.131 if riga % 2 else 0), 0
            x1 = x0 + .250
            x0, x1 = max(x0, -.94), min(x1, .94)
            if x1 - x0 > .03:
                sagomato([rett(x1 - x0, .121, .006)], .020, mt[r.randrange(4)], .020, .005, (x0 + x1) / 2, y)
    bi = liscio(col("bianco"), .5, .5, .06)
    for s in (-1, 1):
        sagomato([rett(.070, 1.46, .008)], .090, bi, .012, .010, s * .970, .010)
        pannello(rett(.440, 1.44, .01), liscio(col("bosco"), .5, .5, .06), .050, .012, x=s * 1.240, y=.010, smusso=.008)
        for k in range(11):
            sagomato([rett(.330, .060, .006)], .022, liscio(tinta("#2f6a45"), .5, .5, .06), .058, .010, s * 1.240, -.560 + .114 * k)
    sagomato([rett(2.00, .070, .008)], .098, bi, .012, .010, 0, .715)
    pannello(rett(2.16, .090, .01), bi, .130, .012, y=-.720, smusso=.010)
    cr = liscio(tinta("#fff3d6"), .3, .6, .03)
    scritta("Vista", LOBSTER, 0, .440, .042, 1.10, .360, cr, d=.040, smusso=.006)
    scritta("Così Così", LOBSTER, 0, .040, .042, 1.66, .380, cr, d=.040, smusso=.006)
    piatta("ciceri e tria", JOSEFINO, 0, -.310, .043, 1.20, .170, pittura("crema", .03), peso=700, grasso=.006)
    piatta("orecchiette", JOSEFINO, 0, -.540, .043, 1.10, .170, pittura("crema", .03), peso=700, grasso=.006)


costruisci_tutte()
