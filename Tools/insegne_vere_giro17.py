"""Le insegne di Squinzano (diciassettesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("squinzano_raniero")
def f():
    """Profumeria: il rossetto aperto e coricato, col tappo sfilato."""
    strada((3.2, 1.2))
    oro_ = metallo("oro", .16, .1, .15)
    z = pannello(rett(1.72, .800, .03), liscio(col("nero"), .10, 1., .05), .060, .010, smusso=.014, x=-.560)
    scatola(.100, .800, .066, oro_, .330, 0, .010, .010)
    scatola(.360, .660, .064, oro_, .540, 0, .010, .010)
    a = [(.700, -.270), (1.160, -.270), (1.440, .150), (1.440, .240), (1.400, .270), (.700, .270)]
    pannello(largo_(a, -.004), plastica("carminio", .25, .7), .050, .010, smusso=.018)
    ritaglia([[(1.170, -.250), (1.422, .140), (1.422, .230), (1.310, .230), (1.050, -.250)]], a, plastica("rosso", .2, .8), .0615)
    piatta("Raniero", GREAT, -.560, .060, z, 1.42, .400, oro_, grasso=.005)
    piatta("COSMESI · PROFUMI", CINZEL, -.560, -.260, z, 1.16, .082, oro_, peso=700)


@insegna("squinzano_fraria")
def f():
    """Gioielleria: un braccialetto coi ciondoli, e i ciondoli sono le lettere."""
    strada((3.2, 1.45))
    oro_ = metallo("oro", .18, .1, .15)
    scatola(2.90, .090, .050, vero("smoked_walnut_veneer", .8, forza=.6, luce=1.1), 0, .560, .010, .010)
    y = lambda x: .300 + .115 * (x / 1.3) ** 2
    n = 52
    for k in range(n):
        x = -1.330 + 2.66 * k / (n - 1)
        g = math.degrees(math.atan(.23 * x / 1.69))
        sagomato(anello(.036, .024, .009, 20) if k % 2 else [ovale(.030, .010, 14)], .010, oro_, .036 + .006 * (k % 2), .003, x, y(x), g)
    for s in (-1, 1):
        tornito([(0, .055), (.026, .050), (.034, .030), (.022, .012), (.022, 0)], oro_, s * 1.330, y(1.33) + .010, .010, "Z")
    for k, c in enumerate("FRARIA"):
        x, w = -1.060 + .424 * k, .190
        g = (5, -4, 3, -3, 4, -5)[k]
        yc = y(x) - .400
        sagomato(sposta(anello(.030, .030, .009, 20), x, y(x) - .062), .010, oro_, .050, .003)
        z = pannello(scudo(.370, .560) if k % 2 else ovale(.190, .280, 50), oro_, .020, .034, x=x, y=yc, gradi=g, smusso=.006)
        piatta(c, PLAYFAIR, x, yc, z, None, .300, liscio(col("bordeaux"), .1, .8, 0), peso=800, gradi=g)
    sul_muro("oro · argento", CINZEL, 0, -.560, 1.10, .110, pittura("bordeaux", .05), peso=700)


@insegna("squinzano_estroso")
def f():
    """Barbiere: una lettera diversa dall'altra, su pezzi di lamiera avanzati."""
    strada((3.2, 1.05), alone=.05)
    dati = (("E", BUNGEE, "giallo", "notte", 4), ("S", LOBSTER, "carminio", "panna", -5), ("T", RYE, "salvia", "cacao", 3), ("R", MONOTON, "notte", "acqua", -2), ("O", GOTICO, "panna", "carminio", 6), ("S", BANGERS, "arancio", "bianco", -4), ("O", LIMELIGHT, "petrolio", "ocra", 2))
    scatola(2.86, .050, .020, metallo("ferro"), 0, .200, .010, .004)
    scatola(2.86, .050, .020, metallo("ferro"), 0, -.120, .010, .004)
    for k, (c, f_, a, b, g) in enumerate(dati):
        x, h = -1.215 + .405 * k, (.60, .70, .58, .66, .72, .60, .68)[k]
        z = pannello(rett(.400, h, .012), pittura(a, .28), .012, .032 + .003 * (k % 2), smusso=.002, x=x, y=.055, gradi=g)
        piatta(c, f_, x, .055, z, .300, .380, pittura(b, .10), gradi=g)
        O.borchia(x, .055 + h / 2 - .045, z, .012, metallo("ferro"))
    sul_muro("barba · capelli", BEBAS, 0, -.430, 1.10, .110, pittura("cacao", .05))


@insegna("squinzano_minetta")
def f():
    """Parrucchiera: la spazzola di legno lunga tre metri, con le setole di sotto."""
    strada((3.2, 1.2))
    leg = vero("lacquered_cherry_wood", 1.0, tinge=(.44, .19, .08), forza=.5, lucido=.5, luce=1.3)
    for k in range(27):
        for j in range(2):
            scatola(.012, .240, .010, plastica(("cacao", "marrone")[j], .5), -.400 + .066 * k + .030 * j, -.330 + .01 * ((k * 7) % 3), .024 + .012 * j, .003, gradi=((k * 5) % 7 - 3))
    a = curva([(-1.420, .06), (-1.340, .19), (-1.10, .20), (-.80, .13), (-.52, .26), (0, .37), (.70, .38), (1.22, .30), (1.42, .06), (1.36, -.13), (1.10, -.20), (-.30, -.20), (-.66, -.06), (-1.0, -.05), (-1.32, -.09)])
    z = pannello(a, leg, .056, .040, smusso=.020)
    piatta("Minetta", PACIFICO, .440, .085, z, 1.30, .370, pittura("panna", .08), grasso=.002)
    piatta("taglio · piega", JOSEFINO, -.960, .070, z, .620, .088, pittura("panna", .04), peso=700)


