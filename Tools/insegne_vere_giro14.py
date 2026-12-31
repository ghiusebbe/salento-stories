"""Le insegne di San Pancrazio Salentino, terza parte (quattordicesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


def filetto(a, dentro_, spesso, mat, z):
    """Un filo dipinto lungo il contorno, `dentro_` metri più in dentro."""
    sagomato([max(margine([a], -dentro_, .002), key=len), max(margine([a], -dentro_ - spesso, .002), key=len)], .0008, mat, z, .0001)


def sul_muro(t, font, x, y, larg, alt, mat, **altro):
    """Scritta piccola senza fondo: quasi piatta, se no l'ombra la impasta."""
    scritta(t, font, x, y, .003, larg, alt, mat, d=.005, smusso=.0005, **altro)


def riga(punti, largo):
    """Una linea larga uguale dappertutto (`striscia` si assottiglia ai capi, come una pennellata)."""
    su, giu = [], []
    for i, (x, y) in enumerate(punti):
        (x0, y0), (x1, y1) = punti[max(0, i - 1)], punti[min(len(punti) - 1, i + 1)]
        d = math.hypot(x1 - x0, y1 - y0)
        su.append((x - (y1 - y0) / d * largo / 2, y + (x1 - x0) / d * largo / 2))
        giu.append((x + (y1 - y0) / d * largo / 2, y - (x1 - x0) / d * largo / 2))
    return su + giu[::-1]


@insegna("sanpancrazio_portu_cesareu")
def f():
    """Pescheria: un pesce di lamiera fatto a squame, una sull'altra come le tegole."""
    strada((3.2, 1.45))
    corpo = curva([(-1.42, .02), (-1.10, .34), (-.50, .54), (.20, .50), (.80, .24), (1.02, .13), (1.02, -.13), (.80, -.24), (.20, -.52), (-.50, -.56), (-1.10, -.34)])
    coda = [(.94, 0), (1.42, .50), (1.30, 0), (1.42, -.50)]
    sagomato([margine([coda], 0, .012)[0]], .020, metallo("alluminio", .30, .2, .3), .012, .005)
    sagomato([corpo], .020, metallo("alluminio", .34, .2, .3), .014, .005)
    sq = [pittura(c, .16, lucido=.6) for c in ("azzurro", "acqua", "celeste")]
    interno = max(margine([corpo], -.030, .004), key=len)
    tonda = [(.110 * math.cos(math.radians(g)), .105 * math.sin(math.radians(g))) for g in range(0, 360, 20)]
    for c in range(14, -1, -1):                                         # dalla coda alla testa, così ognuna copre quella dietro
        for r in range(-5, 6):
            x, y = -.62 + .118 * c, r * .128 + (.064 if c % 2 else 0)
            for q in dentro([spostata(tonda, x, y)], interno):
                sagomato([q], .003, sq[(c + 2 * r) % 3], .0352 + .0022 * (14 - c) + .0007 * (r % 2), .0006)
    testa = dentro([curva([(-1.5, .7), (-.62, .7), (-.52, .30), (-.50, 0), (-.52, -.30), (-.62, -.7), (-1.5, -.7)])], interno)[0]
    z = pannello(testa, pittura("petrolio", .16, lucido=.5), .006, .068, smusso=.002)
    sagomato([poligono(40, .072)], .003, pittura("bianco", 0), z, .001, -1.000, .150)
    sagomato([poligono(40, .036)], .002, pittura("nero", 0), z + .0032, .0005, -1.010, .150)
    z = pannello(spostata(rett(1.90, .400, .20), .060, -.020), pittura("panna", .12), .014, .078, smusso=.003)
    piatta("PORTU CESAREU", BEBAS, .060, .040, z, 1.62, .215, pittura("notte", .10), grasso=.003)
    piatta("pesce fresco", LOBSTER, .060, -.140, z, .72, .105, pittura("carminio", .05))


@insegna("sanpancrazio_aroma")
def f():
    """Profumeria: la boccetta coricata, col profumo rosa a metà e la pompetta di stoffa."""
    strada((3.2, 1.3))
    boccia = rett(1.86, 1.02, .16)
    x0 = -.48
    sagomato([spostata(boccia, x0, 0)], .050, liscio((.62, .66, .68), .08, 1., 0), .010, .016)
    dentro_ = max(margine([boccia], -.070, .004), key=len)
    liq = dentro([[(x, -.9) for x in (1.2,)] + [(1.2, .16), (.6, .19), (0, .16), (-.6, .13), (-1.2, .16), (-1.2, -.9)]], dentro_)[0]
    sagomato([spostata(liq, x0, 0)], .002, liscio(col("rosa"), .10, .9, 0), .0604, .0006)
    oro_ = metallo("oro", .18, .1, .15)
    scatola(.120, .420, .060, oro_, .510, 0, .012, .008)
    scatola(.190, .620, .070, oro_, .660, 0, .010, .012)
    tubo([(.750, .080, .050), (.900, .130, .055), (.980, .060, .055)], .022, oro_)
    pera = curva([(.940, .110), (1.120, .250), (1.340, .190), (1.420, 0), (1.340, -.190), (1.120, -.250), (.940, -.070)])
    z = pannello(pera, pittura("fucsia", .10), .050, .014, smusso=.022)
    for y in (-.10, .02, .14):
        for q in dentro([[(.9, y - .004), (1.5, y * .6 - .004), (1.5, y * .6 + .004), (.9, y + .004)]], max(margine([pera], -.030, .004), key=len)):
            sagomato([q], .0008, oro_, z, .0001)
    ze = pannello(spostata(ovale(.700, .300, 90), x0, 0), pittura("panna", .08), .004, .064, filo=pittura("oro", .05), dentro=.026, spesso=.007, smusso=.001)
    piatta("Aroma", ITALIANA, x0, .055, ze, 1.02, .270, pittura("bordeaux", .05), grasso=.007)
    piatta("cosmesi · profumi", JOSEFINO, x0, -.170, ze, .72, .078, pittura("cacao", .03), peso=600)


