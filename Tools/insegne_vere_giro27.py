"""Le insegne di Castro, prima parte (ventisettesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("castro_366")
def f():
    """Rosticceria: il segnapunti a fogli che si voltano, fermo su un giorno in più."""
    strada((3.2, 1.1))
    for k, t in enumerate("366"):
        x = -1.160 + .560 * k
        pannello(rett(.520, .880, .03), pittura("nero", .14), .030, .010, x=x, y=-.030, smusso=.008)
        for j in range(3):
            z = pannello(rett(.470, .800 - .020 * j, .02), pittura("panna", .08, lucido=.2), .004, .041 + .0052 * j, x=x, y=-.030 + .010 * j, smusso=.001)
        piatta(t, OSWALD, x, -.030, z, None, .560, pittura("carminio" if k == 2 else "nero", .03), peso=700)
        scatola(.470, .008, .0016, pittura("nero", 0), x, -.030, z, 0)
        for s in (-1, 1):
            sagomato(sposta(anello(.040, .040, .010, 24), x + s * .130, .400), .016, metallo("acciaio"), z - .002, .004)
    z = pannello(rett(1.20, .880, .03), pittura("carminio", .16, lucido=.4), .034, .010, x=.840, y=-.030, smusso=.007)
    for k, t in enumerate(("pizze", "rustici", "panzerotti")):
        piatta(t, OSWALD, .840, .230 - .250 * k, z, None, .175, pittura("panna", .04), peso=700)


@insegna("castro_crosta")
def f():
    """Enoteca: lo spicchio di formaggio stagionato, con la crosta nera: il resto è vino."""
    strada((3.2, 1.35))
    a = [(-1.43, -.050), (1.16, -.560), (1.22, -.28), (1.24, 0), (1.22, .28), (1.16, .560), (-1.43, .050)]
    z = pannello(a, granuloso((.92, .76, .42), (.84, .64, .28), 9, .003, .6), .090, .010, smusso=.016)
    cr = granuloso((.10, .065, .045), (.17, .11, .07), 26, .004, .6)
    pannello([(1.15, -.575), (1.33, -.520), (1.41, -.26), (1.43, 0), (1.41, .26), (1.33, .520), (1.15, .575), (1.22, .28), (1.24, 0), (1.22, -.28)], cr, .100, .010, smusso=.022)
    r = random.Random(5)
    bu = pittura((.66, .46, .17), 0, lucido=0)
    for _ in range(46):
        x = r.uniform(-.9, 1.14)
        y = r.uniform(-1, 1) * .19 * (x + 1.43) * .9
        if abs(y) < .30 and x > -.52:
            continue
        sagomato([ovale(r.uniform(.008, .024), r.uniform(.006, .012), 12)], .0008, bu, z, .0001, x, y, r.uniform(0, 90))
    piatta("Crosta", ALFA, .360, .040, z + .001, 1.34, .330, pittura("bordeaux", .05))
    piatta("vini del Salento", ALFA, .440, -.240, z + .001, 1.08, .110, pittura("marrone", .02))


@insegna("castro_la_chianchetta")
def f():
    """Bar: le chianche del cortile, consumate dai piedi, e il nome scolpito in mezzo."""
    strada((3.2, 1.3))
    pi = [vero("sandstone_cracks", .9, gradi=90 * k, tinge=c, forza=.5, luce=1.3) for k, c in enumerate(((.82, .76, .62), (.76, .68, .52), (.86, .79, .64)))]
    r = random.Random(12)
    for j, (y, h) in enumerate(((.460, .260), (-.460, .260))):
        x, k = -1.43, j
        while x < 1.40:
            w = min(r.uniform(.34, .58), 1.43 - x)
            if 1.43 - x - w < .24:
                w = 1.43 - x
            pannello(raccorda([(x + w / 2, y - h / 2), (x + w - .014, y - h / 2), (x + w - .014, y + h / 2 - .010), (x + .014, y + h / 2), (x + .014, y - h / 2), (x + w / 2, y - h / 2)], .03), pi[k % 3], .050 + .004 * (k % 2), .010, smusso=.012)
            x, k = x + w, k + 1
    z = pannello(rett(2.84, .620, .035), pi[2], .066, .010, smusso=.014)
    piatta("La Chianchetta", CINZEL, 0, .060, z, 2.34, .250, pittura("cacao", .08, lucido=0), peso=900)
    piatta("caffè · aperitivi", CINZEL, 0, -.190, z, 1.20, .110, pittura("bordeaux", .05, lucido=0), peso=800)


@insegna("castro_caffedderie_martinucci")
def f():
    """Caffè: il sacco di juta aperto di lato, coi chicchi che rotolano sotto il nome."""
    strada((3.2, 1.1))
    ju = vero("rough_linen", .22, tinge=(.62, .46, .28), forza=.9, luce=1.2)
    a = curva([(-1.40, -.380), (-1.43, 0), (-1.38, .380), (-.60, .430), (.20, .420), (.66, .350), (.74, .380), (.80, 0), (.74, -.400), (.66, -.370), (.20, -.430), (-.60, -.440)])
    r = random.Random(31)
    ch = [liscio(c, .22, .8, .05) for c in ((.16, .065, .025), (.21, .09, .035), (.12, .05, .02))]
    for k in range(70):
        t = r.random()
        x = .78 + .62 * t
        y = -.400 + r.uniform(0, .62) * (1 - t) ** 1.1 + r.uniform(0, .05)
        q = r.uniform(.044, .056)
        g, zz = r.uniform(0, 180), .010 + .008 * (k % 5)
        pannello(spostata(ovale(q, q * .68, 20), x, y, g), ch[k % 3], .020, zz, smusso=.009)
        sagomato([spostata(rett(q * 1.5, .007), x, y, g)], .0010, pittura("nero", 0), zz + .0195, .0002)
    z = pannello(a, ju, .090, .010, smusso=.034)
    zt = pannello(rett(1.78, .600, .03), pittura("panna", .18, lucido=0), .004, z + .001, x=-.350, smusso=.001, filo=pittura("bordeaux", .05), dentro=.030, spesso=.010)
    piatta("Caffetterie", OLEO, -.350, .170, zt, None, .130, pittura("cacao", .03, lucido=0))
    piatta("Mardinucci", OLEO, -.350, -.020, zt, 1.50, .220, pittura("bordeaux", .04, lucido=0))
    piatta("caffè · cornetti · pasticciotti", OLEO, -.350, -.205, zt, 1.44, .090, pittura("cacao", .02, lucido=0))


@insegna("castro_praza_cafe")
def f():
    """Caffè: i portici della piazza, cinque archi bianchi e dentro è già sera."""
    strada((3.2, 1.45))
    mu = pittura("panna", .18, lucido=.1)
    w = rett(2.80, .640, .01)
    ar = [spostata(arcata(.400, .500, .200), -1.120 + .560 * k, -.030) for k in range(5)]
    pannello(rett(2.70, .600, .01), pittura("notte", .06), .010, .010, y=-.280, smusso=.002)
    sagomato([spostata(w, 0, -.280)] + [spostata(a, 0, -.280)[::-1] for a in ar], .060, mu, .020, .008)
    for k in range(5):
        x = -1.120 + .560 * k
        LUCI.append(sagomato([poligono(20, .034)], .006, acceso((1., .66, .24), 1.2), .024, .002, x, -.160))
        tubo([(x, -.130, .030), (x, -.050, .030)], .004, pittura("nero", 0))
    for k in range(6):
        pannello(rett(.120, .030, .004), mu, .074, .012, x=-1.400 + .560 * k, y=-.290, smusso=.006)
    z = pannello(rett(2.88, .560, .02), pittura("mattone", .14), .084, .010, y=.330, smusso=.009)
    pannello(rett(2.88, .050, .01), mu, .100, .010, y=.625, smusso=.008)
    pannello(rett(2.88, .050, .01), mu, .100, .010, y=.045, smusso=.008)
    piatta("Plaza Café", LIMELIGHT, 0, .400, z, 1.80, .250, pittura("panna", .05))
    piatta("caffè · cornetti · pasticciotti", LIMELIGHT, 0, .160, z, 1.70, .100, pittura("giallo", .02))


@insegna("castro_il_scoglio_del_sole")
def f():
    """Rosticceria: lo scoglio, e il sole che ci si è steso sopra a prendere sé stesso."""
    strada((3.2, 1.1))
    so = pittura("giallo", .08, lucido=.5)
    for k in range(13):
        g = 6 + 14 * k
        sagomato([spostata([(.300, -.034), (.430 if k % 2 else .380, 0), (.300, .034)], .560, .080, g)], .016, pittura("arancio", .06), .010, .003)
    pannello(spostata(poligono(50, .280), .560, .080), so, .030, .012, smusso=.010)
    for s in (-1, 1):
        sagomato([spostata(rett(.170, .090, .035), .560 + s * .105, .190)], .010, plastica("nero", .06, 1.), .042, .003)
    scatola(.060, .018, .010, plastica("nero", .06, 1.), .560, .215, .042, .002)
    a = [(-1.43, -.480), (1.43, -.480), (1.40, -.300), (1.22, -.160), (1.02, -.110), (.80, .070), (.30, .060), (.05, .110), (-.16, .260), (-.50, .300), (-.74, .410), (-1.02, .330), (-1.16, .130), (-1.34, -.040)]
    z = pannello(raccorda(a + a[:1], .03), vero("sandstone_cracks", 1.3, tinge=(.50, .40, .30), forza=.8, luce=1.2), .090, .014, smusso=.026)
    piatta("Lo Scoglio", LILITA, -.560, .100, z + .001, 1.06, .200, pittura("panna", .05))
    piatta("del Sole", LILITA, -.180, -.130, z + .001, .98, .200, pittura("giallo", .05))
    piatta("pizze · rustici · panzerotti", LILITA, 0, -.360, z + .001, 1.90, .110, pittura("panna", .03))


@insegna("castro_annetta")
def f():
    """Estetica: il portacipria aperto, da una parte lo specchietto e dall'altra il piumino."""
    strada((3.2, 1.5))
    oro_ = metallo("oro", .2, .1, .15)
    for s in (-1, 1):
        pannello(poligono(90, .690), oro_, .050, .010, x=s * .740, smusso=.016)
    pannello(rett(.100, .260, .02), oro_, .070, .010, smusso=.016)
    z = pannello(poligono(80, .610), pittura("rosa", .06, lucido=.3), .004, .061, x=-.740, smusso=.001)
    ritaglia([spostata(rett(.10, 1.6), -1.060, 0, -32), spostata(rett(.04, 1.6), -.930, 0, -32)], spostata(poligono(80, .610), -.740, 0), pittura("panna", 0), z, .0005)
    piatta("Annetta", PARISIENNE, -.740, .030, z + .001, 1.00, .330, pittura("bordeaux", .02), grasso=.006)
    zc = pannello(poligono(80, .610), granuloso((.86, .60, .48), (.80, .52, .40), 40, .002, .9), .004, .061, x=.740, smusso=.001)
    pi = pannello(curva([((.440 + .012 * (k % 2)) * math.cos(2 * math.pi * k / 40), (.440 + .012 * (k % 2)) * math.sin(2 * math.pi * k / 40)) for k in range(40)]), pittura("panna", .06, lucido=0), .050, zc, x=.740, smusso=.030)
    pannello(rett(.800, .150, .02), liscio(col("fucsia"), .2, .9, .03), .012, pi - .006, x=.740, y=.060, smusso=.005)
    piatta("bellezza", JOSEFINO, .740, .066, pi + .0062, None, .105, pittura("panna", 0), peso=700)
    piatta("benessere", JOSEFINO, .740, -.120, pi, None, .090, pittura("bordeaux", .02), peso=700)


