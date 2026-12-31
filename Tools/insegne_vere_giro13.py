"""Le insegne di San Pancrazio Salentino, seconda parte (tredicesimo giro, dicembre 2026): una funzione per insegna.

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


@insegna("sanpancrazio_suleti")
def f():
    """Tabaccheria: il coperchio della scatola di latta del tabacco, coi giri d'oro e la cerniera sopra."""
    strada((3.2, 1.3))
    a, oro_ = ovale(1.40, .520, 120, .62), pittura("oro", .22, lucido=.5)
    for x in (-.42, .42):
        tubo([(x - .13, .515, .040), (x + .13, .515, .040)], .026, metallo("ottone", .25, .2, .35), morbido=False)
    sagomato([a], .060, metallo("ottone", .28, .25, .35), .010, .014)
    z = pannello(max(margine([a], -.030, .002), key=len), pittura("bosco", .24, lucido=.5), .010, .066, smusso=.006)
    filetto(a, .075, .014, oro_, z)
    filetto(a, .105, .005, oro_, z)
    for s in (-1, 1):
        for g in range(-60, 61, 30):
            sagomato([goccia(0, 0, .150, .034, (0 if s > 0 else 180) + g)], .0006, oro_, z + .001, .0001, s * 1.060, 0)
        sagomato([poligono(30, .030)], .0006, oro_, z + .002, .0001, s * 1.060, 0)
    piatta("SULETI", LIMELIGHT, 0, .055, z, 1.62, .330, pittura("crema", .14))
    piatta("sali e tabacchi", LIMELIGHT, 0, -.250, z, .98, .105, oro_)


@insegna("sanpancrazio_intimita")
def f():
    """Intimo: la mostrina d'ottone della porta di camera, e dal buco della serratura esce una luce rosa."""
    strada((3.2, 1.3), sole=.8, alone=.18)
    a = cartiglio(2.80, 1.02)
    buco = [fusa(spostata(ovale(.112, .112, 40), 0, .115), [(-.045, .12), (.045, .12), (.095, -.235), (-.095, -.235)], tondo=.006)]
    b = [spostata(buco[0], -.960, .015)]
    LUCI.append(sagomato([spostata(rett(.32, .50), -.960, 0)], .002, acceso((1, .16, .36), 1.7), .014, .0002))
    ott = metallo("ottone", .26, .20, .14)
    sagomato([a, b[0][::-1]], .026, ott, .022, .006)
    sagomato([max(margine(b, .034, .004), key=len), max(margine(b, .012, .004), key=len)[::-1]], .012, ott, .046, .005)
    z = .0486
    filetto(a, .055, .009, pittura("cacao", .1), z)
    piatta("Intimità", PARISIENNE, .270, .095, z, 1.72, .440, pittura("bordeaux", .10), grasso=.007)
    piatta("intimo · pigiami", JOSEFINO, .270, -.285, z, 1.06, .115, pittura("cacao", .06), peso=600)


@insegna("sanpancrazio_eccentrica")
def f():
    """Borse: cerchi uno dentro l'altro, ma nessuno in centro."""
    strada((3.2, 1.45))
    z = .010
    for i, (r_, x, y, c) in enumerate(((.680, -.76, .00, "nero"), (.560, -.86, -.05, "bianco"), (.440, -.94, .01, "nero"), (.325, -.98, .07, "bianco"), (.215, -.93, .10, "nero"), (.110, -.88, .08, "fucsia"))):
        z = pannello(poligono(100, r_), plastica(c), .018 if i == 0 else .008, z, x=x, y=y, smusso=.002)
    zf = pannello(spostata(rett(2.06, .400, .200), .420, -.030), plastica("fucsia"), .022, .062, smusso=.004)
    piatta("eccentrica", MONT, .440, -.012, zf, 1.72, .270, plastica("bianco"), peso=800)
    sul_muro("borse · accessori", MONT, .700, -.400, 1.24, .130, plastica("nero"), peso=700)


