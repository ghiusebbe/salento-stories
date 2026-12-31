"""Le insegne di Squinzano (diciottesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("squinzano_morso_e_vino")
def f():
    """Ristorante: una fetta di pane già morsa, con la macchia tonda del bicchiere."""
    strada((3.2, 1.45))
    a = curva([(-1.38, .10), (-1.30, .44), (-1.00, .56), (-.50, .50), (.40, .52), (1.10, .55), (1.38, .40), (1.40, 0), (1.32, -.44), (1.00, -.56), (0, -.53), (-1.00, -.56), (-1.32, -.42)])
    morsi = [spostata(ovale(q, q, 24), x, y) for x, y, q in ((1.36, .50, .20), (1.10, .62, .17), (1.46, .24, .17), (1.25, .40, .14))]
    a = max(O.margine([a], 0, .008, meno=morsi), key=len)
    pannello(a, granuloso((.50, .26, .09), (.36, .16, .05), 16, .005, .85), .044, .010, smusso=.014)
    mol = max(margine([a], -.050, .006), key=len)
    z = pannello(mol, granuloso((.88, .74, .50), (.80, .63, .38), 24, .004, .9), .004, .052, smusso=.002)
    vino = liscio((.30, .035, .06), .6, .1, .2)
    ritaglia([spostata(ovale(.330, .330, 48), .720, -.060)], mol, vino, z, .0006, -.01)
    ritaglia([spostata(ovale(.300, .300, 48), .720, -.060)], mol, granuloso((.84, .62, .42), (.76, .50, .32), 24, .001, .9), z + .0008, .0006, -.01)
    piatta("Morso e", LOBSTER, -.480, .190, z + .001, 1.30, .300, pittura("cacao", .08, lucido=0))
    piatta("Vino", LOBSTER, .720, -.060, z + .002, .46, .200, vino)
    piatta("cucina salentina", LOBSTER, -.480, -.250, z + .001, 1.20, .140, vino)


@insegna("squinzano_odierno")
def f():
    """Abbigliamento: il calendario a blocco, che qui segna sempre oggi."""
    strada((3.2, 1.5))
    for i in range(3):
        z = pannello(rett(2.80, 1.10, .008), pittura("panna", 0, lucido=0), .008, .010 + .0085 * i, x=.010 * (2 - i), y=-.060 - .010 * (2 - i), smusso=.001)
    zt = pannello(rett(2.84, .270, .02), pittura("carminio", .16, lucido=.4), .050, .010, y=.560, smusso=.010)
    acc = metallo("cromo", .15, .1, .1)
    for x in (-1.10, -.36, .36, 1.10):
        tubo([(x, .400, .040), (x, .470, zt + .020), (x, .660, zt + .020), (x, .720, .030)], .016, acc)
    piatta("OGGI, COME IERI", BEBAS, 0, .548, zt, None, .110, pittura("panna", .05))
    piatta("Odierno", YESEVA, -.340, .110, z, 1.86, .400, pittura("nero", .05))
    piatta("moda donna · uomo", YESEVA, -.340, -.310, z, 1.46, .125, pittura("carminio", .04))
    piatta("31", ALFA, 1.000, .060, z, None, .420, pittura("carminio", .05))
    piatta("sempre aperto", OSWALD, 1.000, -.300, z, .56, .075, pittura("nero", 0), peso=600)
    pannello([(1.08, -.606), (1.41, -.380), (1.20, -.400), (1.12, -.470)], pittura("tortora", .05), .010, z, smusso=.002)


@insegna("squinzano_forbici_d_oro")
def f():
    """Parrucchiere: le forbici d'oro aperte, che stanno tagliando il cartello."""
    strada((3.2, 1.6))
    oro_ = metallo("oro", .16, .1, .15)
    ner = pittura("notte", .14)
    z = pannello(rett(2.00, 1.160, .02), ner, .024, .010, x=.440, smusso=.004)
    sagomato([[(-.565, -.030), (.080, -.004), (.080, .004), (-.565, .030)]], .0008, liscio((.72, .62, .42), .9, 0, 0), z, .0001)
    for s in (-1, 1):
        zz = .040 + .016 * (s > 0)
        lama = [(-.72, -.030), (.10, -.016), (.16, 0), (.08, .034), (-.70, .062)]
        g = s * 9
        P = lambda a: spostata([(x + .64, y * s) for x, y in a], -.64, 0, g)
        sagomato([P(lama)], .016, oro_, zz, .005)
        man = curva([(-.66, .055), (-.80, -.030), (-1.02, -.080), (-1.06, -.050), (-.84, .020), (-.70, .075)])
        sagomato([P(largo_(man, .010))], .016, oro_, zz, .005)
        sagomato([P(q_) for q_ in sposta(anello(.230, .155, .042, 48), -1.200, -.170)], .024, oro_, zz - .004, .010)
    tornito([(0, .018), (.030, .014), (.034, 0)], metallo("acciaio"), -.640, 0, .074, "Z")
    piatta("Forbici", OLEO, .790, .270, z, 1.14, .300, pittura("panna", .06))
    piatta("d'Oro", OLEO, .790, -.160, z, .90, .280, oro_)
    piatta("taglio · piega", OLEO, .790, -.430, z, .80, .100, pittura("ocra", .03))


