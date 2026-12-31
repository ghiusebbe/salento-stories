"""Le insegne di Squinzano (sedicesimo giro, dicembre 2026): una funzione per insegna.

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


@insegna("squinzano_alla_moda")
def f():
    """Parrucchiera: un bigodino gigante, con la sua forcina infilata."""
    strada((3.2, 1.25))
    ros = plastica("rosa", .25, .6)
    a = rett(2.60, .900, .10)
    buchi = [spostata(ovale(.030, .046, 16), -1.17 + .13 * i, y) for i in range(19) for y in (-.375, -.265, .265, .375)]
    sagomato([spostata(rett(2.50, .84, .08), 0, 0)], .010, liscio((.36, .10, .16), .6, .1, 0), .010, .002)
    sagomato([a] + [q[::-1] for q in buchi], .030, ros, .034, .006)
    for s in (-1, 1):
        scatola(.110, .980, .064, plastica("fucsia", .25, .6), s * 1.300, 0, .010, .022)
    z = .0648
    zf = pannello(rett(2.20, .390, .02), plastica("panna", .3, .4), .008, z, smusso=.002)
    piatta("Alla Moda", LOBSTER, -.300, .010, zf, 1.30, .300, pittura("fucsia", .06))
    piatta("taglio · piega", JOSEFINO, .760, .000, zf, .56, .082, pittura("bordeaux", .04), peso=700)
    cro = metallo("cromo", .15, .1, .1)
    tubo([(-1.44, .555, .080), (-.20, .530, .100), (1.20, .545, .090), (1.42, .580, .080), (1.42, .530, .080), (1.20, .500, .090), (-.20, .490, .100), (-1.40, .510, .080)], .0095, cro)


@insegna("squinzano_marco_ricci")
def f():
    """Barbiere: un cartello serio col ciuffo impomatato e pieno di ricci."""
    strada((3.2, 1.5))
    ner = liscio((.030, .022, .020), .22, .7, .1)
    y0 = .250
    ciocche = [(-1.02, .02, .230), (-.66, .12, .270), (-.22, .17, .300), (.26, .19, .310), (.72, .13, .270), (1.08, .02, .220)]
    base = fusa(*[spostata(ovale(q, q * .92, 40), x, y0 + y) for x, y, q in ciocche], spostata(rett(2.30, .34, .10), 0, y0 - .05), tondo=.012)
    zc = pannello(base, ner, .040, .010, smusso=.012)
    for i, (x, y, q) in enumerate(ciocche):
        v = 1 if i % 2 else -1
        p = [(x + v * q * .86 * (1 - t / 62) * math.cos(.23 * t + 1.2), y0 + y + q * .80 * (1 - t / 62) * math.sin(.23 * t + 1.2), zc + .004) for t in range(52)]
        tubo(p, .012, liscio((.13, .10, .09), .2, .8, 0))
    z = pannello(spostata(rett(2.80, .800, .06), 0, -.290), pittura("panna", .22, lucido=.3), .036, .044, filo=pittura("carminio", .10), dentro=.036, spesso=.012, smusso=.005)
    piatta("MARCO RICCI", LIMELIGHT, 0, -.200, z, 2.24, .280, pittura("nero", .12))
    piatta("barba · capelli", LIMELIGHT, 0, -.500, z, 1.06, .112, pittura("carminio", .06))


@insegna("squinzano_golosia")
def f():
    """Gelateria: il ghiacciolo coricato, già morso in cima."""
    strada((3.2, 1.3), alone=.05)
    leg = vero("oak_veneer_01", .8, tinge=(.82, .64, .40), forza=.55, luce=1.35)
    scatola(.90, .210, .030, leg, 1.000, 0, .010, .012)
    corpo = [(.720, -.500), (.780, -.440), (.780, .440), (.720, .500)] + curva([(.720, .500), (-.70, .500), (-1.10, .420), (-1.34, .220), (-1.42, 0), (-1.34, -.220), (-1.10, -.420), (-.70, -.500), (.720, -.500)], False, 8)[1:-1]
    morsi = [spostata(ovale(.150, .150, 30), -1.330, .430), spostata(ovale(.140, .140, 30), -1.120, .560), spostata(ovale(.130, .130, 30), -1.460, .230)]
    corpo = max(O.margine([corpo], 0, .008, meno=morsi), key=len)
    z = pannello(corpo, plastica("panna", .3, .5), .044, .016, smusso=.014)
    gl = [(-1.6, -.7), (.300, -.7)] + [(.300 + .055 * math.sin(5.2 * y + 1.0) + .040 * math.sin(11 * y), y) for y in (-.60 + 1.2 * k / 40 for k in range(41))] + [(-1.6, .7)]
    for q in dentro([gl], max(margine([corpo], -.020, .006), key=len)):
        sagomato([q], .010, plastica("fucsia", .12, .9), z - .002, .004)
    z += .0086
    r = random.Random(3)
    int_ = max(margine([corpo], -.060, .006), key=len)
    for k in range(46):                                                  # le codette, lontane dal nome
        x, y = r.uniform(-1.3, .20), r.choice((-1, 1)) * r.uniform(.30, .44)
        if O.nel_pieno(x, y, [int_]):
            sagomato([spostata(rett(.055, .014, .006), 0, 0, r.uniform(0, 180))], .003, plastica(("giallo", "acqua", "bianco", "arancio")[k % 4]), z, .001, x, y)
    piatta("Golosia", LOBSTER, -.480, .030, z, 1.34, .400, plastica("bianco"))
    piatta("dolci", LOBSTER, .565, .110, z - .008, .30, .130, pittura("fucsia", .05))
    piatta("gelati", LOBSTER, .565, -.110, z - .008, .32, .130, pittura("fucsia", .05))


@insegna("squinzano_il_focolare")
def f():
    """Ristorante: il camino di pietra col fuoco acceso, e il nome sulla trave."""
    strada((3.2, 1.6), sole=.7, alone=.30)
    pie = vero("sandstone_cracks", 1.0, tinge=(.66, .52, .36), forza=.8, luce=1.2)
    sagomato([[(-1.12, -.700), (1.12, -.700), (1.12, .24), (-1.12, .24)]], .008, liscio((.020, .013, .010), .95, 0, 0), .008, .001)
    for s in (-1, 1):
        for k in range(4):
            scatola(.300 - .014 * (k % 2), .224, .080 + .008 * (k % 2), pie, s * 1.120, -.590 + .228 * k, .010, .014)
    r = random.Random(5)
    for giro, (c, h, f_) in enumerate((((1., .10, .012), .46, 1.5), ((1., .28, .03), .33, 1.7), ((1., .60, .14), .19, 1.9))):
        for k in range(7):
            x, l = -.66 + .22 * k + r.uniform(-.03, .03), h * r.uniform(.72, 1.12)
            fi = curva([(-.115, 0), (-.105, l * .34), (-.040, l * .62), (.020 * (-1) ** k, l), (.060, l * .58), (.110, l * .30), (.115, 0), (0, -.03)])
            LUCI.append(sagomato([fi], .003, acceso(c, f_), .018 + .006 * giro + .0006 * k, .001, x, -.560))
    leg = vero("stained_pine", .9, tinge=(.24, .12, .05), forza=.6)
    for x, y, l, g in ((-.10, -.600, 1.50, 3), (.16, -.560, 1.10, -9)):
        o = tornio_x([(.050, -l / 2), (.058, -l / 2 + .02), (.058, l / 2 - .02), (.050, l / 2)], leg, x, y, .060, .8)
        o.rotation_euler = (0, 0, -math.pi / 2 + math.radians(g))
    tr = vero("stained_pine", 1.3, tinge=(.36, .19, .085), forza=.6, luce=1.2)
    z = pannello(spostata(rotta(2.88, .500, .010, .08, 3), 0, .420), tr, .110, .010, smusso=.014)
    piatta("Il Focolare", LOBSTER, -.020, .475, z, 1.94, .290, pittura("crema", .14))
    piatta("cucina salentina", LOBSTER, 0, .258, z, 1.10, .110, pittura("ocra", .06))


@insegna("squinzano_bar_piccinnu")
def f():
    """Bar: «piccinnu» vuol dire piccolino, e le lettere si fanno sempre più piccole."""
    strada((3.2, 1.35))
    t = "BAR PICCINNU"
    hs = [.86 * .845 ** k for k in range(12)]
    larghi = [.72 * h if c not in "I " else (.40 * h if c == "I" else .30 * h) for c, h in zip(t, hs)]
    k_ = 2.70 / sum(larghi)
    cime, x = [], -1.35                                                    # il bordo di sopra segue le lettere
    for h, w in zip(hs, larghi):
        cime.append((x + w * k_ / 2, -.250 + h * .670 + .100))
        x += w * k_
    a = [(-1.44, -.520), (1.44, -.520), (1.44, cime[-1][1] - .010)] + curva([(1.44, cime[-1][1] - .010)] + cime[::-1] + [(-1.44, cime[0][1] + .080)], False, 6)[1:]
    z = pannello(max(margine([a], 0, .02), key=len), pittura("petrolio", .20, lucido=.4), .030, .010, filo=pittura("ocra", .08), dentro=.026, spesso=.009, smusso=.005)
    x = -1.35
    for c, h, w in zip(t, hs, larghi):
        w *= k_
        if c != " ":
            piatta(c, ALFA, x + w / 2, -.250 + h * .335, z, w * .88, h * .66, pittura("panna", .12))
        x += w
    piatta("caffè · cornetti · pasticciotti", ALFA, -.300, -.390, z, 1.90, .100, pittura("ocra", .06))


@insegna("squinzano_valzani")
def f():
    """Gioielleria: uno smeraldo tagliato a gradini, largo tre metri, e il nome sulla faccia piana."""
    strada((3.2, 1.3), alone=.04)
    def otto(w, h, q):
        return [(-w / 2 + q, -h / 2), (w / 2 - q, -h / 2), (w / 2, -h / 2 + q), (w / 2, h / 2 - q), (w / 2 - q, h / 2), (-w / 2 + q, h / 2), (-w / 2, h / 2 - q), (-w / 2, -h / 2 + q)]
    pannello(otto(2.88, 1.16, .270), metallo("oro", .16, .1, .15), .040, .010, smusso=.012)
    giri = [otto(2.78, 1.06, .245), otto(2.48, .820, .180), otto(2.18, .600, .120)]
    toni = (.55, .30, .42, .85, 1.0, 1.5, 1.15, .75)                       # la luce viene dall'alto a sinistra
    for j in range(2):
        for k in range(8):
            q = [giri[j][k], giri[j][(k + 1) % 8], giri[j + 1][(k + 1) % 8], giri[j + 1][k]]
            c = toni[k] * (1 if j == 0 else 1.35)
            sagomato([q], .003, liscio((.012 * c + .010 * max(0, c - 1), .165 * c, .080 * c), .06, 1., 0), .051 + .003 * j, .0006)
    z = pannello(giri[2], liscio((.008, .115, .058), .05, 1., 0), .003, .0575, smusso=.0006)
    piatta("VALZANI", CINZEL, 0, .045, z, 1.72, .270, metallo("oro", .22, .05, .1), peso=700, grasso=.002)
    piatta("oro · argento", CINZEL, 0, -.200, z, .86, .092, pittura("crema", 0), peso=700)


@insegna("squinzano_guidone")
def f():
    """Boutique: il guidone è la bandierina a punta delle barche: questa sventola sulla sua asta."""
    strada((3.2, 1.45))
    ott = metallo("ottone", .2, .15, .25)
    tubo([(-1.330, -.690, .040), (-1.330, .640, .040)], .024, vero("lacquered_cherry_wood", .6, tinge=(.34, .16, .07), forza=.5, lucido=.5), morbido=False)
    tornito([(0, -.03), (.040, -.02), (.052, .02), (.034, .06), (0, .07)], ott, -1.330, .640, .040)
    f_ = lambda x: .060 * math.sin(2.7 * (x + 1.30))
    alto = lambda x: .560 - .440 * (x + 1.30) / 2.74
    xs = [-1.30 + 2.74 * k / 60 for k in range(61)]
    a = [(x, f_(x) - alto(x)) for x in xs] + [(x, f_(x) + alto(x)) for x in xs[::-1]]
    z = pannello(a, pittura("notte", .10, lucido=.1), .012, .030, smusso=.002)
    for y0, y1, c in ((.36, .62, "carminio"), (-.62, -.36, "carminio")):
        q = [(x, f_(x) + alto(x) * y0 / .62) for x in xs] + [(x, f_(x) + alto(x) * y1 / .62) for x in xs[::-1]]
        for p in dentro([q], max(margine([a], -.003, .001), key=len)):
            sagomato([p], .0006, pittura(c, .08, lucido=.1), z, .0001)
    for y in (.44, -.44):
        tubo([(-1.330, y + .03, .062), (-1.260, y, .050), (-1.330, y - .03, .062)], .008, ott)
    piatta("GUIDONE", OSWALD, -.330, 0, z + .001, 1.66, .330, pittura("panna", .08), peso=700, piega=lambda x, y: (x, y * (1 - .20 * x / .83) + f_(x - .330)))
    piatta("moda", LOBSTER, .860, 0, z + .001, .42, .150, pittura("ocra", .05), piega=lambda x, y: (x, y + f_(x + .860)))


@insegna("squinzano_mondo_sport")
def f():
    """Sport: la pista d'atletica vista dall'elicottero, col nome sull'erba."""
    strada((3.2, 1.35))
    ros, bia = granuloso((.55, .15, .075), (.46, .11, .055), 50, .002, .9), pittura("bianco", .12, lucido=0)
    z = pannello(rett(2.84, 1.16, .578), ros, .026, .010, smusso=.005)
    for k in range(5):
        d = .024 + .052 * k
        w, h = 2.84 - 2 * d, 1.16 - 2 * d
        sagomato([rett(w, h, h / 2 - .001), rett(w - .014, h - .014, h / 2 - .008)[::-1]], .0005, bia, z, .0001)
    for k in range(4):
        piatta(str(k + 1), OSWALD, .640, -.555 + .025 + .052 * k + .026, z, None, .036, bia, peso=600)
    scatola(.014, .208, .0005, bia, .710, -.452, z + .0006, 0)
    er = rett(2.36, .680, .339)
    ze = pannello(er, granuloso((.16, .33, .10), (.12, .26, .075), 40, .002, .95), .003, z, smusso=.0006)
    for k in range(-3, 4, 2):                                             # l'erba tagliata a strisce
        for q in dentro([spostata(rett(.170, 1.0), k * .170, 0)], er):
            sagomato([q], .0004, granuloso((.21, .40, .13), (.17, .33, .10), 40, .002, .95), ze, .0001)
    piatta("MONDO SPORT", BOWLBY, 0, .055, ze + .001, 1.86, .225, pittura("bianco", .14, lucido=0))
    piatta("scarpe · tute", BOWLBY, 0, -.190, ze + .001, .92, .100, pittura("giallo", .10, lucido=0))