@insegna("sanpancrazio_cibo_e_spirito")
def f():
    """Ristorante: CIBO è di ferro pesante, lo Spirito gli esce da dietro come un fumo."""
    strada((3.2, 1.45), sole=.75, alone=.26)
    a = scritta("CIBO", ALFA, -.62, -.150, .012, 1.52, .470, metallo("corten"), d=.060, smusso=.004)
    scatola(2.76, .046, .070, metallo("corten"), 0, -.425, .010, .004)
    LUCI.append(scritta("e Spirito", DAFOE, .560, .270, .030, 1.66, .500, acceso((1., .86, .62), 1.7), d=.014, gradi=7, grasso=.010, smusso=.002))
    sul_muro("cucina salentina", OSWALD, .760, -.290, 1.16, .140, pittura("cacao", .1), peso=600, spazio=.03)


@insegna("sanpancrazio_il_passo_giusto")
def f():
    """Calzature: una suola di cuoio col suo tacco, coricata, coi punti tutt'intorno."""
    strada((3.2, 1.3))
    cuoio, spago = vero("brown_leather", .75, tinge=(.50, .25, .09), luce=1.25), liscio((.78, .62, .38), .8, 0, .2)
    pianta = curva([(-.70, .255), (-.30, .235), (.15, .330), (.62, .470), (1.05, .455), (1.36, .240), (1.42, .000), (1.30, -.260), (.96, -.420), (.50, -.430), (.05, -.320), (-.35, -.245), (-.70, -.265)])
    z = pannello(pianta, cuoio, .036, .010, smusso=.012)
    tacco = curva([(-1.42, 0), (-1.36, .200), (-1.18, .305), (-.92, .315)], False, 8) + [(-.800, .285), (-.800, -.295)] + curva([(-.92, -.325), (-1.18, -.315), (-1.36, -.200), (-1.42, 0)], False, 8)[:-1]
    zt = pannello(tacco, liscio((.030, .022, .018), .6, .1, .3), .060, .010, smusso=.012)
    cuciti(max(margine([pianta], -.045, .01), key=len), spago, z)
    for g in range(0, 360, 45):
        borchia(-1.110 + .200 * math.cos(math.radians(g)), .200 * math.sin(math.radians(g)), zt, .015, metallo("ottone", .2, .2, .3))
    piatta("il passo", YESTER, .240, .165, z, .96, .255, pittura("crema", .12), grasso=.005)
    piatta("GIUSTO", ALFA, .500, -.090, z, 1.40, .255, pittura("crema", .14))
    piatta("scarpe · borse", OSWALD, .640, -.312, z, .74, .088, pittura("ocra", .06), peso=500)


@insegna("sanpancrazio_dettagli")
def f():
    """Abbigliamento: lettere sul muro, e sotto il metro della sarta che fa una curva."""
    strada((3.2, 1.25))
    scritta("dettagli", ABRIL, 0, .180, .010, 2.20, .520, pittura("nero", .10), d=.016, smusso=.002)
    f_ = lambda x: -.320 + .075 * math.sin(2.35 * x + .5)
    xs = [-1.42 + 2.84 * k / 90 for k in range(91)]
    gia = [(x, f_(x) - .098) for x in xs] + [(x, f_(x) + .098) for x in xs[::-1]]
    z = pannello(gia, pittura("giallo", .14), .010, .010, smusso=.002)
    ner = pittura("nero", .05)
    for k in range(1, 72):
        x = -1.42 + 2.84 * k / 72
        g = math.degrees(math.atan(.075 * 2.35 * math.cos(2.35 * x + .5)))
        h = .060 if k % 6 == 0 else .030
        scatola(.005, h, .0005, ner, x, f_(x) + .092 - h / 2, z, 0, g)
    piatta("moda donna · uomo", MONT, 0, -.030, z, 1.32, .092, ner, peso=700, piega=lambda x, y: (x, y + f_(x)))
    for s in (-1, 1):
        scatola(.040, .200, .016, metallo("ottone", .25, .2, .3), s * 1.420, f_(s * 1.42), .008, .003)


