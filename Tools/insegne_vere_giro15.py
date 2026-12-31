"""Le insegne di San Pancrazio Salentino, quarta e ultima parte (quindicesimo giro, dicembre 2026): una funzione per insegna.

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


@insegna("sanpancrazio_bellezza_e_salute")
def f():
    """Estetica: una capsula grande, metà bellezza e metà salute."""
    strada((3.2, 1.2))
    a = rett(2.84, .920, .455)
    sx, dx = dentro([[(-2, -1), (-.06, -1), (-.06, 1), (-2, 1)]], a)[0], dentro([[(-.06, -1), (2, -1), (2, 1), (-.06, 1)]], a)[0]
    zd = pannello(dx, plastica("menta", .14, .8), .050, .012, smusso=.020)
    zs = pannello(margine([sx], .016, .002)[0], plastica("fucsia", .14, .8), .060, .010, smusso=.022)
    for x0, x1, y in ((-1.05, -.25, .335), (.12, 1.05, .325)):          # il riflesso della plastica
        sagomato([spostata(rett(x1 - x0, .030, .015), (x0 + x1) / 2, y)], .0006, liscio((.95, .95, .95), .2, .6, 0), (zs if x0 < 0 else zd), .0001)
    piatta("Bellezza", LOBSTER, -.720, .010, zs, 1.04, .275, plastica("bianco"))
    piatta("e Salute", LOBSTER, .610, .040, zd, 1.02, .270, pittura("bosco", .05))
    piatta("bellezza · benessere", MONT, .610, -.250, zd, .94, .085, pittura("bosco", .03), peso=700)


@insegna("sanpancrazio_arbri")
def f():
    """Ristorante: una forchetta di legno coricata, coi rebbi che hanno messo le foglie."""
    strada((3.2, 1.35))
    leg = vero("stained_pine", 1.2, tinge=(.50, .29, .13), forza=.55, luce=1.25)
    man = curva([(-1.42, 0), (-1.36, .230), (-1.10, .270), (.10, .215), (.34, .130), (.52, .180), (.66, .330), (.80, .370), (.80, -.370), (.66, -.330), (.52, -.180), (.34, -.130), (.10, -.215), (-1.10, -.270), (-1.36, -.230)])
    r = random.Random(3)
    k = 0
    for i, y in enumerate((.310, .105, -.105, -.310)):
        l = (.54, .62, .60, .50)[i]
        pannello([(.76, y - .052), (.80 + l, y - .024), (.80 + l + .03, y), (.80 + l, y + .024), (.76, y + .052)], leg, .036, .012, smusso=.008)
        for x, s in ((.98, 1), (1.14, -1), (1.28, 1)):
            if abs(y) > .2 or (s > 0) == (y > 0) or x > 1.2:
                sagomato([goccia(0, 0, .215, .105, s * r.uniform(38, 62))], .010, pittura("verde" if k % 2 else "bosco", .10), .046 + .0012 * k, .003, x, y)
            k += 1
        sagomato([goccia(0, 0, .16, .085, r.uniform(-15, 15))], .010, pittura("verde", .10), .046, .003, .80 + l - .04, y)
    z = pannello(man, leg, .044, .010, smusso=.012)
    piatta("ARBRÌ", CINZEL, -.620, .050, z, 1.16, None, pittura("crema", .10), peso=900)
    piatta("cucina · pizza", CINZEL, -.620, -.165, z, .82, .072, pittura("crema", .04), peso=700)


@insegna("sanpancrazio_mimmo_fanulli")
def f():
    """Macelleria: la bistecca con l'osso, di lamiera smaltata."""
    strada((3.2, 1.4))
    a = curva([(-1.40, .06), (-1.30, .40), (-.90, .56), (-.20, .50), (.40, .57), (1.05, .50), (1.38, .22), (1.36, -.16), (1.08, -.44), (.55, -.56), (.05, -.46), (-.45, -.54), (-1.00, -.52), (-1.32, -.28)])
    z = pannello(a, pittura("panna", .16, lucido=.6), .030, .010, smusso=.008)
    carne = max(margine([a], -.085, .05), key=len)
    sagomato([carne], .0008, pittura("carminio", .16, lucido=.6), z, .0001)
    interno = max(margine([carne], -.01, .003), key=len)
    osso = fusa([(-1.50, .040), (-.98, .055), (-.98, -.055), (-1.50, -.040)], [(-1.02, .60), (-.90, .60), (-.915, 0), (-.89, -.60), (-1.03, -.60), (-1.005, 0)], tondo=.040)
    for q in dentro([osso], max(margine([a], -.020, .003), key=len)):
        sagomato([q], .0008, pittura("crema", .12, lucido=.6), z + .0010, .0001)
    for p in ([(-.62, .30), (-.35, .36), (-.10, .33)], [(.62, .40), (.86, .37), (1.02, .29)], [(-.70, -.34), (-.45, -.40), (-.25, -.36)], [(.70, -.40), (.92, -.33), (1.08, -.20)]):
        for q in dentro(striscia(curva(p, False, 5), .034), interno):
            sagomato([q], .0008, pittura("rosa", .05, lucido=.6), z + .0010, .0001)
    piatta("Mimmo Fanulli", OLEO, .200, .045, z + .001, 1.94, .310, pittura("panna", .10))
    piatta("carne · fornello", OLEO, .200, -.250, z + .001, 1.00, .120, pittura("crema", .06))