@insegna("sanpancrazio_sise")
def f():
    """Supermercato di catena: il carrello acceso di plexiglas, col nome nel cesto."""
    strada((3.2, 1.5), alone=.10)
    ros, rosl = col("carminio"), liscio(col("rosso"), .35, .4, .05)
    cesto = margine([[(-1.06, .520), (1.36, .390), (1.12, -.280), (-.82, -.280)]], 0, .050)[0]
    tubo([(-1.42, .600, .060), (-1.17, .600, .060), (-1.04, .540, .060)], .030, rosl)
    tubo([(-.84, -.300, .050), (-.90, -.440, .050), (1.08, -.440, .050)], .022, rosl)
    z = luminosa(cesto, "rosso", metallo("alluminio"), .090, .85)
    for x in (-.660, .860):
        sagomato([poligono(50, .105)], .050, liscio((.05, .05, .055), .4, .3, .1), .020, .010, x, -.545)
        sagomato([poligono(40, .045)], .010, metallo("alluminio", .3), .070, .004, x, -.545)
    LUCI.append(piatta("SISE", BOWLBY, .110, .130, z, 1.62, .420, luce("bianco", 1.15)))
    piatta("spesa di tutti i giorni", MONT, .110, -.185, z, 1.46, .115, plastica("bianco"), peso=700)


@insegna("sanpancrazio_la_biga")
def f():
    """Pizzeria: la ruota della biga ha gli spicchi di una pizza, e il nome corre sul timone."""
    strada((3.2, 1.45))
    leg, fer = vero("stained_pine", 1.0, tinge=(.40, .21, .09), forza=.6, luce=1.2), metallo("ferro", .5, .2, .3)
    cx = -.800
    tim = [(-.40, .215), (1.36, .215), (1.44, .170), (1.44, -.170), (1.36, -.215), (-.40, -.215)]
    z = pannello(tim, leg, .034, .012, filo=pittura("ocra", .1), dentro=.026, spesso=.008, smusso=.006)
    piatta("LA BIGA", CINZEL, .650, .055, z, 1.20, .200, pittura("crema", .10), peso=900)
    piatta("pizze · rustici · panzerotti", CINZEL, .650, -.115, z, 1.26, .082, pittura("ocra", .05), peso=700)
    sagomato([poligono(90, .560)], .012, pittura("mattone", .16), .046, .002, cx, 0)
    moz, bas = pittura("panna", .08), pittura("bosco", .05)
    for k in range(8):
        g = math.radians(45 * k + 22.5)
        for q, w in ((.400, .066), (.250, .046)):
            sagomato([ovale(w * 1.15, w, 14)], .0008, moz, .0584, .0001, cx + q * math.cos(g + (.16 if q > .3 else -.1)), q * math.sin(g + (.16 if q > .3 else -.1)))
        sagomato([goccia(0, 0, .10, .05, 45 * k + 70)], .0008, bas, .0596, .0001, cx + .44 * math.cos(g - .20), .44 * math.sin(g - .20))
    sagomato(anello(.660, .660, .110, 100), .040, leg, .044, .010, cx, 0)
    sagomato(anello(.672, .672, .022, 100), .044, fer, .042, .004, cx, 0)
    for k in range(4):
        scatola(1.16, .050, .024, leg, cx, 0, .058 + .0006 * k, .008, 45 * k)
    tornito([(0, .070), (.060, .066), (.110, .030), (.120, 0)], metallo("bronzo", .3, .2, .3), cx, 0, .080, "Z")


@insegna("sanpancrazio_margaro")
def f():
    """Bar tabacchi: la schedina, con le crocette già fatte dal titolare."""
    strada((3.2, 1.35))
    z = pannello(rett(2.84, 1.16, .015), liscio(col("menta"), .85, 0, .2), .012, .010, smusso=.001)
    ver, ner = pittura("bosco", .06, lucido=0), pittura("notte", .06, lucido=0)
    segni = "1X2 1XX2 1"
    lato = .108
    for i in range(9):
        for j in range(3):
            x, y = .690 + j * .270, .455 - i * lato * 1.05
            sagomato([rett(.236, lato * .92), rett(.226, lato * .92 - .010)[::-1]], .0005, ver, z, .0001, x, y)
            piatta("1X2"[j], OSWALD, x - .070, y, z, None, .056, ver, peso=500)
            if (0, 1, 2, 0, 0, 1, 1, 2, 0)[i] == j:
                for g in (-1, 1):                                       # la crocetta a penna
                    sagomato([riga([(x + .035 - .042, y - g * .038), (x + .035 + .044, y + g * .042)], .014)], .0005, pittura("carminio", 0, lucido=0), z + .0008, .0001)
    scatola(.010, 1.02, .0005, ver, .480, 0, z, 0)
    piatta("MARGARO", ALFA, -.480, .150, z, 1.62, .290, ner)
    piatta("caffè · tabacchi · giocate", ALFA, -.480, -.130, z, 1.52, .110, pittura("carminio", .06, lucido=0))
    piatta("concorso n. 13", OSWALD, -1.000, .455, z, .58, .076, ver, peso=500)
    scatola(1.62, .006, .0005, ver, -.480, -.300, z, 0)
    piatta("firma: vincerò io", DAFOE, -.480, -.400, z, .96, .130, pittura("blu", 0, lucido=0))