@insegna("squinzano_casa_cafe")
def f():
    """Bar: una tazza col tetto."""
    strada((3.2, 1.6))
    sm = liscio(col("panna"), .14, .8, .12)
    man = curva([(.86, .20), (1.26, .24), (1.40, -.04), (1.24, -.32), (.80, -.36), (.80, -.24), (1.10, -.21), (1.21, -.04), (1.12, .10), (.86, .09)])
    pannello(man, sm, .036, .010, smusso=.014)
    corpo = [(-1.02, .270), (1.02, .270)] + curva([(1.02, .270), (1.00, -.10), (.80, -.44), (.46, -.600), (-.46, -.600), (-.80, -.44), (-1.00, -.10), (-1.02, .270)], False, 8)[1:-1]
    z = pannello(corpo, sm, .054, .012, smusso=.016)
    tet = pittura("mattone", .22)
    scatola(.150, .230, .040, pittura("panna", .2), .560, .560, .012, .005)
    zt = pannello([(-1.22, .240), (1.22, .240), (1.22, .300), (.05, .700), (-.05, .700), (-1.22, .300)], tet, .060, .020, smusso=.006)
    for i, y in enumerate((.340, .430, .520, .610)):                       # i filari di coppi
        w = 1.22 * (.715 - y) / .415 * .97
        for k in range(int(2 * w / .115)):
            x = -w + .0575 + .115 * k + (2 * w - .115 * int(2 * w / .115)) / 2
            sagomato([[(.050 * math.cos(math.radians(g)), .050 * math.sin(math.radians(g))) for g in range(180, 361, 15)]], .010, pittura(("mattone", "terracotta")[(i + k) % 2], .16), zt - .002, .003, x, y)
    piatta("Casa Cafè", LOBSTER, 0, -.040, z, 1.62, .330, pittura("cacao", .08))
    piatta("caffè · aperitivi", LOBSTER, 0, -.360, z, 1.00, .125, pittura("mattone", .05))
    pannello(spostata(rett(1.60, .070, .035), 0, -.665), sm, .040, .010, smusso=.010)