@insegna("squinzano_stile_vivo")
def f():
    """Parrucchieri: il battito al neon, che lo stile qui è vivo."""
    strada((3.2, 1.35), sole=.5, cielo=.6, alone=.30)
    z = pannello(rett(2.84, 1.10, .04), liscio((.022, .020, .030), .12, .9, .1), .050, .010, smusso=.010)
    pt = [(-1.32, -.300), (-.92, -.300), (-.84, -.240), (-.76, -.300), (-.66, -.300), (-.58, -.440), (-.46, .420), (-.34, -.480), (-.26, -.300), (-.10, -.300), (0, -.220), (.10, -.300), (1.32, -.300)]
    neon([pt], (.10, 1., .42), z + .030, .010, forza=2.6)
    LUCI.append(piatta("STILE VIVO", RIGHTEOUS, .500, .150, z, 1.62, .300, acceso(col("bianco"), 1.0)))
    piatta("taglio · piega", RIGHTEOUS, .700, -.430, z, .86, .098, pittura("menta", .03))
    viti(2.70, .96, z, metallo("cromo"))


@insegna("squinzano_non_solo_ciccia")
def f():
    """Macelleria: una foglia di lattuga sopra e la carne sotto, così la dieta è salva."""
    strada((3.2, 1.65))
    b = [(1.34 * math.cos(t) * (1 + .035 * math.sin(15 * t)), .33 + .400 * math.sin(t) * (1 + .09 * math.sin(15 * t + 1))) for t in (2 * math.pi * k / 220 for k in range(220))]
    zl = pannello(b, pittura("verde", .12), .022, .040, smusso=.008)
    ritaglia([[(x * .93, .33 + (y - .33) * .84) for x, y in b]], b, pittura((.17, .42, .12), .10), zl, .003)
    for k in range(-4, 5):
        sagomato([riga([(.26 * k, .30 + (.02 if k else 0)), (.31 * k, .56 - .012 * k * k)], .010)], .0008, pittura("salvia", .05), zl + .004, .0001)
    c = curva([(-1.38, -.10), (-1.05, .05), (0, .02), (1.05, .06), (1.40, -.12), (1.36, -.46), (1.00, -.68), (.10, -.66), (-.90, -.70), (-1.32, -.50)])
    z = pannello(c, pittura("panna", .08), .040, .066, smusso=.012)
    z = pannello(largo_(c, -.050), pittura("carminio", .14, lucido=.4), .006, z, smusso=.002)
    for x, y, g in ((-1.08, -.22, 30), (1.10, -.24, -26), (1.05, -.52, 18), (-1.06, -.50, -14)):
        sagomato([goccia(-.10, 0, .22, .026, g)], .0008, pittura("rosa", .03), z, .0001, x, y)
    piatta("Non Solo", LILITA, 0, .335, zl + .006, 1.36, .270, pittura("panna", .06))
    piatta("Ciccia", LILITA, 0, -.225, z + .001, 1.40, .330, pittura("panna", .08))
    piatta("carne · fornello", LILITA, 0, -.520, z + .001, 1.00, .110, pittura("cipria", .03))


@insegna("squinzano_la_ginestra")
def f():
    """Fiori: il ramo di ginestra che attraversa la tavola, giallo da far male agli occhi."""
    strada((3.2, 1.75))
    z = pannello(rett(2.70, .860, .43), pittura("petrolio", .18), .024, .010, y=-.170, smusso=.005, filo=pittura("giallo", .06), dentro=.030, spesso=.010)
    ver = pittura("bosco", .08)
    r = random.Random(12)
    gial = [pittura(c, .04) for c in ("giallo", "limone", "ocra")]
    rami = [[(-1.38, -.08), (-.80, .24), (0, .40), (.80, .44), (1.42, .34)], [(-.70, .27), (-.30, .52), (.20, .64), (.66, .66)], [(.30, .42), (.80, .58), (1.24, .62)]]
    n = 0
    for ram in rami:
        c = curva(ram, False, 10)
        tubo([(x, y, .062) for x, y in c], .010, ver)
        for i in range(3, len(c), 3):
            x, y = c[i]
            for s in (-1, 1):
                dx, dy = r.uniform(-.03, .03), s * r.uniform(.035, .085)
                zf = .070 + .0140 * (n % 5)
                n += 1
                for j, (g, w) in enumerate(((90 + 26, .074), (90 - 26, .074), (-90, .066))):
                    sagomato([goccia(0, 0, .125, w, g + r.uniform(-12, 12) + (0 if s > 0 else 180))], .004, gial[n % 3], zf + .0045 * j, .0015, x + dx, y + dy)
    piatta("La Ginestra", LOBSTER, 0, -.200, z, 1.84, .330, pittura("panna", .08))
    piatta("fiori · piante", LOBSTER, 0, -.460, z, .92, .110, pittura("giallo", .03))