@insegna("squinzano_maltonero")
def f():
    """Pub: un boccale di scura largo e basso, con la schiuma che cola."""
    strada((3.2, 1.6))
    vet = liscio((.055, .022, .010), .05, 1., .05)
    man = [(1.02, .300), (1.300, .300), (1.420, .180), (1.420, -.360), (1.300, -.480), (1.02, -.480)]
    sagomato([largo_(raccorda(man, .06), .0), raccorda([(1.02, .170), (1.220, .170), (1.290, .100), (1.290, -.280), (1.220, -.350), (1.02, -.350)], .04)[::-1]], .050, liscio((.40, .36, .30), .06, 1., .05), .012, .014)
    corpo = [(-1.24, -.640), (1.06, -.640), (1.12, .420), (-1.30, .420)]
    z = pannello(largo_(corpo, .01), vet, .070, .012, smusso=.018)
    for k in range(9):
        scatola(.012, .900, .004, liscio((.12, .055, .025), .05, 1., 0), -1.12 + .275 * k, -.13, z - .002, .001)
    bol = [spostata(ovale(q, q * .78, 40), x, y) for x, y, q in ((-1.16, .48, .22), (-.82, .56, .24), (-.42, .52, .25), (0, .58, .24), (.42, .53, .25), (.78, .56, .22), (1.02, .47, .19))]
    gocce_ = [spostata(rett(.17, l, .084), x, .42 - l / 2 + .05) for x, l in ((-1.10, .42), (-.80, .22), (.86, .34), (.62, .20))]
    zs = pannello(fusa(*bol, spostata(rett(2.40, .20, .05), -.09, .42), *gocce_, tondo=.03), plastica("panna", .6, .1), .030, z, smusso=.022)
    piatta("MALTO", ALFA, -.560, -.080, z + .003, 1.000, .270, pittura("ocra", .08))
    piatta("NERO", ALFA, .440, -.080, z + .003, .800, .270, pittura("panna", .08))
    piatta("birre · panini", ALFA, -.080, -.430, z + .003, 1.10, .120, pittura("ocra", .04))


@insegna("squinzano_la_madia")
def f():
    """Pasta fresca: la madia della nonna, col coperchio alzato e l'impasto che trabocca."""
    strada((3.2, 1.6))
    leg = vero("stained_pine", 1.0, tinge=(.50, .28, .13), forza=.6, luce=1.2)
    scu = vero("stained_pine", 1.0, tinge=(.34, .17, .07), forza=.6, luce=1.1)
    pannello([(-1.34, .230), (1.34, .230), (1.28, .680), (-1.28, .680)], scu, .026, .010, smusso=.008)
    pas = [spostata(ovale(a, b, 50), x, y) for x, y, a, b in ((-.72, .22, .46, .19), (.02, .25, .52, .24), (.74, .22, .44, .17))]
    pannello(fusa(*pas, tondo=.03), granuloso((.86, .74, .50), (.80, .66, .42), 20, .002, .8), .050, .034, smusso=.040)
    for s in (-1, 1):
        scatola(.110, .420, .060, scu, s * 1.100, -.520, .010, .010)
    z = pannello([(-1.18, -.440), (1.18, -.440), (1.42, .200), (-1.42, .200)], leg, .080, .010, smusso=.012)
    scatola(2.86, .070, .100, scu, 0, .215, .010, .010)
    piatta("La Madia", BERK, 0, -.045, z, 1.70, .300, pittura("crema", .12), grasso=.003)
    piatta("sagne · orecchiette · tria", BERK, 0, -.325, z, 1.44, .115, pittura("ocra", .06))


@insegna("squinzano_pentole_e_co")
def f():
    """Casalinghi: la pentola smaltata rossa, col coperchio e i due manici."""
    strada((3.2, 1.65))
    ros, ner = plastica("carminio", .10, 1.), plastica("nero", .3, .5)
    for s in (-1, 1):
        sagomato([curva([(s * 1.10, .100), (s * 1.38, .130), (s * 1.44, -.010), (s * 1.38, -.150), (s * 1.10, -.120)]), curva([(s * 1.10, .030), (s * 1.31, .045), (s * 1.345, -.010), (s * 1.31, -.065), (s * 1.10, -.050)])[::-1]], .040, ner, .020, .012)
    a = [(-1.18, .230), (-1.18, -.440), (-1.02, -.620), (1.02, -.620), (1.18, -.440), (1.18, .230)]
    z = pannello(largo_(raccorda(a, .10), 0), ros, .080, .010, smusso=.020)
    pannello(raccorda([(-1.22, .270), (-.96, .460), (-.40, .560), (.40, .560), (.96, .460), (1.22, .270)], .10), ros, .070, .010, smusso=.016)
    scatola(2.52, .050, .090, metallo("cromo", .15, .1, .1), 0, .250, .010, .012)
    pannello(spostata(rett(.34, .100, .05), 0, .640), ner, .060, .020, smusso=.016)
    scatola(.100, .070, .040, ner, 0, .570, .020, .006)
    piatta("Pentole e Co.", LOBSTER, 0, -.110, z, 2.00, .370, pittura("panna", .08))
    piatta("casalinghi · regali", LOBSTER, 0, -.440, z, 1.10, .125, pittura("ocra", .05))


@insegna("squinzano_la_toscana")
def f():
    """Ottica: le colline di lamiera una dietro l'altra, coi cipressi in fila."""
    strada((3.2, 1.5))
    def colle(y, alta, fase, sotto=-.600):
        xs = [-1.42 + 2.84 * k / 60 for k in range(61)]
        return [(-1.42, sotto), (1.42, sotto)] + [(x, y + alta * math.sin(2.0 * x + fase)) for x in xs[::-1]]
    z = pannello([(-1.42, -.600), (1.42, -.600), (1.42, .10)] + [(1.42 * math.cos(math.pi * k / 50), .10 + .520 * math.sin(math.pi * k / 50)) for k in range(51)], pittura("crema", .12), .014, .010)
    sagomato([spostata(ovale(.170, .170, 40), -.86, .240)], .003, pittura("arancio", .08), z, .001)
    for i, (y, a, f_, c) in enumerate(((.110, .10, .4, "salvia"), (-.010, .09, 2.4, "oliva"), (-.150, .055, 4.6, "bosco"))):
        z = pannello(colle(y, a, f_), pittura(c, .18), .010, .026 + .012 * i, smusso=.003)
        if i < 2:
            for k in range(5 if i else 3):
                x = (.44 + .19 * k) if i else (-.50 + .17 * k)
                b = y + a * math.sin(2.0 * x + f_) - .03
                sagomato([spostata(coricato([(0, .012), (.05, .036), (.18, .040), (.34 - .03 * i, .002)]), x, b, 90)], .006, pittura("bosco", .10), z, .002)
    piatta("La Toscana", YESEVA, 0, -.310, z + .001, 2.00, .235, pittura("panna", .08))
    piatta("occhiali · lenti", YESEVA, 0, -.525, z + .001, .94, .080, pittura("ocra", .03))