@insegna("sanpancrazio_la_caraffa")
def f():
    """Ristorante: la caraffa di terracotta smaltata, larga di pancia, coi filetti blu."""
    strada((3.2, 1.6))
    blu_, ros = pittura("blu", .08, lucido=.8), pittura("carminio", .05, lucido=.8)
    sm = liscio((.80, .77, .69), .12, .9, .2)
    manico = curva([(.62, .52), (1.10, .64), (1.42, .36), (1.34, -.02), (.98, -.26), (.92, -.12), (1.16, .06), (1.22, .30), (1.04, .44), (.66, .36)])
    pannello(manico, sm, .036, .010, smusso=.014)
    a = [(-1.42, .610)] + curva([(-1.42, .610), (-1.10, .660), (-.40, .640), (.66, .660)], False, 6)[1:] + curva([(.66, .660), (.60, .44), (.84, .22), (1.06, -.12), (.92, -.46), (.56, -.700), (-.76, -.700), (-1.12, -.46), (-1.26, -.12), (-1.04, .22), (-.94, .40), (-1.42, .610)], False, 7)[1:-1]
    a = max(margine([a], 0, .035), key=len)
    z = pannello(a, sm, .060, .012, smusso=.012)
    interno = max(margine([a], -.020, .004), key=len)
    for y, h, m in ((.510, .040, blu_), (.440, .014, blu_), (-.505, .014, blu_), (-.575, .040, blu_)):
        for q in dentro([[(-2, y - h / 2), (2, y - h / 2), (2, y + h / 2), (-2, y + h / 2)]], interno):
            sagomato([q], .0006, m, z, .0001)
    piatta("La Caraffa", BERK, -.100, .070, z, 1.66, .330, blu_, grasso=.003)
    piatta("cucina · pizza · vini", BERK, -.100, -.270, z, 1.22, .120, ros)
    for s in (-1, 1):
        for i, g in enumerate((-35, 0, 35)):
            sagomato([goccia(0, 0, .13, .05, (0 if s > 0 else 180) + g)], .0006, blu_, z + .0008 * i, .0001, -.100 + s * .74, -.270)


@insegna("sanpancrazio_pizza_pi_tutti")
def f():
    """Pizzeria: «pi» si scrive col pi greco, e il cerchio è la pizza."""
    strada((3.2, 1.45))
    a = rett(2.86, .560, .28)
    z = pannello(a, pittura("notte", .16, lucido=.4), .028, .010, filo=pittura("panna", .08), dentro=.030, spesso=.009, smusso=.005)
    bia = pittura("panna", .10)
    piatta("PIZZA", BOWLBY, -1.000, .040, z, .66, .215, bia)
    piatta("TUTTI", BOWLBY, 1.000, .040, z, .66, .215, bia)
    piatta("rustici", OSWALD, -1.000, -.165, z, .38, .090, pittura("giallo", .05), peso=500)
    piatta("panzerotti", OSWALD, .980, -.165, z, .54, .090, pittura("giallo", .05), peso=500)
    zp = pannello(poligono(90, .610), pittura("ocra", .16), .030, .034, smusso=.010)
    sagomato([poligono(90, .520)], .0006, pittura("rosso", .14), zp, .0001)
    r = random.Random(21)
    for k in range(9):
        g = math.radians(40 * k + 12)
        q = .425 if k % 2 else .405
        sagomato([ovale(r.uniform(.050, .072), r.uniform(.045, .060), 20)], .0006, pittura("panna", .06), zp + .001, .0001, q * math.cos(g), q * math.sin(g), r.uniform(0, 90))
        sagomato([goccia(0, 0, .085, .042, r.uniform(0, 360))], .0006, pittura("bosco", .04), zp + .002, .0001, .46 * math.cos(g + .33), .46 * math.sin(g + .33))
    pi = fusa(curva([(-.330, .150), (-.250, .255), (-.120, .262), (.300, .262), (.310, .175), (-.120, .175), (-.215, .168), (-.285, .110)]), [(-.140, .20), (-.055, .20), (-.085, -.10), (-.150, -.270), (-.235, -.265), (-.165, -.10)], curva([(.085, .20), (.170, .20), (.160, -.10), (.185, -.185), (.250, -.170), (.290, -.110), (.325, -.130), (.270, -.245), (.170, -.280), (.085, -.230), (.072, -.10)]), tondo=.006)
    sagomato([margine([pi], .022, .006)[0]], .008, pittura("notte", .04), zp + .003, .003)
    sagomato([pi], .008, pittura("panna", .06), zp + .0110, .003)


