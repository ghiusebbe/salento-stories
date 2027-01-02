"""Le insegne di Tricase rifatte, seconda parte (settantanovesimo giro, gennaio 2027): il nome sta sull'oggetto, mai la targa col pupazzetto a lato.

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


@insegna("tricase_mc_cartoleria_bis")
def f():
    """Cartoleria: il temperamatite di ferro, e il ricciolo che viene sempre a metà."""
    strada((3.2, 1.5))
    al = metallo("alluminio", .2, .15, .3)
    a = [(-1.44, -.58), (.66, -.70), (.66, .70), (-1.44, .58), (-1.30, .30), (-1.30, -.30)]
    z = pannello(a, al, .130, .012, smusso=.022)
    for y0, s in ((.46, 1), (-.46, -1)):
        for k in range(9):
            x = -1.16 + .060 * k
            sagomato([rett(.018, .150, .006)], .006, liscio((.30, .31, .33), .4, .5, .05), z - .003, .002, x, y0)
    zl = pannello(spostata(rett(1.70, .780, .03), -.300, 0, 0), liscio(col("carminio"), .25, .7, .04), .016, z, smusso=.004)
    piatta("MC Cartoleria", OLEO, -.300, .150, zl, 1.50, .260, pittura("crema", .03))
    piatta("BIS", ALFA, -.300, -.090, zl, .50, .170, pittura("giallo", .03))
    piatta("cartoleria · scuola", JOSEFINO, -.300, -.285, zl, 1.24, .115, pittura("crema", .03), peso=700)
    le, bo = vero("oak_veneer_01", .3, forza=.4, luce=1.2), liscio(col("giallo"), .2, .7, .03)
    r = random.Random(6)
    for cx, cy, q, g in ((1.02, .36, .26, 20), (1.12, -.26, .30, 150), (.92, -.02, .18, 260)):
        for k in range(11):
            t = math.radians(g + 28 * k)
            u = math.radians(g + 28 * (k + 1.15))
            sagomato([verso_su([(cx, cy), (cx + q * math.cos(t), cy + q * math.sin(t)), (cx + q * 1.02 * math.cos((t + u) / 2), cy + q * 1.02 * math.sin((t + u) / 2)), (cx + q * math.cos(u), cy + q * math.sin(u))])], .012, le, .020 + .003 * k, .003)
            sagomato([verso_su([(cx + q * .90 * math.cos(t), cy + q * .90 * math.sin(t)), (cx + q * 1.06 * math.cos(t), cy + q * 1.06 * math.sin(t)), (cx + q * 1.08 * math.cos((t + u) / 2), cy + q * 1.08 * math.sin((t + u) / 2)), (cx + q * 1.06 * math.cos(u), cy + q * 1.06 * math.sin(u)), (cx + q * .90 * math.cos(u), cy + q * .90 * math.sin(u))])], .013, bo, .0215 + .003 * k, .002)


@insegna("tricase_il_trarcio")
def f():
    """Enoteca: il tralcio di vite che si è arrampicato da solo, coi suoi riccioli, e regge il nome."""
    strada((3.2, 1.6))
    le, ve = liscio(tinta("#6b4526"), .7, .2, .05), liscio(tinta("#5e8b32"), .4, .5, .03)
    p = [(-1.46, .28), (-1.0, .46), (-.50, .40), (0, .54), (.50, .44), (1.0, .56), (1.40, .42)]
    c = curva(p, False, 8)
    tubo([(x, y, .050 + .014 * math.sin(k * .8)) for k, (x, y) in enumerate(c)], .038, le)
    for x in (-1.0, 0, 1.0):
        borchia(x, (.46, .54, .56)[int(x) + 1], .050, .052, le)
    for x0, y0, s, g in ((-.72, .42, 1, -70), (.52, .44, -1, -110), (1.36, .44, -1, -60)):
        v = []
        for k in range(70):
            t = k / 69
            if t < .35:
                v.append((x0 + .10 * s * t, y0 - .5 * t, .060))
            else:
                u = (t - .35) / .65
                q = .090 * (1 - .80 * u)
                w = s * u * 4.4 * math.pi
                v.append((x0 + .035 * s + .090 * s - q * s * math.cos(w * s), y0 - .175 - q * math.sin(w * s) * 1., .060 + .03 * u))
        tubo(v, .012, ve)
    fo = [liscio(tinta(t), .45, .4, .04) for t in ("#4d7a2c", "#6f9a3a", "#8a3b2a")]
    for k, (x, y, g, q) in enumerate(((-1.20, .52, 110, .30), (-.30, .54, 70, .32), (.28, .36, -80, .26), (.76, .62, 100, .24), (-1.08, .28, -100, .24), (1.20, .30, -70, .26))):
        an = []
        for j in range(40):
            t = 2 * math.pi * j / 40
            an.append((q * .5 * (1 + .34 * abs(math.cos(2.5 * t)) ** 1.4 - .10 * abs(math.sin(7 * t))) * math.cos(t), q * .5 * (1 + .34 * abs(math.cos(2.5 * t)) ** 1.4 - .10 * abs(math.sin(7 * t))) * math.sin(t)))
        sagomato([verso_su([(x + a * math.cos(math.radians(g)) - b * math.sin(math.radians(g)), y + a * math.sin(math.radians(g)) + b * math.cos(math.radians(g))) for a, b in an])], .016, fo[k % 3], .096 + .006 * k, .006)
    uv = [liscio(c_, .1, .9, .02) for c_ in ((.20, .03, .14), (.30, .05, .20))]
    for gx, gy in ((-1.24, -.02), (1.20, -.06)):
        for j, n in enumerate((4, 5, 4, 3, 2, 1)):
            for i in range(n):
                borchia(gx + (i - (n - 1) / 2) * .096, gy - .084 * j, .030 + .012 * ((i + j) % 2), .056, uv[(i + j) % 2])
    scritta("Il Tralcio", LOBSTER, 0, -.110, .012, 1.76, .420, liscio(col("bordeaux"), .2, .7, .04), d=.040, smusso=.007)
    sul_muro("vini del Salento", JOSEFINO, 0, -.560, 1.70, .160, pittura("bosco", .05), peso=700)


@insegna("tricase_da_daniere")
def f():
    """Pescheria: la cassa di polistirolo piena di ghiaccio, e le sarde messe in riga come a scuola."""
    strada((3.2, 1.6))
    po = granuloso((.95, .96, .96), (.84, .86, .88), 60, .006, .8)
    r = random.Random(14)
    gh = [liscio(c, .06, 1., 0) for c in ((.86, .94, .98), (.94, .97, .99), (.76, .89, .96))]
    sagomato([rett(2.74, .600, .02)], .060, po, .010, .010, 0, .220)
    for k in range(120):
        x, y = r.uniform(-1.30, 1.30), r.uniform(.0, .52)
        sagomato([rett(r.uniform(.07, .12), r.uniform(.06, .10), .012)], .050, gh[k % 3], .050 + .0006 * k, .014, x, y, r.uniform(0, 90))
    ar, az = metallo("alluminio", .14, .1, .2), liscio((.10, .22, .34), .1, .9, .02)
    for k in range(7):
        x = -1.14 + .380 * k
        b = curva([(.0, -.34), (.085, -.10), (.070, .16), (.0, .36), (-.070, .16), (-.085, -.10)], True, 7)
        sagomato([verso_su([(x + px, .340 + py) for px, py in b])], .050, ar, .150, .024)
        sagomato([verso_su([(x - .004, .0), (x - .080, .24), (x - .066, .50), (x - .004, .69), (x - .022, .44)])], .004, az, .1985, .001)
        borchia(x + .012, .600, .196, .016, liscio((.02, .02, .02), .1, 1., 0))
    z = pannello([(-1.47, .06), (1.47, .06), (1.36, -.72), (-1.36, -.72)][::-1], po, .220, .012, smusso=.024)
    piatta("Da Daniere", KAUSHAN, 0, -.180, z, 2.00, .360, pittura("blu", .05))
    piatta("pesce fresco", JOSEFINO, 0, -.530, z, 1.50, .170, pittura("carminio", .05), peso=700)


@insegna("tricase_overrine")
def f():
    """Bar: la tazzina sul filo, con l'asta per non cadere. Sotto non c'è la rete, c'è il barista."""
    strada((3.2, 1.6))
    fi = corda_((.80, .64, .38))
    tubo([(-1.46, .20, .070), (0, .130, .070), (1.46, .20, .070)], .020, fi)
    for s in (-1, 1):
        tubo([(s * 1.42, .30, .050), (s * 1.42, -.74, .050)], .034, liscio(col("carminio"), .2, .7, .04), morbido=False)
        borchia(s * 1.42, .32, .050, .060, liscio(col("giallo"), .2, .7, .04))
    bi = liscio(col("crema"), .06, 1., .02)
    sagomato([verso_su(curva([(-.20, .58), (-.19, .36), (-.11, .26), (.11, .26), (.19, .36), (.20, .58)], False, 7))], .110, bi, .040, .040)
    sagomato([ovale(.200, .040, 40)], .020, liscio((.16, .07, .03), .2, .7, 0), .142, .006, 0, .575)
    sagomato([cerchio(.085, 30), cerchio(.050, 30)[::-1]], .040, bi, .060, .014, .250, .440)
    for s in (-1, 1):
        tubo([(s * .060, .27, .080), (s * .080, .20, .090), (s * .050 + .03, .150, .090)], .018, bi)
        sagomato([ovale(.060, .026, 20)], .040, liscio(col("carminio"), .1, .9, .02), .070, .012, s * .060 + .03, .150)
    tubo([(-.86, .47, .190), (0, .42, .200), (.86, .47, .190)], .014, vero("oak_veneer_01", .3, luce=1.1))
    for k, x in enumerate((-.10, .02, .12)):
        tubo([(x, .62, .090), (x + .03, .67, .090), (x - .02, .73, .090)], .009, liscio(col("bianco"), .5, .3, 0))
    scritta("OVERLINE", RIGHTEOUS, 0, -.210, .012, 2.40, .360, liscio(col("petrolio"), .2, .7, .04), d=.040, smusso=.006)
    sul_muro("caffè · aperitivi", JOSEFINO, 0, -.590, 1.50, .170, pittura("bordeaux", .05), peso=700)