@insegna("sanpancrazio_venere_moda")
def f():
    """Abbigliamento: la conchiglia di Venere, di gesso rosa, col nome sulla fascia."""
    strada((3.2, 1.5))
    n, cx, cy = 9, 0, -.560
    b, spic = [], []
    for k in range(n):
        g0, g1 = 176 - 172 * k / n, 176 - 172 * (k + 1) / n
        gm = (g0 + g1) / 2
        R = lambda g: 1.0 / math.sqrt((math.cos(math.radians(g)) / 1.36) ** 2 + (math.sin(math.radians(g)) / 1.10) ** 2)
        p0, p1 = [(R(g) * math.cos(math.radians(g)), R(g) * math.sin(math.radians(g))) for g in (g0 - .5, g1 + .5)]
        pm = (R(gm) * 1.070 * math.cos(math.radians(gm)), R(gm) * 1.070 * math.sin(math.radians(gm)))
        arco_ = curva([p0, pm, p1], False, 8)
        spic.append([(0, 0)] + arco_)
    for k, q in enumerate(spic):
        sagomato([q], .040, pittura("cipria" if k % 2 else "rosa", .18), .012, .016, cx, cy)
        sagomato([q], .006, pittura("salmone", .1), .010, .001, cx, cy)
    a = nastro(2.90, .400, .15)
    z = pannello(spostata(a, 0, -.190), pittura("panna", .14), .022, .056, smusso=.004)
    filetto(spostata(a, 0, -.190), .030, .007, pittura("oro", .1), z)
    piatta("Venere", PLAYFAIR, -.420, -.180, z, 1.00, .240, pittura("bordeaux", .06), peso=800)
    piatta("MODA", JOSEFINO, .640, -.190, z, .74, .180, pittura("salmone", .06), spazio=.14, peso=600)
    z = pannello(spostata(rett(1.30, .150, .075), 0, -.500), pittura("bordeaux", .12), .016, .056, smusso=.003)
    piatta("moda donna · uomo", JOSEFINO, 0, -.498, z, 1.04, .092, pittura("panna", .03), peso=700)


@insegna("sanpancrazio_puglisi")
def f():
    """Elettronica: aperta dagli anni Ottanta, e l'insegna è ancora la musicassetta."""
    strada((3.2, 1.5))
    corpo = rett(2.76, 1.26, .06)
    z = pannello(corpo, liscio((.075, .075, .085), .42, .3, .3), .046, .010, smusso=.008)
    ze = pannello(spostata(rett(2.50, .880, .05), 0, .115), pittura("panna", .16, lucido=.1), .003, z, smusso=.001)
    for i, c in enumerate(("carminio", "arancio", "giallo")):
        scatola(2.50, .044, .0006, pittura(c, .10), 0, -.040 - .044 * i, ze, 0)
    zf = pannello(spostata(rett(1.50, .300, .150), 0, -.115), liscio((.05, .05, .055), .2, .6, .2), .008, ze + .001, smusso=.003)
    for s in (-1, 1):
        dente = [((.105 if k % 4 < 2 else .078) * math.cos(2 * math.pi * k / 24), (.105 if k % 4 < 2 else .078) * math.sin(2 * math.pi * k / 24)) for k in range(24)]
        sagomato([poligono(50, .122), dente[::-1]], .006, plastica("bianco"), zf, .001, s * .520, -.115)
    scatola(.56, .180, .001, liscio((.20, .10, .06), .15, .7, .1), 0, -.115, zf, .0004)
    trap = [(-.98, -.630), (.98, -.630), (.88, -.385), (-.88, -.385)]
    zt = pannello(trap, liscio((.095, .095, .105), .42, .3, .3), .018, z, smusso=.006)
    for x, y in ((-.78, -.535), (-.48, -.500), (.48, -.500), (.78, -.535)):
        sagomato([poligono(24, .032)], .0006, liscio((.012, .012, .012), .8, 0, 0), zt, .0001, x, y)
    for s in (-1, 1):
        for y in (-.555, .555):
            borchia(s * 1.310, y, z, .018, metallo("acciaio", .3, .2, .3))
    piatta("LATO A", MONT, -1.070, .465, ze, .230, .050, pittura("carminio", .05), peso=800)
    piatta("PUGLISI", AUDIO, 0, .310, ze, 1.70, .240, pittura("nero", .10))
    piatta("elettronica · casa", AUDIO, 0, .110, ze, 1.24, .092, pittura("carminio", .06))


