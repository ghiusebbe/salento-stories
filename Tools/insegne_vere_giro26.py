"""Le insegne di Porto Cesareo (ventiseiesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("portocesareo_luc_e_trend")
def f():
    """Parrucchiere: la palla a specchi della discoteca, e il resto della serata."""
    strada((3.2, 1.45), alone=.08)
    r = random.Random(7)
    q, x0 = .560, -.840
    pannello(poligono(60, q), liscio((.05, .05, .06), .3, .5, 0), .030, .010, x=x0, smusso=.010)
    toni = [metallo("cromo", a, .05, .05) for a in (.06, .14, .25)] + [liscio(col(c), .08, 1., 0) for c in ("fucsia", "acqua", "viola")]
    for j in range(-6, 7):
        f = math.radians(13.2 * j)
        y, w = q * math.sin(f), q * math.cos(f)
        for i in range(-6, 7):
            g0, g1 = math.radians(13.2 * i - 6.0), math.radians(13.2 * i + 6.0)
            xa, xb = w * math.sin(g0), w * math.sin(g1)
            h = .112 * math.cos(f)
            if xb - xa < .012 or h < .02:
                continue
            m = toni[r.choice((0, 0, 1, 1, 2, 2, 3, 4, 5))]
            scatola(xb - xa, h, .006, m, x0 + (xa + xb) / 2, y, .040 + .050 * math.cos(f) * math.cos((g0 + g1) / 2), .0015)
    tubo([(x0, q - .01, .040), (x0, .720, .040)], .010, metallo("acciaio"))
    z = pannello(rett(1.82, .660, .06), pittura("notte", .04, lucido=.5), .030, .012, x=.500, smusso=.007)
    piatta("Luc e Trend", AUDIO, .580, .070, z, 1.46, .200, pittura("panna", .03))
    piatta("taglio · piega", AUDIO, .580, -.160, z, .96, .100, pittura("fucsia", .02))
    for x, y, s in ((-.02, .46, .05), (.50, .52, .035), (1.20, .50, .05), (.30, -.50, .040), (1.00, -.52, .035), (-1.42, .50, .030)):
        sagomato([[(s * (1.3 if k % 2 == 0 else .36) * math.cos(math.radians(45 * k)), s * (1.3 if k % 2 == 0 else .36) * math.sin(math.radians(45 * k))) for k in range(8)]], .010, pittura("giallo", .04), .008, .002, x, y)


@insegna("portocesareo_lokalino")
def f():
    """Caffè: la cassetta della posta. Di più, nel locale, non ci sta."""
    strada((3.2, 1.55))
    ros = pittura("carminio", .16, lucido=.5)
    a = arcata(2.50, .800, .300)
    pannello(a, ros, .080, .010, y=-.080, smusso=.024)
    z = .0905
    pannello(rett(1.80, .130, .05), liscio((.02, .01, .01), .6, .2, 0), .001, z - .0005, y=.390, smusso=.0002)
    pannello([(-.94, .430), (.94, .430), (.98, .520), (-.98, .520)], ros, .034, z - .004, smusso=.010)
    bu = pannello(rett(.620, .220, .004), pittura("panna", .05, lucido=0), .004, z + .002, x=.420, y=.330, gradi=-6, smusso=.0006)
    piatta("per te", CAVEAT, .420, .300, bu, None, .080, pittura("blu", 0, lucido=0), gradi=-6)
    zt = pannello(rett(2.00, .490, .03), pittura("panna", .12), .008, z - .001, y=-.100, smusso=.002)
    piatta("Lokalino", LOBSTER, 0, -.060, zt, 1.30, .250, pittura("carminio", .05))
    piatta("caffè in ghiaccio · latte di mandorla", OSWALD, 0, -.265, zt, 1.70, .090, pittura("notte", .02), peso=600)
    sagomato([poligono(20, .032)], .012, metallo("ottone"), z - .001, .004, 1.120, -.100)
    pannello(rett(.050, .440, .01), metallo("acciaio"), .020, .040, x=1.310, y=.150, smusso=.004)
    pannello(rett(.180, .150, .01), pittura("giallo", .08), .020, .044, x=1.360 - .03, y=.400, smusso=.004)


@insegna("portocesareo_cra_cra_beach")
def f():
    """Abbigliamento: la rana in vacanza, con gli occhiali da sole e la bocca da qui a lì."""
    strada((3.2, 1.6))
    ver = pittura((.16, .46, .10), .12, lucido=.5)
    for s in (-1, 1):
        pannello(poligono(50, .270), ver, .060, .008, x=s * .480, y=.440, smusso=.026)
    z = pannello(ovale(1.40, .580, 110, .84), ver, .070, .024, y=-.090, smusso=.034)
    ner = plastica("nero", .06, 1.)
    for s in (-1, 1):
        zz = pannello(raccorda([(0, -.190), (.230, -.150), (.270, .130), (-.270, .130), (-.230, -.150), (0, -.190)], .07), ner, .030, .080, x=s * .480, y=.460, smusso=.008)
        ritaglia([[(s * .480 - .16, .2), (s * .480 - .08, .2), (s * .480 + .08, .7), (s * .480, .7)]], spostata(rett(.44, .24, .05), s * .480, .440), liscio((.16, .18, .22), .05, 1., 0), zz, .0008)
    tubo([(-.24, .530, .096), (0, .560, .100), (.24, .530, .096)], .020, ner)
    zb = pannello(curva([(-1.16, .060), (-.60, .010), (0, -.010), (.60, .010), (1.16, .060), (.90, -.360), (.40, -.500), (0, -.530), (-.40, -.500), (-.90, -.360)]), pittura("carminio", .08, lucido=.4), .003, z - .001, smusso=.0006)
    for s in (-1, 1):
        sagomato([ovale(.022, .016, 14)], .001, pittura("nero", 0), z, .0002, s * .070, .190)
    piatta("Cra Cra Beach", CHANGO, 0, -.160, zb, 1.66, .190, pittura("panna", .04))
    piatta("moda donna · uomo", CHANGO, 0, -.365, zb, 1.00, .092, pittura("giallo", .02))


@insegna("portocesareo_scontatissimo")
def f():
    """Supermercato: il buono sconto da ritagliare, con le forbici già a metà strada."""
    strada((3.2, 1.5))
    z = pannello(rett(2.86, 1.14, .01), pittura("giallo", .10, lucido=.2), .018, .010, y=-.060, smusso=.003)
    ner = pittura("nero", .02, lucido=0)
    for k in range(26):
        for y in (.390, -.510):
            scatola(.060, .012, .0008, ner, -1.270 + .1016 * k, y, z, 0)
    for k in range(9):
        for x in (-1.330, 1.330):
            scatola(.012, .060, .0008, ner, x, -.460 + .1000 * k, z, 0)
    acc, ros = metallo("acciaio", .16, .1, .2), plastica("carminio", .15, .9)
    sagomato([spostata([(0, -.014), (.480, .004), (0, .026)], .700, .400, 8)], .010, acc, z + .006, .002)
    sagomato([spostata([(0, -.026), (.480, -.004), (0, .014)], .700, .400, -8)], .010, acc, z + .018, .002)
    for s in (-1, 1):
        b = riga([(.600, .400 + s * .070), (.680, .400 + s * .030), (.750, .400)], .036)
        sagomato([b if area(b) > 0 else b[::-1]], .012, ros, z + .005 * (s + 1), .003)
        sagomato([spostata(ovale(.130, .085, 34), .520, .400 + s * .105, -s * 24), spostata(ovale(.088, .048, 28), .520, .400 + s * .105, -s * 24)[::-1]], .024, ros, z + .006 * (s + 1), .007)
    sagomato([poligono(16, .020)], .008, metallo("ottone"), z + .028, .003, .720, .400)
    piatta("Scontatissimo", BOWLBY, 0, .080, z, 2.30, .250, pittura("carminio", .04, lucido=0))
    for k, t in enumerate(("10,00", "5,00", "1,00")):
        x = -.980 + .520 * k
        piatta(t, OSWALD, x, -.180, z, None, .120, ner, peso=700)
        sagomato([spostata(rett(.380, .018), x, -.180, 14)], .0008, pittura("carminio", 0), z + .001, .0001)
    piatta("quasi niente!", CAVEAT, .740, -.180, z, .90, .160, pittura("carminio", 0, lucido=0))
    piatta("spesa di tutti i giorni", OSWALD, 0, -.400, z, 1.24, .098, ner, peso=600)


@insegna("portocesareo_parenti_in_posa")
def f():
    """Foto: la foto di famiglia, tutti in fila e uno che si è mosso."""
    strada((3.2, 1.75))
    pannello(smerlata(2.84, 1.52, .036), pittura("panna", .12, lucido=.3), .016, .010, smusso=.002)
    q = rett(2.60, .960, .003)
    q = spostata(q, 0, .180)
    z = pannello(q, liscio((.56, .42, .27), .4, .4, .2), .002, .0255, smusso=.0005)
    ritaglia([[(-1.5, -.5), (1.5, -.5), (1.5, -.12), (-1.5, -.12)]], q, liscio((.44, .31, .18), .5, .3, .2), z, .0004)
    sep = [liscio(c, .5, .3, .1) for c in ((.11, .065, .035), (.16, .10, .055), (.20, .13, .075))]
    chi = liscio((.74, .60, .42), .5, .3, .1)
    for k, (x, h, w, t) in enumerate(((-1.10, .60, .19, "u"), (-.80, .70, .20, "u"), (-.50, .54, .19, "d"), (-.18, .46, .22, "d"), (.16, .66, .21, "u"), (.47, .34, .13, "b"), (.72, .44, .14, "b"), (1.02, .64, .20, "u"))):
        y0 = -.300
        c = curva([(x - w * .72, y0), (x - w * .70, y0 + h * .55), (x - w * .40, y0 + h * .80), (x, y0 + h * .84), (x + w * .40, y0 + h * .80), (x + w * .70, y0 + h * .55), (x + w * .72, y0)])
        ritaglia([c], q, sep[k % 3], z + .0006 + .0005 * k, .0005)
        ts = y0 + h * .84 + w * .36
        if t == "d":
            ritaglia([spostata(ovale(w * .48, w * .50, 24), x, ts + .02)], q, sep[0], z + .0054, .0004)
        ritaglia([spostata(ovale(w * .34, w * .42, 24), x + (.0 if k != 6 else .03), ts)], q, chi, z + .0060, .0005)
        if t == "u":
            ritaglia([[(x - w * .36, ts + w * .12), (x + w * .36, ts + w * .12), (x + w * .28, ts + w * .44), (x, ts + w * .52), (x - w * .28, ts + w * .44)]], q, sep[0], z + .0066, .0005)
    ritaglia([spostata(ovale(.045, .056, 24), .795, .135)], q, liscio((.64, .50, .34), .5, .3, .1), z + .0061, .0003)
    piatta("Parenti in Posa", PARISIENNE, -.060, -.420, .0262, 1.80, .190, pittura("cacao", .02, lucido=0), grasso=.004)
    piatta("foto · stampe", JOSEFINO, 0, -.620, .0262, .80, .090, pittura("bordeaux", .02, lucido=0), peso=700)


@insegna("portocesareo_villa_malincanto")
def f():
    """Ristorante: la villa al tramonto, storta quanto basta, con una finestra accesa di troppo."""
    strada((3.2, 1.45))
    q = rett(2.86, 1.24, .05)
    z = pannello(q, pittura("viola", .12, lucido=.3), .030, .010, smusso=.007)
    ritaglia([spostata(poligono(50, .330), .880, .170)], q, pittura("giallo", .10), z, .0008)
    ritaglia([[(-1.5, -.8), (1.5, -.8)] + [(1.5 - .1 * k, -.300 + .05 * math.sin(.5 * k)) for k in range(31)]], q, pittura("notte", .10), z + .001, .0010)
    nr = pittura((.022, .014, .045), .10)
    casa = [(.44, -.34), (1.30, -.34), (1.28, .100), (1.35, .110), (1.18, .300), (1.17, .100), (1.02, .115), (1.03, .330), (1.09, .335), (.94, .540), (.77, .320), (.83, .325), (.82, .110), (.62, .095), (.60, .250), (.50, .245), (.51, .090), (.42, .080)]
    sagomato([casa if area(casa) > 0 else casa[::-1]], .012, nr, z + .002, .002)
    for x, y in ((.92, .250), (.60, -.060), (1.16, -.050), (.88, -.040)):
        LUCI.append(sagomato([spostata(arcata(.075, .080, .030), x, y)], .001, acceso((1., .55, .12), 1.0), z + .014, .0002))
    for x, y, w in ((.52, .440, .060), (.38, .350, .042), (1.28, .430, .050)):
        sagomato([curva([(-w, .30 * w), (-.4 * w, .62 * w), (0, .10 * w), (.4 * w, .62 * w), (w, .30 * w), (.4 * w, .24 * w), (0, -.16 * w), (-.4 * w, .24 * w)])[::-1]], .003, nr, z + .002, .001, x, y)
    piatta("Villa", BERK, -.740, .330, z, .74, .220, pittura("panna", .04), grasso=.002)
    piatta("Malincanto", BERK, -.440, .050, z, 1.66, .260, pittura("panna", .04), grasso=.002)
    piatta("ciceri e tria · orecchiette", BERK, 0, -.450, z + .002, 1.60, .110, pittura("giallo", .02))


@insegna("portocesareo_aglio_e_fumo")
def f():
    """Tabacchi: la treccia d'aglio, che tiene lontani i vampiri e pure quelli che scroccano."""
    strada((3.2, 1.4))
    ag = liscio((.84, .80, .74), .30, .6, .08)
    ven = liscio((.56, .40, .52), .5, .3, 0)
    pag = vero("rough_linen", .10, tinge=(.66, .54, .32), forza=.7, luce=1.3)
    tubo([(-1.44, .440, .030), (-.70, .400, .034), (0, .420, .034), (.70, .400, .034), (1.44, .460, .030)], .034, pag)
    for k in range(9):
        x, y = -1.200 + .300 * k, .330 + .020 * (-1) ** k
        t = curva([(0, .210), (.035, .110), (.125, .030), (.135, -.060), (.070, -.120), (0, -.130), (-.070, -.120), (-.135, -.060), (-.125, .030), (-.035, .110)])[::-1]
        zz = pannello(t, ag, .070, .030, x=x, y=y, gradi=14 * (-1) ** k, smusso=.032)
        for s in (-1, 0, 1):
            sagomato([spostata(riga([(s * .060, -.080), (s * .050, 0), (s * .010, .080)], .005), x, y, 14 * (-1) ** k)], .0010, ven, zz - .001, .0002)
    z = pannello(rett(2.86, .720, .04), pittura("bordeaux", .16, lucido=.3), .036, .010, y=-.280, filo=pittura("ocra", .05), dentro=.030, spesso=.011, smusso=.008)
    piatta("Aglio e Fumo", OLEO, 0, -.220, z, 1.96, .270, pittura("crema", .06))
    piatta("sali e tabacchi", OLEO, 0, -.490, z, .90, .110, pittura("ocra", .03))