@insegna("squinzano_leucci")
def f():
    """Ottica: il raggio entra nella lente ed esce a colori."""
    strada((3.2, 1.35))
    a = rett(2.84, 1.14, .03)
    z = pannello(a, pittura("panna", .10), .028, .010, smusso=.004)
    inter = max(margine([a], -.002, .001), key=len)
    col_ = ("carminio", "arancio", "giallo", "verde", "azzurro", "viola")
    for k, c in enumerate(col_):                                           # il ventaglio dei colori, sotto il nome
        y0, y1 = -.100 - .420 * k / 6, -.100 - .420 * (k + 1) / 6
        u0, u1 = .02 - .11 * k / 6, .02 - .11 * (k + 1) / 6
        for q in dentro([[(-.74, u0), (1.5, y0 - .06), (1.5, y1 - .06), (-.74, u1)]], inter):
            sagomato([q], .0006, pittura(c, .06), z, .0001)
    for q in dentro([[(-1.5, -.030), (-.90, -.030), (-.90, .020), (-1.5, .020)]], inter):
        sagomato([q], .0006, pittura("ocra", .02), z, .0001)
    zt = pannello(spostata(ovale(.190, .450, 60), -.900, 0), liscio((.50, .66, .70), .04, 1., 0), .026, z + .001, smusso=.012)
    sagomato([spostata([(.150 * math.cos(math.radians(g)), .370 * math.sin(math.radians(g))) for g in range(115, 200, 5)] + [(.105 * math.cos(math.radians(g)), .345 * math.sin(math.radians(g))) for g in range(195, 114, -5)], -.900, 0)], .0006, liscio((.86, .93, .95), .1, .8, 0), zt, .0001)
    piatta("Leucci", PLAYFAIR, .380, .225, z + .001, 1.54, .390, pittura("notte", .08), peso=800)
    piatta("occhiali · lenti", PLAYFAIR, -.120, -.455, z + .001, .92, .110, pittura("notte", .04), peso=700)