@insegna("squinzano_sant_annina")
def f():
    """Bar: il santino col bordo di pizzo, e l'aureola ce l'ha la tazzina."""
    strada((3.2, 1.6))
    car = pittura("panna", .10, lucido=.3)
    a = smerlata(2.80, 1.26, .055)
    fori = [spostata(poligono(12, .018), -1.33 + .111 * k, s * .570) for k in range(25) for s in (-1, 1)] + [spostata(poligono(12, .018), s * 1.34, -.46 + .115 * k) for k in range(9) for s in (-1, 1)]
    sagomato([a] + [q[::-1] for q in fori], .012, car, .012, .002)
    zi = pannello(scavata(2.48, .980, .10), pittura("celeste", .12), .004, .024, filo=pittura("oro", .05), dentro=.022, spesso=.009, smusso=.001)
    x0 = -.820
    for k in range(24):
        g = 15 * k
        q = [(.300, -.010), (.440 if k % 2 else .390, 0), (.300, .010)]
        sagomato([spostata(q, x0, -.010, g)], .0008, pittura("oro", .04), zi, .0002)
    sagomato(sposta(anello(.280, .280, .024), x0, -.010), .003, metallo("oro", .2, .1, .2), zi, .001)
    figura_("coffee-cup", x0, -.010, zi, .330, pittura("cacao", .06))
    piatta("Sant'Annina", SANSITA, .400, .070, zi, 1.46, .290, pittura("bordeaux", .08))
    piatta("caffè · aperitivi", SANSITA, .400, -.220, zi, .96, .115, pittura("blu", .04))


@insegna("squinzano_paparo")
def f():
    """Ristorante: il paparo di legno dipinto, che galleggia sulla mensola."""
    strada((3.2, 1.75))
    gia = pittura("giallo", .16, legno=True)
    corpo = curva([(-1.40, .160), (-1.20, -.300), (-.70, -.560), (.30, -.590), (.92, -.430), (1.12, -.080), (.86, .020), (.40, -.020), (-.30, .050), (-.80, .010), (-1.12, .070)])
    pannello(curva([(1.18, .420), (1.40, .400), (1.45, .310), (1.30, .240), (1.10, .270)]), pittura("arancio", .10), .040, .020, smusso=.012)
    testa_ = spostata(ovale(.350, .340, 60), .880, .330)
    z = pannello(fusa(corpo, testa_, tondo=.05), gia, .050, .012, smusso=.022)
    sagomato([spostata(poligono(30, .062), 1.000, .420)], .003, pittura("bianco", .02), z, .001)
    sagomato([spostata(poligono(24, .034), 1.015, .420)], .003, pittura("nero", 0), z + .003, .001)
    ala = curva([(-.98, -.06), (-.60, -.02), (0, -.06), (.52, -.12), (.70, -.24), (.36, -.44), (-.30, -.48), (-.80, -.34)])
    zz = pannello(ala, pittura("ocra", .14, legno=True), .016, z - .001, smusso=.008)
    piatta("Paparo", LOBSTER, -.150, -.215, zz, 1.10, .300, pittura("bordeaux", .08))
    sul_muro("cucina salentina", LOBSTER, -.420, .260, 1.36, .160, pittura("bordeaux", .04))
    pannello(spostata(onda(2.80, .110, .018, 7), 0, -.660), pittura("petrolio", .14), .070, .010, smusso=.008)


@insegna("squinzano_la_nota_giusta")
def f():
    """Caffè: il diapason d'acciaio, che la nota giusta la sa sempre, e il nome fra i rebbi."""
    strada((3.2, 1.35))
    acc = metallo("cromo", .16, .1, .15)
    z = pannello(rett(2.12, .560, .02), pittura("notte", .14), .020, .010, x=.360, smusso=.003)
    pt = [(1.440, .400), (-.620, .400), (-.900, .280), (-.960, 0), (-.900, -.280), (-.620, -.400), (1.440, -.400)]
    tubo([(x, y, .050) for x, y in raccorda(pt, .16)], .040, acc)
    tornio_x([(0, -.260), (.030, -.255), (.034, 0), (.034, .240), (.044, .260)], acc, -1.200, 0, .050)
    tornito([(0, .050), (.048, .030), (.056, 0), (.048, -.030), (0, -.050)], acc, -1.440, 0, .050)
    piatta("La Nota Giusta", PLAYBALL, .370, .070, z, 1.90, .290, pittura("panna", .06), grasso=.002)
    piatta("caffè · cornetti · pasticciotti", JOSEFINO, .370, -.170, z, 1.56, .098, pittura("ocra", .03), peso=700)


@insegna("squinzano_forno_antico")
def f():
    """Forno: la bocca ad arco, coi mattoni veri attorno, nera di cent'anni di fumo."""
    strada((3.2, 1.7), alone=.10)
    mat = [granuloso(tuple(v * k for v in (.44, .17, .085)), tuple(v * k for v in (.33, .12, .06)), 26, .004, .9) for k in (.85, 1., 1.2)]
    pannello([(-1.42, -.700), (1.42, -.700), (1.42, .02)] + [(1.42 * math.cos(math.pi * k / 50), .02 + .680 * math.sin(math.pi * k / 50)) for k in range(51)], granuloso((.58, .50, .38), (.48, .40, .30), 30, .003, .95), .020, .008, smusso=.006)
    r = random.Random(2)
    n = 23
    for k in range(n):
        g0, g1 = (180 * k / n + .5, 180 * (k + 1) / n - .5)
        P = lambda g, q: (q * 1.40 * math.cos(math.radians(g)), .02 + (.665 - 1.40 * (1 - q)) * math.sin(math.radians(g)))
        sagomato([[P(g0, .84), P(g0, 1), P(g1, 1), P(g1, .84)]], .036, mat[r.randrange(3)], .014, .006)
    for s in (-1, 1):
        for k in range(5):
            scatola(.224, .130, .036, mat[(k + s) % 3], s * 1.288, -.072 - .140 * k, .014, .007)
    boc = [(-1.150, -.660), (1.150, -.660), (1.150, .01)] + [(1.15 * math.cos(math.pi * k / 40), .01 + .430 * math.sin(math.pi * k / 40)) for k in range(41)]
    z = pannello(boc, liscio((.022, .015, .011), .9, 0, .2), .006, .026, smusso=.001)
    LUCI.append(sagomato([[(-1.10, -.655), (1.10, -.655), (.80, -.600), (0, -.575), (-.80, -.600)]], .002, acceso((1., .24, .03), 1.3), z, .0005))
    piatta("Forno Antico", BERK, 0, .060, z, 1.86, .310, pittura("crema", .16), grasso=.003)
    piatta("pane · friselle · pizzi", BERK, 0, -.280, z, 1.36, .125, pittura("ocra", .06))