@insegna("tricase_grss")
def f():
    """Abbigliamento: il prato, e il nome l'ha scritto il tagliaerba. Le vocali le ha tosate."""
    strada((3.2, 1.5))
    r = random.Random(21)
    te = liscio(tinta("#9ccc55"), .8, .2, .03)
    z = pannello(rett(2.94, 1.20, .06), te, .030, .012, y=-.090, smusso=.010)
    for k in range(7):
        sagomato([rett(.210, 1.16, .002)], .0006, liscio(tinta("#8cbd48"), .8, .2, .03), z, .0001, -1.26 + .42 * k, -.090)
    ve = [liscio(c, .6, .3, .02) for c in ((.05, .25, .05), (.08, .33, .07), (.03, .18, .04))]
    scritta("GRSS", ALFA, -.270, -.020, z, 2.20, .640, ve[0], d=.040, smusso=.010)
    for k in range(110):
        x = r.choice((r.uniform(-1.44, 1.44), r.choice((-1.42, 1.42))))
        y = r.choice((-.66, .47)) + r.uniform(-.01, .02)
        sagomato([goccia(x, y, r.uniform(.05, .11), .026, 90 + r.uniform(-25, 25))], .006, ve[k % 3], z + .0003 * k, .002)
    piatta("moda donna · uomo", JOSEFINO, -.270, -.510, z + .001, 1.70, .150, pittura("bordeaux", .03), peso=700)
    ro = liscio(col("carminio"), .1, .9, .03)
    sagomato([rett(.440, .360, .06)], .100, ro, z + .030, .030, 1.130, -.060)
    sagomato([cerchio(.110, 40)], .060, liscio((.06, .06, .065), .4, .5, .03), z + .128, .020, 1.130, -.060)
    for x in (.93, 1.33):
        for y in (-.220, .100):
            sagomato([rett(.070, .130, .03)], .070, liscio((.05, .05, .055), .6, .3, .04), z + .002, .018, x, y)
    for s in (-1, 1):
        tubo([(1.130 + s * .17, .10, z + .100), (1.130 + s * .19, .68, z + .130)], .018, metallo("alluminio", .1), morbido=False)
    tubo([(.94, .68, z + .130), (1.32, .68, z + .130)], .028, liscio((.05, .05, .055), .6, .3, .04), morbido=False)