@insegna("portocesareo_i_gusti_del_grano")
def f():
    """Panificio: il campo di grano maturo, che spunta dietro l'asse."""
    strada((3.2, 1.55))
    gr = [granuloso(c, d, 20, .003, .8) for c, d in (((.84, .58, .18), (.74, .46, .10)), ((.90, .68, .28), (.80, .56, .18)))]
    r = random.Random(13)
    for k in range(21):
        x, h, g = -1.360 + .136 * k, r.uniform(.20, .37), r.uniform(-11, 11)
        x1 = x + math.sin(math.radians(-g)) * .5
        tubo([(x, -.20, .020), (x + (x1 - x) * .5, h * .4, .024), (x1, h - .05, .030)], .007, pittura("ocra", .05))
        for j in range(5):
            for s in (-1, 1):
                sagomato([goccia(0, 0, .105, .046, 90 + g - s * 30)], .014, gr[(k + j) % 2], .024 + .0016 * j + .0008 * (s + 1) + .0004 * (k % 4), .005, x1 - .0 + math.sin(math.radians(-g)) * .050 * j, h - .05 + .050 * j)
        sagomato([goccia(0, 0, .110, .046, 90 + g)], .014, gr[k % 2], .036, .005, x1 + math.sin(math.radians(-g)) * .25, h + .20)
    z = pannello(rett(2.88, .760, .02), vero("wood_table_worn", 1.1, tinge=(.46, .27, .13), forza=.7, luce=1.3), .040, .060, y=-.340, smusso=.009)
    piatta("I Gusti del Grano", OLEO, 0, -.265, z, 2.24, .250, pittura("crema", .07))
    piatta("pane · friselle · pizzi", OLEO, 0, -.545, z, 1.16, .110, pittura("giallo", .04))