@insegna("squinzano_cantina_restia")
def f():
    """Vini: il tappo che non vuole uscire, col cavatappi già dentro."""
    strada((3.2, 1.2))
    sug = granuloso((.62, .42, .24), (.44, .27, .14), 34, .006, .95)
    acc = metallo("cromo", .16, .1, .15)
    tubo([(1.420 - .010 * k, .055 * math.sin(.62 * k), .050 + .020 * math.cos(.62 * k)) for k in range(52)], .016, acc)
    scatola(.080, .840, .070, vero("lacquered_cherry_wood", .6, tinge=(.40, .17, .07), forza=.5, lucido=.5), 1.440 - .010, 0, .020, .030)
    z = pannello(rett(2.36, .800, .05), sug, .080, .010, smusso=.030, x=-.260)
    r = random.Random(6)
    for k in range(34):
        x, y = r.uniform(-1.38, .86), r.uniform(-.36, .36)
        if abs(y) > .27 or x < -1.30 or x > .78:
            sagomato([ovale(r.uniform(.010, .030), r.uniform(.004, .010), 10)], .0005, liscio((.10, .05, .025), .9, 0, 0), z, .0001, x, y, r.uniform(-20, 20))
    bru = pittura("bordeaux", .16, lucido=0)
    piatta("Cantina Restìa", SANSITA, -.260, .070, z, 1.90, .300, bru)
    piatta("vini del Salento", SANSITA, -.260, -.220, z, 1.04, .120, bru)


@insegna("squinzano_valzanetti")
def f():
    """Tabaccheria: un fiammifero lungo tre metri, appena acceso."""
    strada((3.2, 1.35), alone=.20)
    leg = vero("oak_veneer_01", 1.2, tinge=(.90, .74, .50), forza=.45, luce=1.5)
    z = pannello(rett(2.40, .400, .008), leg, .050, .010, x=-.240, y=-.200, smusso=.006)
    pannello(ovale(.250, .215, 40), granuloso((.40, .055, .03), (.25, .03, .02), 30, .003, .9), .060, .010, x=1.080, y=-.200, smusso=.040)
    fi = [curva([(-.30, -.05), (-.26, .22), (-.10, .42), (.04, .66), (.16, .40), (.30, .20), (.30, -.05), (0, -.22)])]
    for i, (k, c, q) in enumerate(((1., (1., .20, .02), 1.4), (.74, (1., .45, .06), 1.6), (.44, (1., .78, .30), 1.8))):
        LUCI.append(sagomato([[(x * k, y * k) for x, y in fi[0]]], .003, acceso(c, q), .012 + .004 * i, .001, 1.100, -.060 + .03 * i))
    piatta("Valzanetti", LOBSTER, -.700, -.180, z, 1.26, .300, pittura("bordeaux", .08))
    piatta("sali e tabacchi", LOBSTER, .400, -.200, z, .76, .130, pittura("cacao", .03))


@insegna("squinzano_la_gola")
def f():
    """Ristorante: una bocca spalancata, e il nome è già dentro."""
    strada((3.2, 1.6))
    lab = curva([(-1.42, .040), (-1.02, .360), (-.42, .620), (0, .520), (.42, .620), (1.02, .360), (1.42, .040), (1.02, -.360), (.46, -.620), (-.46, -.620), (-1.02, -.360)])
    z = pannello(lab, plastica("carminio", .12, .9), .050, .010, smusso=.030)
    den_ = curva([(-1.16, .030), (-.80, .260), (-.36, .400), (0, .345), (.36, .400), (.80, .260), (1.16, .030), (.80, -.270), (.38, -.430), (-.38, -.430), (-.80, -.270)])
    zi = pannello(den_, liscio((.030, .008, .010), .5, .2, 0), .001, z, smusso=.0002)
    for k in range(-4, 5):
        x = .172 * k
        ritaglia([spostata(rett(.164, .30, .05), x, .345)], den_, plastica("panna", .15, .8), zi + .0002 * (k % 2), .006, -.004)
    lin = fusa(spostata(ovale(.44, .24, 50), -.22, -.420), spostata(ovale(.44, .24, 50), .22, -.420), tondo=.02)
    ritaglia([lin], den_, plastica("salmone", .3, .5), zi, .008, -.004)
    piatta("La Gola", SHRIK, 0, .035, zi + .0065, 1.44, .270, pittura("ocra", .04))
    piatta("cucina salentina", SHRIK, 0, -.300, zi + .0095, .86, .095, pittura("bordeaux", .02))


@insegna("squinzano_speciale")
def f():
    """Accessori: la borsetta con la chiusura a scatto e i manici a catena."""
    strada((3.2, 1.75))
    pel = vero("brown_leather", .9, tinge=(.50, .075, .10), forza=.45, luce=1.5, lucido=.3)
    oro_ = metallo("oro", .18, .1, .15)
    pt = [(1.10 * math.cos(math.radians(g)), .180 + .560 * math.sin(math.radians(g))) for g in range(180, -1, -9)]
    for a, b in zip(pt, pt[1:]):
        O.catena((*a, .040), (*b, .040), oro_, .052, .008)
    a = curva([(-1.10, .230), (0, .250), (1.10, .230), (1.36, -.220), (1.40, -.560), (1.10, -.690), (0, -.710), (-1.10, -.690), (-1.40, -.560), (-1.36, -.220)])
    z = pannello(a, pel, .076, .010, smusso=.030)
    O.cuciti(largo_(a, -.045), plastica("ocra", .6, 0), z, .044, .004)
    scatola(2.30, .070, .100, oro_, 0, .235, .010, .014)
    for s in (-1, 1):
        tornito([(0, .050), (.030, .040), (.046, 0), (.030, -.040), (0, -.050)], oro_, s * .045, .300, .070)
    piatta("Speciale", PARISIENNE, 0, -.180, z, 1.74, .420, pittura("panna", .05), grasso=.007)
    piatta("borse · bigiotteria", JOSEFINO, 0, -.520, z, 1.20, .110, pittura("crema", .03), peso=700)