@insegna("tricase_120")
def f():
    """Ristorante: il pallottoliere, e il conto fa centoventi. Coperti, si spera, non euro."""
    strada((3.2, 1.0))
    le = vero("dark_wood", .7, forza=.5, luce=1.7)
    sagomato([rett(1.50, .900, .04), rett(1.34, .740, .02)[::-1]], .110, le, .012, .018, -.710, 0)
    co = [liscio(col(c), .08, .9, .02) for c in ("carminio", "giallo", "petrolio")]
    for j, n in enumerate((1, 2, 0)):
        y = .240 - .240 * j
        tubo([(-1.40, y, .070), (-.02, y, .070)], .010, metallo("alluminio", .1), morbido=False)
        for k in range(9):
            x = -1.330 + .104 * k if k < n else -.100 - .104 * (8 - k)
            sagomato([ovale(.049, .096, 30)], .090, co[j], .026 + .001 * (k % 2), .040, x, y)
    scritta("120", ALFA, .760, .110, .012, 1.34, .480, co[0], d=.046, smusso=.008)
    sul_muro("cucina salentina", JOSEFINO, .760, -.330, 1.36, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_sanda_lucia")
def f():
    """Caffè: il mandolino, che dopo il primo caffè suona da solo. Dopo il terzo non lo ferma nessuno."""
    strada((3.2, 1.5))
    ab, sc = vero("oak_veneer_01", .7, forza=.4, luce=1.3), vero("dark_wood", .5, luce=1.5)
    a = curva([(-1.44, .0), (-1.34, .42), (-.96, .66), (-.46, .58), (-.02, .30), (.34, .10), (.34, -.10), (-.02, -.30), (-.46, -.58), (-.96, -.66), (-1.34, -.42)], True, 9)
    z = pannello(verso_su(a), ab, .110, .012, orlo=sc, largo=.030, smusso=.016)
    zm = pannello(rett(1.20, .140, .01), sc, .030, .100, x=.740, smusso=.010)
    sagomato([verso_su([(1.20, .11), (1.46, .16), (1.43, .0), (1.46, -.16), (1.20, -.11)])], .070, sc, .060, .012)
    for k in range(4):
        for s in (-1, 1):
            borchia(1.26 + .052 * k, s * .175, .080, .020, metallo("ottone", .15))
    for k in range(9):
        sagomato([rett(.010, .130, .002)], .004, metallo("ottone", .15), zm, .001, .30 + .100 * k, 0)
    sagomato([cerchio(.155, 50)], .002, liscio((.03, .015, .01), .8, .1, 0), z, .0004, -.170, 0)
    for s in (-1, 1):
        for d in (.012, .034):
            tubo([(-1.22, s * d, z + .030), (1.30, s * d, z + .046)], .0032, metallo("ottone", .1), morbido=False)
    piatta("Santa", LOBSTER, -.760, .285, z, .74, .250, pittura("bordeaux", .03))
    piatta("Lucia", LOBSTER, -.760, -.245, z, .74, .250, pittura("bordeaux", .03))
    sul_muro("caffè · cornetti", JOSEFINO, .820, .420, 1.24, .150, pittura("petrolio", .05), peso=700)
    sul_muro("pasticciotti", JOSEFINO, .820, -.420, 1.10, .150, pittura("petrolio", .05), peso=700)


@insegna("tricase_chinel")
def f():
    """Regali: la palla con la neve dentro. L'unico posto di Tricase dove nevica tutto l'anno."""
    strada((3.2, 1.6))
    ve = liscio(tinta("#2f6f9f"), .04, 1., 0)
    cx = -.800
    t_ = [(cx + .58 * math.cos(math.radians(-50 + 7.1795 * k)), .140 + .58 * math.sin(math.radians(-50 + 7.1795 * k))) for k in range(40)]
    z = pannello(verso_su(t_), ve, .090, .012, smusso=.040)
    bi = liscio(col("bianco"), .6, .3, 0)
    sagomato([verso_su(curva([(cx - .40, -.210), (cx - .20, -.120), (cx + .10, -.170), (cx + .40, -.200), (cx + .34, -.285), (cx - .34, -.285)], True, 6))], .010, bi, z, .003)
    for x, h, c in ((cx - .24, .30, "crema"), (cx + .02, .46, "panna"), (cx + .25, .26, "crema")):
        sagomato([rett(.190, h, .004)], .012, liscio(col(c), .6, .3, .02), z + .004, .003, x, -.190 + h / 2)
        sagomato([verso_su([(x - .115, -.19 + h), (x + .115, -.19 + h), (x, -.06 + h)])], .014, bi, z + .006, .003)
        sagomato([rett(.050, .070, .004)], .003, liscio(col("giallo"), .3, .5, 0), z + .0155, .0006, x, -.110 + h * .45)
    r = random.Random(4)
    for k in range(60):
        t, q = r.uniform(0, 6.28), .50 * math.sqrt(r.random())
        x, y = cx + q * math.cos(t), .140 + q * math.sin(t)
        if y > -.20:
            borchia(x, y, z + .020, r.uniform(.008, .016), bi)
    sagomato([verso_su([(cx - .50, -.300), (cx + .50, -.300), (cx + .60, -.680), (cx - .60, -.680)])], .140, vero("dark_wood", .5, luce=1.5), .012, .024)
    zt = pannello(rett(.860, .190, .03), metallo("ottone", .18), .010, .150, x=cx, y=-.490, smusso=.003)
    piatta("idee regalo", JOSEFINO, cx, -.490, zt, .74, .110, pittura("notte", .03), peso=700)
    scritta("Chinel", OLEO, .680, .060, .012, 1.46, .460, liscio(col("carminio"), .15, .8, .03), d=.044, smusso=.008)


@insegna("tricase_vaccali_parrucchieri")
def f():
    """Parrucchiere: la pinza per i capelli, di quelle coi denti, che sta in fondo a ogni borsa e in nessuna tasca."""
    strada((3.2, 1.6))
    ta = [liscio(tinta(c), .12, .9, .03) for c in ("#8a4a1c", "#a8642a")]
    sagomato([verso_su(curva([(-1.44, .02), (-1.20, .46), (-.60, .70), (0, .74), (.60, .70), (1.20, .46), (1.44, .02), (1.20, .0), (-1.20, .0)], True, 8))], .090, ta[0], .012, .040)
    for k in range(13):
        x = -1.26 + .210 * k
        l = .42 + .16 * math.cos(x * 1.1)
        sagomato([goccia(x, .060, l, .170, -90 + x * 7)], .080, ta[k % 2], .030 + .002 * (k % 2), .026)
    z = pannello(rett(2.20, .440, .18), liscio(col("crema"), .2, .7, .03), .030, .100, y=.330, smusso=.010)
    piatta("Vaccali", LOBSTER, 0, .385, z, 1.16, .280, pittura("bordeaux", .03))
    piatta("PARRUCCHIERI", OSWALD, 0, .185, z, 1.00, .095, pittura("bordeaux", .03), peso=700)
    sagomato([rett(.420, .100, .05)], .140, metallo("ottone", .15), .040, .030, 0, .050)
    sul_muro("taglio · piega", JOSEFINO, 0, -.655, 1.60, .160, pittura("petrolio", .05), peso=700)


@insegna("tricase_sichaf")
def f():
    """Rosticceria: la comanda infilata nella guida della cucina. Tavolo quattro, tutto, e di corsa."""
    strada((3.2, 1.1))
    al = metallo("alluminio", .16, .15, .3)
    sagomato([rett(2.94, .150, .02)], .080, al, .012, .014, 0, .440)
    bi = liscio(col("bianco"), .6, .3, .04)
    sg = [(1.02 - 2.04 * k / 34, -.500 + (.030 if k % 2 else 0)) for k in range(35)]
    z = pannello(verso_su([(-1.02, .40), (1.02, .40)][::-1] + sg[::-1]), bi, .016, .030, smusso=.003)
    sagomato([rett(2.94, .060, .02)], .050, al, .070, .012, 0, .390)
    piatta("TAVOLO 4", PIXEL, -.560, .290, z, .74, .070, pittura("notte", .03))
    piatta("SUBITO!", PIXEL, .640, .290, z, .56, .070, pittura("carminio", .03))
    piatta("Sì Chef", KNEWAVE, 0, .050, z, 1.70, .330, pittura("carminio", .03))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.250, z, 1.80, .135, pittura("notte", .03), peso=700)
    for s, g, t in ((-1, 5, "x2"), (1, -4, "x7")):
        zk = pannello(spostata(rett(.300, .480, .004), s * 1.240, .140, g), liscio(tinta("#f6e07a" if s < 0 else "#f3b8c4"), .6, .3, .04), .014, .024, smusso=.003)
        piatta(t, CAVEAT, s * 1.240, .070, zk, .22, .190, pittura("notte", .03), gradi=g, peso=700)