@insegna("sanpancrazio_lo_scacco")
def f():
    """Bar: il re nero coricato. Scacco matto."""
    strada((3.2, 1.2))
    # profilo del re, dal piede (a sinistra) alla croce
    p = [(-1.42, .50), (-1.24, .50), (-1.21, .44), (-1.12, .40), (-1.05, .30), (-.95, .285), (.30, .235), (.38, .34), (.45, .34), (.47, .25), (.53, .25), (.56, .38), (.96, .47), (1.00, .40), (1.10, .12), (1.18, .10)]
    croce = [(1.18, .055), (1.26, .055), (1.25, .15), (1.35, .15), (1.34, .055), (1.42, .06)]
    a = p + croce
    a = a + [(x, -y) for x, y in a[::-1]]
    z = pannello(margine([a], 0, .012)[0], liscio((.018, .018, .021), .16, .8, .1), .050, .010, smusso=.018)
    oro_ = metallo("ottone", .2, .15, .2)
    for x, h in ((-1.180, .74), (.425, .56), (.545, .60)):
        scatola(.016, h, .006, oro_, x, 0, z - .002, .002)
    piatta("LO SCACCO", LIMELIGHT, -.340, .055, z, 1.26, .235, pittura("crema", .06))
    piatta("caffè · aperitivi", LIMELIGHT, -.340, -.150, z, .92, .090, pittura("ocra", .04))


@insegna("sanpancrazio_dafne_interni")
def f():
    """Arredamento: il paralume acceso sulla mensola, e il nome accanto."""
    strada((3.2, 1.6), sole=.75, alone=.22)
    leg = vero("oak_veneer_01", 1.2, tinge=(.60, .38, .18), forza=.55, luce=1.2)
    scatola(2.84, .070, .110, leg, 0, -.440, .010, .008)
    par = [(-1.300, -.020), (-.600, -.020), (-.740, .520), (-1.160, .520)]
    LUCI.append(sagomato([par], .060, acceso((1., .66, .30), 1.25), .040, .006))
    ott = metallo("ottone", .2, .15, .25)
    for y, w in ((-.020, .715), (.520, .435)):
        scatola(w, .016, .070, ott, -.950, y, .038, .004)
    tornito([(.020, -.02), (.020, -.16), (.075, -.22), (.090, -.28), (.050, -.36), (.130, -.40)], pittura("bosco", .05, lucido=.8), -.950, 0, .075)
    scritta("Dafne", PLAYFAIR, .340, .110, .010, 1.36, .420, pittura("bosco", .10), d=.018, peso=800, smusso=.002)
    sul_muro("I N T E R N I", JOSEFINO, .340, -.240, 1.34, .140, pittura("bosco", .08), peso=600)
    sul_muro("mobili · arredo", JOSEFINO, .340, -.640, 1.10, .115, pittura("cacao", .05), peso=700)


@insegna("sanpancrazio_lilla_e_viole")
def f():
    """Fiori: il mazzo già incartato, coricato, legato col nastro."""
    strada((3.2, 1.4))
    r = random.Random(12)
    for k in range(16):                                                  # le foglie che escono dietro
        g = -78 + 156 * k / 15
        sagomato([goccia(0, 0, .40, .13, g)], .006, pittura("bosco" if k % 2 else "oliva", .12), .010 + .0006 * k, .002, .980, 0)
    carta = [(-1.42, .200), (-1.16, .085), (1.02, .600), (1.10, .30), (1.04, 0), (1.10, -.30), (1.02, -.600), (-1.16, -.085), (-1.42, -.200)]
    z = pannello(carta, liscio((.60, .47, .66), .8, 0, .15), .016, .022, smusso=.003)
    sagomato([[(-1.14, .070), (1.00, .570), (.55, .02), (-1.14, -.070)]], .001, liscio((.68, .56, .73), .8, 0, .1), z, .0002)
    i = 0
    for x, y in ((.98, .50), (1.14, .31), (.92, .27), (1.21, .08), (1.00, .04), (1.14, -.16), (.93, -.20), (1.06, -.38), (.97, -.54)):
        c, m = (("viola", "giallo"), ("lilla", "panna"), ("notte", "ocra"))[i % 3]
        n, q = 5, .098 if i % 2 else .112
        for k in range(n):
            g = 360 * k / n + i * 23
            sagomato([ovale(q * .62, q * .52, 24)], .004, pittura(c, .08), z + .004 + .0050 * i + .0006 * k, .0012, x + q * .60 * math.cos(math.radians(g)), y + q * .60 * math.sin(math.radians(g)), g)
        sagomato([poligono(20, q * .26)], .003, pittura(m, 0), z + .0125 + .0050 * i, .001, x, y)
        i += 1
    for g in (-28, 28, 160, 200):
        sagomato([goccia(0, 0, .34 if abs(g) < 90 else .26, .12, g)], .008, pittura("viola", .05), z + .004 + abs(g) * .00001, .002, -1.160, 0)
    scatola(.070, .200, .012, pittura("viola", .05), -1.160, 0, z + .010, .004)
    piatta("Lillà e Viole", LOBSTER, .040, .030, z + .002, 1.40, .300, pittura("viola", .06))
    piatta("fiori · piante", LOBSTER, .330, -.210, z + .002, .74, .120, pittura("notte", .04))