@insegna("sanpancrazio_lalo")
def f():
    """Abbigliamento: cinque tondini di ferro fanno il pentagramma, e le lettere ci stanno sopra come note."""
    strada((3.2, 1.35))
    fer = metallo("ferro", .45, .3, .4)
    for k in range(5):
        tubo([(-1.42, -.290 + .160 * k, .030), (1.42, -.290 + .160 * k, .030)], .0085, fer, morbido=False)
    for x in (-1.42, 1.36, 1.42):
        scatola(.018 if x != 1.42 else .036, .665, .034, fer, x, .030, .014, .003)
    nero_ = pittura("carminio", .14, lucido=.5)
    for t, x, y in (("L", -.900, -.030), ("a", -.360, .010), ("l", .080, .120)):
        scritta(t, PAYTONE, x, y, .040, None, .520 if t != "a" else .400, nero_, d=.034, smusso=.004)
    sagomato([ovale(.215, .165, 60), ovale(.088, .058, 40)[::-1]], .034, nero_, .040, .004, .660, .150, 18)       # la o è una nota, col suo accento
    sagomato([[(-.012, 0), (.030, 0), (-.060, .130), (-.140, .130)]], .034, nero_, .040, .004, .680, .385)
    scatola(.034, .600, .034, nero_, .858, -.110, .040, .004)
    sul_muro("moda donna · uomo", MONT, 0, -.510, 1.70, .130, pittura("nero", .1), peso=700)


@insegna("sanpancrazio_lava_e_asciuga")
def f():
    """Lavanderia: una molletta di legno lunga quanto la porta, con la sua molla."""
    strada((3.2, 1.15))
    leg = vero("oak_veneer_01", 1.3, tinge=(.80, .60, .36), forza=.55, luce=1.35)
    su = curva([(-1.44, .100), (-1.40, .330), (-1.20, .400)], False, 6) + [(1.00, .400), (1.42, .270), (1.42, .200), (.62, .012), (.50, .012)] + curva([(.50, .012), (.40, .075), (.30, .012)], False, 6)[1:] + [(-.80, .012), (-.88, .012)] + curva([(-.88, .012), (-1.02, .090), (-1.16, .012)], False, 6)[1:] + [(-1.40, .012)]
    giu = [(x, -y) for x, y in su][::-1]
    for q in (su, giu):
        z = pannello(margine([q], 0, .006)[0], leg, .044, .010, smusso=.007)
    fer = metallo("acciaio", .22, .15, .2)
    for k in range(6):
        x = .345 + .022 * k
        tubo([(x, .400, .062), (x + .010, .2, .076), (x + .010, -.2, .076), (x, -.400, .062)], .0085, fer)
    piatta("LAVA", BOWLBY, -.500, .205, z, .86, .220, pittura("azzurro", .10))
    piatta("E ASCIUGA", BOWLBY, -.440, -.205, z, 1.30, .190, pittura("arancio", .10))
    piatta("lavanderia", OSWALD, .860, .205, z, .52, .100, pittura("notte", .06), peso=600)
    piatta("stireria", OSWALD, .860, -.215, z, .42, .100, pittura("notte", .06), peso=600)