@insegna("tricase_fresco_fruit")
def f():
    """Fruttivendolo: il blocco di ghiaccio con la frutta dentro. Più fresca di così è ancora sull'albero."""
    strada((3.2, 1.1))
    gh = liscio(tinta("#8fc9e6"), .05, 1., 0)
    a = verso_su([(-1.44, -.40), (-1.30, -.50), (1.24, -.50), (1.45, -.36), (1.44, .38), (1.26, .50), (-1.20, .50), (-1.45, .36)])
    z = pannello(a, gh, .140, .012, smusso=.040)
    ch = liscio(tinta("#b9e0f1"), .05, 1., 0)
    for b in ([(-1.38, .34), (-1.18, .44), (-.70, .44), (-1.00, .10), (-1.38, -.10)], [(1.38, -.30), (1.20, -.44), (.70, -.44), (1.05, -.05), (1.38, .12)], [(.60, .44), (1.20, .44), (1.38, .30), (1.00, .18)], [(-.60, -.44), (-1.24, -.44), (-1.38, -.34), (-1.05, -.16)]):
        sagomato([verso_su(b)], .002, ch, z - .001, .0006)
    for x, y, q, c in ((-1.12, .22, .150, "carminio"), (1.12, .24, .150, "arancio"), (-1.16, -.20, .130, "limone"), (1.16, -.18, .140, "verde")):
        sagomato([ovale(q, q * (.74 if c == "limone" else .96), 40)], .030, liscio(col(c), .1, .9, 0), z, .014, x, y, 20)
        sagomato([goccia(x + .02, y + q * .8, .110, .050, 40)], .012, liscio(col("bosco"), .3, .6, 0), z + .020, .004)
    piatta("Frutta Fresca", PACIFICO, 0, .090, z + .002, 1.76, .360, pittura("bordeaux", .02))
    piatta("frutta · verdura", JOSEFINO, 0, -.290, z + .002, 1.36, .140, pittura("notte", .02), peso=700)
    for x, l in ((-.90, .070), (-.20, .050), (.52, .080), (1.00, .050)):
        sagomato([goccia(x, -.475, l + .010, .040, -90)], .050, gh, .050, .016)


