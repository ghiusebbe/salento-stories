"""Le insegne di San Foca, prima parte (ventinovesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("sanfoca_boulangelie")
def f():
    """Ristorante: il gallo francese in cima, e una baguette per trespolo."""
    strada((3.2, 1.55))
    cr = granuloso((.78, .48, .18), (.60, .33, .09), 7, .004, .7)
    z = pannello(gi(coricato([(-1.43, .010), (-1.36, .080), (-1.0, .125), (0, .135), (1.0, .125), (1.36, .080), (1.43, .010)])), cr, .090, .030, y=.260, smusso=.044)
    for k in range(8):
        sagomato([spostata(ovale(.022, .120, 22), -1.05 + .30 * k, .260, -52)], .004, granuloso((.92, .78, .52), (.84, .66, .38), 20, .001, .9), z - .003, .001)
    figura_("rooster", 0, .555, .020, .420, pittura("carminio", .08), d=.030)
    zp = pannello(rett(2.60, .760, .03), pittura("blu", .14, legno=True), .034, .010, y=-.310, filo=pittura("panna", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Boulangerie", LIMELIGHT, 0, -.220, zp, 2.00, .250, pittura("panna", .06))
    piatta("cucina salentina", LIMELIGHT, 0, -.500, zp, 1.10, .110, pittura("giallo", .03))


@insegna("sanfoca_bonta_del_salento")
def f():
    """Panificio: due friselle appoggiate all'asse, una per parte, col loro buco."""
    strada((3.2, 1.35))
    fr = [granuloso(c, d, 9, .006, .9) for c, d in (((.80, .55, .26), (.62, .36, .12)), ((.86, .64, .34), (.68, .42, .16)))]
    for s in (-1, 1):
        x = s * 1.000
        for j, (q, h) in enumerate(((.440, .060), (.400, .088), (.340, .100))):
            a = curva([((q + .010 * math.sin(3 * t + j)) * math.cos(t), (q + .010 * math.cos(4 * t)) * math.sin(t)) for t in [2 * math.pi * k / 24 for k in range(24)]])
            sagomato([spostata(a, x, .060), spostata(poligono(40, .110 + .012 * j), x, .060)[::-1]], h, fr[j % 2], .010, .020)
    z = pannello(rett(1.90, .720, .03), pittura("panna", .18, legno=True), .030, .116, filo=pittura("mattone", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Bontà", OLEO, 0, .170, z, None, .190, pittura("mattone", .06))
    piatta("del Salento", OLEO, 0, -.050, z, 1.40, .210, pittura("mattone", .06))
    piatta("pane · friselle · pizzi", OLEO, 0, -.250, z, 1.30, .100, pittura("bosco", .02))


@insegna("sanfoca_la_fornelia_delle_baguette")
def f():
    """Panificio: lo steccato davanti al forno, fatto di baguette."""
    strada((3.2, 1.6))
    r = random.Random(19)
    cr = [granuloso(c, d, 7, .004, .7) for c, d in (((.80, .50, .19), (.62, .34, .09)), ((.74, .44, .15), (.56, .29, .07)))]
    le = vero("wood_table_worn", .8, tinge=(.36, .22, .12), forza=.8, luce=1.2)
    for y in (-.560, .200):
        scatola(2.88, .100, .030, le, 0, y, .010, .010)
    for k in range(13):
        x, h = -1.320 + .220 * k, r.uniform(1.24, 1.44)
        b = [(v, u) for u, v in coricato([(-h / 2, .005), (-h / 2 + .06, .050), (-h / 2 + .22, .078), (h / 2 - .22, .078), (h / 2 - .06, .050), (h / 2, .005)])]
        z = pannello(gi(b), cr[k % 2], .060, .040, x=x, y=-.740 + h / 2, smusso=.030)
        for j in range(5):
            sagomato([spostata(ovale(.050, .012, 16), x, -.740 + h * (.16 + .17 * j), 28)], .003, granuloso((.92, .78, .52), (.84, .66, .38), 20, .001, .9), z - .002, .001)
    zp = pannello(rett(2.60, .620, .04), pittura("bordeaux", .15, legno=True), .030, .104, y=-.110, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.008)
    piatta("La Forneria delle Baguette", LOBSTER, 0, -.050, zp, 2.34, .220, pittura("crema", .06))
    piatta("pane · friselle · pizzi", LOBSTER, 0, -.290, zp, 1.20, .110, pittura("ocra", .03))


@insegna("sanfoca_la_triglia_allegra")
def f():
    """Pescheria: la triglia, rossa, coi suoi baffi e il cappellino della festa."""
    strada((3.2, 1.45))
    ro, sc = pittura((.72, .16, .09), .10, lucido=.6), pittura("salmone", .08, lucido=.5)
    pannello(gi(curva([(.90, .060), (1.12, .330), (1.43, .440), (1.30, .060), (1.30, -.060), (1.43, -.440), (1.12, -.330), (.90, -.060)])), sc, .040, .010, smusso=.014)
    pannello(gi([(-.50, .340), (-.20, .600), (.16, .520), (.34, .300)]), sc, .034, .012, smusso=.010)
    pannello(gi([(-.20, -.330), (.06, -.560), (.24, -.290)]), sc, .034, .012, smusso=.010)
    a = gi(coricato([(-1.36, .060), (-1.30, .230), (-1.04, .390), (-.50, .440), (.10, .400), (.66, .230), (1.00, .080)]))
    z = pannello(a, ro, .080, .014, smusso=.034)
    tubo([(-1.300, -.090, .086), (-1.14, -.170, .096), (-1.000, -.120, .096)], .012, pittura("bordeaux", 0))
    for d in (0, .08):
        tubo([(-1.180 + d, -.300, .060), (-1.26 + d, -.480, .050), (-1.14 + d, -.600, .034)], .014, sc)
    sagomato([poligono(30, .070)], .004, pittura("panna", 0), z, .001, -1.020, .130)
    sagomato([poligono(24, .036)], .004, pittura("nero", 0, lucido=1.), z + .004, .001, -1.035, .125)
    ca = gi([(-1.20, .380), (-.86, .450), (-1.12, .710)])
    zc = pannello(ca, pittura("giallo", .06), .030, .030, smusso=.008)
    ritaglia([spostata(rett(.06, 1), -1.15, .5, 52), spostata(rett(.06, 1), -1.02, .5, 52)], ca, pittura("petrolio", .04), zc, .001)
    piatta("La Triglia", LILITA, -.210, .170, z + .001, 1.10, .210, pittura("panna", .05))
    piatta("Allegra", LILITA, -.140, -.050, z + .001, 1.00, .210, pittura("panna", .05))
    piatta("pesce fresco", LILITA, -.240, -.265, z + .001, .74, .105, pittura("giallo", .02))


@insegna("sanfoca_la_putea_del_fornaio")
def f():
    """Supermercato: il banco della putea coi cassetti della pasta sfusa, pomelli compresi."""
    strada((3.2, 1.6))
    le = vero("smoked_walnut_veneer", 1., tinge=(.44, .25, .12), forza=.7, luce=1.25, lucido=.35)
    pannello(rett(2.88, 1.46, .02), le, .030, .010, smusso=.008)
    ott = metallo("ottone", .2, .14, .2)
    nomi = ("pasta", "fave", "ceci", "farina", "sale", "orzo")
    for j, y in enumerate((-.290, -.580)):
        for k in range(6):
            x = -1.180 + .472 * k
            z = pannello(rett(.440, .250, .012), le, .024, .040, x=x, y=y, smusso=.010)
            zt = pannello(rett(.250, .078, .008), pittura("crema", .10, lucido=.2), .003, z, x=x, y=y + .050, smusso=.0006)
            piatta((nomi if j == 0 else ("riso", "lenticchie", "zucchero", "caffè", "semola", "pane"))[k], YESEVA, x, y + .050, zt, .20 if k == 1 and j else None, .056, pittura("nero", 0, lucido=0))
            tornito([(0, .034), (.018, .032), (.026, .020), (.016, .006), (.018, 0)], ott, x, y - .060, z, "Z")
    zp = pannello(rett(2.74, .720, .02), pittura("bosco", .14), .016, .040, y=.290, filo=pittura("ocra", .04), dentro=.028, spesso=.012, smusso=.004)
    piatta("La Putea del Fornaio", YESEVA, 0, .350, zp, 2.40, .230, pittura("crema", .05))
    piatta("spesa di tutti i giorni", YESEVA, 0, .105, zp, 1.36, .110, pittura("ocra", .02))


@insegna("sanfoca_glingo")
def f():
    """Ristorante: il sombrero, che fa ombra a tutta la porta."""
    strada((3.2, 1.55))
    pag = granuloso((.86, .64, .28), (.74, .50, .18), 40, .003, .9)
    c = gi(curva([(-.62, -.060), (-.50, .300), (-.26, .660), (0, .710), (.26, .660), (.50, .300), (.62, -.060)]))
    z = pannello(c, pag, .060, .010, smusso=.034)
    for y, h, t in ((.100, .110, "carminio"), (.200, .050, "bosco"), (.020, .040, "bosco")):
        ritaglia([spostata(rett(3, h), 0, y)], c, pittura(t, .06, lucido=.1), z, .0016, -.022)
    for k in range(7):
        sagomato([poligono(4, .034)], .0010, pittura("giallo", .02, lucido=.1), z + .0016, .0001, -.45 + .15 * k, .100)
    a = gi(curva([(-1.43, .220), (-1.30, -.160), (-.80, -.480), (0, -.580), (.80, -.480), (1.30, -.160), (1.43, .220), (1.16, .100), (.70, -.010), (0, -.040), (-.70, -.010), (-1.16, .100)]))
    z = pannello(a, pag, .090, .024, smusso=.030)
    for k in range(15):
        x = -1.20 + .1715 * k
        y = -.640 + .460 * (abs(x) / 1.28) ** 2.3
        tubo([(x, y + .06, .050), (x, y, .046)], .005, pittura("carminio", 0))
        pannello(poligono(16, .036), pittura("carminio" if k % 2 else "bosco", .06, lucido=.1), .050, .020, x=x, y=y - .010, smusso=.016)
    piatta("Gringo", SANCREEK, 0, -.200, z + .001, 1.50, .270, pittura("bordeaux", .05))
    piatta("cucina salentina", SANCREEK, 0, -.425, z + .001, 1.10, .100, pittura("cacao", .02))


@insegna("sanfoca_porcalia")
def f():
    """Rosticceria: il grugno, visto da vicino. Le narici fanno da virgolette."""
    strada((3.2, 1.5))
    ro = pittura((.86, .46, .44), .10, lucido=.5)
    for s in (-1, 1):
        pannello(gi([(s * .62, .380), (s * 1.10, .690), (s * 1.16, .200)]), pittura((.78, .36, .36), .10, lucido=.5), .050, .010, smusso=.020)
    pannello(ovale(1.43, .620, 110, .84), ro, .060, .016, y=-.060, smusso=.034)
    z = pannello(ovale(1.24, .440, 100, .84), pittura((.91, .56, .53), .08, lucido=.5), .040, .070, y=-.130, smusso=.026)
    for s in (-1, 1):
        sagomato([ovale(.080, .130, 40)], .002, pittura((.20, .045, .05), .0, lucido=.3), z, .0006, s * 1.000, -.110)
        sagomato([poligono(24, .046)], .006, plastica("nero", .06, 1.), .0745, .002, s * .300, .410)
    piatta("Porcheria", CHANGO, 0, -.040, z, 1.64, .230, pittura("bordeaux", .04))
    piatta("pizze · rustici", CHANGO, 0, -.240, z, 1.14, .105, pittura("cacao", .02))
    piatta("panzerotti", CHANGO, 0, -.390, z, .76, .100, pittura("cacao", .02))


@insegna("sanfoca_redibino")
def f():
    """Enoteca: il re di coppe, la carta giusta per un'enoteca, messa di traverso."""
    strada((3.2, 1.6))
    z = pannello(rett(2.86, 1.44, .09), pittura("crema", .12, lucido=.5), .020, .010, smusso=.005)
    sagomato([rett(2.70, 1.28, .05), rett(2.67, 1.25, .04)[::-1]], .0008, pittura("blu", 0), z, .0001)
    oro_, ros = pittura("ocra", .06, lucido=.5), pittura("carminio", .06, lucido=.4)
    for s in (-1, 1):
        x = s * 1.060
        c = gi([(x - .190, .300), (x + .190, .300), (x + .160, .080), (x + .050, -.060), (x + .040, -.220), (x + .140, -.300), (x - .140, -.300), (x - .040, -.220), (x - .050, -.060), (x - .160, .080)])
        zc = pannello(raccorda(c + c[:1], .03), oro_, .012, z, y=-.060, smusso=.005)
        ritaglia([spostata(rett(1, .070), x, .100)], spostata(raccorda(c + c[:1], .03), 0, -.060), ros, zc, .0014, -.006)
        co = gi([(x - .150, .300), (x + .150, .300), (x + .190, .500), (x + .080, .400), (x, .540), (x - .080, .400), (x - .190, .500)])
        pannello(co, ros, .012, z, smusso=.004)
    for s in (-1, 1):
        piatta("12", OSWALD, s * 1.240, s * .530, z, None, .100, pittura("blu", 0), gradi=0 if s > 0 else 180, peso=700)
    piatta("Re", CINZEL, 0, .300, z, None, .300, pittura("bordeaux", .04), peso=900)
    piatta("Divino", CINZEL, 0, -.030, z, 1.30, .280, pittura("bordeaux", .04), peso=900)
    piatta("vini del Salento", CINZEL, 0, -.340, z, 1.24, .105, pittura("blu", .02), peso=800)


@insegna("sanfoca_ete_piccinna")
def f():
    """Ristorante: le infradito della stagione, quella del padre e quella della piccinna."""
    strada((3.2, 1.45))
    def piede(q):
        return gi(curva([(-1.0 * q, .02 * q), (-.92 * q, .26 * q), (-.55 * q, .30 * q), (0, .24 * q), (.55 * q, .36 * q), (.94 * q, .26 * q), (1.04 * q, -.02 * q), (.90 * q, -.30 * q), (.50 * q, -.38 * q), (0, -.28 * q), (-.55 * q, -.30 * q), (-.92 * q, -.24 * q)]))
    for q, x, y, c, t, g in ((1.18, -.180, -.100, "petrolio", "panna", 0), (.52, .840, .440, "fucsia", "giallo", 10)):
        b = spostata(piede(q), 0, 0, g)
        pannello(b, plastica("panna", .3, .5), .034, .010, x=x, y=y, smusso=.008)
        z = pannello(largo_(b, -.012), plastica(c, .35, .5), .024, .044, x=x, y=y, smusso=.008)
        ca = math.cos(math.radians(g)); sa = math.sin(math.radians(g))
        rr = lambda u, v, w: (x + (u * ca - v * sa) * q, y + (u * sa + v * ca) * q, w)
        for s in (-1, 1):
            tubo([rr(.30, s * .31, z - .01), rr(.50, s * .20, z + .050 * q + .02), rr(.72, 0, z + .01)], .030 * q + .006, plastica(t, .2, .8))
        sagomato([poligono(18, .040 * q + .008)], .012, plastica(t, .2, .8), z, .004, rr(.74, 0, 0)[0], rr(.74, 0, 0)[1])
    piatta("Été", LOBSTER, -.960, -.025, .0685, None, .290, pittura("giallo", .04))
    piatta("Piccinna", LOBSTER, -.320, -.060, .0685, .82, .230, pittura("panna", .04))
    sul_muro("cucina salentina", LOBSTER, .020, -.620, 1.30, .130, pittura("bordeaux", .04))


@insegna("sanfoca_gilo_bistrot")
def f():
    """Ristorante: lo yo-yo, sceso e quasi risalito: il giro giusto si chiama Giló."""
    strada((3.2, 1.6))
    fi = pittura("panna", 0)
    tubo([(-.900, .100, .040), (-.380, .480, .040), (.300, .600, .040), (.930, .600, .040), (1.160, .480, .040)], .010, fi)
    sagomato(sposta(anello(.080, .080, .014, 30), 1.230, .430), .016, fi, .030, .004)
    for q, c, h in ((.560, "carminio", .060), (.480, "giallo", .070), (.400, "carminio", .080)):
        z = pannello(poligono(90, q), plastica(c, .12, .9), h, .012, x=-.860, y=-.120, smusso=.014)
    piatta("G", OLEO, -.870, -.110, z, None, .460, pittura("panna", .04))
    zp = pannello(rett(1.86, .760, .05), pittura("petrolio", .15, lucido=.4), .034, .010, x=.480, y=-.140, smusso=.008)
    piatta("Giló Bistrot", OLEO, .640, -.040, zp, 1.40, .240, pittura("panna", .05))
    piatta("cucina salentina", OLEO, .640, -.315, zp, 1.06, .115, pittura("giallo", .03))


@insegna("sanfoca_trattoria_li_brigandini")
def f():
    """Pizzeria: il brigantino a vele spiegate, e sulle vele c'è scritto dove va: a tavola."""
    strada((3.2, 1.8))
    le = vero("wood_table_worn", 1., tinge=(.38, .22, .11), forza=.8, luce=1.25)
    for x in (-.700, .620):
        tubo([(x, -.420, .020), (x, .830, .020)], .022, le, morbido=False)
    tubo([(1.06, -.330, .030), (1.45, -.120, .030)], .020, le, morbido=False)
    def vela(x, y, w, h):
        return gi([(x - w / 2, y - h / 2)] + [(x - w / 2 + w * k / 12, y - h / 2 + .045 * math.sin(math.pi * k / 12)) for k in range(1, 12)] + [(x + w / 2, y - h / 2), (x + w * .44, y + h / 2), (x - w * .44, y + h / 2)])
    for x in (-.700, .620):
        pannello(vela(x, .650, .84, .220), stoffa("panna"), .020, .050, smusso=.006)
        z = pannello(vela(x, .140, 1.24, .720), stoffa("panna"), .024, .050, smusso=.008)
        for y, w in ((.515, 1.14), (.765, .80)):
            tubo([(x - w / 2, y, .066), (x + w / 2, y, .066)], .014, le, morbido=False)
        sagomato([gi([(x, .860), (x - .22, .835), (x, .800)])], .008, pittura("carminio", .04), .020, .002)
    pannello(gi([(1.02, -.240), (1.40, -.140), (1.03, .420)]), stoffa("panna"), .014, .036, smusso=.004)
    sc = gi([(-1.36, -.260), (-1.24, -.700), (-1.10, -.780), (1.00, -.780), (1.24, -.560), (1.36, -.300), (.90, -.400), (-.90, -.400)])
    zs = pannello(sc, le, .090, .030, smusso=.020)
    piatta("Trattoria", SANCREEK, -.700, .160, z + .001, .96, .190, pittura("bordeaux", .04, lucido=0))
    piatta("Li Brigantini", SANCREEK, .620, .160, z + .001, 1.06, .190, pittura("bordeaux", .04, lucido=0))
    piatta("cucina salentina", SANCREEK, 0, -.590, zs, 1.50, .150, pittura("crema", .05))


@insegna("sanfoca_boleas")
def f():
    """Ristorante: la faccia del vento sulle carte antiche, con le guance gonfie."""
    strada((3.2, 1.45))
    nu = pittura("celeste", .10, lucido=.2)
    a = fusa(*[spostata(poligono(40, q), x, y) for x, y, q in ((-1.06, -.10, .360), (-.80, .240, .340), (-.44, .060, .380), (-1.08, -.16, .340), (-.70, -.300, .300), (-.30, -.10, .300))], tondo=.03)
    z = pannello(a, nu, .080, .012, smusso=.040)
    bu = pittura("notte", 0)
    for x in (-.860, -.500):
        sagomato([gi(riga([(x - .10, .170), (x, .215), (x + .10, .170)], .026))], .003, bu, z, .001)
    pannello(poligono(40, .140), pittura("rosa", .08, lucido=.3), .020, z - .010, x=-.740, y=-.060, smusso=.009)
    sagomato([ovale(.050, .070, 26)], .006, bu, z - .006, .002, -.170, -.060)
    for k, (y, x1, c) in enumerate(((.440, 1.20, "petrolio"), (-.520, 1.30, "petrolio"), (-.400, .90, "azzurro"))):
        x0 = .02 if k else .10
        tubo([(x0, y * .55, .030), (x0 + .5, y * .95, .030), (x1 - .25, y, .030), (x1, y + .050, .030), (x1 + .04, y + .13, .030), (x1 - .06, y + .14, .030)], .020, pittura(c, .04, lucido=.4))
    sul_muro("Boreas", SHRIK, .700, .080, 1.36, .330, pittura("blu", .05))
    sul_muro("cucina salentina", SHRIK, .700, -.220, 1.26, .120, pittura("bordeaux", .04))


@insegna("sanfoca_mi_sciorgo")
def f():
    """Gelateria: il pupazzo di neve in vacanza a San Foca: ha retto fino a mezzogiorno."""
    strada((3.2, 1.6))
    ne = liscio((.88, .91, .94), .35, .5, .03)
    p = gi(curva([(-1.43, -.690), (-1.36, -.560), (-1.16, -.520), (-.86, -.580), (-.50, -.530), (-.20, -.590), (-.10, -.700), (-.70, -.730)]))
    pannello(p, liscio((.56, .78, .90), .08, 1., 0), .024, .010, smusso=.010)
    pannello(gi(curva([(-1.20, -.560), (-1.16, -.260), (-.98, -.080), (-.74, -.040), (-.50, -.100), (-.34, -.290), (-.32, -.560), (-.74, -.600)])), ne, .080, .014, smusso=.044)
    zt = pannello(spostata(ovale(.270, .250, 50), -.760, .150, 10), ne, .090, .030, smusso=.050)
    for s in (-1, 1):
        sagomato([poligono(20, .028)], .010, pittura("nero", 0), zt - .004, .003, -.760 + s * .085, .200)
    pannello(gi([(-.760, .160), (-.48, .090), (-.755, .095)]), pittura("arancio", .05), .030, zt - .004, smusso=.008)
    sagomato([gi(riga([(-.870, .060), (-.77, .020), (-.66, .050)], .016))], .006, pittura("nero", 0), zt - .003, .002)
    for k in range(3):
        sagomato([poligono(18, .030)], .010, pittura("nero", 0), .090, .003, -.750 + .01 * k, -.180 - .110 * k)
    pannello(spostata(rett(.640, .050, .02), -.770, .385, 10), pittura("nero", .05), .050, .070, smusso=.012)
    pannello(spostata(rett(.360, .250, .03), -.795, .520, 10), pittura("nero", .05), .060, .050, smusso=.014)
    ritaglia([spostata(rett(.50, .060), -.785, .440, 10)], spostata(rett(.360, .250, .03), -.795, .520, 10), pittura("carminio", .03), .110, .0016, -.006)
    sul_muro("Mi Sciolgo", LECKERLI, .600, .080, 1.66, .340, pittura("blu", .05))
    for x, l in ((.02, .10), (.50, .16), (.96, .12), (1.20, .18)):
        sagomato([spostata(goccia(0, 0, l, .052, 90), x, -.20 - l)], .016, pittura("blu", .0), .010, .005)
    sul_muro("gelati · spumoni", LECKERLI, .600, -.520, 1.40, .150, pittura("bordeaux", .04))


@insegna("sanfoca_scoglio_fritto")
def f():
    """Ristorante: la cozza aperta, nera fuori e arancione dentro, pronta per la padella."""
    strada((3.2, 1.45))
    a = gi(curva([(-1.43, -.060), (-1.10, .300), (-.40, .560), (.40, .600), (1.10, .420), (1.43, .020), (1.16, -.380), (.50, -.560), (-.40, -.480), (-1.10, -.260)]))
    gu = granuloso((.035, .040, .075), (.07, .075, .13), 30, .003, .35)
    pannello(a, gu, .080, .010, smusso=.034)
    for k in range(5):
        sagomato([largo_(a, -.030 - .009 * k), largo_(a, -.0325 - .009 * k)[::-1]], .002, pittura("petrolio", 0), .0895 - .001 * k if k > 1 else .0885, .0005)
    z = pannello(largo_(a, -.080), liscio((.62, .68, .76), .14, 1., .05), .006, .088, smusso=.002)
    z2 = pannello(largo_(a, -.150), liscio((.88, .42, .10), .20, .9, .05), .022, z, smusso=.012)
    piatta("Scoglio Fritto", LOBSTER, .060, .080, z2, 1.96, .290, pittura("panna", .05))
    piatta("cucina salentina", LOBSTER, .060, -.220, z2, 1.06, .125, pittura("bordeaux", .02))


@insegna("sanfoca_la_rosta")
def f():
    """Rosticceria: la rosta è la grata a ventaglio sopra i portoni, e questa ha i raggi di ferro."""
    strada((3.2, 1.7))
    pie = vero("sandstone_cracks", .9, tinge=(.82, .70, .50), forza=.5, luce=1.3)
    fe = pittura("nero", .2, lucido=.4)
    def arco(a, b): return [(a * math.cos(math.radians(g)), b * math.sin(math.radians(g)) - .300) for g in range(0, 181, 4)]
    sagomato([gi(arco(1.43, 1.100) + arco(1.240, .910)[::-1])], .070, pie, .010, .012)
    pannello(gi(arco(1.240, .910)), pittura("notte", .08), .006, .010, smusso=.001)
    for k in range(1, 12):
        g = math.radians(15 * k)
        tubo([(.34 * math.cos(g), .25 * math.sin(g) - .300, .036), (1.24 * math.cos(g), .910 * math.sin(g) - .300, .036)], .014, fe, morbido=False)
        x, y = 1.02 * math.cos(g), .750 * math.sin(g) - .300
        sagomato(sposta(anello(.060, .060, .012, 24), x, y), .016, metallo("ottone", .2, .1, .1), .034, .004)
    for q in (.28, .66):
        tubo([(x * q, (y + .300) * q - .300, .040) for x, y in arco(1.24, .910)], .014, fe)
    LUCI.append(sagomato([gi([(x * .26, (y + .300) * .26 - .300) for x, y in arco(1.24, .910)])], .004, acceso((1., .50, .12), .9), .018, .001))
    z = pannello(rett(2.88, .480, .03), pittura("carminio", .16, lucido=.3), .060, .030, y=-.530, filo=pittura("ocra", .05), dentro=.026, spesso=.011, smusso=.009)
    piatta("La Rosta", ALFA, -.620, -.525, z, 1.30, .240, pittura("crema", .06))
    for k, t in enumerate(("pizze · rustici", "panzerotti")):
        piatta(t, ALFA, .720, -.445 - .160 * k, z, None, .115, pittura("giallo", .03))


@insegna("sanfoca_goud_ice_gelateria")
def f():
    """Gelateria: il pinguino sul suo pezzo di ghiaccio, che ha già capito dove mettersi."""
    strada((3.2, 1.6))
    ne, bi = pittura("nero", .08, lucido=.5), pittura("bianco", .05, lucido=.4)
    ic = liscio((.58, .82, .92), .08, 1., .03)
    a = gi([(-1.43, -.260), (-1.20, -.150), (.30, -.190), (1.40, -.130), (1.43, -.300), (1.16, -.700), (.50, -.740), (-.30, -.690), (-1.00, -.740), (-1.34, -.560)])
    z = pannello(a, ic, .090, .010, smusso=.030)
    ritaglia([gi([(-1.5, -.1), (1.5, -.1), (1.5, -.260), (.8, -.245), (.1, -.290), (-.6, -.245), (-1.5, -.300)])], a, bi, z, .0014, -.016)
    x = -1.020
    for s in (-1, 1):
        pannello(spostata(ovale(.070, .250, 30), x + s * .270, .170, s * 22), ne, .034, .030, smusso=.014)
        pannello(spostata(ovale(.100, .046, 24), x + s * .110, -.160), pittura("arancio", .04), .050, .060, smusso=.014)
    pannello(gi(curva([(x - .270, .020), (x - .250, .360), (x - .180, .600), (x, .700), (x + .180, .600), (x + .250, .360), (x + .270, .020), (x + .150, -.150), (x - .150, -.150)])), ne, .060, .036, smusso=.026)
    pannello(gi(curva([(x - .190, .040), (x - .170, .300), (x, .380), (x + .170, .300), (x + .190, .040), (x, -.120)])), bi, .010, .094, smusso=.004)
    for s in (-1, 1):
        sagomato([ovale(.050, .060, 24)], .006, bi, .0945, .002, x + s * .066, .500)
        sagomato([poligono(16, .022)], .004, ne, .1005, .001, x + s * .060, .495)
    pannello(gi([(x - .060, .440), (x + .060, .440), (x, .350)]), pittura("arancio", .04), .030, .094, smusso=.008)
    sul_muro("Good Ice", LILITA, .330, .250, 1.80, .420, pittura("blu", .05))
    piatta("gelateria", LILITA, 0, -.440, z + .0005, 1.20, .190, pittura("blu", .03))
    piatta("gelati · spumoni", LILITA, .020, -.625, z + .0005, 1.14, .110, pittura("bordeaux", .02))


@insegna("sanfoca_da_romamo")
def f():
    """Ristorante: un pezzo di anfiteatro, tre file di archi e il lato rotto da una parte."""
    strada((3.2, 1.7))
    pi = vero("sandstone_cracks", 1., tinge=(.84, .72, .52), forza=.5, luce=1.3)
    pannello(gi([(-1.38, -.150), (1.38, -.150), (1.38, .260), (.96, .300), (.80, .500), (.44, .500), (.30, .740), (-1.38, .740)]), pittura((.10, .06, .035), .05, lucido=0), .006, .010, smusso=.001)
    def fila(y, n, x1, h):
        b = gi([(-1.40, y), (x1, y), (x1, y + h), (-1.40, y + h)])
        w = (x1 + 1.40) / n
        bu = [spostata(arcata(w * .56, h * .40, h * .26), -1.40 + w * (k + .5), y + h * .36) for k in range(n)]
        sagomato([b] + [q[::-1] for q in bu], .060, pi, .016, .006)
        pannello(rett(x1 + 1.44, .034, .008), pi, .080, .010, x=(x1 - 1.40) / 2, y=y + h, smusso=.008)
    fila(-.150, 11, 1.400, .290)
    fila(.155, 9, .890, .290)
    fila(.460, 7, .382, .270)
    z = pannello(rett(2.88, .560, .03), pittura("bordeaux", .15), .050, .020, y=-.480, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.008)
    piatta("Da Romolo", CINZEL, 0, -.405, z, 1.80, .230, pittura("crema", .06), peso=900)
    piatta("cucina salentina", CINZEL, 0, -.635, z, 1.20, .105, pittura("ocra", .02), peso=800)


@insegna("sanfoca_bar_zero")
def f():
    """Bar: il conto alla rovescia, tre, due, uno, e si accende lo zero: aperitivo."""
    strada((3.2, 1.55), alone=.12)
    ne = pittura("nero", .14, lucido=.3)
    z = pannello(rett(2.88, 1.34, .05), ne, .050, .010, smusso=.010)
    for k, t in enumerate("321"):
        x = -1.200 + .400 * k
        sagomato(sposta(anello(.170, .170, .014, 50), x, .290), .006, pittura("grigio", .05), z, .002)
        piatta(t, OSWALD, x, .290, z, None, .200, pittura("grigio", .05), peso=700)
    LUCI.append(sagomato([ovale(.380, .480, 80, .9), ovale(.235, .335, 80, .9)[::-1]], .050, acceso((1., .24, .04), 1.0), z, .012, .900, .060))
    piatta("Bar Zero", AUDIO, -.620, -.140, z, 1.50, .250, pittura("panna", .04))
    piatta("caffè · aperitivi", AUDIO, -.620, -.410, z, 1.30, .115, pittura("giallo", .02))


@insegna("sanfoca_lu_tunnu")
def f():
    """Ristorante: il tonno intero, con le pinne gialle, che prende tutta la porta."""
    strada((3.2, 1.35))
    bl, ar, gi_ = pittura("notte", .10, lucido=.6), liscio((.66, .74, .78), .14, 1., .04), pittura("giallo", .06, lucido=.4)
    pannello(gi(curva([(1.02, .050), (1.20, .360), (1.42, .600), (1.34, .240), (1.25, 0), (1.34, -.240), (1.42, -.600), (1.20, -.360), (1.02, -.050)])), bl, .040, .010, smusso=.012)
    pannello(gi([(-.08, .360), (.14, .640), (.28, .340)]), gi_, .030, .012, smusso=.008)
    pannello(gi([(.02, -.360), (.26, -.640), (.34, -.330)]), gi_, .030, .012, smusso=.008)
    for k in range(6):
        for s in (-1, 1):
            sagomato([gi([(.44 + .095 * k, s * (.300 - .036 * k)), (.53 + .095 * k, s * (.370 - .036 * k)), (.53 + .095 * k, s * (.26 - .036 * k))])], .020, gi_, .014, .004)
    a = gi(coricato([(-1.43, .010), (-1.28, .170), (-.86, .370), (-.30, .440), (.30, .360), (.80, .170), (1.08, .050)]))
    z = pannello(a, ar, .090, .014, smusso=.040)
    ritaglia([gi([(-1.6, .9), (1.6, .9), (1.6, .03), (.8, -.040), (-.1, -.150), (-.8, -.130), (-1.2, -.020), (-1.6, .02)])], a, bl, z - .0008, .0020, -.030)
    sagomato([poligono(26, .046)], .004, pittura("panna", 0), z + .001, .001, -1.140, .050)
    sagomato([poligono(20, .026)], .004, pittura("nero", 0), z + .005, .001, -1.145, .050)
    piatta("Lu Tunnu", PAYTONE, -.240, .100, z + .0012, 1.34, .270, pittura("panna", .05))
    piatta("cucina salentina", PAYTONE, -.240, -.250, z + .0004, .96, .100, pittura("carminio", .02))


@insegna("sanfoca_l_antico_molo")
def f():
    """Ristorante: il quadro dei nodi, quello che sta in ogni capitaneria."""
    strada((3.2, 1.6))
    le = vero("smoked_walnut_veneer", 1., tinge=(.40, .22, .10), forza=.6, luce=1.2, lucido=.4)
    z = pannello(rett(2.72, 1.28, .01), pittura("crema", .14, lucido=.1), .012, .010, smusso=.002)
    sagomato([rett(2.88, 1.44, .02), rett(2.68, 1.24, .01)[::-1]], .060, le, .010, .014)
    co = corda_()
    def nodo(p): tubo([(x, y, w) for x, y, w in p], .030, co)
    h0, h1 = z + .030, z + .078
    nodo([(-1.20, .360, h0), (-.98, .360, h1), (-.80, .480, h0), (-.66, .360, h1), (-.80, .240, h0), (-.94, .300, h0), (-.92, .440, h1), (-.62, .500, h0), (-.52, .420, h0)])
    nodo([(-.28, .300, h0), (-.02, .300, h0), (.14, .380, h1), (.02, .460, h0), (-.18, .440, h1), (-.28, .460, h0)])
    nodo([(.40, .460, h0), (.16, .440, h0), (.02, .380, h0 + .01), (.14, .300, h1), (.30, .320, h0), (.40, .300, h0)])
    nodo([(.60, .300, h0), (.78, .380, h0), (1.00, .470, h1), (1.16, .380, h0), (1.00, .290, h0), (.80, .420, h1), (.66, .480, h0)])
    for x, t in ((-.86, "savoia"), (.06, "piano"), (.90, "parlato")):
        piatta(t, CAVEAT, x, .160, z, None, .085, pittura("cacao", 0, lucido=0))
    piatta("L'Antico Molo", YESEVA, 0, -.130, z, 2.00, .260, pittura("notte", .04, lucido=0))
    piatta("cucina salentina", YESEVA, 0, -.420, z, 1.30, .125, pittura("bordeaux", .02, lucido=0))


costruisci_tutte()