@insegna("sanpancrazio_fuori_orario")
def f():
    """Bar: la radiosveglia del comodino, che segna le venticinque."""
    strada((3.2, 1.3), sole=.55, cielo=.8, alone=.34)
    z = pannello(rett(2.84, 1.08, .13), vero("stained_pine", 1.1, tinge=(.30, .15, .07), forza=.6), .060, .010, smusso=.018)
    zv = pannello(spostata(rett(2.62, .640, .05), 0, .150), liscio((.012, .008, .008), .10, .8, .1), .012, z, smusso=.004)
    acc, spe = acceso((1, .055, .030), 2.4), liscio((.045, .010, .008), .3, .2, 0)
    a, b, t = .118, .125, .046                                           # sette segmenti, come quelli veri
    seg = dict(a=(0, 2 * b, 0), g=(0, 0, 0), d=(0, -2 * b, 0), f=(-a, b, 1), b=(a, b, 1), e=(-a, -b, 1), c=(a, -b, 1))
    cifre = {"2": "abged", "5": "afgcd", "0": "abcdef"}
    for x0, n in ((-.840, "2"), (-.440, "5"), (.100, "0"), (.500, "0")):
        for k, (x, y, ritto) in seg.items():
            l = .094
            q = [(-l, 0), (-l + t / 2, t / 2), (l - t / 2, t / 2), (l, 0), (l - t / 2, -t / 2), (-l + t / 2, -t / 2)]
            si = k in cifre[n]
            o = sagomato([[(v, u) for u, v in q][::-1] if ritto else q], .0010, acc if si else spe, zv, .0001, x0 + x + y * .10, .150 + y)
            if si:
                LUCI.append(o)
    for y in (.080, .220):
        LUCI.append(sagomato([poligono(24, .024)], .0010, acc, zv, .0001, -.170 + (y - .15) * .1, y))
    piatta("bar", LOBSTER, .960, .250, zv, None, .160, pittura("ocra", .03))
    piatta("aperto", OSWALD, .960, .035, zv, .30, .080, pittura("ocra", .03), peso=500)
    piatta("FUORI ORARIO", OSWALD, -.360, -.345, z, 1.80, .185, pittura("crema", .10), peso=700, spazio=.03)
    piatta("caffè · aperitivi", OSWALD, .990, -.345, z, .72, .095, pittura("ocra", .06), peso=500)


@insegna("sanpancrazio_sempreverde")
def f():
    """Fiori: un semaforo coricato con tre verdi."""
    strada((3.2, 1.45), sole=.8, alone=.22)
    y0 = .245
    z = pannello(spostata(rett(1.90, .640, .13), 0, y0), pittura("nero", .22, lucido=.4), .060, .010, smusso=.014)
    filetto(spostata(rett(1.90, .640, .13), 0, y0), .024, .012, pittura("bianco", .12), z)
    for k in (-1, 0, 1):
        x = k * .580
        sagomato(anello(.262, .262, .026, 80), .060, pittura("nero", .15), z - .002, .008, x, y0)
        LUCI.append(sagomato([poligono(80, .232)], .004, acceso((.03, .95, .20), 1.35), z, .001, x, y0))
        figura_(("linden-leaf", "daisy", "curled-leaf")[k + 1], x, y0, z + .005, .270, pittura("bosco", 0))
    zf = pannello(spostata(rett(2.76, .400, .04), 0, -.330), pittura("verde", .18, lucido=.4), .024, .010, filo=pittura("bianco", .08), dentro=.022, spesso=.009, smusso=.005)
    for x in (-.60, .60):
        scatola(.060, .110, .020, metallo("ferro"), x, -.105, .012, .002)
    piatta("SEMPREVERDE", OVERPASS, -.340, -.330, zf, 1.86, .180, pittura("bianco", .08), peso=800)
    piatta("fiori · piante", OVERPASS, .985, -.330, zf, .56, .090, pittura("bianco", .05), peso=600)


@insegna("sanpancrazio_quarantuno")
def f():
    """Biciclette: la tabella col numero, quella che si lega al manubrio il giorno della corsa."""
    strada((3.2, 1.35))
    a = margine([[(-1.36, .540), (1.36, .540), (1.40, .200), (1.16, -.540), (-1.16, -.540), (-1.40, .200)]], 0, .070)[0]
    fori = [spostata(poligono(24, .034), x, .455) for x in (-1.18, -.98, .98, 1.18)]
    sagomato([a] + [q[::-1] for q in fori], .012, plastica("giallo", .35, .4, .3), .014, .003)
    z = .0268
    filetto(a, .040, .016, pittura("nero", .05), z)
    for s in (-1, 1):                                                    # le fascette che la tengono
        tubo([(s * .98, .455, .018), (s * 1.02, .470, .050), (s * 1.14, .470, .050), (s * 1.18, .455, .018)], .012, liscio((.03, .03, .03), .4, .3, 0))
    piatta("41", ANTON, -.640, -.015, z, None, .720, pittura("nero", .16))
    piatta("Quarantuno", KNEWAVE, .470, .110, z, 1.24, .300, pittura("carminio", .10))
    scatola(1.16, .012, .0006, pittura("nero", .05), .470, -.115, z, 0)
    piatta("BICICLETTE", OSWALD, .470, -.215, z, 1.16, .125, pittura("nero", .08), peso=700, spazio=.05)
    piatta("vendita · riparazione", OSWALD, .420, -.375, z, 1.00, .090, pittura("nero", .05), peso=500)