@insegna("squinzano_cibo_di_strada")
def f():
    """Rosticceria: il cono dei lavori in corso, coricato. Si mangia per strada, no?"""
    strada((3.2, 1.3))
    aran, bia = plastica("arancio", .35, .4), plastica("bianco", .35, .4)
    pannello(rett(.180, 1.10, .04), aran, .050, .010, x=-1.330, smusso=.016)
    a = [(-1.24, -.460), (1.30, -.120), (1.42, -.080), (1.42, .080), (1.30, .120), (-1.24, .460)]
    a = largo_(a, 0)
    z = pannello(a, aran, .060, .012, smusso=.022)
    ritaglia([[(-.92, -.6), (.60, -.6), (.60, .6), (-.92, .6)]], a, bia, z, .0010, -.003)
    piatta("CIBO DI STRADA", BOWLBY, -.170, .035, z + .002, 1.34, .225, pittura("nero", .06), piega=lambda x, y: (x, y * (1.10 - .22 * (x + .67))))
    piatta("pizze · rustici · panzerotti", OSWALD, -.290, -.215, z + .002, 1.00, .078, pittura("nero", .02), peso=600)


@insegna("squinzano_blu_pulito")
def f():
    """Lavanderia: l'oblò con l'acqua che gira, e il nome sullo sportello bianco."""
    strada((3.2, 1.5))
    z = pannello(rett(2.84, 1.26, .07), plastica("bianco", .2, .6), .050, .010, smusso=.014)
    cro = metallo("cromo", .15, .1, .1)
    x0 = -.780
    sagomato(sposta(anello(.530, .530, .085, 72), x0, 0), .034, cro, z - .002, .014)
    zv = pannello(spostata(ovale(.450, .450, 64), x0, 0), liscio((.015, .10, .30), .06, 1., 0), .003, z, smusso=.001)
    for i, (c, q, f0) in enumerate((("azzurro", .40, 0), ("celeste", .30, 1.7), ("bianco", .20, 3.4))):
        su = [(x0 + (q * (1 - t / 34)) * math.cos(.20 * t + f0), (q * (1 - t / 34)) * math.sin(.20 * t + f0)) for t in range(28)]
        sagomato([riga(su, .046 - .006 * i)], .0010, pittura(c, 0), zv + .0012 * i, .0001)
    scatola(.050, .200, .040, cro, x0 + .560, 0, z, .014)
    piatta("Blu", COMFORTAA, .620, .290, z, .96, .320, pittura("blu", .04))
    piatta("Pulito", COMFORTAA, .620, -.070, z, 1.24, .320, pittura("blu", .04))
    piatta("lavanderia · stireria", COMFORTAA, .620, -.430, z, 1.22, .105, pittura("azzurro", .02))


@insegna("squinzano_da_rai")
def f():
    """Bar: la torcia accesa, e il nome sta tutto nel suo raggio."""
    strada((3.2, 1.35), sole=.7, cielo=.8, alone=.16)
    ner = plastica("nero", .3, .6)
    LUCI.append(sagomato([[(-.50, -.200), (1.42, -.560), (1.42, .560), (-.50, .200)]], .012, acceso(col("crema"), 1.15), .012, .003))
    z = pannello(rett(.780, .260, .03), ner, .080, .010, x=-1.050, smusso=.030)
    pannello([(-.70, -.130), (-.52, -.240), (-.44, -.240), (-.44, .240), (-.52, .240), (-.70, .130)], ner, .100, .010, smusso=.030)
    scatola(.030, .500, .114, metallo("cromo", .15, .1, .1), -.440, 0, .008, .010)
    for k in range(6):
        scatola(.016, .250, .010, plastica("ardesia"), -1.36 + .055 * k, 0, z - .002, .004)
    scatola(.150, .070, .020, plastica("carminio"), -.880, 0, z, .010)
    piatta("Da Rai", TITAN, .560, .060, .0260, 1.36, .380, pittura("nero", .04))
    piatta("caffè · aperitivi", TITAN, .760, -.265, .0260, 1.06, .112, pittura("carminio", .03))