@insegna("tricase_suber_day")
def f():
    """Supermercato: la tessera coi bollini. Ne manca sempre uno, e la promozione è finita ieri."""
    strada((3.2, 1.6))
    z = pannello(rett(2.94, 1.46, .12), liscio(col("giallo"), .15, .8, .04), .030, .012, smusso=.008)
    z2 = pannello(rett(2.94, .620, .12), liscio(col("carminio"), .15, .8, .04), .002, z, y=.420, smusso=.0008)
    piatta("SUPER", LILITA, -.560, .460, z2, 1.40, .380, pittura("bianco", .02))
    piatta("Day", KAUSHAN, .780, .460, z2, .96, .420, pittura("giallo", .02))
    piatta("spesa di tutti i giorni", JOSEFINO, 0, -.005, z, 2.00, .145, pittura("bordeaux", .03), peso=700)
    for j in range(2):
        for k in range(7):
            x, y = -1.14 + .380 * k, -.250 - .290 * j
            u = j == 1 and k == 6
            sagomato([cerchio(.125, 40), cerchio(.113, 40)[::-1]], .002, pittura("bordeaux", .03), z, .0004, x, y)
            if not u:
                sagomato([[(.118 * (1 if i % 2 else .90) * math.cos(math.pi * i / 16), .118 * (1 if i % 2 else .90) * math.sin(math.pi * i / 16)) for i in range(32)]], .008, liscio(col("carminio" if (j + k) % 2 else "petrolio"), .2, .7, .03), z + .002, .002, x + .006 * ((k * 7) % 3 - 1), y)
                piatta("SI", LILITA, x + .006 * ((k * 7) % 3 - 1), y, z + .0102, None, .095, pittura("crema", .02), gradi=(k * 37 + j * 20) % 40 - 20)
            else:
                piatta("?", LILITA, x, y, z, None, .130, pittura("bordeaux", .02))