@insegna("sanpancrazio_piedi_contenti")
def f():
    """Pedicure: cinque dita che spuntano dal cartello, con una faccia contenta sulle unghie."""
    strada((3.2, 1.5))
    pelle, unghia, rosso_ = pittura("salmone", .08), pittura("cipria", .05, lucido=.6), pittura("carminio", 0)
    for x, q, h in ((-.930, .275, .335), (-.395, .195, .300), (.030, .180, .265), (.420, .165, .215), (.770, .150, .150)):
        z = pannello(spostata(rett(2 * q, .74, q * .98), x, h + q * .9 - .37), pelle, .024, .010, smusso=.007)
        y = h + q * .32
        zu = pannello(spostata(ovale(q * .62, q * .64, 60, .85), x, y), unghia, .005, z, smusso=.002)
        for s in (-1, 1):
            sagomato([ovale(q * .070, q * .100, 20)], .0006, rosso_, zu, .0001, x + s * q * .22, y + q * .12)
        bocca = [(q * .34 * math.cos(math.radians(g)), q * .34 * math.sin(math.radians(g))) for g in range(200, 341, 10)] + [(q * .26 * math.cos(math.radians(g)), q * .25 * math.sin(math.radians(g)) - q * .01) for g in range(340, 199, -10)]
        sagomato([bocca], .0006, rosso_, zu, .0001, x, y + q * .06)
    a = curva([(-1.42, -.10), (-1.36, .180), (-.80, .220), (0, .150), (.80, .040), (1.30, -.040), (1.42, -.300), (1.30, -.600), (.60, -.660), (-.60, -.660), (-1.30, -.610)])
    zc = pannello(a, pittura("acqua", .14), .026, .040, smusso=.005)
    piatta("Piedi contenti", PAYTONE, -.030, -.195, zc, 2.36, .330, pittura("bianco", .08), gradi=-2.5)
    piatta("pedicure · benessere", PAYTONE, 0, -.500, zc, 1.40, .125, pittura("notte", .05))


@insegna("sanpancrazio_l_alba")
def f():
    """Panificio: una tavola lunga che fa da orizzonte, e dietro il sole che esce insieme al pane."""
    strada((3.2, 1.45), sole=.75, alone=.22)
    disco = [(.620 * math.cos(math.radians(g)), .620 * math.sin(math.radians(g))) for g in range(0, 181, 4)]
    sagomato([max(margine([spostata(disco, .640, -.050)], .022, .002), key=len)], .070, metallo("rame", .3, .3, .4), .010, .006)
    for k, c in enumerate(((1, .16, .02), (1, .25, .03), (1, .36, .05), (1, .48, .09))):  # più chiaro verso l'alto
        fette = dentro([[(-.7, .155 * k), (.7, .155 * k), (.7, .155 * (k + 1) - .012), (-.7, .155 * (k + 1) - .012)]], disco)
        for q in fette:
            LUCI.append(sagomato([q], .006, acceso(c, 1.25), .078, .001, .640, -.050))
    leg = vero("stained_pine", 1.3, tinge=(.42, .24, .12), forza=.6, luce=1.25)
    scatola(2.86, .440, .046, leg, 0, -.270, .092, .008)
    scatola(2.40, .090, .040, leg, .050, -.560, .040, .006)
    scritta("L’ALBA", YESEVA, -.740, -.265, .136, 1.04, .270, pittura("crema", .10), d=.014, smusso=.002)
    piatta("pane · friselle · pizzi", YESEVA, .640, -.275, .1386, 1.32, .125, pittura("crema", .06))