@insegna("sanpancrazio_mita")
def f():
    """Supermercato: «mità» vuol dire metà, e il cartello è tagliato a metà e scivolato."""
    strada((3.2, 1.4))
    w, h = 2.80, .96
    sx = [(-w / 2, -h / 2), (.10, -h / 2), (-.14, h / 2), (-w / 2, h / 2)]
    dx = [(.10, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-.14, h / 2)]
    b = lettere(testo="MITÀ", font=BOWLBY, larg=2.20, alt=None, tondo=.002)
    alto = max(q[1] for a in b for q in a) - min(q[1] for a in b for q in a)
    k = min(1, .66 / alto)
    b = [[(x * k * 1.12, y * k + .080) for x, y in a] for a in b]
    for lato, c, inch, dy, dxx in ((sx, "bosco", "giallo", .075, -.022), (dx, "giallo", "bosco", -.075, .022)):
        z = pannello(spostata(lato, dxx, dy), pittura(c, .16, lucido=.4), .032, .010, smusso=.005)
        pezzi = O.margine(b, 0, .0006, dentro=lato)
        sagomato([spostata(a, dxx, dy) for a in pezzi], .0008, pittura(inch, .10), z, .0001)
        piatta("spesa di" if lato is sx else "tutti i giorni", MONT, (-.700 if lato is sx else .740) + dxx, -.365 + dy, z, .62 if lato is sx else .90, .120, pittura(inch, .06), peso=800)


@insegna("sanpancrazio_mai_tardi")
def f():
    """Pizzeria: il cartone della pizza che corre così forte da lasciarsi dietro le righe."""
    strada((3.2, 1.3))
    q = lambda x, y: (x + .30 * y, y)
    ros = pittura("rosso", .16, lucido=.3)
    for i, (y, l) in enumerate(((.38, .52), (.19, .86), (0, .60), (-.19, .96), (-.38, .44))):
        pannello([q(-.42 - l, y - .038), q(-.30, y - .038), q(-.30, y + .038), q(-.42 - l, y + .038)], ros if i % 2 == 0 else pittura("ocra", .16), .012, .010, smusso=.003)
    a = [q(-.62, -.50), q(1.24, -.50), q(1.24, .50), q(-.62, .50)]
    z = pannello(a, vero("rough_linen", .5, tinge=(.70, .50, .29), forza=.88, luce=1.35), .040, .018, smusso=.004)
    filetto(a, .038, .010, ros, z)
    piatta("MAI TARDI", BOWLBY, .320, .120, z, 1.44, .300, ros, piega=lambda x, y: (x + .30 * y, y))
    piatta("pizze · rustici", OSWALD, .260, -.155, z, 1.10, .120, pittura("cacao", .10), peso=600, piega=lambda x, y: (x + .30 * y, y))
    piatta("panzerotti", OSWALD, .220, -.325, z, .74, .120, pittura("cacao", .10), peso=600, piega=lambda x, y: (x + .30 * y, y))


@insegna("sanpancrazio_luna_piena")
def f():
    """Pizzeria: la luna accesa, che a guardarla bene è una pizza, dietro una nuvola di lamiera."""
    strada((3.2, 1.6), sole=.65, alone=.26)
    r = random.Random(4)
    cy = .140
    sagomato([poligono(100, .640)], .070, metallo("alluminio", .3), .010, .006, .420, cy)
    LUCI.append(sagomato([poligono(100, .620)], .006, acceso((1., .74, .30), 1.15), .080, .001, .420, cy))
    for x, y, q, c in ((.20, .34, .105, 0), (-.14, .40, .070, 1), (.42, .12, .080, 1), (-.36, .14, .090, 0), (.05, .13, .065, 1), (-.10, -.08, .080, 0)):
        sagomato([ovale(q, q * .92, 30)], .0008, liscio((.85, .40, .12) if c == 0 else (.92, .58, .20), .4, .2, 0), .0868, .0001, .420 + x, cy + y)
    a = fusa(spostata(rett(2.84, .420, .21), 0, -.420), spostata(ovale(.420, .300, 40), -.820, -.250), spostata(ovale(.330, .230, 40), -.300, -.220), spostata(ovale(.300, .200, 40), 1.020, -.300), tondo=.020)
    z = pannello(a, pittura("notte", .16, lucido=.4), .030, .100, smusso=.006)
    piatta("Luna Piena", OLEO, -.200, -.320, z, 1.86, .330, pittura("crema", .08))
    piatta("pizze · rustici · panzerotti", OLEO, 0, -.550, z, 1.50, .108, pittura("ocra", .04))