@insegna("portocesareo_maurino")
def f():
    """Parrucchiere: i bigodini in fila, uno per lettera, ancora caldi."""
    strada((3.2, 1.35))
    cc = ("rosa", "celeste", "menta", "limone", "rosa", "celeste", "menta")
    cap = liscio((.20, .085, .030), .28, .8, .05)
    for k, t in enumerate("MAURINO"):
        x = -1.200 + .400 * k
        for s in (-1, 1):
            tubo([(x - .10, s * .33 + .1, .020), (x - .02, s * .40 + .1, .030), (x + .09, s * .35 + .1, .020)], .030, cap)
        z = pannello(rett(.350, .640, .05), plastica(cc[k], .25, .7), .100, .012, x=x, y=.100, smusso=.044)
        for i in range(2):
            for j in range(4):
                for s in (-1, 1):
                    sagomato([poligono(10, .013)], .0010, pittura("cacao", 0, lucido=0), z - .0005, .0002, x - .050 + .100 * i, .100 + s * (.175 + .038 * j * .9 - .0))
        zt = pannello(rett(.270, .270, .04), pittura("panna", .06), .006, z, x=x, y=.100, smusso=.002)
        piatta(t, LILITA, x, .100, zt, None, .190, pittura("bordeaux", .04))
    z = pannello(rett(1.90, .230, .05), pittura("bordeaux", .12, lucido=.4), .024, .010, y=-.470, smusso=.005)
    piatta("taglio · piega", LILITA, 0, -.465, z, 1.10, .125, pittura("panna", .04))