@insegna("squinzano_casa_amica")
def f():
    """Casalinghi: il telaio da ricamo, col nome ancora da finire e l'ago appeso."""
    strada((3.2, 1.6))
    leg = vero("oak_veneer_01", .8, tinge=(.72, .48, .25), forza=.55, luce=1.3)
    z = pannello(ovale(1.36, .640, 90), stoffa("panna"), .018, .010, smusso=.004)
    sagomato(anello(1.40, .680, .066, 90), .056, leg, .010, .014)
    scatola(.120, .070, .060, metallo("ottone"), 0, .690, .016, .010)
    ros = [stoffa(c) for c in ("carminio", "blu", "bosco")]
    piatta("Casa Amica", LOBSTER, 0, .070, z, 1.76, .350, ros[0])
    piatta("casalinghi · regali", LOBSTER, 0, -.225, z, 1.00, .115, ros[1])
    for s in (-1, 1):                                                        # due casette a punto croce
        for i in range(9):
            for j in range(9):
                tetto = j >= 5 and abs(i - 4) <= 8 - j
                muro_ = j < 5 and 1 <= i <= 7 and not (j < 3 and 3 <= i <= 4)
                if tetto or muro_:
                    x, y = s * .480 + .024 * (i - 4), .300 + .024 * j
                    for g in (45, -45):
                        scatola(.028, .007, .003, ros[0 if tetto else 2], x, y, z + (.0015 if g < 0 else 0), .001, g)
    for k in range(-14, 15):
        if abs(k) > 1:
            for g in (45, -45):
                scatola(.034, .008, .003, ros[k % 3], .060 * k, -.370, z + (.0015 if g < 0 else 0), .001, g)
    tubo([(1.02, -.225, z + .004), (1.10, -.30, z + .010), (1.06, -.42, .076), (1.16, -.60, .076)], .005, ros[1])
    sagomato([spostata(coricato([(-.12, .009), (.06, .008), (.16, .001)], False), 1.20, -.68, -60)], .006, metallo("cromo", .15, .1, .1), .040, .002)


@insegna("squinzano_l_angoletto")
def f():
    """Bar: l'angolo del cartello si è piegato, e sotto si vede il rosso."""
    strada((3.2, 1.25))
    z0 = pannello(rett(2.84, 1.06, .02), pittura("carminio", .14), .016, .010)
    a = [(-1.42, -.53), (.86, -.53), (1.42, .03), (1.42, .53), (-1.42, .53)]
    z = pannello(a, pittura("crema", .16), .010, z0, filo=pittura("petrolio", .08), dentro=.040, spesso=.010, smusso=.002)
    pie = [(.86, -.53), (1.42, .03), (.90, .06), (.835, -.01)]
    pannello(pie, pittura("panna", .08), .012, z + .003, smusso=.003)
    ritaglia([[(.84, -.60), (.90, -.60), (1.50, .0), (1.50, .06)]], pie, pittura("tortora", .05), z + .0162)
    piatta("L'Angoletto", OLEO, -.260, .130, z + .001, 1.90, .340, pittura("petrolio", .10))
    piatta("caffè · aperitivi", OLEO, -.400, -.260, z + .001, 1.20, .135, pittura("carminio", .05))
    piatta("bar", OLEO, 1.235, -.385, z0 + .001, .22, .110, pittura("crema", .04), gradi=45)


@insegna("squinzano_muerti_te_fame")
def f():
    """Pizzeria: la cinghia tirata all'ultimo buco, che più di così non stringe."""
    strada((3.2, 1.05))
    cuo = vero("brown_leather", .8, tinge=(.34, .145, .05), forza=.6, luce=1.4)
    ott = metallo("ottone", .2, .15, .25)
    a = [(-1.00, -.260), (1.26, -.260), (1.43, -.120), (1.43, .120), (1.26, .260), (-1.00, .260)]
    fori = [spostata(poligono(16, .022), x, 0) for x in (.860, 1.000, 1.140, 1.280)]
    sagomato([largo_(a, 0)] + [q[::-1] for q in fori], .028, cuo, .020, .010)
    z = .0488
    for s in (-1, 1):
        O.cuciti([(-.94, s * .222), (1.24, s * .222), (1.24, s * .221), (-.94, s * .221)], plastica("crema", .6, 0), z, .046, .004)
    sagomato([rett(.460, .800, .09), rett(.300, .620, .05)[::-1]], .036, ott, .030, .014, -1.190, 0)
    scatola(.440, .046, .030, ott, -1.080, 0, .062, .012)
    scatola(.110, .620, .046, cuo, -.790, 0, .014, .012)
    piatta("Muerti te Fame", RYE, .040, .062, z, 1.42, .215, pittura("crema", .10))
    piatta("pizze · rustici · panzerotti", OSWALD, .040, -.128, z, 1.24, .085, pittura("ocra", .03), peso=600)


@insegna("squinzano_acqua_e_tubi")
def f():
    """Ferramenta: il tubo grosso con le flange, il rubinetto in fondo e la goccia che nessuno ha mai fermato."""
    strada((3.2, 1.55))
    zin = metallo("alluminio", .3, .4, .6)
    az = pittura("azzurro", .30, lucido=.4)
    z = pannello(rett(2.10, .520, .02), az, .080, .010, x=-.340, y=.120, smusso=.030)
    for x in (-1.390, .720):
        scatola(.090, .700, .100, zin, x, .120, .010, .012)
        for y in (-.150, .030, .210, .390):
            O.bullone(x, y, .110, .022, metallo("ferro"))
    pannello(raccorda([(.76, .300), (1.20, .300), (1.40, .200), (1.40, -.180), (1.18, -.180), (1.18, -.040), (.76, -.040)], .08), zin, .070, .010, smusso=.022)
    scatola(.290, .070, .080, zin, 1.290, -.200, .010, .014)
    scatola(.070, .200, .050, zin, 1.080, .380, .020, .012)
    pannello(spostata(rett(.440, .090, .044), 1.080, .500), pittura("carminio", .15), .040, .026, smusso=.014)
    gocc = curva([(0, .20), (.070, .02), (.085, -.06), (0, -.145), (-.085, -.06), (-.070, .02)])
    sagomato([gocc], .030, liscio((.10, .42, .62), .04, 1., 0), .020, .014, 1.290, -.460)
    piatta("ACQUA E TUBI", BEBAS, -.340, .180, z, 1.80, .280, pittura("bianco", .14))
    piatta("IDRAULICA · FERRAMENTA", BEBAS, -.340, -.040, z, 1.34, .100, pittura("giallo", .06))
    sul_muro("perdite? passate di qua", CAVEAT, .200, -.420, 1.30, .130, pittura("blu", .04))