@insegna("squinzano_mare_nostru")
def f():
    """Pescheria: la lapide romana con le orecchie, scolpita sul serio, coi delfini."""
    strada((3.2, 1.3))
    mar, fon = vero("sandstone_cracks", 1.4, tinge=(.74, .62, .42), forza=.45, luce=1.25), pittura("carminio", .22, lucido=0)
    a = [(-1.12, -.54), (1.12, -.54), (1.12, -.27), (1.43, -.37), (1.43, .37), (1.12, .27), (1.12, .54), (-1.12, .54), (-1.12, .27), (-1.43, .37), (-1.43, -.37), (-1.12, -.27)]
    inciso(margine([a], 0, .008)[0], [("MARE", CINZEL, -.420, .180, .98, .240, 800), ("NOSTRU", CINZEL, .300, -.130, 1.36, .240, 800)], mar, fon, d=.055)
    z = .0665
    piatta("PESCE FRESCO", CINZEL, 0, -.390, z, .92, .085, fon, peso=800)
    figura_("dolphin", .620, .190, z, .400, fon)
    figura_("anchor", -.700, -.140, z, .220, fon)
    orlo = rett(2.10, .96, .01)
    for x in (-1.270, 1.270):
        borchia(x, 0, z, .034, metallo("bronzo", .3, .3, .4))
    sagomato([orlo, max(margine([orlo], -.012, .001), key=len)[::-1]], .0006, fon, z, .0001)