@insegna("sanpancrazio_agritutto")
def f():
    """Agraria: la marca gialla che portano all'orecchio le pecore, col suo bottone."""
    strada((3.2, 1.3))
    a = fusa(spostata(rett(2.84, .740, .10), 0, -.170), [(-.48, .15), (.48, .15), (.26, .36), (.20, .55), (-.20, .55), (-.26, .36)], tondo=.050)
    z = pannello(a, plastica("giallo", .32, .45, .35), .024, .010, smusso=.008)
    sagomato(anello(.112, .112, .030, 50), .010, plastica("giallo", .3, .5), z - .001, .004, 0, .410)
    tornito([(0, .034), (.030, .032), (.052, .018), (.060, 0)], metallo("acciaio", .25, .2, .3), 0, .410, z, "Z")
    ner = pittura("nero", .20, lucido=0)
    piatta("AGRITUTTO", STAAT, 0, -.050, z, 1.86, .310, ner)
    piatta("mangimi · sementi · animali", STAAT, 0, -.330, z, 1.76, .125, ner)
    for k, t in ((-1, "IT"), (1, "091")):
        piatta(t, OSWALD, k * 1.180, .050, z, None, .100, ner)
    r = random.Random(7)
    for k in range(9):
        w = r.choice((.008, .014, .020))
        for s in (-1, 1):
            scatola(w, .200, .0005, ner, s * (1.300 - .026 * k) - s * w / 2, -.170, z, 0)


@insegna("sanpancrazio_sistema_91")
def f():
    """Ferramenta: la chiave a forchetta del novantuno, lunga tre metri."""
    strada((3.2, 1.35))
    def testa(cx, q, apre, g, verso):
        c = [(q * math.cos(math.radians(k)), q * math.sin(math.radians(k))) for k in range(0, 360, 6)]
        gola = rett(q * 1.5, apre, .001)
        t = max(O.margine([c], 0, .0008, meno=[spostata(gola, q * .80, 0)]), key=len)
        return spostata(t if verso > 0 else [(-x, y) for x, y in t][::-1], cx, 0, g)
    a = fusa(testa(-.930, .490, .480, 15, -1), testa(1.060, .360, .330, 15, 1), [(-.70, .215), (.90, .165), (.90, -.165), (-.70, -.215)], tondo=.030)
    z = pannello(a, metallo("acciaio", .24, .12, .14), .044, .010, smusso=.012)
    inc = max(margine([[(-.46, .150), (.74, .115), (.74, -.115), (-.46, -.150)]], 0, .040), key=len)
    sagomato([inc], .0006, pittura("carminio", .18, lucido=.4), z, .0001)
    piatta("SISTEMA", BEBAS, .140, .012, z + .001, .92, .180, pittura("panna", .10), spazio=.04)
    piatta("91", ANTON, -.780, 0, z, None, .235, pittura("nero", .10))
    piatta("91", ANTON, .930, 0, z, None, .165, pittura("nero", .10))
    sul_muro("ferramenta · casalinghi", BEBAS, .280, -.480, 1.36, .140, pittura("nero", .08))


@insegna("sanpancrazio_del_pieno")
def f():
    """Caffè: la lancetta della benzina, e per una volta è tutta sul pieno."""
    strada((3.2, 1.3), sole=.85, alone=.12)
    a = [(-1.42, -.520), (1.42, -.520)] + [(1.42 * math.cos(math.radians(g)), -.420 + .960 * math.sin(math.radians(g))) for g in range(0, 181, 4)]
    z = pannello(margine([a], 0, .010)[0], liscio((.030, .030, .034), .28, .5, .1), .040, .010, orlo=metallo("cromo", .16, .1, .15), largo=.034, alto=.020, smusso=.006)
    bia = pittura("panna", .04)
    R = lambda g, k: (1.42 * k * math.cos(math.radians(g)), -.420 + .960 * k * math.sin(math.radians(g)))
    for i, g in enumerate(range(160, 19, -14)):
        if i == 5:
            continue                                                     # qui c'è la tazzina
        q0, q1 = (.80, .92) if i % 5 == 0 else (.85, .92)
        sagomato([riga([R(g, q0), R(g, q1)], .030 if i % 5 == 0 else .014)], .0006, pittura("rosso", 0) if i < 2 else bia, z, .0001)
    arco_ = [R(g, .955) for g in range(20, 49, 2)] + [R(g, .925) for g in range(48, 19, -2)]
    LUCI.append(sagomato([arco_], .0008, acceso((.10, .9, .25), 1.2), z, .0001))
    piatta("V", OSWALD, *R(158, .70), z, None, .130, pittura("rosso", 0), peso=700)
    piatta("P", OSWALD, *R(22, .70), z, None, .130, bia, peso=700)
    figura_("coffee-cup", 0, .260, z, .250, bia)
    sagomato([[R(34, .86), (.050, -.400), (.010, -.440)]], .008, liscio(col("rosso"), .3, .4, 0), z + .010, .002)
    piatta("DEL PIENO", OSWALD, -.120, -.060, z, 1.34, .260, bia, peso=700)
    piatta("caffè · cornetti · pasticciotti", OSWALD, -.700, -.330, z, 1.08, .080, pittura("ocra", .03), peso=500)
    sagomato([poligono(50, .110)], .040, liscio((.05, .05, .055), .35, .4, .1), z + .006, .010, .020, -.415)