@insegna("sanpancrazio_spagnulu")
def f():
    """Ottica: un monocolo d'ottone appeso, la catenella che corre sotto il nome."""
    strada((3.2, 1.35))
    ott = metallo("ottone", .18, .12, .22)
    sagomato(anello(.500, .500, .062, 100), .044, ott, .012, .014, -.880, .060)
    sagomato([poligono(100, .442)], .012, liscio((.42, .62, .68), .05, 1., 0), .018, .003, -.880, .060)
    for q, g in ((.30, 0), (.17, 0)):
        sagomato([goccia(-q / 2, 0, q, q * .20, 52)], .0008, liscio((.80, .90, .92), .2, .5, 0), .0306, .0001, -1.03 + (.13 if q < .2 else 0), .200 - (.09 if q < .2 else 0))
    piatta("S", PLAYFAIR, -.850, .035, .0320, None, .520, pittura("notte", .04), peso=800)
    scritta("pagnulu", PLAYFAIR, .500, .060, .012, 1.78, .440, pittura("notte", .10), d=.024, peso=800, smusso=.003)
    pts = curva([(-.430, -.170), (-.250, -.330), (.200, -.390), (.750, -.330), (1.400, -.370)], False, 8)
    for a_, b_ in zip(pts[::4], pts[4::4]):
        catena((*a_, .024), (*b_, .024), ott, .050, .0065)
    sul_muro("occhiali · lenti", PLAYFAIR, .560, -.540, 1.20, .135, pittura("notte", .08), peso=700)


@insegna("sanpancrazio_alfabeto")
def f():
    """Birrificio: le parole crociate, con BIRRA che scende dalla B."""
    strada((3.2, 1.85))
    lato, y0 = .318, .640
    bian, ner = pittura("panna", .14), pittura("nero", .08)
    def casella(c, x, y, fondo, inch, n=None):
        z = pannello(spostata(rett(lato - .010, lato - .010, .004), x, y), fondo, .022, .018, smusso=.003)
        piatta(c, BOWLBY, x + .008, y - .020, z, None, .190, inch)
        if n:
            piatta(n, OSWALD, x - .120, y + .120, z, None, .046, inch, peso=600)
    x0 = -3.5 * lato
    fuori = [spostata(rett(8 * lato + .028, lato + .028), 0, y0), spostata(rett(lato + .028, 5 * lato + .028), x0 + 4 * lato, y0 - 2 * lato)]
    sagomato([fusa(*fuori, tondo=.002)], .014, ner, .010, .002)
    for i, c in enumerate("ALFABETO"):
        casella(c, x0 + i * lato, y0, bian, ner, "1" if i == 0 else ("2" if i == 4 else None))
    for i, c in enumerate("IRRA"):
        casella(c, x0 + 4 * lato, y0 - (i + 1) * lato, pittura("giallo", .14), ner)
    scritta("fatta qui", LOBSTER, .960, -.150, .010, .98, .270, pittura("carminio", .1), d=.012, smusso=.0015)
    scritta("birrificio", LOBSTER, -.660, -.150, .010, 1.08, .290, ner, d=.012, smusso=.0015)


@insegna("sanpancrazio_il_pellegrino")
def f():
    """Tipografia: i caratteri di legno messi in fila sul compositoio, ognuno di un altro cassetto."""
    strada((3.2, 1.2))
    r = random.Random(9)
    scatola(2.92, .056, .100, metallo("acciaio", .3, .3, .35), 0, -.215, .010, .005)
    for x in (-1.445, 1.445):
        scatola(.030, .24, .100, metallo("acciaio", .3, .3, .35), x, -.110, .010, .005)
    pezzi = [("IL", ALFA, .30), ("P", ALFA, .285), ("E", ANTON, .200), ("L", BOWLBY, .265), ("L", ABRIL, .270), ("E", ALFA, .285), ("G", BOWLBY, .310), ("R", ANTON, .225), ("I", ALFA, .175), ("N", ABRIL, .335), ("O", BOWLBY, .310)]
    vuoti = .040 + .006 * 10
    k = (2.84 - vuoti) / sum(p[2] for p in pezzi)
    x = -1.42
    for i, (t, font, w) in enumerate(pezzi):
        w *= k
        h, c = r.uniform(.500, .620), r.uniform(.80, 1.2)
        z = pannello(spostata(rett(w, h, .006), x + w / 2, -.185 + h / 2), vero("oak_veneer_01", .5, 90, tinge=(.60 * c, .36 * c, .17 * c), forza=.6, luce=1.1), .066, .012, smusso=.005)
        scritta(t, font, x + w / 2, -.185 + h / 2, z - .001, w * .80, None if t == "IL" else min(.40, h * .72), pittura("nero" if i % 4 != 1 else "carminio", .22), d=.012, smusso=.002)
        x += w + .006 + (.040 if i == 0 else 0)
    z = pannello(spostata(rett(1.90, .190, .01), 0, -.390), pittura("panna", .14), .012, .010, smusso=.002)
    piatta("stampe · fototessere", ALFA, 0, -.390, z, 1.62, .100, pittura("nero", .16))