@insegna("sanpancrazio_terra_nostra")
def f():
    """Fruttivendolo: una carota grande di legno dipinto, col ciuffo e un po' di terra."""
    strada((3.2, 1.3))
    for k, (l, g) in enumerate(((.62, 150), (.60, 210), (.66, 180), (.52, 128), (.50, 232), (.64, 165), (.62, 196))):
        sagomato([goccia(0, 0, l, .17, g)], .010, pittura("verde" if k % 2 else "bosco", .14, legno=True), .010 + .0022 * k, .003, -.780, .010)
    a = curva([(-.900, 0), (-.860, .300), (-.700, .440), (-.300, .420), (.300, .310), (.950, .130), (1.420, -.020), (.950, -.160), (.300, -.320), (-.300, -.430), (-.700, -.440), (-.860, -.290)])
    z = pannello(a, pittura("arancio", .20, legno=True), .036, .030, smusso=.008)
    interno = max(margine([a], -.012, .003), key=len)
    for x, su, l in ((-.70, 1, .16), (-.36, -1, .20), (.10, 1, .13), (.46, -1, .12), (.86, 1, .08), (-.55, -1, .10), (.98, -1, .07)):
        for q in dentro([[(x, su * .5), (x + .012, su * .5), (x + .02, su * (.46 - .26 * max(0, x) - l)), (x + .006, su * (.46 - .26 * max(0, x) - l))]], interno):
            sagomato([q], .0008, pittura("mattone", .05), z, .0001)
    piatta("TERRA NOSTRA", PAYTONE, -.080, .040, z, 1.44, .215, pittura("panna", .12), piega=lambda x, y: (x, y * (1.28 - .36 * x)))
    piatta("frutta · verdura", PAYTONE, -.240, -.200, z, .84, .105, pittura("bosco", .06))


@insegna("sanpancrazio_punto_verde")
def f():
    """Fiori: un pezzo di pianta del paese, e il puntatore verde che dice «è qui»."""
    strada((3.2, 1.6))
    y0 = -.200
    a = spostata(rett(2.84, .960, .05), 0, y0)
    z = pannello(a, liscio((.80, .77, .68), .5, .2, .15), .022, .010, smusso=.004)
    interno = max(margine([a], -.004, .001), key=len)
    bia = liscio(col("bianco"), .5, .1, 0)
    for q in dentro([[(-1.5, -.9), (-.95, -.9), (-.70, -.35), (-1.5, -.20)], [(.95, .5), (1.6, .5), (1.6, -.10), (1.12, -.02)]], interno):
        sagomato([q], .0005, liscio((.45, .62, .38), .5, .1, 0), z, .0001)
    for i, (pts, w) in enumerate((([(-1.6, -.28), (-.50, -.10), (.70, .06), (1.6, .02)], .062), ([(-.72, .6), (-.62, -.1), (-.90, -.9)], .046), ([(1.02, .6), (1.10, .05), (.96, -.9)], .046), ([(-1.6, .14), (-.68, .16), (.30, .5)], .030), ([(-.2, -.9), (-.30, -.08)], .030), ([(.42, -.9), (.36, .02)], .030))):
        for q in dentro([riga(pts, w)], interno):
            sagomato([q], .0005, bia, z + .0008 + .0002 * i, .0001)
    zt = pannello(spostata(rett(1.92, .560, .06), .380, y0 - .040), pittura("panna", .08), .010, z + .003, smusso=.002)
    piatta("Punto Verde", MONT, .380, y0 + .040, zt, 1.66, .230, pittura("bosco", .06), peso=800)
    piatta("fiori · piante", MONT, .380, y0 - .200, zt, .86, .110, pittura("verde", .04), peso=600)
    pin = [(.330 * math.cos(math.radians(g)), .330 * math.sin(math.radians(g))) for g in range(-28, 209, 6)] + [(0, -.700)]
    zp = pannello(spostata(pin, -1.010, .400), plastica("verde", .18, .7), .050, .040, smusso=.010)
    sagomato([poligono(50, .200)], .003, plastica("bianco"), zp, .001, -1.010, .400)
    figura_("daisy", -1.010, .400, zp + .0034, .270, pittura("verde", 0))