@insegna("castro_mirino")
def f():
    """Bar: quello che si vede dal mirino, e in mezzo al bersaglio c'è l'oliva."""
    strada((3.2, 1.5))
    ner = plastica("nero", .25, .6)
    a = ovale(1.43, .700, 110)
    v = ovale(1.34, .610, 110)
    sagomato([a, v[::-1]], .090, ner, .010, .022)
    z = pannello(v, pittura("menta", .10, lucido=.6), .006, .012, smusso=.001)
    li = pittura("nero", 0)
    for q in (.20, .42):
        sagomato([ovale(q * 1.0 + .006, q + .006, 70), ovale(q - .006, q - .006, 70)[::-1]], .0010, li, z, .0001)
    for s in (-1, 1):
        scatola(.52, .012, .0010, li, s * .400, 0, z + .0011, 0)
        scatola(.012, .36, .0010, li, 0, s * .360, z + .0011, 0)
        for k in range(6):
            scatola(.008, .060, .0010, li, s * (.24 + .08 * k), 0, z + .0022, 0)
    zo = pannello(ovale(.130, .115, 40), liscio((.34, .42, .08), .12, 1., .04), .050, z + .004, smusso=.034)
    sagomato([poligono(20, .034)], .004, pittura("carminio", .02), zo - .002, .002, .020, .010)
    piatta("Mirino", AUDIO, -.620, .250, z + .004, 1.00, .210, pittura("bordeaux", .03))
    piatta("cocktail", AUDIO, .640, .240, z + .004, None, .120, pittura("bosco", .02))
    piatta("aperitivi", AUDIO, .640, -.240, z + .004, None, .120, pittura("bosco", .02))
    piatta("dist. 2 passi", PIXEL, -.620, -.240, z + .004, .74, .070, pittura("carminio", 0))