@insegna("portocesareo_guerra_e_pace")
def f():
    """Regali: metà mimetica e metà arcobaleno, come certi pranzi di Natale."""
    strada((3.2, 1.35))
    a = rett(2.86, 1.10, .05)
    z = pannello(a, pittura("oliva", .14, lucido=.1), .034, .010, smusso=.008)
    sx = [(-1.45, -.6), (-.10, -.6), (.10, .6), (-1.45, .6)]
    sb = dentro([sx], largo_(a, -.004))[0]
    r = random.Random(33)
    for k in range(34):
        x, y = r.uniform(-1.4, .1), r.uniform(-.5, .5)
        m = curva([(r.uniform(.07, .19) * 1.4 * math.cos(2 * math.pi * j / 8), r.uniform(.05, .13) * math.sin(2 * math.pi * j / 8)) for j in range(8)])
        ritaglia([spostata(m, x, y)], sb, pittura(("bosco", "marrone", (.085, .10, .035))[k % 3], .10, lucido=.1), z + .00025 * k, .0003)
    for k, c in enumerate(("viola", "blu", "azzurro", "verde", "giallo", "arancio", "rosso")):
        y = .471 - .157 * k
        ritaglia([[(-.10 + (y - .079 + .6) / 6, y - .079), (1.5, y - .079), (1.5, y + .079), (-.10 + (y + .079 + .6) / 6, y + .079)]], a, pittura(c, .10, lucido=.3), z + .0090, .0006, -.004)
    piatta("Guerra", ALFA, -.720, .090, z + .0098, 1.06, .260, pittura("crema", .06, lucido=0))
    piatta("e Pace", LOBSTER, .740, .090, z + .0098, .98, .290, pittura("panna", .04))
    piatta("idee", ALFA, -.720, -.240, z + .0098, None, .140, pittura("crema", .04, lucido=0))
    piatta("regalo", LOBSTER, .740, -.240, z + .0098, None, .170, pittura("notte", .02))


