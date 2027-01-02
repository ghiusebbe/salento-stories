"""Le insegne di Gallipoli, prima parte (quarantacinquesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("gallipoli_trattoria_molo_antico")
def f():
    """Osteria: il molo di legno: il nome è sulle assi, sotto ci sono i pali e l'acqua."""
    strada((3.2, 1.85))
    le = vero("wood_table_worn", 1., tinge=(.62, .42, .26), luce=1.3)
    pa = vero("wood_table_worn", .7, tinge=(.40, .26, .16), luce=1.2)
    for u in (-1.180, -.400, .400, 1.180):
        pannello(rett(.150, 1.500, .03), pa, .100, .012, x=u, y=-.080, smusso=.036)
        pannello(ovale(.095, .036, 22), pa, .110, .012, x=u, y=.680, smusso=.018)
    for k in range(4):
        z = pannello(rett(2.860, .215, .015), le, .060, .070 + .0015 * (k % 2), y=.430 - .224 * k, smusso=.014)
    piatta("Trattoria", BERK, -.740, .330, .1315, 1.060, .220, pittura("crema", .02))
    piatta("Molo Antico", BERK, .060, .000, .1315, 2.240, .330, pittura("giallo", .02))
    for j, (c, y) in enumerate((("celeste", -.400), ("azzurro", -.500))):
        o = [(-1.440 + 2.880 * k / 60, y + .030 * math.sin(k * .8 + 2 * j)) for k in range(61)]
        z = pannello(gi(o + [(1.440, -.840), (-1.440, -.840)]), pittura(c, .03, lucido=.9), .060, .140 + .020 * j, smusso=.012)
    piatta("cucina salentina", OSWALD, 0, -.690, z, 1.340, .140, pittura("crema", 0))
    for u, v, g in ((1.160, -.540, 0),):
        pannello(gi(spostata(curva([(-.120, 0), (0, .050), (.100, 0), (0, -.050)]), u - .05, v - .14, g)), pittura("arancio", 0, lucido=.6), .016, z, smusso=.006)
        pannello(gi([(u - .150, v - .140), (u - .220, v - .080), (u - .220, v - .200)]), pittura("arancio", 0, lucido=.6), .014, z, smusso=.005)
    tubo([(.700, .600, .100), (.760, .720, .090), (1.000, .700, .100), (1.080, .640, .130)], .018, corda_())


@insegna("gallipoli_il_tramondo")
def f():
    """Ristorante: il sole che cala nel mare di Gallipoli, a strisce, come sulle cartoline."""
    strada((3.2, 1.9))
    c = [("giallo", .860), ("ocra", .680), ("arancio", .500), ("mattone", .320)]
    for k, (n, r1) in enumerate(c):
        a = [(r1 * math.cos(math.radians(g)), -.020 + r1 * math.sin(math.radians(g))) for g in range(0, 181, 5)]
        pannello(gi(a), pittura(n, .03, lucido=.5), .050, .012 + .014 * k, smusso=.014)
    for s in (-1, 1):
        for k, (y, l) in enumerate(((.160, .30), (.360, .22), (.560, .14))):
            pannello(rett(l, .050, .022), pittura("arancio", .02), .030, .012, x=s * (1.060 + .03 * k), y=y, smusso=.014)
    figura_("sailboat", .700, .200, .090, .300, pittura("bordeaux", 0), d=.020)
    for j, (n, y) in enumerate((("azzurro", .020), ("blu", -.100))):
        o = [(-1.440 + 2.880 * k / 60, y + .026 * math.sin(k * .8 + j * 2)) for k in range(61)]
        z = pannello(gi(o + [(1.440, -.840), (-1.440, -.840)]), pittura(n, .04, lucido=.9), .070, .070 + .024 * j, smusso=.014)
    piatta("Il Tramonto", PLAYBALL, 0, -.370, z, 2.100, .360, pittura("crema", 0))
    piatta("cucina salentina", YESEVA, 0, -.690, z, 1.300, .130, pittura("giallo", 0))