@insegna("castro_mardinucci_laboratory_castro")
def f():
    """Gelateria: tre beute da chimico, e dentro, invece dei veleni, fragola, limone e pistacchio."""
    strada((3.2, 1.1))
    for k, c in enumerate(("rosa", "limone", "menta")):
        x = -1.230 + .300 * k
        b = gi([(x - .045, .400), (x - .045, .180), (x - .140, -.380), (x - .120, -.440), (x + .120, -.440), (x + .140, -.380), (x + .045, .180), (x + .045, .400)])
        z = pannello(b, liscio((.80, .88, .90), .06, 1., 0), .034 + .002 * k, .010, smusso=.008)
        ritaglia([[(x - .3, -.6), (x + .3, -.6), (x + .3, .030), (x + .05, .060), (x - .08, .020), (x - .3, .050)]], b, liscio(col(c), .12, 1., .03), z, .0020, -.012)
        pannello(rett(.120, .034, .012), liscio((.80, .88, .90), .06, 1., 0), .040, .010, x=x, y=.410, smusso=.008)
        for j in range(3):
            sagomato([poligono(14, .012 + .004 * j)], .002, pittura("panna", 0), z + .002, .0005, x - .04 + .04 * j, -.28 + .09 * j)
    z = pannello(rett(2.06, .860, .05), pittura("bianco", .10, lucido=.5), .030, .010, x=.400, y=-.010, filo=pittura("petrolio", .04), dentro=.030, spesso=.012, smusso=.007)
    piatta("Mardinucci", PAYTONE, .400, .190, z, 1.72, .220, pittura("fucsia", .04))
    piatta("Laboratory Castro", PAYTONE, .400, -.060, z, 1.60, .140, pittura("petrolio", .03))
    piatta("gelati · spumoni", PAYTONE, .400, -.275, z, 1.10, .110, pittura("bordeaux", .02))