@insegna("sanpancrazio_l_oasi")
def f():
    """Estetica: una pozza d'acqua ferma, col nome che ci si specchia."""
    strada((3.2, 1.4))
    a = curva([(-1.42, .02), (-1.20, .42), (-.60, .54), (.10, .46), (.80, .56), (1.32, .36), (1.42, -.06), (1.16, -.42), (.50, -.54), (-.20, -.47), (-.90, -.55), (-1.30, -.34)])
    z = pannello(a, pittura("sabbia", .16), .030, .010, smusso=.006)
    interno = max(margine([a], -.012, .003), key=len)
    xs = [-1.5 + 3.0 * k / 60 for k in range(61)]
    for i, (y, c) in enumerate(((-.030, "acqua"), (-.250, "petrolio"))):
        for q in dentro([[(x, y + .010 * math.sin(7 * x + i)) for x in xs] + [(1.5, -1), (-1.5, -1)]], interno):
            sagomato([q], .0006, pittura(c, .10, lucido=.6), z + .001 * i, .0001)
    piatta("L’OASI", YESEVA, .180, .185, z + .002, 1.60, .330, pittura("bosco", .08))
    b = lettere(testo="L’OASI", font=YESEVA, larg=1.60, alt=.330, tondo=.0008)
    b = [[(x, y) for x, y in fitto(q, .02)] for q in b]
    sagomato([[(.180 + x + .014 * math.sin(38 * y), -.170 - y * .62) for x, y in q][::-1] for q in b], .0006, pittura("menta", .10), z + .003, .0001)
    figura_("palm-tree", -.930, .190, z + .002, .520, pittura("bosco", .08))
    piatta("bellezza · benessere", JOSEFINO, .180, -.385, z + .004, 1.06, .090, pittura("panna", .03), peso=700)


@insegna("sanpancrazio_pubbli_stampa")
def f():
    """Copisteria: il megafono dei comizi, che di mestiere fa rumore anche sulla carta."""
    strada((3.2, 1.45))
    cono = [(-.72, .150), (1.10, .560), (1.10, -.560), (-.72, -.150)]
    man = [(-.60, -.10), (-.34, -.14), (-.26, -.60), (-.50, -.62)]
    pannello(margine([man], 0, .030)[0], plastica("nero", .4, .3), .036, .010, smusso=.010)
    pannello(spostata(rett(.300, .400, .05), -.860, 0), plastica("nero", .4, .3), .056, .014, smusso=.012)
    pannello(spostata(rett(.090, .540, .04), -1.030, 0), plastica("nero", .4, .3), .060, .012, smusso=.012)
    z = pannello(cono, pittura("arancio", .16, lucido=.5), .044, .020, smusso=.006)
    sagomato([ovale(.105, .590, 70)], .060, pittura("panna", .12, lucido=.5), .018, .012, 1.120, 0)
    sagomato([ovale(.060, .500, 70)], .002, pittura("nero", .05), .0782, .0005, 1.128, 0)
    for r_, h in ((1.300, .30), (1.400, .44)):
        tubo([(r_ + .04 * (1 - (y / h) ** 2), y, .030) for y in (-h, -h * .5, 0, h * .5, h)], .013, pittura("arancio", .1))
    f_ = lambda x, y: (x, y * (1 + .30 * x / .8))
    piatta("PUBBLI", BOWLBY, .280, .130, z, 1.26, .230, pittura("nero", .10), piega=f_)
    piatta("STAMPA", BOWLBY, .280, -.110, z, 1.26, .205, pittura("panna", .10), piega=f_)
    piatta("stampe · fototessere", OSWALD, .520, -.310, z, .86, .088, pittura("nero", .05), peso=600)


@insegna("sanpancrazio_piccone")
def f():
    """Elettronica: il piccone del nonno, col nome bruciato sul manico."""
    strada((3.2, 1.4))
    leg = vero("oak_veneer_01", 1.4, tinge=(.68, .44, .22), forza=.55, luce=1.3)
    man = curva([(-1.10, .150), (-.60, .165), (.30, .170), (1.00, .195), (1.36, .230), (1.42, .10), (1.42, -.10), (1.36, -.230), (1.00, -.195), (.30, -.170), (-.60, -.165), (-1.10, -.150)])
    z = pannello(man, leg, .050, .020, smusso=.016)
    fer = metallo("ferro", .42, .3, .35)
    testa = [(-.800, .630)] + curva([(-.800, .630), (-1.12, .36), (-1.24, 0), (-1.12, -.36), (-.800, -.630)], False, 8)[1:] + curva([(-.800, -.630), (-.94, -.34), (-.96, -.16)], False, 6)[1:] + [(-.900, -.16), (-.900, .16)] + curva([(-.96, .16), (-.94, .34), (-.800, .630)], False, 6)[:-1]
    sagomato([margine([testa], 0, .006)[0]], .060, fer, .024, .012)
    sagomato([spostata(rett(.260, .230, .03), -1.300, 0)], .050, leg, .020, .012)
    fuoco = sbiadito((.055, .025, .012), (.60, .38, .18), .16, 14)
    piatta("PICCONE", ALFA, .230, .010, z, 1.70, .235, fuoco)
    sul_muro("elettronica · casa", OSWALD, .330, -.360, 1.30, .150, pittura("cacao", .08))