@insegna("squinzano_favoloso")
def f():
    """Caffè: il libro delle favole aperto, e comincia come tutte le favole."""
    strada((3.2, 1.55))
    cop = vero("brown_leather", .8, tinge=(.30, .05, .07), forza=.5, luce=1.3)
    pannello(rett(2.88, 1.28, .03), cop, .024, .010, smusso=.008)
    for i in range(3):
        for s in (-1, 1):
            q = [(0, -.520), (s * .40, -.580), (s * 1.0, -.570), (s * (1.39 - .012 * i), -.560), (s * (1.39 - .012 * i), .580), (s * 1.0, .590), (s * .40, .575), (0, .620)]
            z = pannello(q if s > 0 else q[::-1], pittura("crema", 0, lucido=0), .010, .034 + .010 * i, smusso=.002)
    sagomato([[(-.012, -.520), (.012, -.520), (.012, .612), (-.012, .612)]], .0006, liscio((.25, .17, .10), .9, 0, 0), z, .0001)
    piatta("C'era una volta", GOTICO, -.710, .340, z + .001, 1.04, .150, pittura("cacao", .04))
    piatta("un caffè", GOTICO, -.710, .120, z + .001, .62, .150, pittura("cacao", .04))
    figura_("coffee-cup", -.710, -.250, z, .440, pittura("carminio", .06))
    piatta("Favoloso", GOTICO, .700, .130, z + .001, 1.20, .350, pittura("carminio", .06), grasso=.002)
    piatta("caffè · cornetti", GOTICO, .700, -.210, z + .001, .92, .110, pittura("cacao", .02))
    piatta("pasticciotti", GOTICO, .700, -.380, z + .001, .70, .110, pittura("cacao", .02))


@insegna("squinzano_primadonna")
def f():
    """Parrucchieri: la stella d'oro sulla porta del camerino, col nome della diva."""
    strada((3.2, 1.7), alone=.08)
    st = [((.80 if k % 2 == 0 else .36) * math.cos(math.radians(90 + 36 * k)) * 1.05, -.03 + (.80 if k % 2 == 0 else .36) * math.sin(math.radians(90 + 36 * k))) for k in range(10)]
    oro_ = metallo("oro", .16, .1, .15)
    z = pannello(largo_(st, 0), oro_, .040, .010, smusso=.014)
    bs = [(x * .86, -.03 + (y + .03) * .86) for x, y in st]
    pt = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for a, b in zip(bs, bs[1:] + bs[:1]) for t in (0, .5) if abs(a[1] + (b[1] - a[1]) * t + .03) > .26]
    O.bulbi(pt, z, .022)
    z = pannello(cartiglio(2.84, .480), liscio((.18, .020, .055), .12, .9, .05), .030, .056, filo=oro_, dentro=.030, spesso=.010, smusso=.008, y=-.030)
    piatta("Primadonna", LIMELIGHT, 0, .025, z, 2.16, .240, pittura("panna", .06))
    piatta("taglio · piega", LIMELIGHT, 0, -.180, z, .82, .078, pittura("ocra", .02))


@insegna("squinzano_antonellina")
def f():
    """Parrucchiera: il fiocco per i capelli, quello delle foto della prima comunione."""
    strada((3.2, 1.6))
    ras, scu_ = stoffa("rosa"), stoffa("salmone")
    for s in (-1, 1):
        cod = curva([(s * .06, -.10), (s * .52, -.42), (s * .86, -.72), (s * .60, -.70), (s * .42, -.76), (s * .02, -.20)])
        pannello(cod, scu_, .016, .010, smusso=.010)
        ala = curva([(s * .10, .10), (s * .56, .44), (s * 1.18, .52), (s * 1.42, .30), (s * 1.38, -.20), (s * 1.10, -.34), (s * .54, -.24), (s * .10, -.06)])
        z = pannello(ala, ras, .040, .024, smusso=.028)
        for y0, y1 in ((.05, .28), (-.02, -.12)):
            sagomato([riga([(s * (.16 + .30 * t / 8), y0 + (y1 - y0) * t / 8) for t in range(9)], .008)], .0008, liscio(tuple(v * .55 for v in col("rosa")), .8, 0, 0), z, .0001)
    pannello(rett(.340, .420, .10), ras, .062, .030, smusso=.036, y=.040)
    for t, x, y, w, h in (("Antonel", -.830, .130, .94, .270), ("lina", .800, .130, .58, .270), ("taglio", -.830, -.130, .36, .110), ("piega", .800, -.130, .36, .110)):
        piatta(t, LECKERLI, x, y, z + .001, w, h, pittura("bordeaux", .04))


@insegna("squinzano_singolo")
def f():
    """Barbiere: il rasoio a mano libera, aperto."""
    strada((3.2, 1.2))
    acc = metallo("acciaio", .2, .1, .3)
    a = [(-.120, -.090), (-.060, -.300), (1.330, -.300), (1.420, -.180), (1.420, .180), (1.340, .250), (-.060, .250), (-.260, .100), (-.260, -.040)]
    z = pannello(largo_(a, 0), acc, .034, .026, smusso=.006)
    ritaglia([[(-.06, -.31), (1.40, -.31), (1.43, -.215), (-.085, -.215)]], a, metallo("cromo", .12, .05, .1), z, .0006, -.004)
    man = curva([(-1.42, .130), (-1.30, .250), (-.80, .185), (-.24, .175), (-.10, .060), (-.20, -.090), (-.80, -.110), (-1.26, -.040), (-1.41, .020)])
    zm = pannello(man, vero("smoked_walnut_veneer", .5, tinge=(.12, .055, .028), forza=.6, lucido=.6, luce=1.1), .066, .010, smusso=.022)
    for x, y in ((-.230, .040), (-1.300, .130)):
        O.borchia(x, y, zm, .024, metallo("ottone"))
    piatta("Singolo", LIMELIGHT, .640, .025, z + .001, 1.20, .270, pittura("nero", .06))
    piatta("barba · capelli", JOSEFINO, -.780, .042, zm, .700, .092, pittura("crema", .03), peso=700)


