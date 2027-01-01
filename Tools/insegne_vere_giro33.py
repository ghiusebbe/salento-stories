"""Le insegne di Torre San Giovanni, prima parte (trentatreesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("torresangiovanni_lu_pescadore")
def f():
    """Ristorante: la canna da pesca col mulinello, e all'amo ci ha abboccato qualcuno."""
    strada((3.2, 1.1))
    ne = plastica("nero", .25, .7)
    tubo([(-1.42, .300, .050), (-.40, .360, .050), (.60, .430, .046), (1.38, .400, .040)], .015, pittura("carminio", .05, lucido=.6))
    pannello(spostata(rett(.560, .070, .03), -1.140, .318, 3.4), vero("oak_veneer_01", .3, tinge=(.80, .58, .32)), .060, .030, smusso=.024)
    for x in (-.30, .30, .90):
        sagomato(sposta(anello(.030, .030, .008, 20), x, .325 + .06 * (x + .3)), .010, ne, .050, .002)
    pannello(poligono(40, .110), metallo("acciaio", .2, .1, .1), .070, .030, x=-.720, y=.250, smusso=.016)
    pannello(poligono(30, .050), ne, .020, .100, x=-.720, y=.250, smusso=.008)
    z = pannello(rett(2.20, .640, .05), pittura("petrolio", .15, legno=True), .034, .010, x=-.320, y=-.170, filo=pittura("crema", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Lu Pescatore", LOBSTER, -.320, -.080, z, 1.76, .250, pittura("crema", .05))
    piatta("cucina salentina", LOBSTER, -.320, -.345, z, 1.16, .110, pittura("giallo", .03))
    tubo([(1.38, .400, .040), (1.16, .20, .040), (1.14, .06, .040)], .005, pittura("panna", 0))
    pe = gi(curva([(-.26, 0), (-.14, .100), (.04, .100), (.18, .020), (.28, .100), (.26, 0), (.28, -.100), (.18, -.020), (.04, -.100), (-.14, -.100)]))
    pannello(spostata(pe, 1.140, -.190, -90), pittura("arancio", .06, lucido=.6), .044, .020, smusso=.018)
    sagomato([poligono(16, .018)], .004, pittura("nero", 0), .063, .001, 1.170, -.040)


@insegna("torresangiovanni_friggitoria_del_molo")
def f():
    """Ristorante: gli anelli di calamaro fritti, grandi come salvagenti."""
    strada((3.2, 1.1))
    fr = [granuloso(c, d, 12, .009, .85) for c, d in (((.90, .62, .24), (.68, .36, .10)), ((.94, .70, .32), (.74, .44, .14)))]
    for k in range(7):
        x = -1.140 + .380 * k
        q = .270 if k % 2 else .290
        tubo([(x + q * .76 * math.cos(2 * math.pi * j / 40) * (1 + .03 * math.sin(3 * j + k)), (.170 if k % 2 else .110) + q * .76 * math.sin(2 * math.pi * j / 40), .070 + .030 * (k % 2)) for j in range(40)], .062, fr[k % 2], chiuso=True)
    z = pannello(rett(2.86, .560, .05), pittura("carminio", .15, lucido=.3), .050, .100, y=-.220, filo=pittura("giallo", .05), dentro=.028, spesso=.012, smusso=.010)
    piatta("Friggitoria del Molo", LILITA, 0, -.150, z, 2.44, .220, pittura("panna", .05))
    piatta("cucina salentina", LILITA, 0, -.390, z, 1.10, .105, pittura("giallo", .03))


@insegna("torresangiovanni_branchia")
def f():
    """Parrucchiere: lo squalo con le branchie a posto e il ciuffo appena fatto."""
    strada((3.2, 1.45))
    bl, bi = pittura("ardesia", .08, lucido=.6), pittura("panna", .05, lucido=.5)
    pannello(gi([(1.10, .060), (1.30, .640), (1.43, .620), (1.33, .0), (1.41, -.360), (1.30, -.360), (1.10, -.060)]), bl, .034, .010, smusso=.010)
    pannello(gi(curva([(-.10, -.330), (.18, -.360), (.40, -.690), (.22, -.660), (.00, -.500)])), bl, .030, .012, smusso=.008)
    a = gi(curva([(-1.43, .040), (-1.10, .280), (-.60, .410), (.10, .380), (.80, .180), (1.22, .050), (1.22, -.050), (.80, -.160), (.10, -.370), (-.60, -.420), (-1.10, -.300), (-1.34, -.140)]))
    z = pannello(a, bi, .080, .014, smusso=.034)
    ritaglia([gi([(-1.6, .8), (1.6, .8), (1.6, .0), (.9, -.020), (.1, -.090), (-.7, -.110), (-1.2, -.070), (-1.6, -.03)])], a, bl, z - .0006, .0020, -.026)
    for k in range(4):
        tubo([(-.700 + .070 * k, .170, z + .004), (-.735 + .070 * k, .040, z + .004), (-.700 + .070 * k, -.080, z + .004)], .009, pittura("nero", 0))
    sagomato([poligono(24, .042)], .004, pittura("panna", 0), z + .001, .001, -1.030, .100)
    sagomato([poligono(18, .026)], .004, pittura("nero", 0, lucido=1.), z + .005, .001, -1.035, .100)
    sagomato([gi(riga(curva([(-1.25, -.150), (-1.08, -.190), (-.90, -.160)], False, 6), .016))], .003, pittura("nero", 0), z, .0005)
    ca = pittura("arancio", .04, lucido=.5)
    for k, (x, l, g) in enumerate(((-.78, .30, 62), (-.70, .36, 54), (-.60, .38, 46), (-.50, .36, 38), (-.42, .28, 32))):
        pannello(gi(spostata(curva([(0, -.050), (l * .6, -.040), (l, .060), (l * .5, .070), (0, .060)]), x, .370 + .01 * k, 180 - g)), ca, .036, .050 + .006 * k, smusso=.014)
    piatta("Branchia", PAYTONE, .140, .100, z + .0016, 1.06, .210, pittura("panna", .05))
    piatta("taglio · colore · piega", PAYTONE, .020, -.215, z + .0004, 1.10, .095, pittura("carminio", .02))


@insegna("torresangiovanni_jomio")
def f():
    """Bar: il capitello ionico, con le due volute. Lo Jonio sta proprio davanti."""
    strada((3.2, 1.6))
    pi = vero("sandstone_cracks", .9, tinge=(.88, .78, .60), forza=.4, luce=1.35)
    pannello(rett(2.60, .130, .02), pi, .120, .010, y=.690, smusso=.022)
    pannello(gi(curva([(-1.10, .600), (1.10, .600), (1.06, .250), (.60, .130), (0, .090), (-.60, .130), (-1.06, .250)])), pi, .080, .010, smusso=.022)
    for s in (-1, 1):
        pannello(poligono(70, .410), pi, .100, .012, x=s * 1.010, y=.220, smusso=.020)
        p = []
        for k in range(60):
            t = k / 59
            g = math.pi / 2 - t * 2 * math.pi * 2.3
            q = .360 * (1 - t) ** .85 + .030
            p.append((s * (1.010 + q * math.cos(g)), .220 + q * math.sin(g), .114))
        tubo(p, .020, pi)
        pannello(poligono(24, .046), pi, .030, .108, x=s * 1.010, y=.220, smusso=.014)
    for k in range(7):
        x = -.480 + .160 * k
        pannello(ovale(.060, .085, 26), pi, .026, .084, x=x, y=.500, smusso=.014)
    piatta("Jonio", CINZEL, 0, .270, .090, .98, .220, pittura("blu", .05), peso=900)
    z = pannello(gi([(-1.00, .060), (1.00, .060), (1.00, -.740), (-1.00, -.740)]), pi, .060, .008, smusso=.016)
    for k in range(9):
        scatola(.018, .300, .0016, pittura("marrone", 0, lucido=0), -.88 + .22 * k, -.580, z, 0)
    piatta("caffè · cornetti", CINZEL, 0, -.190, z, 1.50, .125, pittura("bordeaux", .03), peso=900)
    piatta("pasticciotti", CINZEL, 0, -.350, z, None, .105, pittura("bordeaux", .03), peso=900)


@insegna("torresangiovanni_il_patto")
def f():
    """Ristorante: il patto scritto e firmato, con la macchia di sugo che vale da sigillo."""
    strada((3.2, 1.55))
    car = granuloso((.90, .80, .58), (.84, .71, .46), 9, .002, .9)
    z = pannello(rotta(2.60, 1.24, .012, .05, 5), car, .014, .012, smusso=.002)
    ne = pittura("cacao", 0, lucido=0)
    piatta("Il Patto", BERK, 0, .330, z, None, .330, pittura("bordeaux", .04, lucido=0))
    piatta("chi si siede finisce il piatto", CAVEAT, 0, .030, z, 1.80, .150, ne)
    piatta("ciceri e tria · orecchiette", BERK, -.100, -.190, z, 1.76, .130, pittura("bosco", .02, lucido=0))
    scatola(.900, .008, .0010, ne, -.700, -.470, z, 0)
    piatta("firmato: la nonna", CAVEAT, -.700, -.390, z, .84, .110, pittura("blu", 0, lucido=0))
    r = random.Random(3)
    m = [(.170 * (1 + r.uniform(-.10, .14)) * math.cos(2 * math.pi * k / 16), .170 * (1 + r.uniform(-.10, .14)) * math.sin(2 * math.pi * k / 16)) for k in range(16)]
    zs = pannello(gi(curva([(1.00 + x, -.360 + y) for x, y in m])), liscio(col("carminio"), .2, .9, .03), .026, z, smusso=.012)
    tubo([(1.00 + .105 * math.cos(2 * math.pi * k / 30), -.360 + .105 * math.sin(2 * math.pi * k / 30), zs) for k in range(30)], .007, liscio(col("carminio"), .2, .9, .03), chiuso=True)
    figura_("wheat", 1.00, -.360, zs, .110, pittura("bordeaux", 0), d=.006)
    for x, y, q in ((1.24, -.240, .024), (1.20, -.500, .034), (.77, -.500, .020)):
        pannello(poligono(20, q), liscio(col("carminio"), .2, .9, .03), .010, z, x=x, y=y, smusso=.004)


@insegna("torresangiovanni_gigi_poi")
def f():
    """Abbigliamento: la camicia piegata, ancora col cartone sotto al colletto. Poi la stiriamo."""
    strada((3.2, 1.6))
    st, sc = stoffa("celeste"), stoffa("azzurro")
    pannello(rett(2.60, 1.30, .05), st, .060, .010, y=-.080, smusso=.022)
    q = rett(2.60, 1.30, .05)
    for x in [-1.15 + .23 * k for k in range(11)]:
        if abs(x) > .1:
            sagomato([gi([(x - .012, -.690), (x + .012, -.690), (x + .012, .530), (x - .012, .530)])], .0008, pittura("blu", 0, lucido=0), .070, .0001)
    pannello(rett(.170, 1.28, .01), st, .010, .070, y=-.080, smusso=.004)
    for s in (-1, 1):
        pannello(gi([(0, .440), (s * .070, .740), (s * .560, .760), (s * .660, .560), (s * .320, .270)]), st, .030, .078, smusso=.012)
    pannello(ovale(.300, .070, 40), pittura("blu", .05, lucido=0), .012, .072, y=.730, smusso=.004)
    for y in (.330, .190, -.640):
        pannello(poligono(24, .034), plastica("bianco", .1, .9), .012, .080, y=y, smusso=.005)
    z = pannello(rett(2.10, .600, .03), pittura("viola", .12, lucido=.3), .014, .084, y=-.220, filo=pittura("panna", .04), dentro=.028, spesso=.011, smusso=.004)
    piatta("Gigi Poi", OLEO, 0, -.140, z, 1.50, .280, pittura("panna", .05))
    piatta("moda donna · uomo", OLEO, 0, -.400, z, 1.20, .110, pittura("lilla", .02))


@insegna("torresangiovanni_sani_semsi")
def f():
    """Rosticceria: i cinque sensi, uno per tondo. Il gusto è quello più grosso."""
    strada((3.2, 1.55))
    pe, ne, bi = pittura("salmone", .05, lucido=.3), pittura("notte", 0), pittura("bianco", 0, lucido=.6)
    for k, (c, q) in enumerate((("celeste", .245), ("menta", .245), ("giallo", .330), ("rosa", .245), ("lilla", .245))):
        x = (-1.170, -.640, 0, .640, 1.170)[k]
        y = .330
        z = pannello(poligono(60, q), pittura(c, .08, lucido=.4), .036, .012, x=x, y=y, smusso=.010)
        if k == 0:
            sagomato([gi(curva([(x - .18, y), (x, y + .110), (x + .18, y), (x, y - .110)]))], .003, bi, z, .0005)
            sagomato([poligono(30, .074)], .003, pittura("marrone", 0, lucido=.8), z + .003, .0005, x, y)
            sagomato([poligono(20, .036)], .003, ne, z + .006, .0005, x, y)
        elif k == 1:
            pannello(gi(curva([(x - .05, y + .17), (x + .09, y + .13), (x + .11, y), (x + .03, y - .08), (x + .01, y - .17), (x - .07, y - .16), (x - .10, y + .02)])), pe, .018, z, smusso=.008)
            tubo([(x - .04, y + .09, z + .020), (x + .04, y + .08, z + .020), (x + .05, y + .0, z + .020), (x - .03, y - .03, z + .020)], .009, pittura("mattone", 0))
        elif k == 2:
            pannello(gi(curva([(x - .22, y + .05), (x - .09, y + .125), (x, y + .095), (x + .09, y + .125), (x + .22, y + .05), (x + .12, y - .05), (x, y - .07), (x - .12, y - .05)])), pittura("rosso", .03, lucido=.8), .020, z, smusso=.008)
            pannello(gi(curva([(x - .10, y + .02), (x + .10, y + .02), (x + .10, y - .13), (x, y - .205), (x - .10, y - .13)])), pittura("rosa", .03, lucido=.8), .020, z + .012, smusso=.009)
            tubo([(x, y + .0, z + .034), (x, y - .14, z + .034)], .006, pittura("carminio", 0))
        elif k == 3:
            pannello(gi(curva([(x - .02, y + .17), (x + .03, y + .17), (x + .05, y + .02), (x + .12, y - .07), (x + .09, y - .14), (x, y - .12), (x - .09, y - .14), (x - .12, y - .07), (x - .05, y + .02)])), pe, .024, z, smusso=.010)
            for s in (-1, 1):
                sagomato([ovale(.022, .012, 16)], .003, ne, z + .023, .0003, x + s * .050, y - .105)
        else:
            pannello(rett(.160, .150, .05), pe, .020, z, x=x, y=y - .070, smusso=.008)
            for j in range(4):
                pannello(rett(.036, (.15, .18, .17, .13)[j], .017), pe, .020, z + .001, x=x - .060 + .040 * j, y=y + .060 + (0, .015, .01, -.01)[j], smusso=.008)
            pannello(spostata(rett(.040, .120, .018), 0, 0, -40), pe, .020, z + .001, x=x + .100, y=y - .030, smusso=.008)
    z = pannello(rett(2.86, .680, .05), pittura("bordeaux", .14, lucido=.3), .040, .010, y=-.380, filo=pittura("ocra", .05), dentro=.028, spesso=.012, smusso=.009)
    piatta("Sani Sensi", SANSITA, 0, -.290, z, 1.86, .270, pittura("crema", .05))
    piatta("pizze · rustici · panzerotti", SANSITA, 0, -.570, z, 1.76, .120, pittura("giallo", .03))


@insegna("torresangiovanni_sassi_design")
def f():
    """Regali: cinque sassi di mare in equilibrio, che è già design."""
    strada((3.2, 1.7))
    x = -1.000
    y = -.740
    r = random.Random(8)
    for k, (w, h, c) in enumerate(((.440, .330, ((.50, .49, .47), (.38, .37, .36))), (.350, .290, ((.82, .78, .70), (.70, .65, .56))), (.290, .250, ((.40, .44, .47), (.30, .33, .36))), (.210, .210, ((.74, .56, .44), (.62, .44, .33))), (.130, .170, ((.88, .86, .82), (.76, .74, .70))))):
        dx = (0, .030, -.020, .016, 0)[k]
        pannello(ovale(w, h / 2, 60, .86), granuloso(c[0], c[1], 26, .002, .5), .090, .012 + .002 * k, x=x + dx, y=y + h / 2, smusso=.044)
        y += h - .008
    z = pannello(rett(1.86, .900, .03), pittura("bosco", .15, lucido=.3), .034, .010, x=.500, y=-.080, filo=pittura("crema", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Sassi", YESEVA, .500, .160, z, None, .230, pittura("crema", .05))
    piatta("& Design", YESEVA, .500, -.120, z, None, .220, pittura("crema", .05))
    piatta("idee regalo", YESEVA, .500, -.375, z, .90, .115, pittura("ocra", .03))


@insegna("torresangiovanni_la_putea_dei_sapori")
def f():
    """Ristorante: il mortaio di pietra col suo pestello e il basilico che spunta."""
    strada((3.2, 1.7))
    pi = vero("sandstone_cracks", .8, tinge=(.86, .78, .64), forza=.4, luce=1.35)
    tubo([(.30, .30, .050), (.72, .740, .060)], .050, vero("oak_veneer_01", .4, tinge=(.80, .58, .32)), morbido=False)
    pannello(ovale(.092, .070, 30), vero("oak_veneer_01", .4, tinge=(.80, .58, .32)), .100, .020, x=.735, y=.740, smusso=.040)
    fo = [pittura(c, .06, lucido=.4) for c in ("verde", "bosco")]
    for k, (x, y, g, l) in enumerate(((-.70, .44, 130, .20), (-.52, .52, 104, .22), (-.34, .50, 76, .22), (-.16, .46, 60, .20), (-.86, .40, 150, .17), (-.43, .42, 90, .18), (.02, .42, 46, .16))):
        b = gi(curva([(-l, 0), (-l * .4, l * .42), (l * .4, l * .34), (l, 0), (l * .4, -l * .34), (-l * .4, -l * .42)]))
        pannello(spostata(b, x, y, g), fo[k % 2], .016, .026 + .006 * k, smusso=.007)
    z = pannello(gi(raccorda([(0, -.620), (.84, -.620), (1.16, .270), (-1.16, .270), (-.84, -.620), (0, -.620)], .08)), pi, .110, .012, smusso=.040)
    pannello(rett(2.52, .160, .06), pi, .130, .010, y=.290, smusso=.036)
    for s in (-1, 1):
        pannello(rett(.240, .190, .06), pi, .100, .010, x=s * 1.220, y=.170, smusso=.036)
    pannello(rett(1.50, .120, .03), pi, .120, .010, y=-.690, smusso=.030)
    piatta("La Putea", LOBSTER, 0, .060, z + .001, 1.16, .240, pittura("bosco", .05))
    piatta("dei Sapori", LOBSTER, 0, -.190, z + .001, 1.16, .220, pittura("bosco", .05))
    piatta("cucina salentina", LOBSTER, 0, -.425, z + .001, 1.10, .115, pittura("carminio", .03))


@insegna("torresangiovanni_terlazza_cafe")
def f():
    """Caffè: la sdraio della terrazza, aperta, e il nome sulla tela a righe."""
    strada((3.2, 1.5))
    le = vero("oak_veneer_01", .8, tinge=(.82, .60, .34), luce=1.3)
    for s in (-1, 1):
        pannello(rett(2.86, .080, .02), le, .060, .010, y=s * .590, smusso=.014)
    for x in (-1.360, 1.360):
        pannello(rett(.090, 1.300, .03), le, .050, .024, x=x, smusso=.018)
    q = gi(curva([(-1.30, -.500), (0, -.470), (1.30, -.500), (1.285, 0), (1.30, .500), (0, .470), (-1.30, .500), (-1.285, 0)]))
    z = pannello(q, stoffa("panna"), .020, .060, smusso=.006)
    for k in range(6):
        ritaglia([spostata(rett(3, .085), 0, -.425 + .170 * k)], q, stoffa("carminio"), z - .0005, .0016)
    zp = pannello(rett(1.90, .560, .28), pittura("crema", .10), .010, z + .0016, filo=pittura("bordeaux", .04), dentro=.028, spesso=.011, smusso=.003)
    piatta("Terrazza Cafè", LOBSTER, 0, .070, zp, 1.44, .220, pittura("bordeaux", .05))
    piatta("caffè · cornetti · pasticciotti", LOBSTER, 0, -.160, zp, 1.30, .095, pittura("petrolio", .02))


@insegna("torresangiovanni_antichi_vapori")
def f():
    """Ristorante: il vapore di una volta, quello con due fumaioli. Oggi il vapore è della pentola."""
    strada((3.2, 1.75))
    fu = [pittura(c, .06, lucido=.1) for c in ("panna", "tortora")]
    for k, (x, y, q) in enumerate(((-.300, .600, .110), (-.480, .680, .140), (-.700, .720, .120), (.420, .600, .110), (.240, .690, .140), (.020, .730, .120))):
        pannello(poligono(40, q), fu[k % 2], .030, .010 + .006 * (k % 3), x=x, y=y, smusso=.014)
    ro = pittura("rosso", .08, lucido=.5)
    for x in (-.180, .540):
        pannello(gi([(x - .110, .100), (x + .110, .100), (x + .080, .520), (x - .140, .520)]), ro, .060, .030, smusso=.018)
        pannello(gi([(x - .134, .430), (x + .092, .430), (x + .080, .530), (x - .142, .530)]), pittura("nero", .05), .068, .028, smusso=.018)
    pannello(rett(1.90, .200, .02), pittura("panna", .08), .060, .034, x=.120, y=.090, smusso=.012)
    for k in range(9):
        sagomato([poligono(24, .040)], .004, pittura("notte", 0, lucido=.8), .093, .001, -.680 + .200 * k, .095)
    tubo([(-1.10, -.02, .030), (-1.06, .480, .030)], .014, pittura("cacao", 0), morbido=False)
    pannello(gi([(-1.060, .480), (-1.065, .300), (-1.34, .400)]), pittura("carminio", .04), .012, .030, smusso=.003)
    a = gi([(-1.43, .060), (1.43, .060), (1.16, -.620), (-1.10, -.620), (-1.28, -.300)])
    z = pannello(a, pittura("notte", .12, lucido=.4), .090, .012, smusso=.020)
    ritaglia([gi([(-2, -.9), (2, -.9), (2, -.500), (-2, -.500)])], a, ro, z, .0012, -.018)
    sagomato([gi([(-1.20, -.560)] + [(1.20, -.560), (1.43, -.640), (1.43, -.780), (-1.43, -.780), (-1.43, -.640)])], .040, liscio(col("petrolio"), .05, 1., 0), .076, .010)
    piatta("Antichi Vapori", YESEVA, 0, -.140, z, 2.16, .250, pittura("crema", .05))
    piatta("cucina salentina", YESEVA, 0, -.400, z, 1.20, .110, pittura("giallo", .03))


@insegna("torresangiovanni_l_arte_di_giove")
def f():
    """Regali: i fulmini di Giove, d'oro, e una nuvola da cui lanciarli."""
    strada((3.2, 1.6))
    a = fusa(*[spostata(poligono(50, q), x, y) for x, y, q in ((-1.00, .060, .360), (-.56, .340, .360), (.10, .380, .400), (.70, .260, .380), (1.07, .040, .350), (.30, .0, .420), (-.40, .0, .420))], tondo=.04)
    oro_ = metallo("oro", .15, .1, .1)
    f_ = [(-.020, .300), (.120, .300), (.050, .060), (.150, .060), (-.090, -.360), (-.030, -.060), (-.130, -.060)]
    for x, y, g, q in ((-.840, -.340, -8, 1.), (0, -.400, 0, 1.), (.840, -.340, 8, 1.)):
        pannello(gi(spostata([(u * q, v * q) for u, v in f_], x, y, g)), oro_, .040, .012, smusso=.012)
    z = pannello(a, pittura("blu", .10, lucido=.4), .060, .050, smusso=.022)
    piatta("L'Arte di Giove", CINZEL, 0, .190, z, 2.00, .210, pittura("crema", .05), peso=900)
    piatta("idee regalo", CINZEL, 0, -.090, z, 1.06, .115, pittura("giallo", .03), peso=900)


@insegna("torresangiovanni_baxder")
def f():
    """Ristorante: i guantoni da pugile appesi al chiodo: qui si combatte solo col secondo."""
    strada((3.2, 1.6))
    ro = pittura("rosso", .07, lucido=.8)
    for s in (-1, 1):
        x = s * 1.030
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        tubo([(x - s * .02, .500, .040), (x - s * .20, .700, .030), (s * .30, .740, .020), (0, .770, .020)], .012, pittura("panna", 0))
        pannello(m([(-.190, .300), (.190, .300), (.210, .560), (-.210, .560)]), pittura("panna", .06, lucido=.4), .090, .014, smusso=.030)
        z = pannello(m(curva([(-.210, .340), (-.290, .080), (-.330, -.220), (-.200, -.460), (.080, -.500), (.300, -.380), (.360, -.100), (.290, .160), (.210, .340), (0, .370)])), ro, .110, .012, smusso=.050)
        pannello(m(curva([(-.230, .180), (-.390, .060), (-.400, -.160), (-.290, -.240), (-.190, -.120), (-.170, .060)])), ro, .060, .080, smusso=.030)
    pannello(poligono(24, .030), metallo("acciaio", .2), .040, .010, y=.760, smusso=.012)
    sul_muro("Baxder", BOWLBY, 0, .200, 1.22, .300, pittura("notte", .05))
    sul_muro("cucina", LILITA, 0, -.110, None, .150, pittura("bordeaux", .04))
    sul_muro("salentina", LILITA, 0, -.310, None, .165, pittura("bordeaux", .04))


@insegna("torresangiovanni_azzulla")
def f():
    """Ristorante: le pinne azzurre, una per parola. Si mangia dopo il bagno."""
    strada((3.2, 1.45))
    az, bl = plastica("azzurro", .2, .7), plastica("blu", .2, .7)
    for s in (-1, 1):
        y0 = s * .345
        m = lambda p: gi([(u, y0 + v) for u, v in p])
        pannello(m([(-.56, -.170), (1.36, -.310), (1.43, -.250), (1.34, -.120), (1.40, 0), (1.34, .120), (1.43, .250), (1.36, .310), (-.56, .170)]), az, .040, .014, smusso=.014)
        for v, w in ((-.150, .235), (.150, .235)):
            pannello(m([(-.60, v - .016), (1.30, (w if v > 0 else -w) - .012), (1.30, (w if v > 0 else -w) + .012), (-.60, v + .016)]), bl, .020, .050, smusso=.008)
        pannello(m(curva([(-1.16, -.150), (-.80, -.190), (-.40, -.170), (-.28, 0), (-.40, .170), (-.80, .190), (-1.16, .150), (-1.05, 0)])), bl, .080, .020, smusso=.030)
        tubo([(-1.12, y0 - .140, .050), (-1.36, y0 - .090, .050), (-1.40, y0, .050), (-1.36, y0 + .090, .050), (-1.12, y0 + .140, .050)], .028, bl)
    piatta("Azzurra", LOBSTER, .480, .360, .054, None, .250, pittura("panna", .05))
    piatta("cucina salentina", LOBSTER, .480, -.345, .054, 1.36, .145, pittura("panna", .04))


@insegna("torresangiovanni_l_applodo")
def f():
    """Ristorante: la zattera di tronchi, che dopo tanto mare ha trovato dove fermarsi."""
    strada((3.2, 1.75))
    r = random.Random(17)
    co = corda_()
    tubo([(0, -.20, .030), (0, .830, .030)], .024, vero("wood_table_worn", 1., tinge=(.42, .26, .14)), morbido=False)
    tubo([(-.62, .700, .050), (.62, .700, .050)], .016, vero("wood_table_worn", 1., tinge=(.42, .26, .14)), morbido=False)
    v = gi([(-.58, .690), (.58, .690), (.74, .0), (.40, -.050), (0, -.060), (-.40, -.050), (-.74, .0)])
    z = pannello(v, stoffa("panna"), .020, .040, smusso=.006)
    pannello(spostata(rett(.190, .180, .01), .430, .530, 12), stoffa("carminio"), .005, z, smusso=.001)
    piatta("L'Approdo", LOBSTER, -.020, .270, z + .0005, 1.10, .240, pittura("notte", .05, lucido=0))
    for j in range(4):
        y = -.210 - .150 * j
        le = vero("wood_table_worn", 1., tinge=((.56, .38, .22), (.48, .31, .17))[j % 2], forza=.7, luce=1.3)
        l = r.uniform(1.30, 1.42)
        tornio_x([(-l, 0), (-l, .066), (-l + .02, .074), (l - .02, .072), (l, .064), (l, 0)], le, 0, y, .060, .8)
    for x in (-1.06, 1.06):
        for d in (-.030, .030):
            tubo([(x + d, -.120, .060), (x + d, -.180, .128), (x + d, -.700, .128), (x + d, -.750, .060)], .014, co, morbido=False)
    zp = pannello(rett(1.74, .300, .03), pittura("petrolio", .12, legno=True), .020, .120, y=-.440, smusso=.005)
    piatta("cucina salentina", LOBSTER, 0, -.440, zp, 1.50, .170, pittura("crema", .05))


@insegna("torresangiovanni_i_salendelli")
def f():
    """Enoteca: la banda dei tappi di sughero: uno per ogni bottiglia finita."""
    strada((3.2, 1.1))
    su = granuloso((.82, .62, .40), (.58, .38, .20), 30, .004, .9)
    r = random.Random(2)
    for k in range(8):
        x = -1.225 + .350 * k
        h = (.46, .52, .44, .50, .54, .45, .51, .47)[k]
        z = pannello(rett(.240, h, .030), su, .090, .014, x=x, y=-.060 + h / 2, smusso=.036, gradi=0)
        ritaglia([spostata(rett(1, .090), x, -.060 + h - .030)], spostata(rett(.240, h, .030), x, -.060 + h / 2), pittura("bordeaux", .05, lucido=.1), z, .0010, -.034)
        y = -.060 + h - .170
        for s in (-1, 1):
            sagomato([poligono(16, .016)], .003, pittura("nero", 0), z, .0004, x + s * .045, y)
        b = ((-.030, -.060), (0, -.085), (.030, -.060)) if k % 3 else ((-.020, -.070), (0, -.072), (.020, -.070))
        sagomato([gi(riga(curva([(x + u, y + v) for u, v in b], False, 6), .012))], .003, pittura("nero", 0), z, .0003)
    z = pannello(rett(2.86, .500, .05), pittura("bordeaux", .14, legno=True), .070, .040, y=-.250, filo=pittura("ocra", .05), dentro=.026, spesso=.011, smusso=.010)
    piatta("I Salentelli", SANSITA, 0, -.180, z, 1.66, .220, pittura("crema", .05))
    piatta("vini del Salento", SANSITA, 0, -.400, z, 1.06, .095, pittura("giallo", .03))


@insegna("torresangiovanni_subliminale")
def f():
    """Parrucchiere: la spirale che ipnotizza. Uno entra per una spuntatina ed esce biondo."""
    strada((3.2, 1.7))
    x0 = -.680
    z = pannello(poligono(100, .760), pittura("panna", .06, lucido=.5), .050, .010, x=x0, smusso=.014)
    p, q = [], []
    n = 150
    for k in range(n + 1):
        t = k / n
        g = 2 * math.pi * 3.5 * t
        r_ = .715 * t
        d = .058 * min(1, t * 5) * (1 if t < .97 else (1 - t) / .03)
        p.append((x0 + (r_ + d * .5) * math.cos(g), (r_ + d * .5) * math.sin(g)))
        q.append((x0 + max(0, r_ - d * .9) * math.cos(g), max(0, r_ - d * .9) * math.sin(g)))
    sagomato([gi(p[3:] + q[3:][::-1])], .0016, pittura("nero", .04, lucido=.5), z, .0003)
    zp = pannello(rett(1.86, .620, .05), pittura("carminio", .12, lucido=.4), .030, .070, x=.480, filo=pittura("panna", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Subliminale", LILITA, .480, .070, zp, 1.60, .230, pittura("panna", .05))
    piatta("taglio · piega", LILITA, .480, -.175, zp, 1.00, .125, pittura("giallo", .03))


@insegna("torresangiovanni_del_porticello")
def f():
    """Ristorante: tre barche ormeggiate viste di prua, con gli occhi dipinti che guardano chi entra."""
    strada((3.2, 1.65))
    for k, (x, c, d) in enumerate(((-.960, "petrolio", "giallo"), (.960, "carminio", "panna"), (0, "azzurro", "bianco"))):
        zt = .012 if k < 2 else .040
        b = gi(curva([(x - .520, .480), (x - .430, .100), (x - .200, -.180), (x, -.260), (x + .200, -.180), (x + .430, .100), (x + .520, .480), (x, .400)]))
        z = pannello(b, pittura(c, .14, legno=True), .060, zt, smusso=.018)
        ritaglia([gi(curva([(x - .6, .62), (x - .5, .400), (x, .300), (x + .5, .400), (x + .6, .62)]))], b, pittura(d, .10), z, .0012, -.016)
        pannello(rett(.060, .860, .024), pittura(d, .10), .040, z - .020, x=x, y=.160, smusso=.016)
        for s in (-1, 1):
            sagomato([spostata(ovale(.085, .050, 26), x + s * .190, .150, s * 12)], .003, pittura("bianco", 0, lucido=.5), z, .0005)
            sagomato([poligono(18, .032)], .003, pittura("nero", 0, lucido=.8), z + .003, .0005, x + s * .180, .146)
    sagomato([gi([(-1.43, -.20 - .20)] + [(-1.43 + .0715 * k, -.160 + .026 * math.sin(1.25 * k)) for k in range(41)] + [(1.43, -.40)])], .030, liscio(col("petrolio"), .05, 1., 0), .104, .006)
    z = pannello(rett(2.86, .480, .04), pittura("crema", .14, legno=True), .060, .110, y=-.480, filo=pittura("blu", .05), dentro=.026, spesso=.011, smusso=.010)
    piatta("Del Porticello", LOBSTER, -.420, -.475, z, 1.60, .240, pittura("blu", .05))
    piatta("pesce fresco", LOBSTER, .900, -.480, z, .72, .130, pittura("carminio", .03))


@insegna("torresangiovanni_scogrio_di_pirro")
def f():
    """Ristorante: l'elefante di Pirro, che arrivò allo scoglio e non volle più scendere."""
    strada((3.2, 1.65))
    pi = vero("sandstone_cracks", 1., tinge=(.74, .64, .50), forza=.5, luce=1.3)
    figura_("elephant", -.760, .340, .014, .860, pittura("ardesia", .06, lucido=.4), d=.050)
    a = gi(raccorda([(0, -.760), (1.43, -.760), (1.40, -.420), (1.16, -.200), (.60, -.150), (.20, -.060), (-.30, -.090), (-1.20, -.060), (-1.34, -.280), (-1.43, -.560), (-1.40, -.760), (0, -.760)], .05))
    z = pannello(a, pi, .100, .012, smusso=.030)
    sul_muro("Pirro", CINZEL, .700, .300, 1.20, .360, pittura("bordeaux", .05), peso=900)
    piatta("Scoglio di Pirro", CINZEL, 0, -.370, z, 2.20, .210, pittura("bordeaux", .05), peso=900)
    piatta("cucina salentina", CINZEL, 0, -.620, z, 1.40, .115, pittura("notte", .03), peso=900)


@insegna("torresangiovanni_quintessenza")
def f():
    """Ristorante: il dado che fa sempre cinque, e i puntini sono orecchiette."""
    strada((3.2, 1.45))
    x0 = -.860
    z = pannello(rett(1.14, 1.14, .16), liscio(col("carminio"), .16, .9, .03), .100, .010, x=x0, smusso=.044)
    pa = granuloso((.94, .84, .60), (.86, .72, .44), 14, .002, .6)
    for u, v in ((-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)):
        x, y = x0 + u * .300, v * .300
        pannello(ovale(.145, .130, 36), pa, .034, z - .002, x=x, y=y, smusso=.018)
        sagomato([ovale(.088, .076, 30)], .0020, granuloso((.80, .66, .38), (.72, .56, .30), 14, .002, .6), z + .0315, .0005, x + .012, y - .006)
    zp = pannello(rett(1.86, .760, .05), pittura("petrolio", .15, lucido=.4), .034, .010, x=.500, filo=pittura("crema", .05), dentro=.034, spesso=.012, smusso=.008)
    piatta("Quintessenza", BERK, .580, .100, zp, 1.50, .230, pittura("crema", .05))
    piatta("ciceri e tria · orecchiette", BERK, .580, -.190, zp, 1.42, .115, pittura("giallo", .03))


@insegna("torresangiovanni_da_gigino")
def f():
    """Pizzeria: il metro da falegname, aperto, e sopra la pizza che si paga a centimetri."""
    strada((3.2, 1.4))
    gi_ = pittura("giallo", .10, lucido=.3)
    cr = granuloso((.84, .58, .28), (.62, .35, .12), 7, .006, .8)
    pannello(rett(2.80, .500, .14), cr, .070, .012, y=.320, smusso=.034)
    zs = pannello(rett(2.64, .350, .09), granuloso((.72, .13, .05), (.60, .09, .03), 14, .003, .4), .008, .078, y=.320, smusso=.003)
    r = random.Random(9)
    for k in range(13):
        x = -1.200 + .200 * k
        m = [(.066 * r.uniform(.8, 1.2) * math.cos(2 * math.pi * j / 9), .060 * r.uniform(.8, 1.2) * math.sin(2 * math.pi * j / 9)) for j in range(9)]
        pannello(gi(curva([(x + u, .320 + (.070 if k % 2 else -.070) + v) for u, v in m])), liscio((.94, .91, .84), .3, .6, 0), .010, zs - .001, smusso=.004)
        if k % 2 == 0:
            pannello(spostata(ovale(.055, .026, 20), x + .03, .400, 30 * k), pittura("verde", .05), .008, zs - .001, smusso=.003)
    z = pannello(rett(2.86, .640, .02), gi_, .030, .010, y=-.330, smusso=.006)
    ne = pittura("nero", 0, lucido=.1)
    for k in range(57):
        l = .100 if k % 5 == 0 else .050
        scatola(.006, l, .0010, ne, -1.400 + .050 * k, -.014 - l / 2, z, 0)
    for k in range(1, 6):
        piatta(str(k * 10), OSWALD, -1.400 + .500 * k, -.158, z, None, .058, ne, peso=700)
    piatta("Da Gigino", LILITA, 0, -.340, z, 1.60, .220, pittura("carminio", .05))
    piatta("pizza al metro · asporto", LILITA, 0, -.555, z, 1.56, .115, pittura("notte", .03))


@insegna("torresangiovanni_essenziale")
def f():
    """Liquorificio: l'alambicco di rame, e in fondo al collo una goccia sola. L'essenziale."""
    strada((3.2, 1.55))
    ra = metallo("rame", .25, .2, .2)
    x = -.980
    pannello(gi(curva([(x - .400, -.420), (x - .420, -.120), (x - .240, .120), (x, .170), (x + .240, .120), (x + .420, -.120), (x + .400, -.420), (x, -.470)])), ra, .110, .012, smusso=.046)
    pannello(gi([(x - .150, .120), (x + .150, .120), (x + .100, .420), (x - .100, .420)]), ra, .080, .020, smusso=.028)
    pannello(poligono(40, .150), ra, .100, .014, x=x, y=.470, smusso=.046)
    tubo([(x + .06, .540, .060), (x + .40, .640, .060), (x + .90, .560, .060), (x + 1.60, .420, .050), (x + 2.16, .310, .050), (x + 2.26, .20, .050)], .044, ra)
    LUCI.append(sagomato([gi([(x - .300, -.640), (x - .220, -.480), (x - .130, -.560), (x - .03, -.455), (x + .07, -.560), (x + .19, -.470), (x + .300, -.640)])], .030, acceso((1., .42, .08), .9), .030, .006))
    pannello(rett(.880, .090, .02), pittura("nero", .1), .100, .012, x=x, y=-.690, smusso=.018)
    pannello(spostata(goccia(0, 0, .190, .110, 90), 1.285, -.130), liscio((.46, .26, .03), .05, 1., 0), .040, .012, smusso=.016)
    z = pannello(rett(1.56, .700, .04), pittura("notte", .14, lucido=.3), .034, .010, x=.330, y=-.240, filo=pittura("ocra", .05), dentro=.030, spesso=.011, smusso=.008)
    piatta("Essenziale", JOSEFINO, .330, -.140, z, 1.26, .200, pittura("crema", .04), peso=700)
    piatta("amari · rosoli", JOSEFINO, .330, -.420, z, .86, .100, pittura("ocra", .02), peso=700)


@insegna("torresangiovanni_speedy_pinsa_da_gino")
def f():
    """Rosticceria: il tachimetro del motorino di Gino, con la lancetta a fondo."""
    strada((3.2, 1.6), alone=.06)
    def arco(a, b): return [(a * math.cos(math.radians(g)), b * math.sin(math.radians(g)) - .300) for g in range(0, 181, 3)]
    pannello(gi(arco(1.40, 1.060)), metallo("acciaio", .15, .1, .1), .060, .010, smusso=.022)
    z = pannello(gi(arco(1.30, .970)), pittura("nero", .08, lucido=.5), .012, .066, smusso=.004)
    for k in range(25):
        g = math.radians(172 - 6.83 * k)
        q = .86 if k % 4 == 0 else .92
        c = "panna" if k < 17 else "rosso"
        sagomato([gi(riga([(1.30 * q * math.cos(g), .97 * q * math.sin(g) - .300), (1.30 * .96 * math.cos(g), .97 * .96 * math.sin(g) - .300)], .020 if k % 4 == 0 else .011))], .0012, pittura(c, 0), z, .0002)
        if k % 4 == 0:
            piatta(str(k * 5), OSWALD, 1.30 * .74 * math.cos(g), .97 * .76 * math.sin(g) - .300, z, None, .090, pittura(c, 0), peso=700)
    LUCI.append(sagomato([gi([(.05, -.26), (1.00, .245), (.03, -.18)])], .012, acceso((1., .20, .05), .9), z + .004, .002))
    pannello(poligono(40, .100), pittura("rosso", .05, lucido=.6), .030, z + .004, y=-.220, smusso=.010)
    piatta("Speedy Pinsa", BANGERS, -.060, .210, z + .0005, 1.02, .190, pittura("giallo", .04))
    zp = pannello(rett(2.86, .480, .05), pittura("carminio", .14, lucido=.5), .100, .012, y=-.510, smusso=.016)
    piatta("da Gino", BANGERS, -.860, -.510, zp, None, .250, pittura("panna", .05))
    piatta("pizze · rustici · panzerotti", BANGERS, .480, -.510, zp, 1.56, .140, pittura("giallo", .03))


costruisci_tutte()
