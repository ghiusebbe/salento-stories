"""Le insegne di Copertino, prima parte (quarantatreesimo giro, gennaio 2027): una funzione per insegna.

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


def targa(x, y, w, h, fondo, filo, righe, legno=False, r=.05, z=.010, d=.034):
    """La targa col filo dipinto e le sue righe: (testo, carattere, quanto sta su, larghezza, altezza, colore)."""
    zt = pannello(rett(w, h, r), pittura(fondo, .13, lucido=.35, legno=legno), d, z, x=x, y=y, filo=pittura(filo, .05), dentro=.030, spesso=.012, smusso=.008)
    for t, c, dy, larg, alt, colore in righe:
        piatta(t, c, x, y + dy, zt, larg, alt, pittura(colore, .04))
    return zt


def stella(x, y, punte, r1, r2, gira=90):
    """Una stella a punte: r1 fuori, r2 nelle rientranze."""
    return [(x + (r1 if j % 2 == 0 else r2) * math.cos(math.radians(gira + 180 * j / punte)), y + (r1 if j % 2 == 0 else r2) * math.sin(math.radians(gira + 180 * j / punte))) for j in range(2 * punte)]


def occhi(x, y, passo, q, z, guarda=(0, 0)):
    """Due occhi tondi: q il raggio, passo la mezza distanza, guarda dove stanno le pupille."""
    for s in (-1, 1):
        sagomato([poligono(28, q)], .006, pittura("bianco", 0), z, .001, x + s * passo, y)
        sagomato([poligono(20, q * .5)], .004, pittura("nero", 0), z + .006, .001, x + s * passo + guarda[0], y + guarda[1])


def segno(punti, largo, mat, z, d=.004):
    """Una riga dipinta, morbida, che passa per i punti."""
    sagomato([gi(riga(curva(punti, False, 6), largo))], d, mat, z, .0008)


@insegna("copertino_venerdi")
def f():
    """Parrucchiere: il foglio del calendario, col venerdì cerchiato e l'angolo già sforbiciato."""
    strada((3.2, 1.85))
    z = pannello(gi([(-1.360, .620), (1.360, .620), (1.360, -.480), (1.060, -.820), (-1.360, -.820)]), pittura("crema", .06, lucido=.2), .034, .012, smusso=.008)
    pannello(gi([(1.350, -.480), (1.060, -.810), (1.130, -.500)]), pittura("tortora", 0), .020, z, smusso=.006)
    zt = pannello(rett(2.740, .300, .02), pittura("bosco", .05, lucido=.5), .060, .012, y=.600, smusso=.016)
    for k in range(9):
        u = -1.200 + .300 * k
        sagomato([poligono(16, .030)], .002, pittura("nero", 0), zt, .0005, u, .560)
        tubo([(u, .560, zt + .006), (u, .640, zt + .040), (u, .760, zt + .010), (u, .800, .040)], .014, metallo("acciaio", .1))
    for k, t in enumerate(("LUN", "MAR", "MER", "GIO", "VEN", "SAB", "DOM")):
        u = -1.140 + .380 * k
        piatta(t, OSWALD, u, .340, z, None, .100, pittura("carminio" if t == "VEN" else "grigio", 0))
    tubo([(.380 + .190 * math.cos(math.radians(g)) * (1 + .0006 * g), .335 + .115 * math.sin(math.radians(g)) * (1 + .0005 * g), z + .003) for g in range(20, 400, 14)], .010, pittura("carminio", 0))
    piatta("Venerdì", SHRIK, -.100, -.090, z, 1.96, .440, pittura("bosco", .03))
    piatta("taglio · piega", SHRIK, -.100, -.580, z, 1.30, .150, pittura("mattone", .02))