@insegna("squinzano_nicco")
def f():
    """Parrucchiere: la molletta che fa clic-clac, di lamiera laccata."""
    strada((3.2, 1.25))
    lac = plastica("viola", .12, .9)
    a = coricato([(-1.42, .10), (-1.20, .30), (-.70, .50), (-.10, .50), (.60, .32), (1.20, .13), (1.42, .05)])
    b = coricato([(-1.12, .02), (-.98, .19), (-.66, .355), (-.10, .37), (.50, .22), (.96, .09), (1.10, .015)])
    pannello(a, liscio((.05, .03, .08), .4, .2, 0), .006, .006, smusso=.001)
    sagomato([a, b[::-1]], .036, lac, .018, .012)
    z = pannello(coricato([(-1.06, .0), (-.92, .15), (-.62, .315), (-.10, .33), (.48, .185), (1.02, .02)]), plastica("lilla", .15, .8), .022, .014, smusso=.010)
    piatta("Nicco", CHANGO, -.300, .035, z, 1.06, .270, pittura("viola", .05))
    piatta("taglio · piega", JOSEFINO, -.300, -.195, z, .64, .078, pittura("viola", .02), peso=700)


@insegna("squinzano_da_toto")
def f():
    """Salumeria: il salame già affettato, tre fette in piedi e il resto col nome."""
    strada((3.2, 1.0))
    r = random.Random(8)
    pel = granuloso((.30, .085, .05), (.42, .20, .13), 16, .006, .7)
    corpo = [(-1.36, -.10), (-1.30, -.26), (-1.12, -.35), (.52, -.35), (.52, .35), (-1.12, .35), (-1.30, .26), (-1.36, .10)]
    z = pannello(largo_(corpo, .01), pel, .080, .010, smusso=.034)
    cor = corda_()
    for x in (-1.10, .44):
        tubo([(x, -.352, .030), (x + .012, 0, z + .006), (x, .352, .030)], .009, cor)
    tubo([(-1.36, 0, .05), (-1.42, .05, .05), (-1.46, 0, .05), (-1.42, -.05, .05), (-1.36, 0, .05)], .010, cor)
    for k, x in enumerate((.700, .960, 1.230)):
        zf = pannello(ovale(.205, .350, 50), pittura("carminio", .10, lucido=.3), .018, .016 + .014 * k, x=x, smusso=.005)
        for _ in range(26):
            g, q = r.uniform(0, 6.28), math.sqrt(r.random())
            sagomato([ovale(r.uniform(.010, .021), r.uniform(.010, .018), 10)], .0006, pittura("panna", .02), zf + .0002 * (_ % 3), .0001, x + .165 * q * math.cos(g), .300 * q * math.sin(g))
        sagomato(sposta(anello(.205, .350, .012), x, 0), .003, pittura("bordeaux", .1), zf, .001)
    za = pannello(rett(1.26, .500, .02), pittura("panna", .12, lucido=0), .003, z, x=-.340, smusso=.0006, filo=pittura("bosco", .05), dentro=.020, spesso=.008)
    piatta("Da Totò", LOBSTER, -.340, .055, za, 1.04, .270, pittura("carminio", .06))
    piatta("salumi · formaggi", LOBSTER, -.340, -.165, za, .86, .088, pittura("bosco", .02))


@insegna("squinzano_gigi")
def f():
    """Abbigliamento: un calzino a righe coricato, col nome sulla gamba."""
    strada((3.2, 1.45))
    a = curva([(1.40, .420), (.60, .400), (-.30, .390), (-.78, .400), (-1.16, .330), (-1.36, .080), (-1.38, -.400), (-1.28, -.600), (-1.00, -.640), (-.78, -.520), (-.74, -.300), (-.60, -.190), (.20, -.200), (1.40, -.220)][::1])
    a = largo_(a, 0)
    z = pannello(a, stoffa("panna"), .044, .010, smusso=.026)
    for k in range(3):
        ritaglia([spostata(rett(.090, 1.0), .980 - .150 * k, .10)], a, stoffa("carminio"), z - .0, .0008, -.006)
    ritaglia([spostata(rett(.320, 1.0), 1.260, .10)], a, stoffa("notte"), z, .0010, -.004)
    ritaglia([spostata(rett(1.0, .260), -1.1, -.560)], a, stoffa("notte"), z, .0010, -.004)
    ritaglia([spostata(rett(1.0, .070), -1.1, -.350)], a, stoffa("carminio"), z, .0010, -.004)
    ritaglia([spostata(ovale(.26, .26, 40), -1.300, .330)], a, stoffa("notte"), z, .0010, -.004)
    piatta("Gigì", TITAN, -.230, .100, z + .002, 1.16, .400, pittura("carminio", .04, lucido=0))
    sul_muro("moda donna · uomo", TITAN, .400, -.420, 1.66, .135, pittura("notte", .04))


@insegna("squinzano_macio")
def f():
    """Panificio: il bilanciere da palestra, e i pesi sono due pagnotte."""
    strada((3.2, 1.35))
    tornio_x([(0, -1.44), (.040, -1.44), (.040, 1.44), (0, 1.44)], metallo("cromo", .16, .1, .15), 0, 0, .046)
    cr, cu = granuloso((.58, .31, .11), (.42, .19, .06), 14, .005, .85), pittura("crema", .06, lucido=0)
    for s in (-1, 1):
        zp = pannello(ovale(.300, .560, 60), cr, .080, .012, x=s * 1.060, smusso=.050)
        for k in (-1, 0, 1):
            sagomato([spostata(coricato([(-.17, .002), (0, .026), (.17, .002)]), s * 1.060, .21 * k, 24)], .002, cu, zp, .0006)
        scatola(.060, .200, .080, metallo("acciaio"), s * 1.400, 0, .010, .012)
    z = pannello(rett(1.50, .540, .04), pittura("nero", .16), .024, .080, filo=pittura("ocra", .06), dentro=.026, spesso=.009, smusso=.005)
    piatta("MACIO", BLACKOPS, 0, .055, z, 1.26, .270, pittura("crema", .10))
    piatta("pane · friselle · pizzi", OSWALD, 0, -.165, z, 1.04, .090, pittura("ocra", .03), peso=600)