@insegna("sanpancrazio_alma_moda")
def f():
    """Abbigliamento: una cravatta stesa, di seta a righe, col nome cucito."""
    strada((3.2, 1.15))
    a = [(-1.42, 0), (-1.10, .420), (.700, .200), (.760, .150), (.760, -.150), (.700, -.200), (-1.10, -.420)]
    seta = lambda c: vero("rough_linen", .16, tinge=col(c), forza=.93, luce={"notte": .30, "bordeaux": .45, "ocra": 1.1}[c])
    z = pannello(margine([a], 0, .006)[0], seta("notte"), .018, .010, smusso=.006)
    interno = max(margine([a], -.008, .002), key=len)
    for k in range(-1, 9):
        x = -1.30 + .30 * k
        for w, dx, c in ((.070, 0, "bordeaux"), (.014, .062, "ocra")):
            for q in dentro([riga([(x + dx - .22, -.5), (x + dx + .22, .5)], w)], interno):
                sagomato([q], .0006, seta(c), z, .0001)
    nodo = [(.740, .170), (1.120, .270), (1.180, .210), (1.180, -.210), (1.120, -.270), (.740, -.170)]
    zn = pannello(margine([nodo], 0, .020)[0], seta("notte"), .034, .014, smusso=.012)
    for q in dentro([riga([(.80, .5), (1.10, -.5)], .070)], max(margine([nodo], -.018, .004), key=len)):
        sagomato([q], .0006, seta("bordeaux"), zn, .0001)
    for s in (-1, 1):
        sagomato([[(1.15, s * .02), (1.42, s * .16), (1.42, s * .30), (1.15, s * .20)]], .016, seta("notte"), .010, .004)
    ze = pannello(spostata(rett(1.46, .430, .02), -.260, 0), pittura("panna", .06, lucido=0), .003, z + .001, smusso=.001)
    cuciti(spostata(rett(1.41, .380, .015), -.260, 0), liscio(col("bordeaux"), .8, 0, 0), ze)
    piatta("Alma Moda", ABRIL, -.260, .055, ze, 1.20, .210, pittura("notte", .04), grasso=.003)
    piatta("moda donna · uomo", JOSEFINO, -.260, -.120, ze, .96, .080, pittura("bordeaux", .02), peso=700)


@insegna("sanpancrazio_piccinni")
def f():
    """Vestiti per bambini: il trenino di legno, due lettere per vagone."""
    strada((3.2, 1.30))
    c_ = lambda n: pittura(n, .12, legno=True, lucido=.4)
    ner = c_("cacao")
    scatola(2.90, .030, .030, vero("oak_veneer_01", .8, tinge=(.62, .42, .22), forza=.5, luce=1.2), 0, -.540, .010, .004)
    def ruote(xs, q):
        for x in xs:
            sagomato([poligono(40, q)], .030, ner, .040, .007, x, -.525 + q)
            sagomato([poligono(24, q * .36)], .008, c_("giallo"), .070, .002, x, -.525 + q)
    muso = fusa(spostata(rett(.62, .300, .04), -1.070, -.190), spostata(rett(.300, .600, .03), -.910, -.045), tondo=.004)
    pannello(muso, c_("rosso"), .044, .012, smusso=.010)
    sagomato([[(-1.31, -.06), (-1.19, -.06), (-1.15, .190), (-1.35, .190)]], .044, c_("blu"), .012, .008)
    scatola(.400, .060, .056, c_("blu"), -.910, .285, .010, .012)
    sagomato([rett(.160, .170, .02)], .004, c_("panna"), .0564, .001, -.910, .110)
    ruote((-1.260, -.900), .110)
    for x, y, q in ((-1.20, .300, .055), (-1.09, .400, .075), (-.93, .470, .060)):
        sagomato([poligono(30, q)], .016, c_("panna"), .012, .005, x, y)
    for i, (t, c, inch) in enumerate((("PI", "giallo", "blu"), ("CC", "azzurro", "panna"), ("IN", "verde", "panna"), ("NI", "arancio", "panna"))):
        x = -.440 + .545 * i
        scatola(.110, .036, .020, ner, x - .272, -.300, .014, .004)
        z = pannello(spostata(rett(.470, .500, .03), x, -.120), c_(c), .044, .012, smusso=.010)
        piatta(t, PAYTONE, x, -.115, z, None, .270, c_(inch))
        ruote((x - .135, x + .135), .078)
    sul_muro("vestiti per bambini", PAYTONE, .380, .330, 1.72, .165, pittura("blu", .08))


@insegna("sanpancrazio_lo_scrittore")
def f():
    """Bar: il foglio nel rullo della macchina da scrivere, fermo a metà della riga."""
    strada((3.2, 1.3))
    fogl = [(-1.10, -.36), (1.10, -.36), (1.12, .540), (-1.08, .560)]
    z = pannello(fogl, liscio((.86, .84, .77), .9, 0, .2), .006, .044, smusso=.001)
    inch = pittura("nero", .22, lucido=0)
    piatta("Lo Scrittore", "CourierPrime.ttf", -.040, .240, z, 1.80, .290, inch)
    piatta("caffè · aperitivi", "CourierPrime.ttf", -.380, -.080, z, 1.12, .125, inch)
    scatola(.012, .130, .0006, pittura("carminio", 0), .260, -.080, z, 0)
    gom, cro = liscio((.030, .030, .034), .45, .3, .2), metallo("cromo", .14, .1, .15)
    tornio_x([(.105, -1.22), (.115, -1.20), (.115, 1.20), (.105, 1.22)], gom, 0, -.420, .070, .7)
    for s in (-1, 1):
        tornio_x([(.030, 0), (.030, .06), (.090, .065), (.100, .09), (.100, .18), (.080, .20), (0, .20)] if s > 0 else [(0, -.20), (.080, -.20), (.100, -.18), (.100, -.09), (.090, -.065), (.030, -.06), (.030, 0)], cro, s * 1.22, -.420, .070, .7)
    scatola(2.30, .020, .014, cro, 0, -.268, .110, .004)
    for x in (-.700, .700):
        sagomato([rett(.120, .070, .02)], .020, cro, .112, .005, x, -.268)