@insegna("castro_mc_puccie")
def f():
    """Rosticceria: la puccia col berretto scozzese, pompon compreso."""
    strada((3.2, 1.1))
    c = curva([(-1.02, .110), (-1.08, .260), (-.70, .420), (0, .470), (.70, .420), (1.08, .260), (1.02, .110), (0, .080)])[::-1]
    c = gi(c)
    z = pannello(c, pittura("carminio", .10, lucido=.1), .060, .010, smusso=.022)
    for k in range(11):
        x = -1.00 + .20 * k
        ritaglia([spostata(rett(.060, 1.), x, .3)], c, pittura("bosco", .06, lucido=.1), z, .0005, -.020)
        ritaglia([spostata(rett(.010, 1.), x + .10, .3)], c, pittura("giallo", .02, lucido=.1), z + .0010, .0004, -.020)
    for y, h, t in ((.180, .050, "bosco"), (.245, .010, "giallo"), (.310, .050, "bosco"), (.370, .010, "giallo")):
        ritaglia([spostata(rett(3, h), 0, y)], c, pittura(t, .04, lucido=.1), z + .0006, .0006, -.020)
    pannello(curva([(.085 * (1 + .1 * (k % 2)) * math.cos(2 * math.pi * k / 18), .085 * (1 + .1 * (k % 2)) * math.sin(2 * math.pi * k / 18)) for k in range(18)]), pittura("giallo", .06, lucido=0), .060, .030, y=.455, smusso=.024)
    z = pannello(gi(coricato([(-1.43, -.0), (-1.34, .220), (-1.00, .330), (0, .360), (1.00, .330), (1.34, .220), (1.43, 0)])), granuloso((.78, .50, .21), (.60, .33, .11), 5, .003, .7), .090, .012, y=-.170, smusso=.040)
    piatta("Mc Puccia", ALFA, 0, -.080, z + .001, 1.66, .260, pittura("carminio", .04))
    piatta("pizze · rustici · panzerotti", ALFA, 0, -.330, z + .001, 1.60, .096, pittura("cacao", .02))