@insegna("squinzano_alba_arreda")
def f():
    """Arredamento: un letto visto dai piedi, col sole che sorge nella testata."""
    strada((3.2, 1.7))
    chi, scu = vero("oak_veneer_01", 1.0, tinge=(.76, .52, .27), forza=.55, luce=1.3), vero("stained_pine", 1.0, tinge=(.42, .22, .10), forza=.6, luce=1.2)
    y0 = -.120
    sagomato([[(1.30 * math.cos(math.radians(g)), y0 + .860 * math.sin(math.radians(g))) for g in range(0, 181, 4)]], .020, scu, .010, .006)
    n = 13
    for k in range(n):                                                     # i raggi, a doghe
        g0, g1 = 180 * k / n + 1.0, 180 * (k + 1) / n - 1.0
        R = lambda g, r_: (1.25 * r_ * math.cos(math.radians(g)), y0 + .815 * r_ * math.sin(math.radians(g)))
        sagomato([[R(g0, .45), R(g0, 1), R((g0 + g1) / 2, 1.0), R(g1, 1), R(g1, .45)]], .016, chi if k % 2 == 0 else pittura("ocra", .14, legno=True), .030, .005)
    sagomato([[(.52 * math.cos(math.radians(g)), y0 + .335 * math.sin(math.radians(g))) for g in range(0, 181, 5)]], .026, pittura("arancio", .12, legno=True), .030, .008)
    for s in (-1, 1):
        cus = curva([(-.36, -.12), (-.38, .10), (0, .135), (.38, .10), (.36, -.12), (0, -.135)])
        sagomato([cus], .060, stoffa("panna"), .050, .028, s * .560, -.130)
        scatola(.090, .740, .060, scu, s * 1.340, -.390, .010, .012)
    cop = curva([(-1.30, -.220), (-.60, -.190), (0, -.215), (.60, -.190), (1.30, -.220), (1.34, -.46), (1.31, -.700), (0, -.720), (-1.31, -.700), (-1.34, -.46)])
    z = pannello(cop, stoffa("petrolio"), .060, .070, smusso=.022)
    piatta("Alba Arreda", YESEVA, 0, -.410, z, 1.96, .260, pittura("panna", .06, lucido=0))
    piatta("mobili · arredo", YESEVA, 0, -.620, z, 1.02, .096, pittura("ocra", .04, lucido=0))