@insegna("sanpancrazio_la_sfoglia")
def f():
    """Pasta fresca: il mattarello lungo appeso, e la sfoglia tirata che gli pende sotto."""
    strada((3.2, 1.35))
    leg = vero("oak_veneer_01", 1.2, tinge=(.72, .48, .24), forza=.55, luce=1.3)
    xs = [-1.16 + 2.32 * k / 40 for k in range(41)]
    r = random.Random(8)
    orlo = [(x, -.500 + .030 * math.sin(4.1 * x + 1) + .018 * math.sin(11 * x) + r.uniform(-.006, .006)) for x in xs]
    past = granuloso((.88, .70, .36), (.82, .62, .28), 6, .001, .75)
    z = pannello([(-1.14, .42), (1.14, .42)][::-1] + curva([(-1.14, .42), (-1.18, .05), *orlo[::4], (1.18, .05), (1.14, .42)], False, 5)[1:-1], past, .014, .020, smusso=.004)
    tornio_x([(.030, -1.44), (.060, -1.42), (.068, -1.34), (.046, -1.24), (.060, -1.20), (.125, -1.16), (.125, 1.16), (.060, 1.20), (.046, 1.24), (.068, 1.34), (.060, 1.42), (.030, 1.44)], leg, 0, .420, .080, .7)
    piatta("La Sfoglia", LOBSTER, 0, .030, z, 1.76, .370, pittura("carminio", .10))
    piatta("sagne · orecchiette · pane", LOBSTER, 0, -.310, z, 1.66, .130, pittura("cacao", .08))


@insegna("sanpancrazio_tutto_sparagnu")
def f():
    """Market: lo scontrino, strappato ai due capi, che finisce col risparmio."""
    strada((3.2, 1.25))
    r = random.Random(5)
    dente = lambda x, s: [(x + s * (.030 if k % 2 else 0), -.53 + 1.06 * k / 30) for k in range(31)]
    a = dente(1.40, 1) + dente(-1.40, -1)[::-1]
    z = pannello(a, liscio((.87, .87, .84), .7, .05, .15), .008, .012, smusso=.001)
    ner = sbiadito((.05, .05, .07), (.87, .87, .84), .22, 30)
    piatta("TUTTO SPARAGNU", BEBAS, -.390, .240, z, 1.72, .340, ner, grasso=.003)
    piatta("ALIMENTARI · CASA", BEBAS, -.390, -.040, z, 1.12, .130, ner)
    for k in range(38):
        scatola(.026, .006, .0005, ner, -1.235 + .0465 * k, -.160, z, 0)
    x = -1.230
    for k in range(52):                                                  # il codice a barre
        w = r.choice((.006, .010, .016))
        scatola(w, .220, .0005, pittura("nero", .05, lucido=0), x + w / 2, -.330, z, 0)
        x += w + r.choice((.007, .012, .018))
    for k, (t, p) in enumerate((("PANE", "1,20"), ("LATTE", "1,49"), ("SCOPA", "3,90"), ("SCONTO", "-6,50"))):
        y = .400 - .115 * k
        c = ner if k < 3 else pittura("carminio", .1, lucido=0)
        piatta(t, OSWALD, .640, y, z, None, .064, c, peso=500, ancora="s")
        piatta(p, OSWALD, 1.330, y, z, None, .064, c, peso=500, ancora="d")
    scatola(.70, .008, .0005, ner, .985, -.030, z, 0)
    piatta("TOTALE", OSWALD, .985, -.130, z, .44, .090, ner, peso=600)
    piatta("€ 0,09", OSWALD, .985, -.340, z, .70, .220, ner, peso=700)


@insegna("sanpancrazio_casa_mia")
def f():
    """Fiori e regali: lo zerbino di cocco della porta di casa."""
    strada((3.2, 1.3))
    r = random.Random(11)
    a = rett(2.84, 1.10, .02)
    z = pannello(a, granuloso((.44, .27, .12), (.26, .14, .055), 42, .012, .95), .034, .010, smusso=.010)
    filetto(a, .070, .034, granuloso((.05, .035, .028), (.09, .06, .04), 42, .008, .95), z)
    ner = granuloso((.035, .024, .020), (.075, .050, .034), 46, .008, .95)
    piatta("CASA MIA", STAAT, .200, .090, z, 1.84, .400, ner)
    piatta("fiori · piante · regali", STAAT, .200, -.270, z, 1.40, .140, ner)
    figura_("dandelion-flower", -1.020, 0, z, .520, granuloso((.40, .05, .05), (.26, .03, .03), 46, .008, .95))


@insegna("sanpancrazio_sonietta")
def f():
    """Parrucchiera: il phon color acqua degli anni Sessanta, che soffia il motto."""
    strada((3.2, 1.6))
    corpo = curva([(-1.42, .20), (-1.32, .46), (-1.04, .62), (-.60, .62), (.10, .47), (.36, .42), (.36, .02), (.10, -.04), (-.60, -.20), (-1.04, -.22), (-1.32, -.06)])
    man = [(-1.10, -.10), (-.66, -.12), (-.58, -.70), (-.94, -.74)]
    zm = pannello(margine([man], 0, .040)[0], plastica("panna", .25, .6), .046, .010, smusso=.016)
    sagomato([rett(.120, .180, .03)], .012, plastica("carminio"), zm - .002, .004, -.830, -.360, 6)
    z = pannello(corpo, plastica("acqua", .18, .7), .060, .020, smusso=.022)
    cro = metallo("cromo", .12, .08, .1)
    scatola(.130, .470, .070, cro, .400, .220, .018, .012)
    for k in range(5):
        scatola(.018, .20 + .05 * (2 - abs(k - 2)), .004, liscio((.02, .06, .07), .6), -1.300 + .044 * k, .200, z, .001)
    piatta("Sonietta", LOBSTER, -.390, .215, z, 1.20, .330, plastica("bianco"))
    for k, (y, l) in enumerate(((.400, .74), (.220, .92), (.040, .74))):  # l'aria
        xs = [.540 + l * j / 24 for j in range(25)]
        tubo([(x, y + .022 * math.sin((x - .54) * 11), .030) for x in xs], .010, plastica("carminio" if k == 1 else "acqua"))
    sul_muro("taglio", LOBSTER, .100, -.310, .56, .200, pittura("carminio", .08))
    sul_muro("e piega", LOBSTER, .860, -.310, .74, .200, pittura("petrolio", .08))