@insegna("sanpancrazio_del_parco")
def f():
    """Bar: la panchina verde del giardinetto, col nome dipinto sulla spalliera."""
    strada((3.2, 1.2))
    ghi = pittura("nero", .20, lucido=.4)
    for s in (-1, 1):
        x = s * 1.200
        scatola(.060, .92, .050, ghi, x, -.020, .010, .008)
        tubo([(x, -.10, .066), (x + s * .13, -.09, .066), (x + s * .19, -.17, .066), (x + s * .12, -.24, .066), (x + s * .07, -.18, .066)], .017, ghi)
        tubo([(x, -.40, .050), (x + s * .10, -.47, .050), (x + s * .18, -.47, .050)], .019, ghi)
    ver = [pittura(c, .26, legno=True, lucido=.3) for c in ("bosco", "verde")]
    for i, y in enumerate((.380, .225, .070, -.085)):
        z = .062 + .001 * i
        scatola(2.84 - .02 * (i % 2), .138, .030, ver[0], .008 * (-1) ** i, y, z, .008)
        for s in (-1, 1):
            borchia(s * 1.200, y, z + .030, .014, metallo("acciaio", .3, .2, .3))
    b = lettere(testo="Del Parco", font=LOBSTER, larg=1.80, alt=.430, tondo=.001)
    pan = pittura("panna", .16)
    for i, y in enumerate((.380, .225, .070, -.085)):                    # la vernice prende le assi e salta le fessure
        for_ = O.margine([spostata(q, 0, .150) for q in b], 0, .0006, dentro=spostata(rett(2.6, .130), 0, y))
        if for_:
            sagomato(for_, .0008, pan, .0926 + .001 * i, .0001)
    scatola(2.86, .160, .070, ver[1], 0, -.290, .060, .010)
    piatta("caffè · cornetti · pasticciotti", LOBSTER, 0, -.290, .1306, 1.50, .110, pan)


@insegna("sanpancrazio_fabia_arredi")
def f():
    """Arredamento: il frontale di un comò, col cassetto di sotto rimasto socchiuso."""
    strada((3.2, 1.45))
    noce = vero("lacquered_cherry_wood", 1.1, tinge=(.44, .22, .09), forza=.6, luce=1.2, lucido=.4)
    scu, ott = vero("lacquered_cherry_wood", 1.1, tinge=(.22, .10, .045), forza=.7, luce=.9), metallo("ottone", .2, .15, .25)
    a = [(-1.36, -.540), (1.36, -.540), (1.36, .500), (-1.36, .500)]
    sagomato([a], .030, scu, .010, .006)
    scatola(2.88, .070, .080, noce, 0, .535, .010, .012)
    for s in (-1, 1):
        sagomato([margine([[(s * 1.36, -.540), (s * 1.04, -.540), (s * 1.18, -.590), (s * 1.24, -.690), (s * 1.36, -.690)]], 0, .012)[0]], .050, noce, .010, .010)
    def cassetto(x, y, w, h, z):
        scatola(w, h, .030, noce, x, y, z, .010)
        return z + .0304
    z = cassetto(0, .230, 2.60, .480, .034)
    filetto(spostata(rett(2.60, .480), 0, .230), .035, .008, pittura("ocra", .06), z)
    piatta("Fabia", PLAYFAIR, -.440, .240, z, .98, .300, pittura("crema", .06), peso=800)
    piatta("ARREDI", JOSEFINO, .620, .215, z, .94, .165, pittura("ocra", .04), spazio=.14, peso=600)
    for x, y, zz in ((-.665, -.270, .034), (.665, -.300, .085)):
        zc = cassetto(x, y, 1.270, .440, zz)
        if zz < .05:
            piatta("mobili", JOSEFINO, x, y + .075, zc, .44, .105, pittura("crema", .04), peso=600)
        else:
            piatta("arredo", JOSEFINO, x, y + .075, zc, .46, .105, pittura("crema", .04), peso=600)
        for s in (-1, 1):
            borchia(x + s * .150, y - .070, zc, .022, ott)
        tubo([(x - .150, y - .070, zc + .020), (x - .110, y - .125, zc + .026), (x + .110, y - .125, zc + .026), (x + .150, y - .070, zc + .020)], .010, ott)