@insegna("squinzano_dettagli_cri")
def f():
    """Abbigliamento: la lente appoggiata sul tessuto. Sotto, i dettagli si vedono grandi."""
    strada((3.2, 1.5))
    a = rett(2.84, .900, .02)
    z = pannello(a, stoffa("notte"), .020, .010, smusso=.004)
    gess = pittura("celeste", .20, lucido=0)
    for k in range(-13, 14):
        scatola(.005, .900, .0005, gess, .105 * k, 0, z, 0)
    piatta("Dettagli", YESEVA, -.560, .080, z + .001, 1.48, .330, pittura("panna", .04))
    piatta("moda donna · uomo", YESEVA, -.560, -.240, z + .001, 1.40, .115, pittura("ocra", .02))
    x0, y0 = .740, .040
    ott = metallo("ottone", .18, .15, .2)
    man = spostata(rett(.700, .110, .05), x0 + .520, y0 - .500, -40)
    sagomato([man], .050, vero("lacquered_cherry_wood", .5, tinge=(.36, .15, .06), forza=.5, lucido=.6), .036, .020)
    zl = pannello(ovale(.500, .500, 64), stoffa("blu"), .014, z + .012, x=x0, y=y0, smusso=.002)
    for k in range(-1, 2):
        ritaglia([spostata(rett(.018, 1.2), x0 + .310 * k, y0)], spostata(ovale(.480, .480, 48), x0, y0), gess, zl)
    sagomato(sposta(anello(.545, .545, .060, 64), x0, y0), .040, ott, z + .008, .014)
    piatta("Cri", YESEVA, x0, y0, zl + .001, .74, .400, pittura("panna", .04))


@insegna("squinzano_t31")
def f():
    """Calzature: la scatola di cartone delle scarpe, vista dalla parte dell'etichetta."""
    strada((3.2, 1.45))
    car = pittura("arancio", .16, lucido=.1)
    z = pannello(rett(2.72, .900, .01), car, .070, .010, y=-.130, smusso=.004)
    zc = pannello(rett(2.86, .330, .01), pittura("mattone", .14, lucido=.1), .096, .010, y=.420, smusso=.005)
    piatta("SCARPE · BORSE", OSWALD, 0, .412, zc, 1.50, .130, pittura("panna", .06), peso=700)
    ze = pannello(rett(2.36, .640, .01), pittura("panna", .08, lucido=0), .002, z, y=-.200, smusso=.0005, filo=pittura("nero", 0), dentro=.022, spesso=.006)
    piatta("T31", ARCHIVO, -.560, -.185, ze, .98, .380, pittura("nero", .05))
    scatola(.006, .560, .0006, pittura("nero", 0), .080, -.200, ze, 0)
    for i, (t, v) in enumerate((("NUMERO", "31"), ("COLORE", "tutti"), ("PIEDE", "tuo"))):
        y = -.020 - .130 * i
        piatta(t, OSWALD, .190, y, ze, None, .066, pittura("nero", 0), peso=500, ancora="s")
        piatta(v, OSWALD, 1.060, y, ze, None, .076, pittura("carminio", 0), peso=700, ancora="d")
    x = .190
    r = random.Random(31)
    while x < 1.05:
        w = r.choice((.006, .010, .016))
        scatola(w, .070, .0006, pittura("nero", 0), x + w / 2, -.440, ze, 0)
        x += w + r.choice((.007, .012))


@insegna("squinzano_il_maestro")
def f():
    """Cartoleria: la riga di legno del maestro, quella che faceva paura solo a vederla."""
    strada((3.2, 1.1))
    leg = vero("oak_veneer_01", 1.2, tinge=(.92, .72, .42), forza=.45, luce=1.45)
    buco = spostata(poligono(24, .045), 1.300, -.060)
    sagomato([rett(2.88, .700, .012), buco[::-1]], .030, leg, .010, .006)
    z = .0408
    scatola(2.86, .022, .012, metallo("ottone"), 0, .345, .034, .003)
    ner = pittura("nero", .10, lucido=0)
    for k in range(0, 141):
        h = .120 if k % 10 == 0 else .090 if k % 5 == 0 else .058
        scatola(.0045, h, .0006, ner, -1.400 + .020 * k, .325 - h / 2, z, 0)
    for k in range(1, 14):
        piatta(str(k), OSWALD, -1.400 + .200 * k, .165, z, None, .060, ner, peso=600)
    piatta("Il Maestro", YESEVA, -.280, -.095, z, 1.66, .270, pittura("carminio", .08, lucido=0))
    piatta("cartoleria", JOSEFINO, .880, -.030, z, .56, .092, ner, peso=700)
    piatta("scuola", JOSEFINO, .880, -.170, z, .38, .092, ner, peso=700)