@insegna("tricase_che_vogria")
def f():
    """Pasticceria: la vetrinetta dei pasticciotti, con le impronte di chi ci si è appoggiato a guardare."""
    strada((3.2, 1.6))
    ot = metallo("ottone", .16, .15, .2)
    sagomato([rett(2.94, 1.00, .05)], .030, liscio(tinta("#f3d9c6"), .5, .4, .03), .012, .006, 0, .250)
    do = [granuloso(c, tuple(v * .7 for v in c), 14, .008, .5) for c in ((.86, .55, .20), (.80, .46, .14))]
    for k in range(8):
        x = -1.20 + .343 * k
        sagomato([ovale(.150, .100, 40)], .080, do[k % 2], .060, .040, x, .530)
        sagomato([rett(.270, .020, .008)], .070, liscio(col("bianco"), .5, .3, 0), .044, .006, x, .438)
    sagomato([rett(2.80, .030, .008)], .090, ot, .030, .010, 0, .415)
    sagomato([rett(2.94, 1.00, .05), rett(2.84, .900, .03)[::-1]], .140, ot, .012, .016, 0, .250)
    piatta("Che Voglia", LOBSTER, 0, .110, .0425, 2.10, .400, pittura("carminio", .03))
    bi = liscio((.97, .98, 1.), .6, .3, 0)
    for s in (-1, 1):
        cx, cy = s * 1.200, .060
        sagomato([ovale(.062, .072, 24)], .0016, bi, .0425, .0004, cx, cy - .050)
        for g, l in ((130 if s > 0 else 50, .09), (104, .125), (88, .135), (72, .125), (40 if s > 0 else 140, .09)):
            t = math.radians(g)
            sagomato([ovale(.040, .017, 16)], .0016, bi, .0425, .0004, cx + l * math.cos(t), cy - .050 + l * 1.05 * math.sin(t), g)
    z = pannello(rett(2.94, .400, .03), liscio(col("bordeaux"), .2, .7, .04), .120, .012, y=-.500, smusso=.020)
    piatta("pasticciotti · dolci salentini", JOSEFINO, 0, -.500, z, 2.50, .170, pittura("crema", .03), peso=700)


@insegna("tricase_agola")
def f():
    """Edicola: il vaso greco, di quando le notizie le scrivevano sui cocci. Il resto lo davano in olive."""
    strada((3.2, 1.5))
    te, ne = liscio(tinta("#c9682c"), .3, .6, .05), liscio((.035, .03, .03), .15, .8, .03)
    a = curva([(-1.10, .30), (-.70, .52), (-.10, .58), (.50, .46), (.90, .22), (1.10, .16), (1.30, .30), (1.36, .30), (1.36, -.30), (1.30, -.30), (1.10, -.16), (.90, -.22), (.50, -.46), (-.10, -.58), (-.70, -.52), (-1.10, -.30), (-1.34, -.36), (-1.42, -.34), (-1.42, .34), (-1.34, .36)], True, 7)
    z = pannello(verso_su(a), te, .110, .012, smusso=.045)
    for s in (-1, 1):
        tubo([(.50, s * .44, .070), (.80, s * .64, .080), (1.14, s * .54, .080), (1.20, s * .22, .070)], .040, ne)
    for x, h in ((-1.28, .52), (1.02, .24), (.80, .44)):
        sagomato([rett(.060, h, .004)], .002, ne, z - .0005, .0005, x, 0)
    for s in (-1, 1):
        for k in range(13):
            x = -.84 + .112 * k
            y = s * .350
            sagomato([rett(.096, .012, .001)], .0016, ne, z, .0004, x, y + .038)
            sagomato([rett(.012, .088, .001)], .0017, ne, z, .0004, x + .042, y)
            sagomato([rett(.070, .012, .001)], .0016, ne, z, .0004, x + .012, y - .038)
            sagomato([rett(.012, .056, .001)], .0018, ne, z, .0004, x - .020, y - .016)
    piatta("AGORÀ", CINZEL, -.160, .060, z, 1.50, .330, ne, peso=900)
    piatta("giornali · riviste", CINZEL, -.160, -.195, z, 1.30, .110, ne, peso=800)


@insegna("tricase_da_luigu")
def f():
    """Pizzeria: la pizza che gira sul dito. Una volta su dieci resta attaccata al soffitto, e si serve lo stesso."""
    strada((3.2, 1.1))
    cr = granuloso((.86, .60, .30), (.64, .36, .12), 12, .012, .6)
    z = pannello(ovale(1.44, .360, 110), cr, .100, .012, y=.160, smusso=.040)
    z = pannello(ovale(1.28, .285, 100), liscio(tinta("#f7e6b4"), .35, .6, .04), .006, z - .002, y=.160, smusso=.002)
    sagomato([ovale(1.31, .305, 100), ovale(1.25, .270, 100)[::-1]], .004, liscio(col("carminio"), .2, .7, .03), z - .003, .001, 0, .160)
    for x, y in ((-1.02, .20), (1.02, .12), (-.90, .05), (.92, .28)):
        sagomato([ovale(.090, .036, 24)], .006, liscio(col("carminio"), .2, .7, .03), z, .002, x, y)
    piatta("da Luigu", LOBSTER, 0, .170, z + .0005, 1.40, .340, pittura("bosco", .03))
    pe = liscio(tinta("#d99c74"), .55, .4, .03)
    sagomato([verso_su(raccorda([(-.050, -.56), (-.050, -.24), (0, -.19), (.050, -.24), (.050, -.56)], .03))], .080, pe, .012, .030)
    for s in (-1, 1):
        for k, (x, y) in enumerate(((.42, -.300), (.66, -.240))):
            tubo([(s * (x + .22 * t / 8), y + .055 * (t / 8) ** 1.5, .030) for t in range(9)], .010, liscio(col("carminio"), .3, .5, .03))
    sul_muro("cucina", JOSEFINO, -.620, -.430, .80, .150, pittura("bordeaux", .05), peso=700)
    sul_muro("salentina", JOSEFINO, .640, -.430, .90, .150, pittura("bordeaux", .05), peso=700)