@insegna("copertino_edu_restaurant")
def f():
    """Ristorante: la lavagna della maestra, col compito per casa: due primi più due secondi."""
    strada((3.2, 1.85))
    le = vero("wood_table_worn", 1., tinge=(.58, .36, .20), luce=1.3)
    z = pannello(rett(2.800, 1.480, .02), le, .050, .012, y=.080, smusso=.020)
    zl = pannello(rett(2.600, 1.280, .01), granuloso((.06, .17, .12), (.09, .21, .15), 4, .001, .9), .006, z, y=.080, smusso=.002)
    ge = pittura("crema", 0, lucido=.05)
    piatta("Edu Restaurant", CAVEAT, 0, .400, zl, 2.20, .320, ge, grasso=.006)
    piatta("cucina salentina", CAVEAT, -.300, .060, zl, 1.40, .170, pittura("giallo", 0, lucido=.05), grasso=.004)
    piatta("2 primi + 2 secondi = 1 pisolino", CAVEAT, -.160, -.270, zl, 2.00, .130, ge, grasso=.003)
    tubo([(-1.060, .220, zl), (-.300, .200, zl), (.600, .225, zl)], .006, ge)
    for a in (((.820, .100), (.820, -.060)), ((.900, .100), (.900, -.060)), ((.980, .100), (.980, -.060)), ((1.060, .100), (1.060, -.060))):
        tubo([(u, v, zl) for u, v in a], .006, ge, morbido=False)
    tubo([(.790, -.010, zl + .004), (1.090, .050, zl + .004)], .006, ge, morbido=False)
    pannello(rett(2.700, .060, .015), le, .130, .012, y=-.690, smusso=.020)
    pannello(rett(.300, .110, .02), stoffa("carminio"), .090, .020, x=-.900, y=-.605, smusso=.024)
    for k, c in enumerate(("bianco", "giallo", "celeste")):
        pannello(rett(.150, .034, .012), pittura(c, 0, lucido=.1), .034, .090, x=-.480 + .190 * k, y=-.643, smusso=.012)
    pannello(gi(curva([(1.000, -.420), (1.080, -.390), (1.170, -.450), (1.150, -.600), (1.050, -.665), (1.000, -.650), (.950, -.665), (.850, -.600), (.830, -.450), (.920, -.390)])), pittura("rosso", .02, lucido=.9), .100, .066, smusso=.040)
    tubo([(1.000, -.420, .130), (1.020, -.320, .130)], .012, pittura("marrone", 0))
    pannello(spostata(ovale(.070, .030, 18), 1.090, -.330, 24), pittura("verde", 0), .012, .124, smusso=.004)


@insegna("copertino_ciokku_cafe")
def f():
    """Caffè: la tavoletta scartata a metà, e ogni quadretto è una lettera."""
    strada((3.2, 1.7))
    ci = pittura("cacao", .02, lucido=.8)
    pannello(rett(2.560, .860, .04), ci, .050, .012, x=-.060, y=.260, smusso=.018)
    for k, t in enumerate("CIOKKU"):
        x = -1.120 + .424 * k
        a = rett(.380, .740, .03)
        z = pannello(a, ci, .050, .060, x=x, y=.260, smusso=.030)
        piatta(t, LILITA, x, .260, z, None, .360, pittura("crema", .0))
    ca = metallo("oro", .5, .1, .1)
    o = [(-1.420 + 2.840 * k / 40, .020 - .070 * (k % 2) - .10 * math.sin(k * .25)) for k in range(41)]
    pannello(gi(o + [(1.420, -.760), (-1.420, -.760)]), ca, .110, .016, smusso=.014)
    o = [(-1.420 + 2.840 * k / 40, -.110 - .020 * math.sin(k * .8)) for k in range(41)]
    z = pannello(gi(o + [(1.430, -.740), (-1.430, -.740)]), pittura("fucsia", .05, lucido=.4), .024, .124, smusso=.008)
    piatta("Cafè", LECKERLI, -.820, -.440, z, None, .270, pittura("crema", 0))
    piatta("caffè · cornetti · pasticciotti", OSWALD, .480, -.440, z, 1.56, .130, pittura("giallo", 0))