@insegna("sanpancrazio_di_renzo")
def f():
    """Elettronica: la lampadina coricata, col nome che fa da filamento."""
    strada((3.2, 1.35), sole=.40, cielo=.7, alone=.45)
    v = curva([(1.42, 0), (1.30, .330), (.95, .540), (.40, .560), (-.20, .430), (-.62, .270), (-.80, .230), (-.80, -.230), (-.62, -.270), (-.20, -.430), (.40, -.560), (.95, -.540), (1.30, -.330)])
    z = pannello(v, liscio((.055, .040, .030), .10, .9, .05), .034, .010, orlo=metallo("cromo", .15, .1, .1), largo=.020, alto=.018, smusso=.012)
    ott = metallo("ottone", .22, .2, .3)
    for k in range(6):
        scatola(.084, .430 - .012 * (k % 2) * 3, .056 + .012 * (k % 2), ott, -.850 - .078 * k, 0, .010, .014, 5)
    sagomato([[(-1.28, .160), (-1.28, -.160), (-1.42, -.070), (-1.42, .070)]], .050, liscio((.03, .03, .03), .4, .3, 0), .010, .008)
    for s in (-1, 1):
        tubo([(-.780, s * .080, z + .02), (-.560, s * .100, z + .02), (-.430, s * .030, z + .035)], .007, ott)
    LUCI.append(piatta("Di Renzo", LOBSTER, .380, .070, z + .004, 1.50, .400, acceso((1., .50, .11), 2.5)))
    piatta("elettronica · casa", OSWALD, .420, -.290, z, .96, .110, pittura("ocra", .03), peso=500)


@insegna("sanpancrazio_esperto")
def f():
    """Elettronica: l'oscilloscopio del laboratorio, con l'onda che fa da sottolineatura."""
    strada((3.2, 1.45), sole=.75, alone=.22)
    z = pannello(rett(2.84, 1.26, .08), pittura("tortora", .20, lucido=.3), .060, .010, smusso=.014)
    sagomato([spostata(rett(1.98, 1.02, .12), -.350, 0), spostata(rett(1.88, .92, .09), -.350, 0)[::-1]], .024, liscio((.06, .06, .065), .4, .3, .1), z - .002, .008)
    zs = pannello(spostata(rett(1.90, .94, .09), -.350, 0), liscio((.008, .035, .025), .10, .9, 0), .002, z, smusso=.0005)
    rete = liscio((.03, .13, .085), .4, .1, 0)
    for k in range(-4, 5):
        scatola(.005, .88, .0004, rete, -.350 + k * .205, 0, zs, 0)
    for k in range(-2, 3):
        scatola(1.84, .005, .0004, rete, -.350, k * .180, zs + .0005, 0)
    ver = acceso((.10, 1., .38), 1.7)
    LUCI.append(piatta("ESPERTO", AUDIO, -.350, .140, zs + .0012, 1.62, .260, ver))
    xs = [-1.24 + 1.78 * j / 160 for j in range(161)]
    onda_ = [(x, -.180 + .115 * math.sin(14 * x) * math.exp(-((x + .35) / .55) ** 2)) for x in xs]
    LUCI.append(tubo([(x, y, zs + .004) for x, y in onda_], .0065, ver))
    piatta("elettronica · casa", AUDIO, -.350, -.365, zs + .0012, 1.06, .080, liscio((.20, .75, .40), .5, 0, 0))
    cro = metallo("alluminio", .25, .15, .2)
    for i, (x, y) in enumerate(((.840, .360), (1.180, .360), (.840, .020), (1.180, .020))):
        for g in range(-135, 136, 45):
            scatola(.008, .030, .0005, pittura("nero", 0), x + .138 * math.sin(math.radians(g)), y + .138 * math.cos(math.radians(g)), z, 0, -g)
        sagomato([poligono(40, .100)], .036, liscio((.04, .04, .045), .4, .3, .1), z, .008, x, y)
        g = (-40, 70, 15, 110)[i]
        scatola(.014, .080, .002, pittura("bianco", 0), x + .050 * math.sin(math.radians(g)), y + .050 * math.cos(math.radians(g)), z + .036, 0, -g)
    for x in (.840, 1.180):
        sagomato(anello(.070, .070, .026, 40), .020, cro, z, .005, x, -.350)
        sagomato([poligono(20, .018)], .014, metallo("ottone", .2), z, .003, x, -.350)


costruisci_tutte()