@insegna("squinzano_verde_in_casa")
def f():
    """Fiori: l'annaffiatoio di latta, che dal becco invece dell'acqua fa uscire foglie."""
    strada((3.2, 1.6))
    lat = pittura("bosco", .22, lucido=.4)
    pannello([(.40, -.420), (.46, -.170), (1.10, .330), (1.22, .240)], lat, .040, .012, smusso=.012)
    pannello(spostata(rett(.120, .420, .03), 1.170, .300, 38), pittura("ocra", .1), .060, .010, smusso=.014)
    tubo([(-1.00, .250, .040), (-1.36, .180, .040), (-1.42, -.140, .040), (-1.28, -.420, .040), (-1.06, -.480, .040)], .030, lat)
    tubo([(-.86, .280, .040), (-.60, .560, .040), (0, .620, .040), (.24, .300, .040)], .026, lat)
    z = pannello(largo_([(-1.14, -.640), (.56, -.640), (.44, .320), (-1.02, .320)], .012), lat, .070, .010, smusso=.018)
    for y in (-.560, .240):
        scatola(1.54 if y > 0 else 1.70, .022, .010, pittura("ocra", .1), -.290, y, z - .004, .004)
    r = random.Random(9)
    for k in range(11):
        g = r.uniform(-60, 30)
        sagomato([goccia(0, 0, .19, .085, g)], .006, pittura(("verde", "salvia", "oliva")[k % 3], .08), .012 + .005 * (k % 3), .002, 1.18 + .19 * r.random(), .30 - .085 * k)
    piatta("Verde", LILITA, -.300, .060, z, 1.14, .260, pittura("panna", .08))
    piatta("in Casa", LILITA, -.300, -.215, z, 1.14, .220, pittura("panna", .08))
    piatta("fiori · piante", LILITA, -.300, -.450, z, .90, .105, pittura("ocra", .03))


@insegna("squinzano_al_go")
def f():
    """Macelleria: il cartellino del prezzo infilzato, come sul banco. Il prezzo non c'è: è da chiedere."""
    strada((3.2, 1.5))
    acc = metallo("acciaio", .2, .1, .3)
    tubo([(-.30, .560, .050), (-.30, .690, .050), (.30, .690, .050), (.30, .560, .050)], .014, acc)
    z = pannello(rett(2.84, 1.10, .05), plastica("bianco", .2, .6), .030, .010, smusso=.008, y=.010)
    a = spostata(rett(2.84, 1.10, .05), 0, .010)
    ritaglia([spostata(rett(3, .260), 0, .440)], a, pittura("carminio", .06), z)
    ritaglia([spostata(rett(3, .190), 0, -.470)], a, pittura("bosco", .06), z)
    piatta("CARNE · FORNELLO", BOWLBY, 0, .432, z + .001, 1.56, .130, pittura("bianco", .04))
    piatta("AL.GO.", BOWLBY, -.380, -.015, z + .001, 1.56, .400, pittura("carminio", .06))
    piatta("€ ?", BOWLBY, .860, .035, z + .001, None, .260, pittura("nero", .03))
    piatta("al chilo", OSWALD, .860, -.215, z + .001, None, .100, pittura("nero", .02), peso=600)
    piatta("nato, cresciuto e mangiato qui", OSWALD, 0, -.462, z + .001, 1.70, .095, pittura("bianco", .02), peso=600)


@insegna("squinzano_trionfo")
def f():
    """Pasticceria: la corona d'alloro d'oro aperta, e in mezzo il vincitore."""
    strada((3.2, 1.6))
    oro_ = [metallo("oro", .22, .1, .2), metallo("ottone", .24, .2, .3)]
    for s in (-1, 1):
        pt = [(s * 1.26 * math.sin(math.radians(g)), -.02 - .610 * math.cos(math.radians(g))) for g in range(6, 146, 7)]
        tubo([(x, y, .020) for x, y in pt], .012, oro_[1])
        for k, ((x0, y0), (x1, y1)) in enumerate(zip(pt, pt[1:])):
            g = math.degrees(math.atan2(y1 - y0, x1 - x0))
            for v in (-1, 1):
                sagomato([goccia(0, 0, .230, .085, g + v * 34)], .012, oro_[k % 2], .022 + .006 * (k % 3) + .002 * (v > 0), .005, x0, y0)
    z = pannello(ovale(.980, .400, 80), pittura("bordeaux", .12, lucido=.4), .034, .040, filo=pittura("oro", .05), dentro=.026, spesso=.010, smusso=.008, y=.020)
    piatta("Trionfo", CINZEL, 0, .085, z, 1.44, .270, pittura("crema", .08), peso=800)
    piatta("pasticciotti", CINZEL, 0, -.130, z, .86, .084, pittura("ocra", .02), peso=800)
    piatta("dolci salentini", CINZEL, 0, -.250, z, .74, .066, pittura("ocra", .02), peso=800)


@insegna("squinzano_sport_primo")
def f():
    """Sport: il pettorale della gara, numero uno, con le quattro spille."""
    strada((3.2, 1.5))
    a = fitto(rett(2.82, 1.22, .02), .05)
    a = [(x, y + .012 * math.sin(4.1 * x) * (1 if y > 0 else -1)) for x, y in a]
    z = pannello(a, stoffa("bianco"), .010, .012, smusso=.002)
    ritaglia([spostata(rett(3, .230), 0, .500)], a, pittura("azzurro", .06, lucido=0), z, .0006, -.001)
    ritaglia([spostata(rett(3, .150), 0, -.550)], a, pittura("carminio", .06, lucido=0), z, .0006, -.001)
    piatta("GARA DI SQUINZANO", OSWALD, 0, .478, z + .001, 1.50, .110, pittura("bianco", .02), peso=700)
    piatta("SPORT", RACING, -.520, .160, z + .001, 1.40, .300, pittura("notte", .06))
    piatta("PRIMO", RACING, -.520, -.200, z + .001, 1.40, .300, pittura("notte", .06))
    piatta("1", ALFA, .820, -.030, z + .001, None, .720, pittura("carminio", .06))
    piatta("articoli sportivi", OSWALD, 0, -.540, z + .001, 1.04, .090, pittura("bianco", .02), peso=600)
    acc = metallo("cromo", .15, .1, .1)
    for x in (-1.30, 1.30):
        for y in (.500, -.500):
            s = 1 if x > 0 else -1
            tubo([(x - .07, y + .03, z + .004), (x + .06, y + .03, z + .014), (x + .085, y + .012, z + .014), (x + .06, y - .006, z + .012), (x - .06, y - .006, z + .004)], .005, acc)
            sagomato([rett(.040, .050, .012)], .010, acc, z + .002, .003, x - .075, y + .012)


costruisci_tutte()