@insegna("squinzano_giemme")
def f():
    """Gioielleria: un orologio da polso steso, col cinturino, e il nome sul quadrante."""
    strada((3.2, 1.35))
    cuo = vero("brown_leather", .7, tinge=(.20, .075, .035), forza=.55, luce=1.2)
    oro_ = metallo("oro", .16, .1, .15)
    for s in (-1, 1):
        a = [(s * .60, -.260), (s * 1.26, -.200), (s * 1.42, -.120), (s * 1.42, .120), (s * 1.26, .200), (s * .60, .260)]
        a = largo_(a, 0)
        fori = [spostata(poligono(14, .018), 1.02 + .10 * k, 0) for k in range(4)] if s > 0 else []
        sagomato([a] + [q[::-1] for q in fori], .030, cuo, .012, .012)
        O.cuciti(largo_(a, -.028), plastica("ocra", .6, 0), .043, .040, .0032)
    scatola(.050, .100, .060, oro_, .770 + .02, .0, .030, .014)
    z = pannello(ovale(.760, .570, 90, .75), oro_, .070, .014, smusso=.024)
    zq = pannello(ovale(.670, .480, 90, .75), pittura("panna", .02, lucido=.5), .004, z - .001, smusso=.001)
    for k in range(12):
        g = math.radians(30 * k)
        c, s_ = math.cos(g), math.sin(g)
        f_ = 1 / (abs(c) ** (2 / .75) + abs(s_) ** (2 / .75)) ** (.75 / 2)
        scatola(.060 if k % 3 == 0 else .040, .014, .002, oro_, .610 * f_ * c, .425 * f_ * s_, zq, .0006, math.degrees(math.atan2(.425 * s_, .610 * c)))
    piatta("Giemme", PLAYFAIR, 0, .010, zq, .94, .190, pittura("notte", .02), peso=800)
    piatta("oro · argento", JOSEFINO, 0, -.180, zq, .58, .062, pittura("bordeaux", 0), peso=700)
    for g, l in ((90 - 52, .300), (90 + 58, .230)):
        sagomato([spostata([(0, -.010), (l, -.003), (l, .003), (0, .010)], 0, .200, g)], .002, pittura("notte", 0), zq + .004, .0005)
    O.borchia(0, .200, zq + .004, .018, oro_)


@insegna("squinzano_la_gente")
def f():
    """Bar pasticceria: la fila di omini di carta ritagliati che si danno la mano, uno per lettera."""
    strada((3.2, 1.45))
    cols = ("carminio", "arancio", "ocra", "bosco", "petrolio", "blu", "viola")
    for k, (c, l) in enumerate(zip(cols, "LAGENTE")):
        x = -1.230 + .410 * k
        omo = [(-.205, .130), (-.205, .040), (-.110, .050), (-.130, -.160), (-.150, -.440), (-.040, -.440), (0, -.240), (.040, -.440), (.150, -.440), (.130, -.160), (.110, .050), (.205, .040), (.205, .130), (.100, .190), (-.100, .190)]
        if k % 2:
            omo = [(-.205, .130), (-.205, .040), (-.110, .050), (-.100, -.080), (-.180, -.330), (-.070, -.330), (-.070, -.440), (-.020, -.440), (-.012, -.330), (.012, -.330), (.020, -.440), (.070, -.440), (.070, -.330), (.180, -.330), (.100, -.080), (.110, .050), (.205, .040), (.205, .130), (.100, .190), (-.100, .190)]
        a = fusa(spostata(omo, x, 0), spostata(ovale(.108, .120, 36), x, .300), spostata(rett(.08, .1), x, .20), tondo=.012)
        z = pannello(a, pittura(c, .12, lucido=.1), .016, .012 + .006 * (k % 2), smusso=.003)
        piatta(l, LILITA, x, .035, z, None, .200, pittura("panna", .04))
    sul_muro("caffè · aperitivi", LILITA, 0, -.590, 1.30, .130, pittura("cacao", .04))


@insegna("squinzano_carluccio")
def f():
    """Tabaccheria: il pacco di sale da un chilo, quello che si comprava solo dal tabaccaio."""
    strada((3.2, 1.4))
    car = pittura("azzurro", .24, lucido=.1)
    a = rotta(2.60, 1.10, .006, .12, 5)
    z = pannello([(x - .120, y) for x, y in a], car, .076, .010, smusso=.020)
    pannello([(1.17, -.53), (1.42, -.40), (1.42, .40), (1.17, .53)], pittura("blu", .22, lucido=.1), .050, .010, smusso=.014)
    fb = pannello(rett(1.90, .860, .43), pittura("panna", .10, lucido=0), .001, z, x=-.120, smusso=.0002, filo=pittura("carminio", .04), dentro=.024, spesso=.012)
    piatta("Carluccio", SHRIK, -.120, .085, fb, 1.44, .280, pittura("carminio", .06, lucido=0))
    piatta("sali e tabacchi", SHRIK, -.120, -.165, fb, .96, .110, pittura("blu", .02, lucido=0))
    piatta("PESO NETTO 1 KG", OSWALD, -.120, -.320, fb, .62, .056, pittura("blu", 0, lucido=0), peso=600)
    r = random.Random(4)
    sal = liscio((.90, .90, .88), .2, .6, 0)
    for k in range(22):                                                      # i cristalli usciti dall'angolo
        q = r.uniform(.020, .042)
        scatola(q, q, q, sal, 1.10 + r.uniform(-.10, .36), -.590 + abs(r.gauss(0, .035)), .010 + .003 * (k % 7), .005, r.uniform(0, 90))