@insegna("gallipoli_pizzeria_il_tramondo")
def f():
    """Ristorante: qui a tramontare nel mare è la pizza: bordo d'oro e riflessi di pomodoro."""
    strada((3.2, 1.9))
    cr = granuloso((.88, .60, .26), (.64, .36, .12), 7, .010, .8)
    an = lambda r1, y0=-.040: gi([(r1 * math.cos(math.radians(g)), y0 + r1 * math.sin(math.radians(g))) for g in range(0, 181, 4)])
    pannello(an(.880), cr, .100, .012, smusso=.044)
    z = pannello(an(.760), granuloso((.84, .22, .08), (.70, .14, .04), 14, .003, .4), .010, .104, smusso=.002)
    for k, (u, v) in enumerate(((-.460, .200), (-.200, .440), (.160, .520), (.440, .260), (.040, .220), (-.560, .040), (.600, .060))):
        pannello(spostata(ovale(.090, .070, 20), u, v, 31 * k), pittura("crema", 0, lucido=.6), .014, z - .001, smusso=.006)
    for u, v, g in ((-.300, .260, 30), (.280, .420, -40), (-.020, .400, 80), (.240, .120, 10)):
        pannello(gi(spostata(curva([(-.080, 0), (0, .040), (.080, 0), (0, -.040)]), u, v, g)), pittura("bosco", 0), .010, z + .003, smusso=.004)
    for s in (-1, 1):
        figura_("seagull", s * 1.120, .520, .012, .360, pittura("bianco", .02), d=.020)
    for j, (n, y) in enumerate((("celeste", .030), ("azzurro", -.090))):
        o = [(-1.440 + 2.880 * k / 60, y + .026 * math.sin(k * .8 + j * 2)) for k in range(61)]
        z = pannello(gi(o + [(1.440, -.840), (-1.440, -.840)]), pittura(n, .04, lucido=.9), .060, .110 + .020 * j, smusso=.014)
    piatta("Pizzeria Il Tramonto", LOBSTER, 0, -.370, z, 2.560, .300, pittura("crema", 0))
    piatta("cucina salentina", LOBSTER, 0, -.690, z, 1.240, .135, pittura("giallo", 0))


@insegna("gallipoli_federe")
def f():
    """Gelateria: la federa ricamata col nome, e il gelato che ci ha appoggiato la testa."""
    strada((3.2, 1.85))
    st = stoffa("crema")
    a = gi(curva([(-1.400, .060), (-1.300, .120), (0, .060), (1.300, .120), (1.400, .060), (1.360, -.340), (1.400, -.760), (1.300, -.820), (0, -.760), (-1.300, -.820), (-1.400, -.760), (-1.360, -.340)], True, 8))
    z = pannello(a, st, .140, .014, smusso=.060)
    for s in (-1, 1):
        tubo([(s * 1.220, .030, z - .010), (s * 1.190, -.340, z), (s * 1.220, -.700, z - .010)], .008, pittura("rosa", 0))
    piatta("Federe", LECKERLI, 0, -.260, z, 1.560, .330, pittura("fucsia", .0))
    piatta("gelati · spumoni", LECKERLI, 0, -.600, z, 1.300, .140, pittura("bordeaux", 0))
    X, Y = -.120, .420
    ci = granuloso((.86, .62, .32), (.72, .46, .18), 14, .004, .7)
    pannello(gi([(X + .100, Y + .190), (X + .100, Y - .190), (X + .880, Y + .020)]), ci, .100, .030, smusso=.030)
    for k in range(4):
        u = X + .180 + .150 * k
        h = .170 * (1 - (u - X - .1) / .78)
        tubo([(u, Y + .010 - h, .124), (u + .050, Y + .010 + h, .124)], .006, pittura("marrone", 0), morbido=False)
    z = pannello(poligono(50, .300), pittura("rosa", 0, lucido=.7), .140, .040, x=X - .120, y=Y, smusso=.056)
    for k, g in enumerate((62, 30, 0, -30, -62)):
        pannello(poligono(24, .090), pittura("rosa", 0, lucido=.7), .110, .044 + .001 * k, x=X - .120 + .260 * math.cos(math.radians(g)), y=Y + .260 * math.sin(math.radians(g)), smusso=.036)
    for s in (-1, 1):
        segno([(X - .170, Y + s * .100 + .045), (X - .200, Y + s * .100), (X - .170, Y + s * .100 - .045)], .016, pittura("bordeaux", 0), z)
    segno([(X - .080, Y + .060), (X - .050, Y), (X - .080, Y - .060)], .018, pittura("bordeaux", 0), z)
    for k, (u, v, h) in enumerate(((-.640, .600, .110), (-.800, .690, .140), (-1.000, .770, .170))):
        piatta("z", LILITA, u, v, .012, None, h, pittura("azzurro", 0))