@insegna("squinzano_tabacchi_n_7")
def f():
    """Tabaccheria: il pacchetto aperto, e le sigarette rimaste sono sette."""
    strada((3.2, 1.45))
    for k in range(7):                                                     # spuntano a destra, il pacchetto è coricato
        y, l = .390 - .130 * k, (.42, .56, .34, .62, .46, .38, .54)[k]
        x0 = .72
        scatola(l * .62, .112, .060, liscio(col("bianco"), .7, 0, .1), x0 + l * .31, y, .020, .024)
        scatola(l * .38 + .06, .113, .061, granuloso((.70, .42, .16), (.58, .32, .10), 60, .001, .8), x0 + l * .62 + (l * .38 + .06) / 2, y, .020, .024)
    a = [(-1.42, -.520), (.760, -.520), (.760, .520), (-1.42, .520)]
    z = pannello(margine([a], 0, .012)[0], pittura("carminio", .14, lucido=.4), .090, .010, smusso=.010)
    inter = max(margine([a], -.008, .003), key=len)
    for q in dentro([[(.36, -.7), (.9, -.7), (.9, .7), (.36, .7), (.12, 0)]], inter):
        sagomato([q], .0006, pittura("panna", .10, lucido=.4), z, .0001)
    for q in dentro([[(.30, -.7), (.33, -.7), (.09, 0), (.33, .7), (.30, .7), (.06, 0)]], inter):
        sagomato([q], .0006, pittura("oro", .06, lucido=.5), z + .001, .0001)
    piatta("TABACCHI", YESEVA, -.680, .130, z + .001, 1.28, .250, pittura("panna", .08))
    piatta("sali e tabacchi", YESEVA, -.680, -.180, z + .001, .90, .105, pittura("ocra", .04))
    piatta("N.", YESEVA, .270, .000, z + .001, None, .105, pittura("carminio", .06))
    piatta("7", YESEVA, .555, .000, z + .001, None, .440, pittura("carminio", .08))


@insegna("squinzano_mare_lisciu")
def f():
    """Ristorante: mare liscio come l'olio. Una riga dritta, una barca, e basta."""
    strada((3.2, 1.15))
    z = pannello(spostata(rett(2.86, .300, .004), 0, -.330), liscio((.030, .17, .24), .04, 1., 0), .030, .010, smusso=.003)
    scatola(2.86, .010, .034, metallo("alluminio", .2, .1, .1), 0, -.176, .010, .002)
    scritta("mare lisciu", JOSEFINO, -.340, .070, .010, 2.10, .330, pittura("petrolio", .06), d=.016, peso=600, smusso=.002)
    sagomato([[(.900, -.120), (1.380, -.120), (1.300, -.170), (.970, -.170)]], .016, pittura("bianco", .1), .012, .003)
    sagomato([[(1.140, -.105), (1.140, .420), (1.360, -.105)]], .014, pittura("bianco", .1), .012, .003)
    sagomato([[(1.110, -.105), (1.110, .300), (.950, -.105)]], .014, pittura("carminio", .1), .012, .003)
    sagomato([[(1.140, -.210), (1.330, -.210), (1.140, -.400)]], .0005, liscio((.16, .33, .40), .1, .8, 0), z, .0001)
    sagomato([[(1.110, -.210), (.965, -.210), (1.110, -.350)]], .0005, liscio((.24, .13, .17), .1, .8, 0), z, .0001)
    piatta("cucina salentina", JOSEFINO, -.720, -.330, z, 1.30, .125, pittura("panna", .02), peso=600)