@insegna("squinzano_caputone")
def f():
    """Bazar: la lampada di Aladino. Si strofina, ed esce il casalingo che cercavi."""
    strada((3.2, 1.5))
    ott = metallo("ottone", .18, .15, .25)
    sagomato([curva([(-.86, .20), (-1.22, .34), (-1.42, .10), (-1.26, -.20), (-.90, -.28)]) , curva([(-.90, .12), (-1.18, .22), (-1.31, .08), (-1.20, -.11), (-.90, -.18)])[::-1]], .040, ott, .012, .014)
    corpo = curva([(-1.02, .160), (-.60, .250), (0, .260), (.60, .240), (.98, .260), (1.28, .420), (1.43, .440), (1.40, .330), (1.16, .060), (.84, -.230), (.40, -.400), (-.40, -.400), (-.86, -.220), (-1.04, 0)])
    z = pannello(corpo, ott, .070, .012, smusso=.036)
    pannello(curva([(-.42, .250), (-.24, .400), (0, .450), (.24, .400), (.42, .250), (0, .230)]), ott, .060, .012, smusso=.024)
    tornito([(0, .060), (.036, .040), (.046, 0), (.020, -.040), (.020, -.070)], ott, 0, .520, .040)
    pannello([(-.26, -.400), (.26, -.400), (.46, -.560), (-.46, -.560)], ott, .056, .012, smusso=.018)
    zt = pannello(cartiglio(1.62, .420), pittura("viola", .05, lucido=.4), .006, z - .001, x=-.090, y=-.050, smusso=.002)
    piatta("Caputone", BERK, -.090, .000, zt, 1.24, .235, pittura("panna", .06), grasso=.002)
    piatta("casalinghi · regali", JOSEFINO, -.090, -.170, zt, .90, .080, pittura("panna", 0), peso=700)


@insegna("squinzano_mirone")
def f():
    """Caffè: due occhi e otto dita che spuntano da sopra il cartello. Chi mira, chi si fa mirare."""
    strada((3.2, 1.55))
    pel = plastica("salmone", .5, .2)
    testa_ = curva([(-.56, 0), (-.54, .30), (-.34, .52), (0, .60), (.34, .52), (.54, .30), (.56, 0)])
    zt = pannello(testa_, pel, .030, .006, smusso=.012)
    for s in (-1, 1):
        zo = pannello(ovale(.150, .175, 40), plastica("bianco", .1, .9), .016, zt - .002, x=s * .190, y=.270, smusso=.006)
        sagomato([spostata(poligono(30, .072), s * .190 + .035, .225)], .003, plastica("nero", .05, 1.), zo, .001)
        sagomato([spostata(poligono(16, .020), s * .190 + .060, .255)], .001, plastica("bianco"), zo + .0035, .0004)
    z = pannello(spostata(rett(2.84, .760, .03), 0, -.270), pittura("petrolio", .18), .030, .062, filo=pittura("ocra", .05), dentro=.032, spesso=.010, smusso=.006)
    for s in (-1, 1):
        for k in range(4):
            scatola(.088, .200, .046, pel, s * (.86 + .098 * k), .100 - .008 * abs(k - 1.5), .070, .022)
    piatta("Mirone", CHANGO, 0, -.250, z, 1.60, .310, pittura("panna", .08))
    piatta("caffè · aperitivi", CHANGO, 0, -.520, z, 1.06, .098, pittura("ocra", .03))


@insegna("squinzano_santuccio_1995")
def f():
    """Pizzeria: la videocassetta dell'inaugurazione, anno 1995."""
    strada((3.2, 1.5))
    ner = plastica("nero", .4, .3)
    z = pannello(rett(2.80, 1.28, .03), ner, .070, .010, smusso=.010)
    for s in (-1, 1):
        zf = pannello(rett(.460, .460, .04), liscio((.012, .012, .014), .1, .9, 0), .002, z, x=s * .940, y=-.260, smusso=.0005)
        sagomato(sposta(anello(.170, .170, .055, 40), s * .940, -.260), .010, plastica("bianco"), zf, .003)
        for k in range(6):
            g = math.radians(60 * k)
            scatola(.050, .020, .010, plastica("bianco"), s * .940 + .100 * math.cos(g), -.260 + .100 * math.sin(g), zf, .003, 60 * k)
        sagomato([spostata(rett(.300, .008), s * .940, -.525)], .004, plastica("ardesia"), z, .001)
    ze = pannello(rett(2.56, .430, .02), pittura("panna", .08, lucido=0), .002, z, y=.330, smusso=.0005)
    for i, c in enumerate(("carminio", "arancio", "giallo", "petrolio")):
        scatola(2.56, .020, .0006, pittura(c, 0), 0, .160 + .022 * i, ze, 0)
    piatta("Santuccio", CAVEAT, -.380, .390, ze + .001, 1.40, .230, pittura("blu", 0, lucido=0))
    piatta("1995", CAVEAT, .800, .385, ze + .001, None, .215, pittura("carminio", 0, lucido=0))
    piatta("pizze", OSWALD, 0, -.120, z, None, .110, pittura("panna", .02), peso=600)
    piatta("rustici", OSWALD, 0, -.275, z, None, .110, pittura("panna", .02), peso=600)
    piatta("panzerotti", OSWALD, 0, -.430, z, None, .110, pittura("panna", .02), peso=600)