@insegna("gallipoli_del_viale")
def f():
    """Trattoria: il viale alberato: gli alberi sono broccoli, la strada è una tagliatella."""
    strada((3.2, 1.85))
    z = pannello(rett(2.860, 1.000, .03), pittura("celeste", .04, lucido=.3), .030, .012, y=.360, smusso=.010)
    pannello(gi([(-1.420, -.120)] + curva([(-1.420, .240), (-.700, .330), (0, .290), (.700, .340), (1.420, .230)], False, 8) + [(1.420, -.120)]), pittura("verde", .03, lucido=.2), .014, z - .001, smusso=.004)
    st = pittura("giallo", .02, lucido=.6)
    pannello(gi([(-.460, -.130), (.460, -.130), (.050, .300), (-.050, .300)]), st, .022, z + .008, smusso=.008)
    for k in range(4):
        u = -.300 + .200 * k
        tubo([(u, -.120, z + .030), (u * .12, .290, z + .030)], .005, pittura("ocra", 0), morbido=False)
    br = granuloso((.16, .42, .14), (.09, .28, .08), 18, .012, .9)
    for j, (u, y, q) in enumerate(((.170, .400, .30), (.340, .440, .50), (.620, .490, .76), (1.060, .500, 1.10))):
        for s in (-1, 1):
            zz = z + .016 + .012 * j + (.0006 if s > 0 else 0)
            pannello(gi([(s * u - .070 * q, y - .380 * q), (s * u + .070 * q, y - .380 * q), (s * u + .100 * q, y), (s * u - .100 * q, y)]), pittura("salvia", .03), .030, zz, smusso=.012)
            for i, (a, b, c) in enumerate(((-.170, .020, .130), (.170, .020, .130), (0, .100, .170), (-.110, .150, .120), (.110, .150, .120))):
                pannello(poligono(24, c * q), br, .050, zz + .010 + .0012 * i, x=s * u + a * q, y=y + b * q, smusso=.022 * min(1, q + .2))
    targa(0, -.540, 2.860, .660, "bosco", "ocra", (("Del Viale", YESEVA, .085, 1.660, .270, "crema"), ("cucina salentina", YESEVA, -.200, 1.240, .125, "giallo")), legno=True)


@insegna("gallipoli_labolatori_urbani")
def f():
    """Bar: la città in provetta: i palazzi sono tubi da laboratorio pieni di aperitivi."""
    strada((3.2, 1.85))
    for k, (h, c) in enumerate(((.620, "arancio"), (.860, "fucsia"), (.500, "giallo"), (.980, "azzurro"), (.720, "carminio"), (.560, "verde"), (.900, "ocra"), (.660, "viola"))):
        x = -1.190 + .340 * k
        y0 = -.200
        ve = liscio((.84, .92, .94), .04, 1., 0)
        zz = pannello(gi(raccorda([(x - .120, y0 + h), (x, y0 + h), (x + .120, y0 + h), (x + .120, y0), (x - .120, y0)], .004)), ve, .070, .030, smusso=.024)
        pannello(rett(.280, .046, .02), ve, .084, .030, x=x, y=y0 + h, smusso=.020)
        l = h * .74
        zl = pannello(rett(.180, l, .01), pittura(c, 0, lucido=1.), .004, zz - .0005, x=x, y=y0 + l / 2 + .04, smusso=.001)
        for j in range(int(l / .130)):
            for s in (-1, 1):
                sagomato([rett(.046, .060, .004)], .002, pittura("crema" if (j * 3 + k + s) % 4 else "notte", 0), zl, .0005, x + s * .042, y0 + .130 + .125 * j)
    pannello(rett(2.820, .110, .02), vero("oak_veneer_01", .7, tinge=(.74, .52, .30), luce=1.1), .140, .014, y=.020, smusso=.024)
    targa(0, -.480, 2.840, .760, "notte", "crema", (("Laboratori Urbani", AUDIO, .100, 2.380, .210, "crema"), ("caffè · aperitivi", AUDIO, -.215, 1.440, .125, "giallo")), z=.030)


costruisci_tutte()