@insegna("portocesareo_la_grattata")
def f():
    """Gelateria: il blocco di ghiaccio e la pialla che lo gratta, col mucchietto già pronto."""
    strada((3.2, 1.1))
    a = raccorda([(-.40, -.460), (1.40, -.460), (1.42, .200), (-1.40, .270), (-1.42, -.460), (-.40, -.460)], .05)
    z = pannello(a, liscio((.50, .76, .88), .08, 1., .10), .090, .010, smusso=.036)
    r = random.Random(12)
    for k in range(16):
        x, y = r.uniform(-1.34, 1.34), r.uniform(-.42, .18)
        g, l = r.uniform(20, 75), r.uniform(.08, .22)
        ritaglia([spostata([(-l, 0), (0, -.008), (l, 0), (0, .008)], x, y, g)], a, liscio((.80, .92, .96), .1, 1., 0), z + .00004 * k, .0005, -.05)
    leg = vero("lacquered_cherry_wood", .5, tinge=(.50, .20, .08), forza=.5, luce=1.2, lucido=.5)
    pannello(raccorda([(.50, .210), (1.20, .190), (1.22, .300), (.50, .320), (.50, .210)], .02), metallo("acciaio"), .070, .020, smusso=.012)
    pannello(curva([(.58, .310), (.62, .420), (.80, .480), (1.02, .470), (1.14, .400), (1.16, .300)])[::-1], leg, .060, .024, smusso=.022)
    nev = granuloso((.88, .94, .97), (.74, .86, .93), 30, .005, .5)
    sagomato([fusa(*[spostata(poligono(18, q), x, y) for x, y, q in ((-.02, .290, .070), (.08, .340, .085), (.20, .380, .095), (.32, .345, .085), (.42, .290, .065), (.20, .290, .090))], tondo=.014)], .060, nev, .026, .020)
    piatta("La Grattata", BANGERS, 0, -.040, z + .001, 2.10, .290, pittura("blu", .04))
    piatta("granite · gelati", BANGERS, 0, -.325, z + .001, 1.30, .125, pittura("carminio", .03))