@insegna("castro_scrive")
def f():
    """Pub: la macchina da scrivere, col foglio infilato e una frase sola."""
    strada((3.2, 1.1))
    fo = pannello(rett(1.90, .560, .004), pittura("panna", .08, lucido=0), .004, .014, y=.230, smusso=.0005)
    piatta("Scrive", "CourierPrime.ttf", 0, .320, fo, 1.20, .270, pittura("nero", .05, lucido=0), peso=700)
    piatta("birre · panini", "CourierPrime.ttf", 0, .120, fo, 1.00, .110, pittura("bordeaux", .02, lucido=0), peso=700)
    ner = plastica("nero", .2, .8)
    pannello(rett(2.50, .110, .05), ner, .080, .020, y=-.020, smusso=.030)
    for s in (-1, 1):
        pannello(rett(.090, .190, .03), metallo("cromo", .14, .1, .1), .100, .014, x=s * 1.290, y=-.020, smusso=.018)
    z = pannello(gi([(-1.20, -.085), (1.20, -.085), (1.36, -.520), (-1.36, -.520)]), pittura("petrolio", .14, lucido=.5), .060, .010, smusso=.016)
    for j, (t, x0) in enumerate((("QWERTYUIOP", -.990), ("ASDFGHJKL", -.900), ("ZXCVBNM", -.690))):
        for k, l in enumerate(t):
            x, y = x0 + (.220 if j == 0 else .225 if j == 1 else .230) * k, -.165 - .125 * j
            zz = pannello(poligono(26, .052), pittura("panna", .06, lucido=.5), .024, z, x=x, y=y, smusso=.006)
            piatta(l, OSWALD, x, y, zz, None, .054, pittura("nero", 0), peso=700)