@insegna("tricase_babaru")
def f():
    """Rosticceria: il turbante con la frutta della ballerina, e al posto delle banane tre panzerotti."""
    strada((3.2, 1.6))
    st = [stoffa(c, .07, .03) for c in ("fucsia", "giallo", "petrolio")]
    a = verso_su(curva([(-1.26, -.62), (-1.36, -.20), (-1.06, .14), (0, .26), (1.06, .14), (1.36, -.20), (1.26, -.62), (0, -.72)], True, 9))
    z = pannello(a, st[0], .100, .012, smusso=.045)
    for k, (y0, c) in enumerate(((.02, 1), (.11, 2))):
        b = [(-1.24 + 2.48 * j / 30, y0 - .30 * (2 * j / 30 - 1) ** 2) for j in range(31)]
        sagomato([verso_su(b + [(x, y + .085) for x, y in b[::-1]])], .012, st[c], z - .003 + .001 * k, .004)
    fr = [("carminio", -.84, .30, .150), ("arancio", -.52, .40, .165), ("limone", .60, .40, .140), ("verde", .90, .28, .150)]
    for c, x, y, q in fr:
        tornito([(0, 0), (q * .8, .0), (q, q * .4), (q * .75, q * .9), (0, q * 1.1)], liscio(col(c), .1, .9, .02), x, y, .040, "Z", 40)
    pa = granuloso((.88, .60, .26), (.66, .38, .12), 14, .010, .5)
    for k, (x, y, g) in enumerate(((-.20, .47, 24), (.06, .56, 0), (.32, .47, -24))):
        sagomato([spostata(lunetta(.430, .230), x, y, g)], .080, pa, .070 + .024 * (k == 1), .034)
    for x, y, g in ((-1.06, .22, 140), (1.10, .20, 40), (-.34, .62, 110), (.50, .62, 65)):
        sagomato([goccia(x, y, .26 if abs(x) > 1 else .13, .110, g)], .016, liscio(col("verde"), .3, .6, .03), .036, .006)
    piatta("Babalù", PACIFICO, 0, -.200, z + .010, 1.60, .400, pittura("crema", .03))
    piatta("pizze · rustici · panzerotti", JOSEFINO, 0, -.545, z, 2.00, .140, pittura("giallo", .03), peso=700)


@insegna("tricase_linea_ufficiu")
def f():
    """Cartoleria: la perforatrice, e i coriandoli che ne escono. A Carnevale li vende a parte."""
    strada((3.2, 1.6))
    ne, al = liscio(col("petrolio"), .22, .7, .04), metallo("alluminio", .15, .1, .2)
    fo = pannello(rett(2.60, .900, .006), liscio(col("bianco"), .6, .3, .03), .010, .012, x=.150, y=-.270, smusso=.002)
    for y in (-.06, -.48):
        sagomato([cerchio(.052, 30)], .001, liscio((.42, .36, .26), .9, .1, 0), fo, .0002, -1.020, y)
    piatta("Linea", ARCHIVO, .250, -.060, fo, 1.24, .290, pittura("petrolio", .03))
    piatta("Ufficio", ARCHIVO, .250, -.360, fo, 1.46, .290, pittura("carminio", .03))
    piatta("cartoleria · scuola", JOSEFINO, .250, -.610, fo, 1.60, .130, pittura("notte", .03), peso=700)
    sagomato([rett(.300, 1.00, .05)], .100, ne, .040, .024, -1.300, -.220)
    tubo([(-1.30, .20, .120), (-1.30, -.64, .120)], .050, al, morbido=False)
    sagomato([spostata(rett(1.30, .200, .08), -.700, .430, 12)], .110, ne, .060, .036)
    tubo([(-1.32, .22, .100), (-1.24, .31, .110)], .050, al)
    r = random.Random(5)
    for k in range(44):
        x, y = r.uniform(.10, 1.44), r.uniform(.28, .74)
        sagomato([cerchio(.034, 18)], .006, liscio(col(("carminio", "giallo", "petrolio", "bianco", "fucsia")[k % 5]), .5, .4, .02), .012 + .0004 * k, .001, x, y)