@insegna("squinzano_la_cumpagnia")
def f():
    """Ristorante: la tavolata vista dall'alto, dodici piatti e nessuno che manca."""
    strada((3.2, 1.55))
    leg = vero("stained_pine", .5, tinge=(.40, .22, .10), forza=.6, luce=1.2)
    for s in (-1, 1):
        for k in range(6):
            scatola(.300, .150, .024, leg, -1.10 + .44 * k, s * .615, .010, .040)
    tav = rett(2.80, 1.10, .06)
    z = pannello(tav, stoffa("bianco"), .044, .012, smusso=.012)
    q = .10
    ros = stoffa("carminio")
    for s in (-1, 1):                                                       # la tovaglia a quadri, solo sui bordi
        for i in range(28):
            for j in range(3):
                if (i + j) % 2 == 0:
                    scatola(q, q, .0005, ros, -1.35 + q * i, s * (.500 - q * j), z, 0)
    for s in (-1, 1):
        for k in range(6):
            x, y = -1.10 + .44 * k, s * .375
            zp = pannello(poligono(40, .135), liscio(col("bianco"), .12, .8, .05), .010, z + .001, x=x, y=y, smusso=.004)
            sagomato(anello(.096, .096, .006, 40), .0006, pittura("blu", 0), zp, .0001, x, y)
            c = (("rosso", "ocra", "verde"), ("ocra", "rosso", "marrone"))[(k + (s > 0)) % 2][k % 3]
            sagomato([ovale(.066, .056, 14)], .008, pittura(c, .05), zp, .004, x, y, 20 * k)
            for d in (-.170, .170):
                scatola(.012, .150, .003, metallo("acciaio", .2, .1, .1), x + d, y, z + .001, .001)
    zf = pannello(rett(2.56, .400, .02), stoffa("ocra"), .003, z + .0012, smusso=.001)
    piatta("La Cumpagnia", LOBSTER, 0, .040, zf, 1.90, .280, pittura("bordeaux", .06, lucido=0))
    piatta("cucina salentina", LOBSTER, 0, -.140, zf, .86, .085, pittura("cacao", .03, lucido=0))


@insegna("squinzano_onda")
def f():
    """Cucina di mare: un tubo blu che fa il ricciolo dell'onda, e il ricciolo è la O."""
    strada((3.2, 1.45))
    lac = [liscio(col(c), .16, .8, .05) for c in ("notte", "azzurro", "acqua")]
    for i, m in enumerate(lac):
        d = .062 * i
        spir = [(-.860 + (.470 - d - .0036 * t) * math.cos(math.radians(-90 - 7.5 * t)), .080 + (.470 - d - .0036 * t) * math.sin(math.radians(-90 - 7.5 * t))) for t in range(0, 58 - 6 * i)]
        cod = [(1.42 - 2.28 * k / 40, -.390 + d + .042 * math.sin(6.2 * k / 40 * 1.6)) for k in range(0, 38)]
        tubo([(x, y, .040) for x, y in cod + spir], .026, m)
    scritta("NDA", PAYTONE, .520, .120, .010, 1.62, .580, lac[0], d=.040, smusso=.005)
    sul_muro("pesce · cucina di mare", JOSEFINO, .260, -.580, 1.80, .140, pittura("notte", .06), peso=700)


@insegna("squinzano_moda_nostra")
def f():
    """Abbigliamento: quattro maglioni piegati nello scaffale, uno sull'altro."""
    strada((3.2, 1.45))
    r = random.Random(4)
    leg = vero("oak_veneer_01", 1.0, tinge=(.66, .44, .22), forza=.55, luce=1.25)
    scatola(2.90, .060, .110, leg, 0, -.630, .010, .006)
    y = -.600
    for i, (c, w, h) in enumerate((("notte", 2.76, .330), ("carminio", 2.68, .330), ("ocra", 2.72, .260), ("salvia", 2.60, .200))):
        x = r.uniform(-.03, .03)
        z = pannello(spostata(rett(w, h - .008, h * .44), x, y + h / 2), stoffa(c), .076, .012, smusso=.030)
        for k in (-1, 1):                                                  # la piega
            sagomato([spostata(rett(w - .30, .005, .001), x - .06, y + h / 2 + k * h * .30)], .0006, liscio(tuple(v * .35 for v in col(c)), .9, 0, 0), z - .001, .0001)
        if i == 0:
            piatta("moda donna · uomo", JOSEFINO, x, y + h / 2, z, 1.56, .135, pittura("panna", .05, lucido=0), peso=600)
        elif i == 1:
            piatta("NOSTRA", ABRIL, x, y + h / 2, z, 1.50, .190, pittura("panna", .05, lucido=0), spazio=.06)
        elif i == 2:
            piatta("MODA", ABRIL, x, y + h / 2, z, .92, .165, pittura("bordeaux", .05, lucido=0), spazio=.10)
        y += h