@insegna("castro_del_molo")
def f():
    """Supermercato: le due bitte del porto, e la cima che ci passa intorno a otto."""
    strada((3.2, 1.4))
    fe = pittura("nero", .22, lucido=.4)
    cor = corda_()
    for s in (-1, 1):
        x = s * 1.180
        pannello(rett(.460, .080, .02), fe, .090, .010, x=x, y=-.560, smusso=.016)
        pannello(rett(.210, .760, .05), fe, .100, .010, x=x, y=-.180, smusso=.040)
        pannello(rett(.400, .150, .070), fe, .120, .010, x=x, y=.250, smusso=.044)
        for k in range(4):
            tubo([(x - .125, -.100 - .060 * k, .060), (x - .06, -.120 - .060 * k, .124), (x + .06, -.100 - .060 * k, .124), (x + .125, -.120 - .060 * k, .060)], .026, cor)
    tubo([(-1.06, .060, .060), (-.5, -.040 + .58, .036), (0, .600, .030), (.5, -.040 + .58, .036), (1.06, .060, .060)], .024, cor)
    z = pannello(rett(1.84, .820, .05), pittura("blu", .18, legno=True), .034, .012, y=-.060, filo=pittura("panna", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Del Molo", PAYTONE, 0, .060, z, 1.44, .280, pittura("panna", .06))
    piatta("alimentari · casa", PAYTONE, 0, -.260, z, 1.20, .120, pittura("giallo", .03))


@insegna("castro_portu_vecchio")
def f():
    """Ristorante: le due luci del porto, la rossa a sinistra e la verde a destra di chi rientra."""
    strada((3.2, 1.45), alone=.12)
    ott = metallo("ottone", .2, .15, .2)
    for s, c, v in ((-1, (1., .05, .02), "carminio"), (1, (.05, .9, .25), "bosco")):
        x = s * 1.220
        pannello(rett(.340, .080, .02), ott, .100, .010, x=x, y=-.420, smusso=.014)
        LUCI.append(pannello(rett(.270, .520, .05), acceso(c, .7), .070, .014, x=x, y=-.110, smusso=.026))
        for k in range(4):
            scatola(.300, .022, .092, ott, x, -.300 + .125 * k, .010, .006)
        for d in (-.145, .145):
            scatola(.022, .560, .088, ott, x + d, -.110, .010, .006)
        pannello(gi([(x - .190, .160), (x + .190, .160), (x + .080, .330), (x - .080, .330)]), ott, .100, .010, smusso=.018)
        sagomato(sposta(anello(.070, .070, .016, 30), x, .400), .018, ott, .030, .005)
    z = pannello(rett(1.94, .900, .03), vero("wood_table_worn", 1.1, tinge=(.24, .30, .34), forza=.8, luce=1.25), .044, .012, y=-.060, smusso=.012)
    piatta("Portu", SANCREEK, 0, .190, z, .94, .250, pittura("panna", .08))
    piatta("Vecchiu", SANCREEK, 0, -.090, z, 1.34, .250, pittura("panna", .08))
    piatta("cucina salentina", SANCREEK, 0, -.345, z, 1.30, .115, pittura("giallo", .03))


@insegna("castro_porto_fritto")
def f():
    """Rosticceria: il cestello della friggitrice, col manico, che scola sul nome."""
    strada((3.2, 1.5))
    acc = metallo("cromo", .2, .12, .2)
    r = random.Random(14)
    fr = [granuloso(c, d, 16, .004, .7) for c, d in (((.88, .60, .22), (.74, .42, .10)), ((.82, .50, .16), (.66, .34, .08)))]
    for k in range(34):
        x, y = -1.02 + 1.66 * ((k * .618) % 1), .400 + r.uniform(-.05, .13)
        if k % 3:
            sagomato([anello(.082, .070, .030, 24)[0], anello(.082, .070, .030, 24)[1]], .026, fr[k % 2], .014 + .007 * (k % 5), .009, x, y, r.uniform(0, 180))
        else:
            pannello(curva([(.070 * r.uniform(.8, 1.15) * math.cos(2 * math.pi * j / 9), .064 * r.uniform(.8, 1.15) * math.sin(2 * math.pi * j / 9)) for j in range(9)]), fr[k % 2], .040, .014 + .007 * (k % 5), x=x, y=y, smusso=.014)
    b = [(-1.20, .360), (.80, .360), (.68, -.240), (-1.08, -.240)]
    pannello(gi(b), pittura("ardesia", .05), .004, .050, smusso=.001)
    for k in range(25):
        t = k / 24
        tubo([(-1.20 + 2.0 * t, .360, .066), (-1.08 + 1.76 * t, -.240, .066)], .006, acc, morbido=False)
    for k in range(8):
        t = k / 7
        tubo([(-1.20 + .12 * t, .360 - .600 * t, .070), (.80 - .12 * t, .360 - .600 * t, .070)], .006, acc, morbido=False)
    tubo([(-1.20, .360, .070), (.80, .360, .070)], .016, acc, morbido=False)
    tubo([(.76, .300, .060), (1.00, .320, .060), (1.16, .330, .060)], .018, acc)
    pannello(rett(.340, .110, .04), plastica("nero", .2, .8), .060, .030, x=1.260, y=.334, smusso=.022)
    zt = pannello(rett(1.50, .340, .03), pittura("carminio", .12, lucido=.4), .010, .078, x=-.200, y=.050, smusso=.003)
    piatta("Porto Fritto", LILITA, -.200, .054, zt, 1.34, .220, pittura("panna", .05))
    z = pannello(rett(2.60, .300, .04), pittura("giallo", .12), .026, .010, y=-.490, smusso=.006)
    piatta("fritti · pesce · pittule", LILITA, 0, -.485, z, 1.90, .150, pittura("bordeaux", .04))


@insegna("castro_tee")
def f():
    """Parrucchiere: la pallina da golf sul suo tee. Nome strano, ma il taglio è da campione."""
    strada((3.2, 1.5))
    pr = pittura("verde", .12, lucido=.3)
    z = pannello(gi([(-1.43, -.680), (1.43, -.680), (1.43, -.300)] + [(1.43 - .143 * k, -.300 + .070 * math.sin(.33 * k)) for k in range(1, 21)]), pr, .040, .010, smusso=.010)
    pannello(gi(curva([(-1.10, .060), (-.90, .060), (-.960, -.020), (-.975, -.400), (-1.00, -.460), (-1.025, -.400), (-1.040, -.020)])), vero("oak_veneer_01", .4, tinge=(.84, .64, .38), luce=1.35), .034, .030, smusso=.012)
    zb = pannello(poligono(70, .290), liscio((.88, .88, .86), .22, .8, .04), .090, .014, x=-1.00, y=.340, smusso=.070)
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = .072 * i + (.036 if j % 2 else 0), .062 * j
            if x * x + y * y < .040:
                sagomato([poligono(14, .020)], .0008, pittura("grigio", 0), zb - .0002, .0001, -1.00 + x, .340 + y)
    tubo([(1.180, -.300, .030), (1.180, .640, .030)], .012, pittura("panna", 0), morbido=False)
    sagomato([[(1.180, .640), (.860, .530), (1.180, .420)]], .008, pittura("carminio", .05), .028, .002)
    sul_muro("TEE", BOWLBY, .100, .190, 1.24, .480, pittura("bordeaux", .05))
    piatta("taglio · piega", BOWLBY, .060, -.480, z, 1.30, .140, pittura("panna", .04))


@insegna("castro_le_stuzzicherie_del_molo")
def f():
    """Rosticceria: il tagliere lungo, col manico bucato e il filo dell'olio tutt'intorno."""
    strada((3.2, 1.35))
    le = vero("oak_veneer_01", 1.3, tinge=(.66, .44, .23), forza=.6, luce=1.3, lucido=.3)
    t = raccorda([(0, -.540), (.92, -.540), (.92, .300), (-1.42, .300), (-1.42, -.540), (0, -.540)], .11)
    m = spostata(rett(.66, .200, .10), 1.120, -.120)
    b = spostata(poligono(30, .048), 1.340, -.120)
    c = fusa(t, m, tondo=.030)
    sagomato([c, b[::-1]], .060, le, .010, .014)
    z = .0705
    g = largo_(t, -.050)
    sagomato([g, largo_(g, -.016)[::-1]], .0008, pittura("marrone", .0, lucido=0), z, .0001)
    piatta("Le Stuzzicherie", OLEO, -.250, .060, z, 1.92, .250, pittura("bordeaux", .05))
    piatta("del Molo", OLEO, -.250, -.160, z, None, .170, pittura("bordeaux", .05))
    piatta("pizze · rustici · panzerotti", OLEO, -.250, -.375, z, 1.66, .105, pittura("cacao", .02))
    for x, y, q, c_ in ((-1.16, .480, .080, "bosco"), (-.90, .470, .070, "carminio"), (-.62, .490, .085, "ocra"), (.10, .480, .076, "bosco"), (.38, .470, .070, "carminio"), (.66, .490, .085, "ocra")):
        pannello(poligono(30, q) if c_ != "ocra" else rett(q * 1.9, q * 1.7, .014), liscio(col(c_), .15, .9, .04), .060, .012, x=x, y=y - .070, smusso=.018)
        tubo([(x, y - .02, .050), (x + .02, y + .130, .056)], .006, vero("oak_veneer_01", .3, tinge=(.86, .68, .42), luce=1.3), morbido=False)


@insegna("castro_vista_naturale")
def f():
    """Ristorante: il binocolo, e in ogni lente un rotolino di sushi."""
    strada((3.2, 1.6))
    ner = plastica("nero", .3, .5)
    pannello(rett(.420, .360, .05), ner, .070, .010, y=.250, smusso=.026)
    for s in (-1, 1):
        x = s * .480
        pannello(poligono(70, .440), ner, .090, .010, x=x, y=.300, smusso=.026)
        sagomato(sposta(anello(.395, .395, .030, 70), x, .300), .010, metallo("cromo", .15, .1, .1), .094, .004)
        z = pannello(poligono(60, .360), liscio((.03, .05, .035), .4, .5, .05), .004, .098, x=x, y=.300, smusso=.001)
        z = pannello(poligono(60, .325), granuloso((.92, .91, .87), (.82, .81, .76), 30, .004, .6), .004, z, x=x, y=.300, smusso=.001)
        sagomato([ovale(.110, .080, 30)], .004, liscio(col("salmone" if s < 0 else "bordeaux"), .2, .8, 0), z, .001, x - .050, .330)
        sagomato([ovale(.080, .060, 30)], .004, liscio(col("verde"), .2, .8, 0), z + .0004, .001, x + .090, .290)
        sagomato([ovale(.070, .050, 30)], .004, liscio(col("giallo"), .2, .8, 0), z + .0008, .001, x - .010, .220)
    z = pannello(rett(2.86, .560, .03), pittura("carminio", .14, lucido=.4), .034, .012, y=-.490, smusso=.008)
    piatta("Vista Naturale", SHRIK, 0, -.420, z, 2.16, .250, pittura("panna", .05))
    piatta("sushi · cucina giapponese", SHRIK, 0, -.655, z, 1.60, .100, pittura("giallo", .02))


@insegna("castro_sotobento")
def f():
    """Caffè: la manica a vento dell'aeroporto, tesa: sottovento è qui sotto."""
    strada((3.2, 1.5))
    fe = metallo("ferro")
    tubo([(-1.360, -.700, .040), (-1.360, .560, .040)], .024, fe, morbido=False)
    sagomato([poligono(20, .044)], .050, fe, .020, .012, -1.360, .590)
    n = 7
    def h(x): return .400 - .150 * (x + 1.22) / 2.64
    def c(x): return .160 + .035 * math.sin(2.6 * (x + 1.22))
    for k in range(n):
        x0, x1 = -1.240 + 2.66 * k / n, -1.240 + 2.66 * (k + 1) / n
        xs = [x0 + (x1 - x0) * j / 8 for j in range(9)]
        a = [(x, c(x) - h(x)) for x in xs] + [(x, c(x) + h(x)) for x in xs[::-1]]
        z = pannello(gi(a), stoffa("arancio" if k % 2 == 0 else "panna"), .050, .016, smusso=.006)
    sagomato([ovale(.060, .420, 50), ovale(.036, .385, 50)[::-1]], .070, fe, .012, .008, -1.250, .160)
    zt = pannello(nastro(1.96, .400, .10), pittura("blu", .10, lucido=.3), .012, z, x=.100, y=.170, smusso=.003)
    piatta("Sottovento", LILITA, .100, .175, zt, 1.48, .230, pittura("panna", .05))
    sul_muro("caffè · cornetti · pasticciotti", LILITA, .120, -.500, 2.10, .140, pittura("bordeaux", .04))


@insegna("castro_l_aragosda")
def f():
    """Ristorante: la nassa di vimini, e dentro, se si guarda bene, c'è la cena."""
    strada((3.2, 1.35))
    vi = vero("oak_veneer_01", .5, tinge=(.62, .40, .19), forza=.6, luce=1.3)
    a = gi(coricato([(-1.42, .300), (-1.30, .470), (-.60, .560), (.50, .540), (1.16, .360), (1.42, .140)]))
    pannello(a, pittura("notte", .10), .010, .010, smusso=.002)
    prof = lambda x: .300 + (x + 1.42) * 1.4 if x < -1.30 else (.470 + .090 * min(1, (x + 1.30) / .7) if x < -.6 else (.560 - .020 * (x + .6) / 1.1 if x < .5 else (.540 - .270 * (x - .5) / .66 if x < 1.16 else .360 - .85 * (x - 1.16))))
    for k in range(-3, 4):
        tubo([(x, prof(x) * k / 3.05, .050) for x in [-1.40 + .14 * j for j in range(21)]], .012, vi)
    for k in range(13):
        x = -1.36 + .225 * k
        p = prof(x)
        tubo([(x, -p, .046), (x + .03, 0, .066), (x, p, .046)], .014, vi)
    z = pannello(rett(1.90, .600, .28), pittura("carminio", .12, lucido=.5), .026, .078, x=-.080, filo=pittura("panna", .05), dentro=.026, spesso=.011, smusso=.006)
    piatta("L'Aragosta", LOBSTER, -.080, .060, z, 1.48, .270, pittura("panna", .05))
    piatta("cucina salentina", LOBSTER, -.080, -.185, z, .94, .105, pittura("giallo", .02))


costruisci_tutte()