@insegna("sanpancrazio_vittorina")
def f():
    """Boutique: la coccarda del primo premio, di raso, col nome sul nastro."""
    strada((3.2, 1.5))
    ras = [vero("rough_linen", .25, tinge=col(c), forza=.92, luce=l) for c, l in (("viola", .42), ("viola", .62))]
    for s in (-1, 1):
        sagomato([[(0, 0), (.300, 0), (.300, -.700), (.150, -.600), (0, -.700)]], .010, ras[1], .010, .002, -.150 + s * .190, .020, s * 14)
    for giro, R, z0 in ((0, .660, .022), (1, .500, .040)):
        n = 40
        for k in range(n):                                               # le pieghe, una chiara e una scura
            a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
            sagomato([[(.2 * math.cos(a0), .2 * math.sin(a0)), (R * math.cos(a0), R * math.sin(a0)), (R * 1.035 * math.cos((a0 + a1) / 2), R * 1.035 * math.sin((a0 + a1) / 2)), (R * math.cos(a1), R * math.sin(a1)), (.2 * math.cos(a1), .2 * math.sin(a1))]], .012, ras[(k + giro) % 2], z0 + .003 * (k % 2), .002, 0, .040)
    z = pannello(poligono(80, .385), pittura("oro", .10, lucido=.6), .016, .058, y=.040, smusso=.005)
    figura_("queen-crown", 0, .305, z, .210, pittura("viola", .04))
    a = nastro(2.90, .500, .16)
    z = pannello(spostata(a, 0, -.050), pittura("panna", .10), .016, .078, smusso=.004)
    filetto(spostata(a, 0, -.050), .026, .008, pittura("oro", .06), z)
    piatta("Vittorina", PLAYFAIR, 0, .015, z, 1.62, .280, pittura("viola", .05), peso=800)
    piatta("moda donna · uomo", PLAYFAIR, 0, -.215, z, 1.06, .100, pittura("viola", .05), peso=700)


@insegna("sanpancrazio_la_corolla")
def f():
    """Fiori: una margherita larga di lamiera, petali bianchi a due giri e il nome nel bottone giallo."""
    strada((3.2, 1.5))
    for giro, n, k_, z0, c in ((0, 22, 1., .010, "salvia"), (1, 22, .94, .022, "bianco")):
        for i in range(n):
            g = 2 * math.pi * (i + .5 * giro) / n
            ex, ey = 1.42 * k_ * math.cos(g), .665 * k_ * math.sin(g)
            l = math.hypot(ex, ey)
            q = curva([(0, 0), (l * .62, .088 + .030 * abs(math.cos(g))), (l * .93, .070), (l, 0), (l * .93, -.070), (l * .62, -.088 - .030 * abs(math.cos(g)))])
            sagomato([q], .008, pittura(c, .14), z0 + .0045 * (i % 2), .002, 0, 0, math.degrees(math.atan2(ey, ex)))
    z = pannello(ovale(.980, .400, 120), pittura("giallo", .14), .026, .040, smusso=.008)
    filetto(ovale(.980, .400, 120), .030, .010, pittura("arancio", .08), z)
    piatta("La Corolla", BERK, 0, .055, z, 1.48, .310, pittura("bosco", .06), grasso=.004)
    piatta("fiori · piante", BERK, 0, -.215, z, .76, .115, pittura("bosco", .05))


costruisci_tutte()