@insegna("copertino_old_kiccen")
def f():
    """Ristorante: la cucina economica della nonna, di ghisa: il nome è sullo sportello del forno."""
    strada((3.2, 1.85))
    gh = pittura("notte", .08, lucido=.6)
    ot = metallo("ottone", .15, .1, .1)
    for s in (-1, 1):
        pannello(gi(curva([(s * 1.120, -.660), (s * 1.300, -.660), (s * 1.340, -.860), (s * 1.220, -.870), (s * 1.160, -.780)])), gh, .110, .014, smusso=.030)
    z = pannello(rett(2.680, 1.040, .05), gh, .120, .016, y=-.170, smusso=.030)
    pannello(rett(2.860, .110, .03), pittura("ardesia", .05, lucido=.7), .160, .014, y=.370, smusso=.030)
    tubo([(-1.340, .220, .190), (1.340, .220, .190)], .020, ot, morbido=False)
    zf = pannello(rett(1.820, .700, .04), pittura("crema", .08, lucido=.8), .024, z - .002, filo=pittura("blu", 0), dentro=.030, spesso=.014, x=-.260, y=-.240, smusso=.010)
    piatta("Old Kiccen", BERK, -.260, -.160, zf, 1.50, .250, pittura("blu", .04))
    piatta("ciceri e tria · orecchiette", OSWALD, -.260, -.440, zf, 1.52, .125, pittura("bordeaux", 0))
    pannello(rett(.460, .300, .03), pittura("ardesia", .05, lucido=.6), .020, z, x=.990, y=-.060, smusso=.008)
    LUCI.append(sagomato([rett(.060, .200, .02)], .006, acceso((1., .36, .06), 1.2), z + .020, .002, .870, -.060))
    for k in range(1, 4):
        LUCI.append(sagomato([rett(.060, .200, .02)], .006, acceso((1., .36, .06), 1.2), z + .020, .002, .870 + .080 * k, -.060))
    pannello(rett(.460, .240, .03), pittura("ardesia", .05, lucido=.6), .020, z, x=.990, y=-.440, smusso=.008)
    pannello(rett(.200, .036, .015), ot, .030, z + .018, x=.990, y=-.400, smusso=.012)
    ra = metallo("rame", .1, .1, .1)
    pannello(rett(.620, .330, .05), ra, .150, .016, x=-.720, y=.590, smusso=.040)
    pannello(rett(.680, .050, .02), ra, .160, .016, x=-.720, y=.760, smusso=.022)
    pannello(poligono(20, .040), ot, .060, .060, x=-.720, y=.820, smusso=.018)
    for s in (-1, 1):
        tubo([(-.720 + s * .300, .660, .090), (-.720 + s * .400, .660, .090), (-.720 + s * .400, .560, .090), (-.720 + s * .300, .560, .090)], .016, ot)
    pannello(rett(.220, .520, .02), gh, .120, .012, x=1.020, y=.640, smusso=.036)
    for k, u in enumerate((-.1, .1)):
        tubo([(.160 + u, .500, .050), (.200 + u, .580, .050), (.130 + u, .680, .050), (.190 + u, .790, .050)], .018, pittura("bianco", 0))


@insegna("copertino_centlal_bar")
def f():
    """Bar: la linea della metropolitana, con una fermata sola che conta: quella del caffè."""
    strada((3.2, 1.05))
    z = pannello(rett(2.880, .920, .05), pittura("crema", .06, lucido=.8), .036, .012, filo=pittura("marrone", 0), dentro=.034, spesso=.014, smusso=.010)
    ca = pittura("carminio", 0, lucido=.6)
    scatola(2.560, .050, .006, ca, 0, .250, z, .002)
    for k, u in enumerate((-1.160, -.820, -.480, .480, .820, 1.160)):
        pannello(poligono(28, .060), ca, .010, z + .001, x=u, y=.250, smusso=.003)
        sagomato([poligono(24, .038)], .003, pittura("bianco", 0), z + .011, .001, u, .250)
    pannello(poligono(50, .170), ca, .014, z + .001, x=0, y=.250, smusso=.005)
    zc = pannello(poligono(50, .140), pittura("bianco", 0, lucido=.8), .006, z + .014, x=0, y=.250, smusso=.002)
    figura_("coffee-cup", 0, .250, zc, .190, pittura("marrone", 0), d=.006)
    piatta("Central Bar", ALFA, 0, -.080, z, 2.060, .230, pittura("marrone", .02))
    piatta("caffè · cornetti · pasticciotti", OSWALD, 0, -.315, z, 1.900, .110, pittura("carminio", 0))


@insegna("copertino_de_paolinis")
def f():
    """Ottica: il tabellone per la vista: il nome si legge riga per riga, se ci riesci."""
    strada((3.2, 1.85))
    z = pannello(rett(2.300, 1.720, .03), pittura("bianco", .03, lucido=.6), .060, .012, filo=pittura("nero", 0), dentro=.040, spesso=.012, smusso=.014)
    ne = pittura("nero", 0)
    for t, y, h, p in (("D E", .560, .340, .0), ("P A O L I", .140, .260, .0), ("N I S", -.200, .200, .0)):
        piatta(t, ALFA, -.100, y, z, None, h, ne)
    scatola(1.700, .012, .003, pittura("carminio", 0), -.100, -.370, z, 0)
    piatta("occhiali · lenti", ALFA, .070, -.480, z, 1.200, .130, pittura("carminio", 0))
    piatta("se leggi qui, sei già a posto", OSWALD, .300, -.690, z, 1.100, .080, ne)
    for k, (t, y) in enumerate((("1/10", .560), ("5/10", .140), ("8/10", -.200), ("10/10", -.490))):
        piatta(t, OSWALD, .960, y, z, None, .070, pittura("grigio", 0))
    oc = plastica("carminio", .05, 1.)
    for s in (-1, 1):
        sagomato([spostata(ovale(.250, .190, 40), -.990 + s * .270, -.690), spostata(ovale(.200, .140, 40), -.990 + s * .270, -.690)[::-1]], .040, oc, z + .020, .014)
    tubo([(-1.050, -.670, z + .050), (-.990, -.640, z + .055), (-.930, -.670, z + .050)], .020, oc)


costruisci_tutte()