@insegna("sanpancrazio_da_mariuccio")
def f():
    """Ristorante: i baffi di Mariuccio, neri e grandi, sotto il suo nome."""
    strada((3.2, 1.45))
    a = curva([(-1.24, .10), (-1.12, .46), (-.60, .60), (0, .63), (.60, .60), (1.12, .46), (1.24, .10), (1.00, -.38), (.50, -.60), (0, -.64), (-.50, -.60), (-1.00, -.38)])
    z = pannello(a, pittura("ocra", .20, lucido=.3), .026, .010, filo=pittura("carminio", .08), dentro=.032, spesso=.012, smusso=.005)
    piatta("Da Mariuccio", YESTER, 0, .265, z, 1.66, .330, pittura("carminio", .10), grasso=.004)
    mezzo = curva([(0, .075), (.150, .150), (.420, .120), (.760, -.060), (1.060, -.080), (1.300, .060), (1.420, .240), (1.400, -.020), (1.220, -.240), (.920, -.310), (.560, -.270), (.220, -.170), (0, -.060)], False, 7)
    baffi = mezzo + [(-x, y) for x, y in mezzo[::-1]][1:-1]
    zb = pannello(spostata(max(margine([baffi], 0, .004), key=len), 0, -.065), pittura("nero", .10, lucido=.6), .034, z + .010, smusso=.014)
    for s in (-1, 1):
        for d in (0, .055, .110):                                        # tre peli per parte, a filo di pennello
            p = curva([(s * .10, .035 - d * .7), (s * .42, .040 - d), (s * .78, -.110 - d * .9), (s * 1.02, -.150 - d * .4)], False, 6)
            sagomato(striscia([(x, y - .065) for x, y in p], .016), .0006, liscio((.13, .13, .14), .5, .2, 0), zb, .0001)
    piatta("cucina salentina", OSWALD, 0, -.460, z, .94, .110, pittura("cacao", .06), peso=600)


@insegna("sanpancrazio_addore_te_pane")
def f():
    """Panificio: la pagnotta appena sfornata e il suo profumo, che si allarga e porta il nome."""
    strada((3.2, 1.55))
    xs = [k / 50 for k in range(44)] + [.88 + .12 * math.sin(math.pi / 2 * k / 12) for k in range(1, 13)]
    f_ = lambda t: -.020 + .150 * math.sin(2.6 * t * 1.9 + 3.6) * (1 - .3 * t)
    w = lambda t: (.045 + .255 * min(1, t * 2.0) ** .7) * math.sqrt(max(.0004, 1 - (max(0, t - .88) / .12) ** 2))
    asse = [(-1.02 + 2.44 * t, .150 + f_(t)) for t in xs]
    a = [(x, y + w(t)) for (x, y), t in zip(asse, xs)] + [(x, y - w(t)) for (x, y), t in list(zip(asse, xs))[::-1]]
    z = pannello(max(margine([a], 0, .010), key=len), pittura("panna", .12), .022, .010, smusso=.004)
    filetto(max(margine([a], 0, .010), key=len), .028, .008, pittura("ocra", .06), z)
    piatta("Addore te Pane", OLEO, .310, .150, z, 1.76, .280, pittura("cacao", .10), piega=lambda x, y: (x, y + f_((x + 1.33) / 2.44)))
    p = curva([(-1.42, -.380), (-1.34, -.180), (-1.00, -.090), (-.62, -.160), (-.48, -.360), (-.58, -.530), (-1.00, -.590), (-1.34, -.540)])
    zp = pannello(p, pittura("mattone", .16, legno=True), .034, .036, smusso=.010)
    sagomato([max(margine([p], -.030, .01), key=len)], .0006, pittura("ocra", .18, legno=True), zp, .0001)
    for x in (-1.20, -.98, -.76):
        sagomato([spostata(curva([(-.13, 0), (0, .030), (.13, 0), (0, -.030)]), x, -.290, 55)], .0006, pittura("crema", .10), zp + .001, .0001)
    sul_muro("pane · friselle · pizzi", OLEO, .520, -.440, 1.52, .155, pittura("cacao", .08))