@insegna("squinzano_pausetta")
def f():
    """Caffè: il cartello che si appende alla porta quando si va a prendere il caffè."""
    strada((3.2, 1.65))
    a = spostata(rett(2.84, .960, .10), 0, -.260)
    fori = [spostata(poligono(24, .030), s * .620, .140) for s in (-1, 1)]
    sagomato([a] + [q[::-1] for q in fori], .022, pittura("carminio", .20, lucido=.4), .012, .005)
    z = .0348
    filetto(a, .034, .012, pittura("panna", .1), z)
    spa = corda_()
    tubo([(-.620, .140, .046), (-.600, .180, .048), (0, .690, .050), (.600, .180, .048), (.620, .140, .046)], .012, spa, morbido=False)
    tornito([(0, .070), (.030, .066), (.040, .030), (.070, .012), (.076, 0)], metallo("ottone", .2, .15, .2), 0, .690, .010, "Z")
    piatta("torno subito, vado a fare una", OLEO, -.140, .030, z, 1.86, .125, pittura("panna", .08))
    piatta("Pausetta", OLEO, -.160, -.260, z, 1.76, .380, pittura("panna", .10))
    piatta("caffè · cornetti · pasticciotti", OLEO, -.160, -.580, z, 1.66, .120, pittura("ocra", .06))
    figura_("coffee-cup", 1.090, -.290, z, .400, pittura("panna", .08))


@insegna("squinzano_rusticone")
def f():
    """Rosticceria: il rustico, ma grande come dice il nome, tutto a cerchi di sfoglia."""
    strada((3.2, 1.5))
    toni = ((.52, .27, .07), (.70, .42, .13), (.80, .54, .20), (.72, .44, .14), (.84, .60, .26))
    z = .010
    for k, c in enumerate(toni):
        w = 1.42 - .085 * k
        a = [((w + .012 * math.sin(17 * g + k)) * math.cos(g), (w * .47 + .010 * math.sin(13 * g + 2 * k)) * math.sin(g)) for g in (2 * math.pi * i / 160 for i in range(160))]
        z = pannello(a, dipinto(c, tuple(v * .6 for v in c), usura=.10), .018 if k == 0 else .010, z, smusso=.004) - .0006
    r = random.Random(7)
    for k in range(12):
        g = 2 * math.pi * k / 12 + .2
        x, y = 1.00 * math.cos(g), .475 * math.sin(g)
        if y > .22:
            sagomato([goccia(-.05, 0, .11, .026, r.uniform(0, 180))], .0005, pittura("mattone", .1), z, .0001, x * .92, y * .92)
    b = lettere(testo="RUSTICONE", font=ALFA, larg=1.86, alt=.330, tondo=.002)
    sagomato([spostata(q, 0, .045) for q in margine(b, .022, .008, unione=True)], .0006, pittura("panna", .06), z + .0008, .0001)
    sagomato([spostata(q, 0, .045) for q in b], .0008, pittura("carminio", .10), z + .0020, .0001)
    piatta("pizze · rustici · panzerotti", ALFA, 0, -.235, z + .001, 1.40, .098, pittura("cacao", .08))


@insegna("squinzano_martino")
def f():
    """Panificio: due mazzi di spighe di ferro dorato, legati in mezzo dalla targa col nome."""
    strada((3.2, 1.35))
    oro_ = [metallo("oro", .26, .15, .25), metallo("ottone", .28, .25, .35)]
    for s in (-1, 1):
        for i, (dy, l) in enumerate(((.420, 1.24), (.225, 1.36), (0, 1.42), (-.225, 1.36), (-.420, 1.24))):
            m = oro_[i % 2]
            z0 = .020 + .006 * (i % 2)
            tubo([(0, dy * .16, z0), (s * .55, dy * .55, z0), (s * (l - .42), dy * .94, z0), (s * l, dy * 1.08, z0)], .008, m)
            for k in range(6):
                x, y = s * (l - .42 + .068 * k), dy * (.94 + .023 * k)
                g = 0 if s > 0 else 180
                for v in (-1, 1):
                    sagomato([goccia(0, 0, .125, .050, g + v * 30)], .012, m, z0 + .004, .005, x, y)
            sagomato([goccia(0, 0, .13, .046, 0 if s > 0 else 180)], .012, m, z0 + .006, .005, s * (l - .03), dy * 1.07)
    a = cartiglio(1.62, .620)
    z = pannello(a, pittura("carminio", .18, lucido=.4), .030, .052, filo=pittura("oro", .06), dentro=.034, spesso=.010, smusso=.006)
    piatta("Martino", BERK, 0, .060, z, 1.20, .260, pittura("crema", .10), grasso=.003)
    piatta("pane · friselle · pizzi", BERK, 0, -.185, z, 1.08, .098, pittura("ocra", .05))


costruisci_tutte()