@insegna("squinzano_maurizietto")
def f():
    """Parrucchiere: la bomboletta di lacca, che spruzza da quando ha aperto."""
    strada((3.2, 1.2), alone=.03)
    z = pannello(rett(2.00, .660, .05), plastica("fucsia", .15, .9), .080, .010, x=-.420, smusso=.036)
    a = spostata(rett(2.00, .660, .05), -.420, 0)
    ritaglia([[(-1.30, -.4), (-1.22, -.4), (-1.02, .4), (-1.10, .4)], [(-1.16, -.4), (-1.12, -.4), (-.92, .4), (-.96, .4)]], a, pittura("giallo", .04), z, .0006, -.030)
    pannello([(.580, -.280), (.680, -.170), (.680, .170), (.580, .280)], metallo("cromo", .15, .1, .1), .070, .012, smusso=.022)
    pannello(rett(.220, .270, .05), plastica("bianco"), .064, .014, x=.780, smusso=.022)
    r = random.Random(19)
    for k in range(70):
        d = .10 + .46 * math.sqrt(r.random())
        g = math.radians(r.uniform(-30, 30))
        sagomato([ovale(.006 + .016 * d, .006 + .016 * d, 12)], .003, plastica(("bianco", "cipria")[k % 2]), .004 + .001 * (k % 4), .001, .86 + d * math.cos(g), d * math.sin(g))
    piatta("Maurizietto", LOBSTER, -.250, .050, z + .001, 1.42, .280, pittura("bianco", .05))
    piatta("taglio · piega", LOBSTER, -.250, -.205, z + .001, .78, .096, pittura("giallo", .02))


@insegna("squinzano_la_corona")
def f():
    """Fiori: la corona della regina, e al posto delle gemme ci sono i fiori."""
    strada((3.2, 1.7))
    ott = pittura("ocra", .12, lucido=.5)
    a = [(-1.24, -.620), (1.24, -.620), (1.40, .340), (.84, -.020), (.50, .440), (0, .020), (-.50, .440), (-.84, -.020), (-1.40, .340)]
    z = pannello(largo_(a, -.004), ott, .040, .010, smusso=.012)
    fio = (("carminio", "giallo"), ("viola", "ocra"), ("fucsia", "giallo"), ("azzurro", "bianco"))
    for k, (x, y, q) in enumerate(((-1.38, .38, .200), (-.50, .48, .240), (.50, .48, .240), (1.38, .38, .200))):
        for j, g in enumerate((-160, -20)):
            sagomato([goccia(0, 0, q * 1.35, q * .5, g)], .005, pittura("bosco", .06), .046 + .001 * j, .002, x * .985, y)
        for i in range(8):
            sagomato([goccia(0, 0, q, q * .52, 45 * i + 10 * k)], .010, pittura(fio[k][0], .06), .054 + .004 * (i % 2), .003, x * .985, y)
        sagomato([poligono(24, q * .30)], .014, pittura(fio[k][1], .04), .066, .005, x * .985, y)
    scatola(2.50, .040, .012, pittura("bordeaux", .1), 0, -.575, z - .003, .004)
    piatta("La Corona", YESEVA, 0, -.215, z, 1.86, .280, pittura("bordeaux", .08))
    piatta("fiori · piante", YESEVA, 0, -.455, z, 1.04, .105, pittura("bosco", .03))


@insegna("squinzano_f_lli_serino")
def f():
    """Macelleria: il tagliere dei fratelli, coi segni di due coltelli diversi."""
    strada((3.2, 1.35))
    leg = vero("oak_veneer_01", 1.1, tinge=(.86, .64, .38), forza=.5, luce=1.4)
    a = fusa(spostata(rett(2.32, 1.08, .12), -.260, 0), spostata(rett(.700, .300, .15), 1.090, 0), tondo=.05)
    sagomato([a, spostata(poligono(28, .070), 1.290, 0)[::-1]], .050, leg, .010, .014)
    z = .0608
    b = largo_(spostata(rett(2.32, 1.08, .12), -.260, 0), -.070)
    sagomato([b, largo_(b, -.016)[::-1]], .0006, liscio((.26, .13, .05), .8, 0, .2), z, .0001)
    r = random.Random(13)
    for k in range(16):
        s = 1 if k % 2 else -1
        x, y = r.uniform(-1.2, .7), r.choice((-1, 1)) * r.uniform(.33, .41)
        sagomato([coricato([(-.09, .0005), (0, .0028), (.09, .0005)], False)], .0005, liscio((.32, .17, .07), .9, 0, 0), z + .0002, .0001, x, y, s * r.uniform(20, 34))
    piatta("F.lli Serino", SANSITA, -.260, .070, z + .001, 1.94, .320, pittura("carminio", .10, lucido=0))
    piatta("carne · fornello", SANSITA, -.260, -.225, z + .001, 1.10, .125, pittura("cacao", .05, lucido=0))