@insegna("portocesareo_oceano_blu_discount")
def f():
    """Supermercato: la scatoletta di sardine, aperta con la sua linguetta."""
    strada((3.2, 1.1))
    lat = metallo("alluminio")
    a = rett(2.80, .980, .24)
    pannello(a, lat, .070, .010, smusso=.014)
    sagomato([a, largo_(a, -.034)[::-1]], .090, lat, .010, .010)
    v = largo_(a, -.050)
    z = pannello(v, pittura("blu", .14, lucido=.6), .008, .078, smusso=.002)
    sagomato([largo_(v, -.026), largo_(v, -.038)[::-1]], .0008, pittura("giallo", .03), z, .0001)
    for k in range(3):
        p = curva([(-.190, 0), (-.05, .045), (.11, .020), (.19, .060), (.17, 0), (.19, -.060), (.11, -.020), (-.05, -.045)])[::-1]
        sagomato([p if area(p) > 0 else p[::-1]], .004, liscio((.58, .68, .74), .10, 1., 0), z, .0012, -1.030, .200 - .190 * k)
        sagomato([poligono(10, .010)], .001, pittura("nero", 0), z + .004, .0002, -1.160, .206 - .190 * k)
    piatta("Oceano Blu", SHRIK, .070, .130, z, 1.52, .240, pittura("panna", .05))
    piatta("DISCOUNT", BOWLBY, .070, -.080, z, 1.10, .125, pittura("giallo", .04))
    piatta("spesa di tutti i giorni", SHRIK, .070, -.265, z, 1.14, .090, pittura("celeste", .02))
    sagomato(sposta(anello(.130, .130, .030, 40), 1.130, -.02), .012, lat, z + .010, .004)
    pannello(rett(.100, .070, .02), lat, .016, z, x=1.130, y=.140, smusso=.004)
    sagomato([poligono(16, .020)], .006, lat, z + .016, .002, 1.130, .150)


@insegna("portocesareo_il_capocollo")
def f():
    """Macelleria: il capocollo intero nella sua rete di spago, coi nodi in fondo."""
    strada((3.2, 1.35))
    a = coricato([(-1.24, .070), (-1.12, .330), (-.70, .480), (-.10, .520), (.50, .480), (1.02, .350), (1.22, .070)])
    z = pannello(a, granuloso((.44, .10, .055), (.30, .055, .030), 5, .003, .7), .110, .012, smusso=.075)
    dd = largo_(a, -.050)
    sp = liscio((.80, .70, .50), .8, .1, 0)
    for s in (-1, 1):
        for k in range(-7, 15):
            x = -1.30 + .185 * k
            ritaglia([riga([(x - .6 * s, -.6), (x + .6 * s, .6)] if s > 0 else [(x + .6, -.6), (x - .6, .6)], .020)], dd, sp, z + .0012 * s, .005, -.002)
    for s in (-1, 1):
        pannello(ovale(.060, .085, 24), sp, .070, .030, x=s * 1.245, smusso=.024)
        for d in (-.07, 0, .07):
            tubo([(s * 1.28, 0, .060), (s * 1.36, d * .8, .050), (s * 1.43, d * 1.7, .036)], .012, sp)
    zt = pannello(etichetta(1.86, .560, .16), pittura("crema", .14, lucido=.1), .010, z + .007, smusso=.002)
    piatta("Il Capocollo", ALFA, .080, .065, zt, 1.44, .210, pittura("carminio", .05, lucido=0))
    piatta("carni fresche", ALFA, .080, -.155, zt, .92, .115, pittura("nero", .03, lucido=0))