@insegna("tricase_estlo_parrucchieri")
def f():
    """Parrucchiere: la cresta, e che cresta. Si entra ragionieri e si esce cantanti."""
    strada((3.2, 1.6))
    C = ("fucsia", "arancio", "giallo", "verde", "petrolio", "blu", "viola")
    n = 21
    for k in range(n):
        x = -1.22 + 2.44 * k / (n - 1)
        h = .50 + .38 * math.cos(x * 1.15) + (.05 if k % 2 else 0)
        sagomato([goccia(x * .90, -.16, h, .220, 90 - x * 24)], .050, liscio(col(C[k * 7 // n]), .3, .6, .03), .014 + .0022 * (k * 5 % n), .018)
    z = pannello(verso_su(curva([(-1.40, -.10), (-.70, .02), (0, .06), (.70, .02), (1.40, -.10), (1.36, -.50), (0, -.60), (-1.36, -.50)], True, 8)), liscio((.05, .045, .05), .35, .6, .04), .120, .012, smusso=.040)
    for s in (-1, 1):
        for k in range(4):
            tornito([(0, 0), (.034, 0), (.012, .05), (0, .07)], metallo("alluminio", .1), s * 1.22, -.20 - .080 * k, z - .012, "Z", 16)
    piatta("Estro", SHRIK, 0, -.150, z, 1.30, .270, pittura("crema", .03))
    piatta("PARRUCCHIERI", OSWALD, 0, -.400, z, 1.24, .125, pittura("giallo", .03), peso=700)
    sul_muro("taglio · piega", JOSEFINO, 0, -.690, 1.30, .125, pittura("bordeaux", .05), peso=700)


@insegna("tricase_chalmant")
def f():
    """Estetica: il guanto lungo di raso nero, con l'anello sopra. Si toglie un dito alla volta, e ci vuole mezz'ora."""
    strada((3.2, 1.5))
    ra = liscio((.045, .038, .050), .22, .9, .02)
    b = verso_su(curva([(-1.44, .36), (-.60, .33), (.20, .25), (.56, .21), (.90, .27), (1.00, .0), (.90, -.27), (.56, -.25), (.20, -.27), (-.60, -.33), (-1.44, -.36)], False, 8))
    D = [(.90, .190, 1.40, .290, .058), (.94, .070, 1.46, .100, .060), (.94, -.060, 1.44, -.090, .058), (.90, -.180, 1.34, -.260, .052)]
    for x0, y0, x1, y1, q in D:
        g = math.degrees(math.atan2(y1 - y0, x1 - x0))
        sagomato([spostata(rett(math.dist((x0, y0), (x1, y1)) + .10, q * 2, q * .95), (x0 + x1) / 2 - .03, (y0 + y1) / 2, g)], .080, ra, .016, .034)
    sagomato([spostata(rett(.440, .130, .060), .720, .330, 48)], .080, ra, .014, .034)
    z = pannello(b, ra, .110, .012, smusso=.045)
    for x in (-.02, .10, .22):
        tubo([(x - .02, .24, z - .004), (x + .03, 0, z + .004), (x - .01, -.25, z - .004)], .012, ra)
    sagomato([rett(.070, .150, .02)], .030, metallo("oro", .1), .084, .010, 1.120, .078)
    di = liscio((.72, .90, .98), .02, 1., 0)
    sagomato([poligono(8, .088, 22.5)], .040, di, .104, .024, 1.120, .078)
    piatta("Charmant", PARISIENNE, -.700, .070, z + .0005, 1.20, .360, pittura("crema", .02), grasso=.008)
    sagomato([rett(.060, .740, .02)], .124, metallo("oro", .14), .010, .012, -1.410, 0)
    sul_muro("bellezza · benessere", JOSEFINO, -.300, -.560, 2.00, .160, pittura("bordeaux", .05), peso=700)


@insegna("tricase_stefamazzi")
def f():
    """Lavanderia: lo stendino aperto sul balcone, carico. Regge tutto, tranne la tramontana."""
    strada((3.2, 1.6))
    al = metallo("alluminio", .14, .1, .2)
    for s in (-1, 1):
        tubo([(s * 1.16, .46, .050), (s * .74, -.74, .050)], .020, al, morbido=False)
        tubo([(s * .78, .46, .030), (s * 1.24, -.74, .030)], .020, al, morbido=False)
        tubo([(s * 1.16, .46, .060), (s * 1.44, .64, .060)], .020, al, morbido=False)
    for y, x in ((.46, 1.16), (.55, 1.30), (.64, 1.44)):
        tubo([(-x, y, .066), (x, y, .066)], .013, al, morbido=False)
    a = verso_su(curva([(-1.02, .48), (0, .47), (1.02, .48), (1.04, -.10), (1.00, -.44), (.50, -.40), (0, -.46), (-.50, -.40), (-1.00, -.44), (-1.04, -.10)], True, 6))
    z = pannello(a, stoffa("crema", .09, .03), .026, .090, smusso=.010)
    sagomato([rett(1.98, .060, .002)], .002, pittura("celeste", .04), z, .0004, 0, -.330)
    piatta("Stefamazzi", OLEO, 0, .160, z, 1.80, .320, pittura("blu", .03))
    piatta("lavanderia · stireria", JOSEFINO, 0, -.160, z, 1.60, .135, pittura("carminio", .03), peso=700)
    for s, c in ((-1, "carminio"), (1, "petrolio")):
        for k in range(2):
            x = s * (1.14 + .17 * k)
            sagomato([verso_su(curva([(x - .060, .62), (x + .060, .62), (x + .058, .36), (x + .130 * s, .26), (x + .080 * s, .18), (x - .060 * s, .28)], True, 5))], .024, stoffa(c, .06, .03), .100, .010)
    for x in (-.90, -.30, .30, .90):
        sagomato([rett(.040, .130, .010)], .030, liscio(col("giallo"), .2, .7, .03), z - .004, .008, x, .490)


costruisci_tutte()