@insegna("squinzano_da_ciccillo")
def f():
    """Salumeria: il caciocavallo coricato, ancora legato per il collo."""
    strada((3.2, 1.35))
    cro = granuloso((.80, .56, .24), (.70, .44, .16), 7, .003, .55)
    a = curva([(-1.40, 0), (-1.34, .230), (-1.06, .420), (-.50, .500), (.10, .470), (.52, .330), (.74, .140), (.86, .110), (1.00, .220), (1.20, .260), (1.38, .150), (1.42, 0), (1.38, -.150), (1.20, -.260), (1.00, -.220), (.86, -.110), (.74, -.140), (.52, -.330), (.10, -.470), (-.50, -.500), (-1.06, -.420), (-1.34, -.230)])
    z = pannello(a, cro, .080, .010, smusso=.050)
    cor = corda_()
    for k in range(4):
        x = .800 + .034 * k
        tubo([(x, -.135, .030), (x, -.06, z + .006), (x, .06, z + .006), (x, .135, .030)], .015, cor)
    tubo([(.85, .120, .050), (.80, .340, .050), (.92, .560, .040), (1.02, .560, .040), (.98, .340, .050), (.88, .120, .050)], .012, cor)
    bru = pittura("bordeaux", .10, lucido=0)
    piatta("Da Ciccillo", LOBSTER, -.390, .070, z + .001, 1.50, .320, bru)
    piatta("carne · salumi · formaggi", LOBSTER, -.390, -.200, z + .001, 1.14, .098, bru)


@insegna("squinzano_la_rete")
def f():
    """Pescheria: la rete stesa coi sugheri, e dentro ci è rimasto il nome."""
    strada((3.2, 1.55))
    fil = corda_((.34, .42, .40))
    z = pannello(rett(2.66, .960, .02), pittura("petrolio", .20), .020, .010, y=-.080, smusso=.004)
    y0 = lambda x: .470 - .050 * math.cos(2.2 * x)
    p = .118
    for s in (-1, 1):
        for k in range(-18, 19):                                              # le maglie, tese un po' storte
            pt = [(x, k * p * 1.0 + s * (x * .92)) for x in (-1.40 + .10 * i for i in range(29))]
            pt = [(x, y - .08) for x, y in pt if -.62 < y < y0(x) + .08]
            if len(pt) > 2:
                tubo([(x, y, .040) for x, y in pt], .0042, fil)
    tubo([(x, y0(x), .046) for x in (-1.44 + .12 * i for i in range(25))], .014, corda_())
    for k in range(9):
        x = -1.28 + .32 * k
        tornio_x([(0, -.075), (.050, -.070), (.060, 0), (.050, .070), (0, .075)], granuloso((.60, .38, .20), (.44, .26, .12), 30, .004, .9), x, y0(x), .056)
    scritta("LA RETE", PAYTONE, 0, -.010, .052, 2.10, .350, pittura("panna", .10), d=.030, smusso=.005)
    zt = pannello(rett(2.00, .170, .02), pittura("ocra", .14), .012, .052, y=-.420, smusso=.003)
    piatta("pesce fresco · gastronomia", PAYTONE, 0, -.415, zt, 1.70, .098, pittura("notte", .03))


@insegna("squinzano_edisone")
def f():
    """Arredamento: il tavolo di casa con due sedie e la lampada accesa sopra. Il nome fa da tovaglia."""
    strada((3.2, 1.75), sole=.8, alone=.14)
    leg = vero("oak_veneer_01", .9, tinge=(.62, .38, .18), forza=.55, luce=1.2)
    scatola(2.10, .070, .090, leg, 0, .010, .010, .010)
    for s in (-1, 1):
        scatola(.080, .680, .060, leg, s * .960, -.360, .010, .012)
        scatola(.060, 1.060, .050, leg, s * 1.400, -.170, .010, .012)
        scatola(.360, .060, .070, leg, s * 1.250, -.330, .010, .010)
        scatola(.050, .360, .050, leg, s * 1.090, -.520, .010, .010)
    z = pannello([(-.98, -.030), (.98, -.030), (.94, -.500)] + [(.94 - 1.88 * k / 40, -.500 - .018 * abs(math.sin(math.pi * k / 4))) for k in range(1, 41)], stoffa("panna"), .020, .080, smusso=.006)
    piatta("Edisone", RIGHTEOUS, 0, -.190, z, 1.46, .240, pittura("petrolio", .05, lucido=0))
    piatta("mobili · arredo", RIGHTEOUS, 0, -.400, z, .86, .092, pittura("mattone", .02, lucido=0))
    tubo([(0, .840, .050), (0, .560, .050)], .008, metallo("ferro"))
    LUCI.append(sagomato([lunetta(.300, .100)], .010, acceso((1., .78, .38), 2.2), .030, .003, 0, .270, 180))
    pannello([(-.340, .310), (.340, .310), (.100, .570), (-.100, .570)], pittura("arancio", .10, lucido=.5), .080, .010, smusso=.016)


costruisci_tutte()