@insegna("sanpancrazio_da_petrucciu")
def f():
    """Panificio: il sacchetto di carta coi due filoni che escono, com'è sul sedile dell'auto."""
    strada((3.2, 1.3))
    for y, l, g, q in ((.200, 1.36, 3, .160), (-.150, 1.24, -2, .170)):
        fil = curva([(.30, y - q), (.30, y + q), (l - .24, y + q * .96), (l - .04, y + q * .55), (l, y), (l - .04, y - q * .55), (l - .24, y - q * .96)])
        fil = spostata(fil, 0, 0, g)
        zf = pannello(fil, pittura("mattone", .14, legno=True), .036, .010, smusso=.012)
        sagomato([max(margine([fil], -.030, .01), key=len)], .0006, pittura("ocra", .20, legno=True), zf, .0001)
        for x in (.90, 1.12):
            sagomato([spostata(curva([(-.12, 0), (0, .028), (.12, 0), (0, -.028)]), x, y + (.05 if g > 0 else -.03), 38 + g)], .0006, pittura("crema", .10), zf + .001, .0001)
    carta = vero("rough_linen", .5, tinge=(.74, .58, .38), forza=.86, luce=1.45)
    d = [(.720 + (.030 if k % 2 else 0), -.520 + 1.04 * k / 26) for k in range(27)]
    z = pannello([(-1.42, .490), (-1.42, -.490)] + d, carta, .012, .062, smusso=.002)
    for s in (-1, 1):
        scatola(2.10, .005, .0005, pittura("marrone", 0), -.36, s * .415, z, 0)
    ros = pittura("carminio", .16, lucido=0)
    piatta("Da Petrucciu", LOBSTER, -.360, .090, z, 1.72, .360, ros)
    piatta("pane · friselle · pizzi", LOBSTER, -.360, -.245, z, 1.30, .130, ros)


@insegna("sanpancrazio_da_miliu")
def f():
    """Forno a legna: la catasta vista di testa, e una tavola inchiodata sopra."""
    strada((3.2, 1.2))
    r = random.Random(14)
    tondi = []
    for giro in range(9000):                                                # tronchi grandi prima, poi i piccoli nei buchi
        q = r.uniform(.105, .150) if giro < 2500 else r.uniform(.035, .085)
        x, y = r.uniform(-1.42 + q, 1.42 - q), r.uniform(-.50 + q, .50 - q)
        if all(math.hypot(x - a, y - b) > (q + c) * .97 for a, b, c in tondi):
            tondi.append((x, y, q))
        if len(tondi) > 130:
            break
    sagomato([rett(2.74, .92, .12)], .010, liscio((.030, .020, .014), .9, 0, 0), .008, .002)
    cort = [pittura(c, .1, lucido=0) for c in ("cacao", "marrone")]
    cuore = [granuloso(a, b, 12, .001, .85) for a, b in (((.66, .46, .25), (.54, .34, .16)), ((.72, .54, .32), (.60, .41, .21)), ((.58, .37, .18), (.47, .28, .12)))]
    an = pittura("marrone", .1, lucido=0)
    for i, (x, y, q) in enumerate(tondi):
        forma = [((q * (1 + .05 * math.sin(3 * g + i) + .03 * math.sin(5 * g + 2 * i))) * math.cos(g), (q * (1 + .05 * math.sin(3 * g + i) + .03 * math.sin(5 * g + 2 * i))) * math.sin(g)) for g in (2 * math.pi * k / 30 for k in range(30))]
        z = .020 + r.uniform(0, .016)
        sagomato([forma], .030, cort[i % 2], z, .004, x, y)
        sagomato([[(u * .87, v * .87) for u, v in forma]], .002, cuore[i % 3], z + .0296, .0006, x, y)
        if abs(y) > .22 or abs(x) > 1.02:
            for k in (.60, .32):
                sagomato([[(u * k, v * k) for u, v in forma], [(u * (k - .05), v * (k - .05)) for u, v in forma][::-1]], .0005, an, z + .0318, .0001, x, y)
    z = pannello(rotta(2.10, .500, .010, .06, 4), vero("oak_veneer_01", 1.2, tinge=(.80, .62, .38), forza=.55, luce=1.4), .026, .072, smusso=.004)
    for x in (-.98, .98):
        borchia(x, .170, z, .014, metallo("ferro"))
        borchia(x, -.170, z, .014, metallo("ferro"))
    fuoco = pittura("cacao", .12, lucido=0)
    piatta("DA MILIU", RYE, 0, .060, z, 1.60, .250, fuoco)
    piatta("pane · friselle · pizzi", RYE, 0, -.160, z, 1.40, .092, fuoco)