@insegna("portocesareo_m_a_g_i_c")
def f():
    """Supermercato: i fazzoletti del mago, annodati uno all'altro. Ne esce sempre un altro."""
    strada((3.2, 1.1))
    cc = ("carminio", "ocra", "bosco", "blu", "viola")
    for k, t in enumerate("MAGIC"):
        x = -1.120 + .560 * k
        y = .080 + .030 * (-1) ** k
        a = curva([(x - .270, y), (x - .200, y + .100), (x - .100, y + .330), (x + .060, y + .270), (x + .180, y + .330), (x + .215, y + .100), (x + .270, y), (x + .210, y - .110), (x + .150, y - .330), (x - .020, y - .270), (x - .180, y - .330), (x - .215, y - .110)])[::-1]
        z = pannello(a, liscio(col(cc[k]), .24, .8, .04), .034 + .003 * (k % 2), .012, smusso=.014)
        piatta(t, LIMELIGHT, x, y, z, None, .320, pittura("panna", .03))
        if k < 4:
            pannello(ovale(.046, .070, 24), liscio(col(cc[k + 1]), .24, .8, .04), .040, .030, x=x + .280, y=.080, smusso=.018)
    sul_muro("spesa di tutti i giorni", LIMELIGHT, 0, -.420, 1.90, .140, pittura("bordeaux", .04))


@insegna("portocesareo_wimpo")
def f():
    """Paninoteca: il cartoccio delle patatine rovesciato, e loro che scappano."""
    strada((3.2, 1.1))
    r = random.Random(18)
    pa = [granuloso((.92, .68, .24), (.82, .52, .13), 12, .002, .6), granuloso((.88, .60, .18), (.76, .45, .10), 12, .002, .6)]
    for k in range(19):
        l = r.uniform(.55, .95)
        y = -.330 + .0367 * k
        pannello(rett(l, .062, .008), pa[k % 2], .034, .012 + .0052 * (k % 7), x=.40 + l / 2 + r.uniform(-.04, .06), y=y, gradi=(y * 30 + r.uniform(-7, 7)), smusso=.007)
    a = [(-1.42, -.330), (.42, -.460), (.56, -.30), (.62, 0), (.56, .30), (.42, .460), (-1.42, .330)]
    a = largo_(a, 0)
    z = pannello(a, pittura("panna", .06, lucido=.2), .030, .062, smusso=.006)
    for k in range(-5, 6):
        ritaglia([[(-1.5, .066 * k - .012), (.8, .098 * k - .020), (.8, .098 * k + .020), (-1.5, .066 * k + .012)]], a, pittura("azzurro", .05, lucido=.2), z, .0006)
    zt = pannello(ovale(.800, .290, 80, .8), pittura("blu", .10, lucido=.4), .006, z, x=-.460, smusso=.002)
    piatta("Wimpo", PAYTONE, -.460, .050, zt, 1.14, .240, pittura("giallo", .04))
    piatta("hamburger · panini", PAYTONE, -.460, -.155, zt, .90, .082, pittura("panna", .02))


@insegna("portocesareo_allo_specchio")
def f():
    """Ristorante: lo specchietto della macchina, con la strada di dietro e il deodorante appeso."""
    strada((3.2, 1.3))
    ner = plastica("nero", .25, .6)
    pannello(rett(.180, .260, .04), ner, .050, .008, y=.500, smusso=.014)
    a = curva([(-1.36, .300), (-.70, .410), (0, .430), (.70, .410), (1.36, .300), (1.43, 0), (1.34, -.300), (.70, -.340), (0, -.350), (-.70, -.340), (-1.34, -.300), (-1.43, 0)])
    pannello(a, ner, .080, .012, y=.050, smusso=.030)
    v = spostata(largo_(a, -.060), 0, .050)
    z = pannello(v, liscio((.58, .74, .82), .05, 1., 0), .002, .0905, smusso=.0004)
    ritaglia([[(-1.5, -.5), (1.5, -.5), (1.5, -.050), (-1.5, -.050)]], v, pittura("oliva", .10, lucido=.5), z, .0005)
    ritaglia([[(-1.0, -.5), (1.0, -.5), (.040, -.048), (-.040, -.048)]], v, pittura("ardesia", .08, lucido=.5), z + .0006, .0005)
    for y, h, w in ((-.255, .070, .030), (-.160, .045, .018), (-.095, .026, .010)):
        ritaglia([spostata(rett(w, h), 0, y)], v, pittura("panna", 0), z + .0012, .0004)
    piatta("Allo Specchio", YESEVA, 0, .220, z + .001, 1.84, .240, pittura("bordeaux", .03))
    zt = pannello(rett(.900, .130, .02), pittura("panna", .06), .003, z + .002, x=-.780, y=-.150, smusso=.0006)
    piatta("cucina di casa", YESEVA, -.780, -.150, zt, .78, .090, pittura("bordeaux", .02))
    tubo([(.94, -.30, .100), (.95, -.38, .100)], .005, plastica("bianco"))
    alb = [(.95, -.370), (1.03, -.450), (.99, -.450), (1.08, -.540), (.98, -.540), (.98, -.590), (.92, -.590), (.92, -.540), (.82, -.540), (.91, -.450), (.87, -.450)]
    sagomato([alb if area(alb) > 0 else alb[::-1]], .006, pittura("bosco", .05), .096, .001)


