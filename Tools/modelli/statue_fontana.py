"""
Le figure delle fontane (Tools/modelli/fontane.py): per la Fontana dell'Armonia di Lecce gli scudi, le volute e la coppia di bronzo in cima; per
quella di piazza San Nicola a Corigliano la donna di pietra col braccio alzato.
Nella fontana vera le due figure sono nude: qui portano una tunica e una veste lunga, scelta del gioco. Figure generiche, nessun volto vero.
"""
import math

import scultura


def _posto(ang, r, lato, z):
    """punto a raggio r, spostato di `lato` metri lungo la tangente."""
    c, s = math.cos(ang), math.sin(ang)
    return r * c - lato * s, r * s + lato * c, z


def scudo(facce, ang, stemma, larga=1.0):
    """targa accartocciata appoggiata alla gola del piedistallo: con lo stemma (corona, albero e lupa) o con righe di scritta che non si leggono."""
    giro = [(-.15, 1.62), (-.20, 1.55), (-.16, 1.47), (-.19, 1.30), (-.21, 1.14), (-.13, 1.08), (0, 1.03), (.13, 1.08), (.21, 1.14), (.19, 1.30), (.16, 1.47), (.20, 1.55), (.15, 1.62), (0, 1.65)]
    giro = [(x * larga, z) for x, z in giro]

    def r(z):
        return 1.035 + 0.14 * max(0.0, (1.36 - z) / 0.33) ** 2 + 0.02 * max(0.0, (z - 1.5) / .12)
    n = len(giro)
    v = [_posto(ang, r(z) + .035, x, z) for x, z in giro] + [_posto(ang, r(z) - .10, x, z) for x, z in giro] + [_posto(ang, r(1.36) + .05, 0, 1.36)]
    f = [((i + 1) % n, i, 2 * n) for i in range(n)] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    facce("bronzo", v, f)

    def dado(x, z, lx, lz, su=.03):
        x, lx = x * larga, lx * larga
        q = [_posto(ang, r(z) + d, x + a * lx / 2, z + b * lz / 2) for d in (.02, .035 + su) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        facce("bronzo", q, [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    if stemma:
        dado(0, 1.51, .20, .035)
        for x in (-.08, 0, .08):
            dado(x, 1.55, .04, .045)
        for x, z, l, a in ((0, 1.40, .17, .06), (0, 1.35, .22, .06), (0, 1.27, .03, .12), (.02, 1.20, .16, .05), (.09, 1.23, .05, .05), (-.04, 1.16, .02, .05), (.07, 1.16, .02, .05)):
            dado(x, z, l, a, .022)
    else:
        for k in range(8):
            dado(0, 1.53 - .052 * k, (.20, .24, .22, .16, .26, .20, .10, .18)[k], .020, .010)


def voluta(tubo, ang):
    """rotolo di marmo in cima alla gola, con le due chiocciole ai capi."""
    p = [_posto(ang, 1.02 + .03 * math.cos(k * math.pi / 2), .20 * k, 1.57 - .02 * abs(k)) for k in (-1, -.5, 0, .5, 1)]
    tubo("marmo_bruno", p, [.075, .050, .062, .050, .075], 8)


def coppia(z):
    """i due che si guardano, uno di fronte all'altra: (materiale, vertici, facce), coi piedi alla quota z."""
    a, b = -.19, .17
    lui = [("c", (a - .05, .045, s * .09), (a + .13, .035, s * .10), .045, .034) for s in (-1, 1)]
    lui += [q for s in (-1, 1) for q in (("c", (a - .01, .08, s * .09), (a + .02, .50, s * .09), .055, .070), ("c", (a + .02, .50, s * .09), (a, .90, s * .08), .070, .095))]
    lui += [("t", (a, .66, 0), (a, .98, 0), .205, .150), ("c", (a, .95, 0), (a + .01, 1.20, 0), .140, .150), ("u", (a + .015, 1.31, 0), (.125, .17, .195)),
            ("c", (a, 1.43, -.16), (a, 1.43, .16), .072, .072), ("c", (a + .01, 1.45, 0), (a + .035, 1.57, 0), .056, .052),
            ("u", (a + .045, 1.665, 0), (.094, .122, .080)), ("u", (a + .010, 1.705, 0), (.095, .100, .090)), ("u", (a + .140, 1.655, 0), (.020, .026, .014)),
            ("t", (a, .965, 0), (a, 1.005, 0), .160, .160)]
    for s in (-1, 1):
        lui += [("c", (a, 1.42, s * .195), (a + .10, 1.19, s * .235), .056, .046), ("c", (a + .10, 1.19, s * .235), (a + .34, 1.17, s * .155), .044, .034), ("u", (a + .37, 1.17, s * .125), (.050, .030, .040))]
    for k in range(9):                                                    # pieghe della tunica
        t = 2 * math.pi * k / 9 + .2
        lui.append(("c", (a + .145 * math.cos(t), .98, .145 * math.sin(t)), (a + .205 * math.cos(t), .665, .205 * math.sin(t)), .010, .022))
    lei = [("t", (b, .02, 0), (b, .50, 0), .235, .175), ("t", (b, .50, 0), (b, .98, 0), .175, .118), ("c", (b, .98, 0), (b, 1.20, 0), .112, .118),
           ("u", (b - .015, 1.24, 0), (.112, .130, .150)), ("c", (b, 1.355, -.135), (b, 1.355, .135), .058, .058), ("c", (b - .01, 1.37, 0), (b - .035, 1.48, 0), .046, .043),
           ("u", (b - .045, 1.575, 0), (.086, .112, .074)), ("u", (b - .010, 1.610, 0), (.092, .095, .086)), ("u", (b + .085, 1.585, 0), (.052, .056, .056)), ("u", (b - .132, 1.565, 0), (.016, .022, .012)),
           ("t", (b, .985, 0), (b, 1.02, 0), .128, .128)]
    for s in (-1, 1):
        lei += [("c", (b, 1.35, s * .165), (b - .14, 1.27, s * .245), .047, .040), ("c", (b - .14, 1.27, s * .245), (b - .33, 1.42, s * .175), .038, .031), ("u", (b - .355, 1.455, s * .145), (.040, .030, .040))]
    for k in range(13):
        t = 2 * math.pi * k / 13
        lei.append(("c", (b + .115 * math.cos(t), .97, .115 * math.sin(t)), (b + .235 * math.cos(t + .10), .03, .235 * math.sin(t + .10)), .008, .030))
    out = []
    for nome, pezzi in (("lui", lui), ("lei", lei)):
        v, f = scultura.scolpisci("armonia_" + nome, pezzi, 0.0155, 2100, 2)
        v = [(x, d, z + h) for x, h, d in v]                              # x, z, d -> x, y, z
        out.append(("bronzo", v, f))
    return out


def donna(z, verso):
    """la figura di pietra in cima alla fontana di Corigliano: donna panneggiata, un braccio alzato con una fiaccola, l'altro piegato sul fianco. `verso` =
    da che parte guarda (gradi da est); dalla foto si legge la posa, non il viso."""
    q = [("t", (0, .0, 0), (0, .06, 0), .20, .20), ("t", (0, .05, 0), (.01, .48, 0), .175, .150), ("t", (.01, .48, 0), (.02, .82, 0), .150, .110), ("c", (.02, .80, 0), (.015, 1.00, 0), .105, .100),
         ("u", (.01, 1.05, .015), (.120, .115, .095)), ("c", (-.115, 1.13, 0), (.115, 1.15, 0), .050, .050), ("c", (0, 1.15, 0), (0, 1.25, .01), .042, .038),
         ("u", (0, 1.325, .015), (.066, .088, .078)), ("u", (0, 1.355, -.02), (.078, .078, .080)), ("u", (0, 1.33, -.085), (.040, .042, .036)), ("u", (0, 1.310, .092), (.012, .018, .014)),
         ("c", (.115, 1.15, 0), (.165, 1.36, .02), .044, .036), ("c", (.165, 1.36, .02), (.125, 1.57, .05), .036, .027), ("u", (.12, 1.60, .055), (.034, .036, .034)),
         ("c", (.12, 1.55, .055), (.115, 1.72, .055), .014, .030), ("u", (.115, 1.78, .055), (.034, .060, .034)),
         ("c", (-.115, 1.13, 0), (-.205, .95, .02), .044, .038), ("c", (-.205, .95, .02), (-.085, .86, .115), .036, .030),
         ("c", (-.16, 1.0, .03), (.12, .70, .10), .050, .065), ("c", (.12, .70, .10), (.16, .30, .06), .060, .035), ("t", (0, .81, 0), (0, .85, 0), .122, .122)]
    for k in range(12):                                                   # le pieghe della veste
        t = 2 * math.pi * k / 12 + .15
        q.append(("c", (.02 + .105 * math.cos(t), .78, .105 * math.sin(t)), (.185 * math.cos(t + .12), .06, .185 * math.sin(t + .12)), .010, .026))
    v, f = scultura.scolpisci("corigliano_donna", q, 0.0135, 2300, 2)
    c, s = math.cos(math.radians(verso - 90)), math.sin(math.radians(verso - 90))
    k = 0.86                                                              # è più piccola del vero: 1,2 metri fino alla testa
    return [("pietra", [((x * c - d * s) * k, (x * s + d * c) * k, h * k + z) for x, h, d in v], f)]