@insegna("sanpancrazio_la_spesetta")
def f():
    """Alimentari: la lista della spesa scritta a penna, e la matita che l'ha scritta."""
    strada((3.2, 1.5))
    r = random.Random(2)
    a = [(-1.24, -.44), (1.16, -.50), (1.20, .42)] + [(1.20 - 2.44 * k / 40, .42 + .06 * k / 40 + (.016 if k % 2 else 0)) for k in range(41)]
    z = pannello(a, liscio((.90, .80, .42), .85, 0, .15), .008, .010, smusso=.001)
    blu_ = pittura("blu", .05, lucido=0)
    for k in range(5):
        sagomato([riga([(-1.20, .235 - .150 * k), (1.14, .190 - .150 * k)], .005)], .0004, pittura("tortora", 0), z, .0001)
    piatta("La Spesetta", DAFOE, -.340, .150, z, 1.60, .400, blu_, gradi=-1, grasso=.005)
    piatta("prodotti tipici", DAFOE, -.480, -.225, z, 1.10, .165, pittura("carminio", .05, lucido=0), gradi=-1, grasso=.002)
    for k, t in enumerate(("pane", "vino", "olio", "friselle")):
        y = .270 - .165 * k
        piatta(t, "CaveatBrush.ttf", .700, y, z, None, .105, blu_, ancora="s", grasso=.003)
        if k < 3:
            sagomato([riga([(.560, y + .005), (.595, y - .035), (.655, y + .060)], .012)], .0005, pittura("carminio", 0, lucido=0), z, .0001)
    y0 = -.620
    scatola(.150, .110, .044, pittura("rosa", .1, lucido=0), -1.345, y0, .012, .014)
    scatola(.120, .116, .050, metallo("ottone", .25, .2, .3), -1.215, y0, .010, .004)
    for k, c in enumerate(("mattone", "rosso", "carminio")):             # le tre facce che si vedono
        scatola(2.24, .037, .044 + (.006 if k == 1 else 0), pittura(c, .14, lucido=.5), -.040, y0 + .037 * (1 - k), .010, .003)
    sagomato([[(1.080, y0 - .055), (1.330, y0 - .018), (1.330, y0 + .018), (1.080, y0 + .055)]], .040, vero("oak_veneer_01", .5, tinge=(.80, .60, .36), forza=.5, luce=1.4), .012, .004)
    sagomato([[(1.330, y0 - .018), (1.420, y0), (1.330, y0 + .018)]], .034, liscio((.04, .04, .045), .5, .2, 0), .014, .002)


@insegna("sanpancrazio_rochiro")
def f():
    """Falegnameria: due legni diversi incastrati a coda di rondine. Non c'è una vite."""
    strada((3.2, 1.2))
    h, n = .860, 4
    passo = h / n
    xa, xb = -.420, -.180                                                # fin dove arrivano le code
    code = []
    for k in range(n):
        y = -h / 2 + passo * k
        code += [(xa, y + passo * .14), (xb, y + passo * .02), (xb, y + passo * .66), (xa, y + passo * .54)]
    chiaro, scuro_ = vero("oak_veneer_01", 1.2, tinge=(.78, .57, .32), forza=.55, luce=1.35), vero("stained_pine", 1.1, tinge=(.34, .17, .08), forza=.6, luce=1.15)
    sin_ = [(-1.42, h / 2), (-1.42, -h / 2), (xa, -h / 2)] + code + [(xa, h / 2)]
    des = [(1.42, -h / 2), (1.42, h / 2), (xa, h / 2)] + code[::-1] + [(xa, -h / 2)]
    zs = pannello(max(margine([sin_], -.0015, .0005), key=len), chiaro, .050, .010, smusso=.003)
    zd = pannello(max(margine([des], -.0015, .0005), key=len), scuro_, .050, .010, smusso=.003)
    scritta("RO", ALFA, -.930, .030, zs - .001, .74, .380, scuro_, d=.014, smusso=.002)
    scritta("CHIRO", ALFA, .640, .030, zd - .001, 1.36, .380, chiaro, d=.014, smusso=.002)
    piatta("mobili su misura", JOSEFINO, .640, -.300, zd, 1.10, .098, pittura("crema", .06), peso=600)


@insegna("sanpancrazio_km_1")
def f():
    """Caffè: il cippo del chilometro uno, piantato sul bordo della provinciale."""
    strada((3.2, 1.5))
    xs = [-1.42 + 2.84 * k / 60 for k in range(61)]
    c_ = lambda x: -.280 + .110 * math.sin(1.5 * x - .3)
    l_ = lambda x: .270 + .060 * (x + 1.42) / 2.84
    a = [(x, c_(x) - l_(x)) for x in xs] + [(x, c_(x) + l_(x)) for x in xs[::-1]]
    z = pannello(margine([a], 0, .010)[0], granuloso((.070, .070, .074), (.045, .045, .050), 60, .004, .9), .026, .010, smusso=.005)
    bia = pittura("bianco", .22, lucido=.1)
    for s in (-1, 1):
        sagomato([riga([(x, c_(x) + s * (l_(x) - .045)) for x in xs[1:-1]], .016)], .0006, bia, z, .0001)
    piatta("caffè · cornetti · pasticciotti", OVERPASS, .450, 0, z, 1.70, .125, pittura("giallo", .14), peso=800, piega=lambda x, y: (x, y + c_(x + .450)))
    pie = vero("sandstone_cracks", .8, tinge=(.80, .77, .70), forza=.8, luce=1.5)
    cip = spostata(arcata(.780, 1.020, .280), -.940, 0)
    y_ = min(q[1] for q in cip)
    cip = [(x, y - y_ - .660) for x, y in cip]
    zc = pannello(cip, pie, .070, .030, smusso=.016)
    piatta("KM", OVERPASS, -.940, .270, zc, .46, .200, pittura("nero", .16), peso=800)
    piatta("1", OVERPASS, -.940, -.120, zc, None, .480, pittura("nero", .16), peso=800)
    scritta("Caffè", LOBSTER, .560, .360, .010, 1.10, .400, pittura("carminio", .10), d=.020, smusso=.002)


costruisci_tutte()