@insegna("portocesareo_sciabo")
def f():
    """Ristorante: la paglietta. Sciapò, e ci si leva il cappello."""
    strada((3.2, 1.3))
    pag = vero("rough_linen", .14, tinge=(.84, .66, .34), forza=.7, luce=1.35)
    c = raccorda([(0, -.260), (.94, -.260), (.90, .440), (-.90, .440), (-.94, -.260), (0, -.260)], .06)
    z = pannello(c, pag, .070, .010, smusso=.030)
    f_ = [(-.97, -.250), (.97, -.250), (.945, .190), (-.945, .190)]
    zn = pannello(f_, stoffa("notte"), .012, z - .004, smusso=.003)
    for y in (-.215, .155):
        scatola(1.90, .030, .0012, stoffa("carminio"), 0, y, zn, 0)
    pannello(rett(2.86, .190, .090), pag, .100, .014, y=-.340, smusso=.036)
    for k in range(3):
        sagomato([riga([(-1.36 + .068 * j, -.385 + .045 * k) for j in range(41)], .006)], .001, liscio((.48, .32, .13), .8, .1, 0), .1135, .0002)
    piatta("Sciapò", SHRIK, 0, -.020, zn + .001, 1.34, .290, pittura("panna", .04, lucido=0))
    sul_muro("cucina salentina", SHRIK, 0, -.555, 1.40, .130, pittura("notte", .04))


@insegna("portocesareo_idee_sfiorite")
def f():
    """Fiori: il mazzo che si è ammosciato aspettando di essere regalato. Gli altri, dentro, sono freschi."""
    strada((3.2, 1.6))
    vd, r = pittura("oliva", .10), random.Random(27)
    for k, (x0, dx, h, c) in enumerate(((-1.16, -.18, .44, "mattone"), (-.90, .20, .56, "viola"), (-.40, .24, .50, "ocra"), (.10, .24, .58, "mattone"), (.55, .20, .46, "viola"), (1.00, .24, .56, "ocra"))):
        tubo([(x0, -.10, .030), (x0 + dx * .1, h * .7, .036), (x0 + dx * .55, h + .06, .044), (x0 + dx, h - .06, .050), (x0 + dx * 1.12, h - .20, .054)], .013, vd)
        sagomato([goccia(0, 0, .220, .085, -60 if dx > 0 else 240)], .008, vd, .030, .002, x0 + dx * .1, h * .55)
        g0 = -90 + (12 if dx > 0 else -12)
        for j in range(7):
            sagomato([goccia(0, 0, r.uniform(.15, .20), .078, g0 + 24 * (j - 3))], .008, pittura(c, .16, lucido=.1), .050 + .0035 * (3 - abs(j - 3)) + .0008 * j, .002, x0 + dx * 1.12, h - .20)
        sagomato([ovale(.042, .034, 16)], .022, vd, .060, .008, x0 + dx * 1.12, h - .195)
    z = pannello(rett(2.86, .740, .03), pittura("salvia", .16, legno=True), .040, .080, y=-.350, filo=pittura("panna", .05), dentro=.030, spesso=.011, smusso=.008)
    piatta("Idee Sfiorite", PARISIENNE, 0, -.270, z, 2.00, .290, pittura("bordeaux", .03), grasso=.006)
    piatta("fiori · piante", JOSEFINO, 0, -.560, z, .90, .105, pittura("bosco", .02), peso=700)
    for k in range(6):
        sagomato([goccia(0, 0, .110, .056, r.uniform(0, 360))], .005, pittura(("mattone", "viola", "ocra")[k % 3], .12, lucido=.1), z + .0015, .001, (-1.25, -1.10, -1.19, 1.14, 1.27, 1.08)[k], (-.62, -.56, -.22, -.60, -.50, -.20)[k])


costruisci_tutte()
