"""Le insegne di Aradeo, seconda parte (trentottesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("aradeo_pelo_e_contropelo")
def f():
    """Animali: il pelo tutto pettinato di qua, e dopo la spazzola tutto di là."""
    strada((3.2, 1.45))
    r = random.Random(44)
    pe = [granuloso(c, d, 40, .004, .9) for c, d in (((.78, .48, .22), (.60, .33, .13)), ((.86, .58, .30), (.70, .42, .18)), ((.68, .38, .16), (.50, .26, .10)))]
    for j in range(5):
        for k in range(50):
            x = -1.300 + .0531 * k + r.uniform(-.02, .02)
            y = .560 - .250 * j + r.uniform(-.02, .02)
            s = -1 if x < 0 else 1
            b = gi(curva([(0, .016), (.16, .030), (.32, -.05), (.16, -.002), (0, -.016)]))
            pannello(spostata(b, x, y, (-32 if s > 0 else 212) + r.uniform(-9, 9)), pe[(j * 2 + k) % 3], .018, .010 + .008 * (4 - j) + .0016 * (k % 5) + .00007 * k, smusso=.003)
    targa(0, -.020, 2.24, .660, "bosco", "crema", (("Pelo e Contropelo", FREDOKA, .080, 1.94, .190, "crema"), ("tutto per gli animali", FREDOKA, -.180, 1.50, .115, "giallo")), z=.066, r=.20)


@insegna("aradeo_la_tempera")
def f():
    """Cartoleria: i vasetti della tempera in fila, e il pennello che ha già sgocciolato."""
    strada((3.2, 1.7))
    for k, c in enumerate(("rosso", "giallo", "verde", "azzurro", "viola")):
        x = -1.160 + .580 * k
        pannello(rett(.420, .470, .05), liscio((.82, .88, .89), .05, 1., 0), .080, .012, x=x, y=.180, smusso=.034)
        pannello(rett(.350, .330, .03), pittura(c, .03, lucido=.8), .006, .090, x=x, y=.130, smusso=.002)
        pannello(rett(.460, .110, .03), plastica("bianco", .2, .8), .100, .010, x=x, y=.460, smusso=.030)
        g = pittura(c, .03, lucido=.9)
        pannello(gi(curva([(x - .10, .420), (x + .12, .420), (x + .09, .300), (x + .05, .200 - .05 * (k % 2)), (x + .01, .300), (x - .07, .330)])), g, .022, .104, smusso=.010)
    tornio_x([(0, -1.20), (.012, -1.20), (.040, -.60), (.046, .20), (.040, .48), (0, .48)], pittura("carminio", .05, lucido=.8), .10, .680, .060, .9)
    tornio_x([(0, .46), (.050, .46), (.056, .72), (0, .72)], metallo("acciaio", .1), .10, .680, .060, .9)
    pannello(gi(curva([(.800, .735), (1.020, .760), (1.240, .670), (1.020, .610), (.800, .625)])), pittura("azzurro", .03, lucido=.6), .060, .034, smusso=.024)
    targa(0, -.430, 2.86, .740, "crema", "petrolio", (("La Tempera", KNEWAVE, .090, 1.90, .290, "petrolio"), ("cartoleria · scuola", KNEWAVE, -.230, 1.30, .130, "carminio")), legno=True)


@insegna("aradeo_sfracassow")
def f():
    """Pub: l'insegna buona l'hanno spaccata la prima sera. Hanno rimesso su i pezzi."""
    strada((3.2, 1.5))
    T = [
        ([(-1.43, .600), (-.78, .600), (-.60, .060), (-.90, -.140), (-1.43, .020)], "Sf", -1.050, .300, -5, (-.01, .02)),
        ([(-.74, .600), (.08, .600), (.18, .220), (-.10, -.040), (-.56, .060)], "ra", -.270, .310, 4, (0, .03)),
        ([(.12, .600), (.78, .600), (.70, .100), (.40, .000), (.22, .220)], "ca", .470, .330, -6, (.01, .01)),
        ([(.82, .600), (1.43, .600), (1.43, -.060), (1.06, -.100), (.74, .100)], "ss", 1.110, .270, 5, (0, .0)),
        ([(-1.43, -.020), (-.90, -.180), (-.60, .020), (-.10, -.080), (-.20, -.600), (-1.43, -.600)], "birre · panini", -.780, -.370, 2, (0, -.03)),
        ([(-.06, -.080), (.20, .180), (.40, -.040), (.72, .060), (1.06, -.140), (1.43, -.100), (1.43, -.600), (-.16, -.600)], "ow", .640, -.300, -3, (0, -.04)),
    ]
    for k, (p, t, x, y, g, (dx, dy)) in enumerate(T):
        cx, cy = sum(u for u, _ in p) / len(p), sum(v for _, v in p) / len(p)
        q = gi(spostata([((u - cx) * .965, (v - cy) * .950) for u, v in p], cx * .985 + dx, cy + dy, g))
        z = pannello(q, pittura("petrolio", .16, lucido=.5), .034, .012 + .008 * (k % 3), smusso=.006)
        if len(t) > 3:
            piatta(t, BANGERS, x, y, z, .96, .150, pittura("giallo", .04), gradi=g)
        else:
            piatta(t, BANGERS, x * .985 + dx, y + dy, z, None, .340, pittura("crema", .05), gradi=g)
    for x, y, g in ((-1.320, .530, 0), (1.320, .500, 0), (-1.300, -.530, 0), (1.320, -.560, 0)):
        pannello(poligono(20, .030), metallo("acciaio", .3), .014, .050, x=x, y=y, smusso=.006)


@insegna("aradeo_regno")
def f():
    """Pasticceria: il castello di wafer, con le torri di biscotto e le bandierine."""
    strada((3.2, 1.8))
    wa = granuloso((.88, .62, .32), (.74, .46, .20), 14, .005, .6)
    ci = liscio((.16, .060, .025), .2, .8, .03)
    pa = pittura("panna", .04, lucido=.6)
    for s in (-1, 1):
        for x, w, h in ((1.160, .480, 1.06),):
            z = pannello(rett(w, h, .02), wa, .080 if x > 1 else .066, .012, x=s * x, y=-.760 + h / 2, smusso=.018)
            for k in range(3):
                pannello(rett(w / 3 - .030, .100, .012), wa, .080 if x > 1 else .066, .012, x=s * x - w / 3 + k * w / 3, y=-.760 + h + .045, smusso=.016)
            for j in range(1, int(h / .17)):
                tubo([(s * x - w / 2 + .02, -.760 + .17 * j, z), (s * x + w / 2 - .02, -.760 + .17 * j, z)], .005, pittura("marrone", 0), morbido=False)
        tubo([(s * 1.160, .400, .040), (s * 1.160, .800, .040)], .012, ci, morbido=False)
        pannello(gi([(s * 1.160, .800), (s * 1.160, .620), (s * 1.160 + .250 * (1 if s < 0 else -1), .710)]), pittura("carminio", .04), .012, .040, smusso=.003)
        sagomato([spostata(rett(.130, .220, .060), s * 1.160, .080)], .004, ci, z + .014, .001)
    z = pannello(rett(1.84, .880, .04), pittura("bordeaux", .12, lucido=.4), .040, .070, y=-.260, filo=metallo("oro", .2), dentro=.034, spesso=.013, smusso=.010)
    figura_("queen-crown", 0, .350, .050, .420, metallo("oro", .15, .1, .1), d=.050)
    piatta("Regno", BERK, 0, -.140, z, 1.34, .330, pittura("crema", .05))
    piatta("pasticciotti", BERK, 0, -.420, z, .90, .120, pittura("giallo", .03))
    piatta("dolci salentini", BERK, 0, -.570, z, 1.06, .110, pittura("giallo", .03))


@insegna("aradeo_iper_sise")
def f():
    """Supermercato: il codice a barre largo come la porta, e il laser che lo sta leggendo."""
    strada((3.2, 1.5))
    z = pannello(rett(2.86, 1.36, .04), pittura("bianco", .08, lucido=.5), .034, .010, smusso=.008)
    ne = pittura("nero", .03, lucido=.1)
    r = random.Random(61)
    x = -1.300
    while x < 1.280:
        w = r.choice((.022, .022, .044, .066))
        if x + w > 1.30:
            break
        lungo = x < -1.20 or x > 1.20
        scatola(w, .620 if lungo else .540, .0014, ne, x + w / 2, .290 - (.04 if lungo else 0), z, 0)
        x += w + r.choice((.022, .030, .044))
    LUCI.append(sagomato([rett(2.94, .022, .008)], .008, acceso((1., .06, .04), 1.1), z + .002, .002, 0, .270))
    piatta("Iper Sise", ALFA, 0, -.190, z, 1.90, .260, pittura("carminio", .05))
    piatta("spesa di tutti i giorni", ALFA, 0, -.500, z, 1.90, .130, pittura("notte", .03))


@insegna("aradeo_che_stile")
def f():
    """Parrucchiere: la bomboletta della lacca coricata, che ha appena spruzzato le stelle."""
    strada((3.2, 1.35))
    a = spostata(rett(1.90, .740, .06), .420, 0)
    z = pannello(a, pittura("fucsia", .08, lucido=.8), .110, .012, smusso=.050)
    ac = metallo("acciaio", .12, .08, .08)
    pannello(rett(.090, .770, .03), ac, .116, .012, x=1.380, smusso=.036)
    pannello(rett(.090, .770, .03), ac, .116, .012, x=-.540, smusso=.036)
    pannello(gi([(-.580, -.330), (-.580, .330), (-.700, .180), (-.700, -.180)]), ac, .100, .012, smusso=.036)
    pannello(rett(.190, .230, .03), plastica("bianco", .15, .9), .090, .014, x=-.790, smusso=.034)
    r = random.Random(9)
    for k in range(46):
        x = -.95 - .46 * r.random() ** .8
        y = (x + .90) * r.uniform(-1.05, 1.05)
        q = r.uniform(.022, .050)
        sagomato([gi(stella(x, y, 4, q * 1.7, q * .60))], .010, pittura(("giallo", "panna", "fucsia")[k % 3], .02, lucido=.5), .010 + .0006 * k, .0008) if abs(y) < .56 else None
    piatta("Che Stile", LIMELIGHT, .420, .080, z, 1.56, .290, pittura("panna", .05))
    piatta("taglio · piega", LIMELIGHT, .420, -.190, z, 1.10, .125, pittura("giallo", .03))


@insegna("aradeo_marko_sushi")
def f():
    """Ristorante: il nigiri largo tre metri, e le bacchette già pronte sopra."""
    strada((3.2, 1.6))
    r = random.Random(28)
    ri = pittura("bianco", .02, lucido=.5)
    for k in range(150):
        x, y = r.uniform(-1.20, 1.20), r.uniform(-.52, -.30)
        pannello(spostata(ovale(.062, .030, 16), x, y, r.uniform(0, 180)), ri, .030, .050 + .0003 * k, smusso=.012)
    pannello(rett(2.44, .420, .16), pittura("panna", .03), .070, .012, y=-.340, smusso=.034)
    sa = liscio((.96, .36, .15), .18, .85, .03)
    a = gi(curva([(-1.40, -.160), (-1.30, .160), (-.80, .300), (0, .340), (.80, .300), (1.30, .160), (1.40, -.160), (1.20, -.300), (0, -.260), (-1.20, -.300)]))
    z = pannello(a, sa, .080, .070, smusso=.036)
    b = largo_(a, -.040)
    for k in range(9):
        x = -1.50 + .350 * k
        if k in (0, 1, 7, 8):
            ritaglia([gi(riga(curva([(x, -.40), (x + .10, -.10), (x + .26, .12), (x + .34, .44)], False, 6), .040))], b, pittura("cipria", 0, lucido=.6), z, .0010, 0)
    for y, g in ((.560, -2), (.430, -5)):
        pannello(spostata(gi([(-1.42, -.018), (1.42, -.034), (1.42, .034), (-1.42, .018)]), 0, y + .06, g), vero("lacquered_cherry_wood", .5, tinge=(.28, .08, .03), lucido=.7), .030, .012 if y > .5 else .020, smusso=.012)
    piatta("Marko Sushi", KNEWAVE, 0, .060, z, 1.84, .250, pittura("panna", .05))
    piatta("sushi · cucina giapponese", LILITA, 0, -.170, z, 1.56, .105, pittura("bordeaux", .03))


@insegna("aradeo_il_ragno")
def f():
    """Ristorante: il ragno che la tela la fa di spaghetti, con la polpetta già presa."""
    strada((3.2, 1.7))
    sp = liscio((.92, .72, .32), .35, .5, .02)
    R = [(1.430 * math.cos(2 * math.pi * k / 12 + .26), .800 * math.sin(2 * math.pi * k / 12 + .26)) for k in range(12)]
    for u, v in R:
        tubo([(0, 0, .024), (u, v, .020)], .014, sp, morbido=False)
    for q in (.30, .52, .74, .95):
        for k in range(12):
            (a, b), (c, d) = R[k], R[(k + 1) % 12]
            tubo([(a * q, b * q, .030), ((a + c) / 2 * q * .90, (b + d) / 2 * q * .90, .032), (c * q, d * q, .030)], .013, sp)
    pannello(poligono(36, .120), granuloso((.40, .19, .09), (.28, .12, .05), 20, .012, .8), .080, .030, x=-.980, y=-.470, smusso=.038)
    sx, sy = .960, .440
    for s in (-1, 1):
        for g, l in ((18, .26), (48, .24), (-14, .26), (-44, .28)):
            u = math.radians(g)
            tubo([(sx, sy, .060), (sx + s * l * .6 * math.cos(u), sy + l * .6 * math.sin(u) + .09, .090), (sx + s * l * math.cos(u), sy + l * math.sin(u), .030)], .012, pittura("nero", 0))
    pannello(poligono(40, .135), pittura("nero", .05, lucido=.6), .080, .050, x=sx, y=sy, smusso=.038)
    for s in (-1, 1):
        sagomato([poligono(18, .036)], .006, pittura("bianco", 0), .127, .001, sx + s * .045, sy + .020)
        sagomato([poligono(12, .016)], .004, pittura("nero", 0), .134, .001, sx + s * .040, sy + .010)
    targa(0, -.060, 1.76, .660, "bordeaux", "crema", (("Il Ragno", BERK, .090, 1.24, .280, "crema"), ("ciceri e tria · orecchiette", BERK, -.200, 1.44, .115, "giallo")), z=.060, r=.20)


@insegna("aradeo_retrogradis")
def f():
    """Calzature: la scarpa allacciata, vista da sopra: le stringhe a croce e il nome sulla linguetta."""
    strada((3.2, 1.45))
    cu = vero("lacquered_cherry_wood", .4, tinge=(.50, .24, .10), forza=.3, luce=1.3, lucido=.5)
    z0 = pannello(rett(2.86, 1.30, .14), cu, .040, .010, smusso=.018)
    O.cuciti(rett(2.74, 1.18, .10), pittura("crema", 0), z0)
    zl = pannello(rett(2.60, .720, .04), stoffa("crema"), .010, z0, smusso=.003)
    for s in (-1, 1):
        zz = pannello(rett(2.64, .210, .03), cu, .026, z0 + .006, y=s * .440, smusso=.010)
        for k in range(8):
            x = -1.190 + .340 * k
            sagomato(sposta(anello(.040, .040, .014, 24), x, s * .440), .008, metallo("ottone", .2), zz, .002)
    for k in range(7):
        x = -1.190 + .340 * k
        for s in (-1, 1):
            if 1 <= k <= 5:
                tubo([(x, s * .440, zz), (x + .10, s * .340, zz + .012), (x + .24, s * .340, zz + .012), (x + .34, s * .440, zz)], .016, pittura("carminio", .03))
            else:
                tubo([(x, s * .440, zz), (x + .17, 0, zz + .016 + .016 * (s > 0)), (x + .34, -s * .440, zz)], .016, pittura("carminio", .03))
    piatta("Retrogradis", AUDIO, 0, .090, zl, 1.46, .210, pittura("bordeaux", .05, lucido=0))
    piatta("scarpe · borse", AUDIO, 0, -.170, zl, 1.00, .120, pittura("petrolio", .03, lucido=0))


@insegna("aradeo_la_favoletta")
def f():
    """Abbigliamento: la principessa sul pisello: i materassi ci sono, il pisello pure, lei si sta cambiando."""
    strada((3.2, 1.75))
    y = -.760
    co = ("rosa", "celeste", "giallo", "menta", "lilla")
    hh = (.200, .190, .560, .190, .170)
    for k, (c, h) in enumerate(zip(co, hh)):
        w = 2.60 - (.10 if k % 2 else 0) + (.16 if k == 2 else 0)
        z = pannello(rett(w, h - .012, .07), stoffa(c), .100, .012, x=(.03, -.04, 0, .05, -.03)[k], y=y + h / 2, smusso=.040)
        if k != 2:
            for j in range(9):
                pannello(poligono(16, .024), pittura("bianco", 0), .010, z - .004, x=-1.04 + .26 * j, y=y + h / 2, smusso=.004)
        else:
            piatta("La Favoletta", LECKERLI, 0, y + h / 2 + .090, z, 2.00, .270, pittura("bordeaux", .05, lucido=0))
            piatta("abiti · maglie · jeans", LECKERLI, 0, y + h / 2 - .180, z, 1.50, .120, pittura("petrolio", .03, lucido=0))
        y += h
    pannello(rett(.760, .190, .09), stoffa("bianco"), .090, .014, x=-.700, y=y + .080, smusso=.038)
    pannello(poligono(30, .060), liscio((.36, .62, .08), .1, .95, .02), .060, .060, x=1.360, y=-.700, smusso=.028)
    figura_("queen-crown", .560, y + .120, .030, .300, metallo("oro", .2, .1, .1), d=.040)


@insegna("aradeo_la_relativita")
def f():
    """Tabacchi: la formula alla lavagna. Il sale è uguale al tabacco al quadrato."""
    strada((3.2, 1.55))
    le = vero("oak_veneer_01", .6, tinge=(.76, .54, .30), luce=1.2)
    for s in (-1, 1):
        pannello(rett(2.88, .080, .01), le, .050, .010, y=s * .660, smusso=.012)
        pannello(rett(.080, 1.26, .01), le, .046, .010, x=s * 1.400, smusso=.012)
    z = pannello(rett(2.74, 1.26, .01), granuloso((.055, .15, .11), (.085, .19, .15), 3, .0006, .9), .016, .010, smusso=.002)
    ge = pittura("panna", .03, lucido=0)
    piatta("La Relatività", CAVEAT, 0, .300, z, 2.20, .330, pittura("giallo", .03, lucido=0), grasso=.006)
    piatta("sali  =  tabacchi", CAVEAT, -.060, -.140, z, 1.70, .230, ge, grasso=.004)
    piatta("2", CAVEAT, .870, -.030, z, None, .130, ge, grasso=.004)
    figura_("steam-locomotive", -1.060, -.440, z, .340, ge, d=.002)
    tubo([(-1.30, -.545, z), (.10, -.545, z)], .005, ge, morbido=False)
    piatta("(vale anche la domenica)", CAVEAT, .560, -.420, z, 1.20, .130, pittura("celeste", .02, lucido=0))
    pannello(rett(.200, .036, .012), pittura("bianco", 0), .030, .060, x=.900, y=-.640, smusso=.010)


@insegna("aradeo_petalo")
def f():
    """Fiori: un petalo solo, caduto, con le gocce di stamattina."""
    strada((3.2, 1.5))
    a = gi(curva([(-1.43, -.120), (-1.16, .240), (-.60, .520), (.20, .640), (.90, .560), (1.32, .300), (1.30, .080), (1.43, -.140), (1.20, -.460), (.60, -.600), (-.20, -.560), (-.90, -.380)]))
    z = pannello(a, pittura("rosa", .06, lucido=.5), .070, .012, smusso=.034)
    for g in ([(-1.30, -.060), (-.80, .300), (.0, .500), (.80, .500)], [(-1.28, -.140), (-.60, -.330), (.20, -.440), (.90, -.400)]):
        tubo([(u, v, z + .0005) for u, v in g], .007, pittura("fucsia", 0))
    ac = liscio((.86, .93, .95), .03, 1., 0)
    for x, y, q in ((1.10, .260, .060), (1.00, .120, .032), (-.80, -.220, .046), (.96, -.300, .050), (-.96, .080, .030), (-.46, .400, .040)):
        pannello(ovale(q, q * .9, 28), ac, .030, z - .004, x=x, y=y, smusso=.014)
    piatta("Il", DAFOE, -.600, .100, z + .0004, None, .300, pittura("bordeaux", .05), grasso=.006)
    piatta("Petalo", DAFOE, .260, .100, z + .0004, 1.24, .330, pittura("bordeaux", .05), grasso=.006)
    piatta("fiori · piante", OLEO, .100, -.250, z + .0004, 1.00, .130, pittura("bosco", .03))


@insegna("aradeo_la_peggio_gioventu")
def f():
    """Bar: lo skateboard visto da sotto, tutto adesivi e graffi."""
    strada((3.2, 1.35))
    ve = pittura("nero", .22, lucido=.5)
    for x in (-.960, .960):
        pannello(rett(.130, .900, .03), metallo("acciaio", .4, .2, .2), .060, .050, x=x, smusso=.022)
    z = pannello(rett(2.88, .760, .378), ve, .050, .012, smusso=.016)
    for x in (-.960, .960):
        for s in (-1, 1):
            pannello(rett(.230, .140, .05), plastica("giallo", .25, .8), .120, .030, x=x, y=s * .470, smusso=.044)
        pannello(rett(.200, .240, .03), metallo("acciaio", .4, .2, .2), .034, z, x=x, smusso=.014)
        for u in (-.07, .07):
            for v in (-.085, .085):
                pannello(poligono(6, .018), metallo("acciaio", .2), .010, z + .034, x=x + u, y=v, smusso=.003)
    pannello(stella(-1.250, .0, 5, .150, .065), pittura("carminio", .1), .002, z, smusso=.0005)
    figura_("lion", 1.250, .0, z, .220, pittura("giallo", .08), d=.002)
    piatta("La Peggio Gioventù", KNEWAVE, 0, .120, z, 1.62, .230, pittura("crema", .08), gradi=2)
    piatta("caffè leccese · rustici", KNEWAVE, 0, -.150, z, 1.40, .125, pittura("fucsia", .06), gradi=2)


@insegna("aradeo_varvara")
def f():
    """Barbiere: il pennello da barba coricato, con la setola di tasso e la punta di schiuma."""
    strada((3.2, 1.3))
    av = liscio((.94, .90, .78), .15, .9, .04)
    z = pannello(gi(curva([(1.42, .0), (1.38, .260), (1.10, .350), (.60, .330), (.10, .350), (-.18, .300), (-.20, 0), (-.18, -.300), (.10, -.350), (.60, -.330), (1.10, -.350), (1.38, -.260)])), av, .110, .012, smusso=.050)
    pannello(rett(.150, .680, .03), metallo("oro", .15, .1, .1), .116, .012, x=-.240, smusso=.040)
    r = random.Random(10)
    se = [granuloso(c, d, 60, .006, .9) for c, d in (((.34, .25, .17), (.20, .14, .09)), ((.50, .40, .28), (.34, .26, .17)))]
    for k in range(30):
        y = -.290 + .020 * k
        tubo([(-.300, y, .060 + .006 * (k % 4)), (-.70, y * 1.35, .080 + .006 * (k % 4)), (-1.10 + .25 * (y / .3) ** 2, y * 1.60, .050)], .017, se[k % 2])
    sc = pittura("bianco", .01, lucido=.5)
    for x, y, q in ((-1.16, .0, .210), (-1.10, .240, .160), (-1.12, -.230, .170), (-1.28, .130, .120), (-1.29, -.120, .120), (-.96, .380, .100), (-.98, -.370, .100), (-.98, .060, .120), (-.96, -.100, .110)):
        pannello(poligono(36, q), sc, .090, .034 + .05 * q, x=x, y=y, smusso=.042)
    piatta("Varvara", BERK, .600, .070, z, 1.16, .270, pittura("bordeaux", .05))
    piatta("barba · capelli", BERK, .600, -.185, z, .96, .115, pittura("petrolio", .03))


@insegna("aradeo_amaro_o_macchiato")
def f():
    """Caffè: il tovagliolino di carta, coi cerchi della tazzina lasciati da chi non si decide."""
    strada((3.2, 1.6))
    o = []
    w, h = 1.38, .700
    for k in range(28):
        o.append((-w + 2 * w * k / 28, -h - .022 * (k % 2)))
    for k in range(14):
        o.append((w + .022 * (k % 2), -h + 2 * h * k / 14))
    for k in range(28):
        o.append((w - 2 * w * k / 28, h + .022 * (k % 2)))
    for k in range(14):
        o.append((-w - .022 * (k % 2), h - 2 * h * k / 14))
    a = gi(o)
    z = pannello(a, pittura("bianco", .03, lucido=0), .012, .012, smusso=.002)
    sagomato([rett(2.56, 1.22, .03), rett(2.53, 1.19, .03)[::-1]], .0012, pittura("carminio", 0, lucido=0), z, .0002)
    for k, (x, y, q) in enumerate(((-1.000, .330, .260), (1.110, -.370, .240), (-1.080, -.400, .170))):
        f1 = [(x + (q + .012 * math.sin(3 * t) + .006 * math.sin(7 * t)) * math.cos(t), y + (q + .010 * math.sin(4 * t)) * math.sin(t)) for t in [2 * math.pi * j / 60 for j in range(60)]]
        f2 = [(x + (q - .030 - .012 * math.sin(2 * t + k)) * math.cos(t), y + (q - .030 - .012 * math.sin(2 * t + k)) * math.sin(t)) for t in [2 * math.pi * j / 60 for j in range(60)]]
        sagomato([gi(f1), gi(f2)[::-1]], .0010 + .0002 * k, pittura("mattone" if k else "marrone", 0, lucido=0), z, .0002)
    for x, y, q in ((.72, .50, .022), (.80, .44, .014), (-.60, -.54, .020), (1.10, .40, .016)):
        sagomato([poligono(18, q)], .0012, pittura("marrone", 0, lucido=0), z, .0002, x, y)
    piatta("Amaro", OLEO, .0, .330, z + .0016, None, .270, pittura("cacao", .03, lucido=0))
    piatta("o Macchiato", OLEO, .100, .020, z + .0016, 1.66, .260, pittura("carminio", .03, lucido=0))
    piatta("colazioni · centrifugati", OLEO, -.060, -.370, z + .0016, 1.50, .130, pittura("petrolio", .02, lucido=0))


@insegna("aradeo_il_super_io")
def f():
    """Abbigliamento: il mantello da supereroe, appeso e in posa, col tondo col pronome."""
    strada((3.2, 1.75))
    st = stoffa("carminio")
    a = gi(curva([(-.520, .660), (0, .600), (.520, .660)], False, 8) + curva([(.620, .600), (.900, .100), (1.420, -.480), (1.10, -.560), (.800, -.700), (.420, -.620), (0, -.760), (-.420, -.620), (-.800, -.700), (-1.10, -.560), (-1.420, -.480), (-.900, .100), (-.620, .600)], False, 8))
    z = pannello(a, st, .044, .012, smusso=.018)
    for s in (-1, 1):
        for x0, x1 in ((.50, 1.10),):
            tubo([(s * x0, .520, z - .004), (s * (x0 + x1) / 2, -.06, z - .002), (s * x1, -.530, z - .006)], .012, st)
    pannello(rett(1.20, .120, .05), pittura("giallo", .05, lucido=.5), .070, .014, y=.640, smusso=.026)
    zt = pannello(ovale(.380, .290, 60), pittura("giallo", .06, lucido=.6), .030, z - .004, y=.290, smusso=.010)
    zz = pannello(ovale(.335, .245, 60), pittura("blu", .06, lucido=.6), .006, zt - .001, y=.290, smusso=.002)
    piatta("IO", ALFA, 0, .290, zz, None, .250, pittura("giallo", .04))
    piatta("Il Super Io", BANGERS, 0, -.170, z + .002, 1.34, .290, pittura("panna", .05, lucido=0))
    piatta("moda donna · uomo", BANGERS, 0, -.460, z + .002, 1.24, .130, pittura("giallo", .03, lucido=0))


@insegna("aradeo_la_preistorica")
def f():
    """Ferramenta: il primo martello del catalogo: una pietra, un ramo e una corda."""
    strada((3.2, 1.55))
    le = vero("wood_table_worn", 1.2, tinge=(.58, .40, .24), forza=.9, luce=1.4)
    pi = vero("sandstone_cracks", 1., tinge=(.56, .55, .52), forza=.7, luce=1.1)
    z = pannello(gi(curva([(-1.20, .170), (-.60, .250), (0, .230), (.70, .290), (1.26, .340), (1.42, .200), (1.43, -.160), (1.28, -.340), (.70, -.290), (0, -.250), (-.60, -.250), (-1.20, -.170)])), le, .080, .012, smusso=.036)
    a = gi([(-1.40, .420), (-1.20, .640), (-.90, .690), (-.66, .560), (-.58, .200), (-.62, -.260), (-.70, -.580), (-.96, -.710), (-1.24, -.640), (-1.42, -.380), (-1.36, 0)])
    pannello(gi(raccorda(a + a[:1], .05)), pi, .130, .014, smusso=.050)
    co = corda_()
    for k in range(4):
        tubo([(-1.36 + .04 * k, .30 - .10 * k, .100), (-1.10 + .03 * k, .12 - .05 * k, .156), (-.84 + .03 * k, -.10 - .05 * k, .156), (-.57, -.26 - .05 * k, .110)], .020, co)
        tubo([(-1.38 + .03 * k, -.10 - .09 * k, .100), (-1.10 + .03 * k, .0 - .05 * k, .176), (-.84 + .03 * k, .20 - .05 * k, .176), (-.56, .36 - .06 * k, .110)], .020, co)
    for k in range(5):
        tubo([(-.50 + .046 * k, .245, .050), (-.50 + .046 * k, .120, .104), (-.50 + .046 * k, -.120, .104), (-.50 + .046 * k, -.245, .050)], .018, co)
    piatta("La Preistorica", SHRIK, .560, .080, z, 1.50, .230, pittura("crema", .05))
    piatta("ferramenta · casalinghi", SHRIK, .560, -.150, z, 1.40, .105, pittura("giallo", .03))


@insegna("aradeo_la_mollica_d_oro")
def f():
    """Panificio: il filone affettato, e dentro, invece della mollica, oro."""
    strada((3.2, 1.45))
    cr = granuloso((.74, .46, .20), (.54, .28, .09), 6, .008, .8)
    oro_ = metallo("oro", .35, .25, .2)
    f_ = [(-.340, -.400), (.340, -.400), (.370, -.100), (.440, .120), (.400, .350), (.200, .470), (-.200, .470), (-.400, .350), (-.440, .120), (-.370, -.100)]
    for k in range(4):
        x = 1.000 - .270 * k
        b = gi(curva([(x + u, v) for u, v in f_]))
        pannello(b, cr, .050, .010 + .016 * k, smusso=.018)
    a = gi(curva([(-1.43, .060), (-1.34, .400), (-.90, .560), (-.10, .580), (.44, .500), (.60, .160), (.50, -.160), (.46, -.460), (-.10, -.560), (-.90, -.550), (-1.30, -.440), (-1.38, -.180)]))
    pannello(a, cr, .060, .080, smusso=.026)
    z = pannello(largo_(a, -.070), oro_, .012, .136, smusso=.005)
    piatta("La Mollica", LOBSTER, -.420, .230, z, 1.36, .270, pittura("bordeaux", .05))
    piatta("d'Oro", LOBSTER, -.420, -.060, z, None, .270, pittura("bordeaux", .05))
    piatta("pane di grano duro · taralli", LOBSTER, -.420, -.330, z, 1.44, .115, pittura("nero", .02))


@insegna("aradeo_il_giardino_proibito")
def f():
    """Fruttivendolo: il serpente girato attorno alla tavola, con la mela pronta. Sta un euro e venti al chilo."""
    strada((3.2, 1.7))
    targa(0, -.040, 2.60, 1.000, "bosco", "giallo", (("Il Giardino", SANSITA, .250, 1.70, .240, "crema"), ("Proibito", SANSITA, -.040, 1.36, .250, "crema"), ("frutta · verdura", SANSITA, -.325, 1.20, .120, "giallo")), legno=True, d=.050, z=.060)
    ve = granuloso((.62, .74, .16), (.44, .58, .08), 40, .006, .4)
    tubo([(-.16, -.700, .030), (-.40, -.740, .050), (-.70, -.660, .060), (-1.00, -.700, .070), (-1.24, -.560, .160), (-1.38, -.300, .160), (-1.22, -.020, .170), (-1.38, .240, .160), (-1.22, .500, .160), (-.90, .640, .150), (-.50, .580, .120), (0, .690, .100), (.44, .600, .100), (.820, .660, .100)], .062, ve)
    pannello(spostata(ovale(.170, .110, 36), .930, .640, -14), ve, .110, .050, smusso=.046)
    for s in (-1, 1):
        sagomato([poligono(18, .030)], .008, pittura("giallo", 0), .156, .001, .960, .640 + s * .048)
        sagomato([poligono(12, .014)], .004, pittura("nero", 0), .165, .001, .968, .640 + s * .048)
    tubo([(1.080, .600, .100), (1.160, .580, .100), (1.200, .530, .100)], .010, pittura("carminio", 0), morbido=False)
    m = [(0, .140), (.085, .170), (.190, .115), (.205, -.015), (.145, -.160), (.06, -.200), (0, -.180), (-.06, -.200), (-.145, -.160), (-.205, -.015), (-.190, .115), (-.085, .170)]
    pannello(gi(curva([(1.220 + u, .300 + v) for u, v in m])), liscio(col("rosso"), .08, 1., .02), .110, .060, smusso=.050)
    tubo([(1.220, .430, .120), (1.240, .520, .110)], .014, pittura("marrone", 0), morbido=False)


@insegna("aradeo_tinozza")
def f():
    """Casalinghi: la tinozza di doghe, con dentro la pila dei piatti e le bolle."""
    strada((3.2, 1.7))
    bo = liscio((.88, .94, .96), .03, 1., 0)
    bi = pittura("bianco", .03, lucido=.9)
    for k in range(5):
        pannello(rett(.800 - .012 * k, .050, .022), bi, .080, .010 + .002 * k, x=-.420 + .012 * (-1) ** k, y=.200 + .064 * k, smusso=.020)
        scatola(.700, .008, .002, pittura("blu", 0), -.420 + .012 * (-1) ** k, .200 + .064 * k, .091 + .002 * k, 0)
    ac = metallo("acciaio", .15, .1, .1)
    pannello(rett(.620, .420, .05), ac, .100, .010, x=.540, y=.300, smusso=.040)
    pannello(rett(.700, .060, .025), ac, .110, .012, x=.540, y=.500, smusso=.024)
    pannello(rett(.140, .060, .025), plastica("nero", .3, .7), .060, .020, x=.540, y=.560, smusso=.022)
    for x, y, q in ((-1.02, .280, .110), (-.96, .480, .060), (.060, .260, .100), (.110, .440, .050), (1.02, .260, .120), (1.10, .480, .070), (.960, .620, .040), (.020, .600, .030)):
        pannello(poligono(36, q), bo, .070, .030, x=x, y=y, smusso=.030)
        sagomato([spostata(ovale(q * .26, q * .12, 16), x - q * .35, y + q * .40, 40)], .003, pittura("bianco", 0), .0975, .001)
    n = 11
    for k in range(n):
        t0, t1 = -1 + 2 * k / n, -1 + 2 * (k + 1) / n
        le = vero("wood_table_worn", 1., tinge=((.56, .36, .20), (.48, .30, .16), (.62, .41, .24))[k % 3], forza=.6, luce=1.4)
        pannello(gi([(t0 * 1.34 + .005, .180), (t1 * 1.34 - .005, .180), (t1 * 1.12 - .004, -.780), (t0 * 1.12 + .004, -.780)]), le, .110 - .020 * abs(t0 + t1) / 2, .012, smusso=.012)
    for y, w in ((.060, 1.318), (-.660, 1.150)):
        pannello(rett(2 * w + .02, .070, .02), metallo("ottone", .4, .25, .2), .018, .112, y=y, smusso=.006)
    targa(0, -.300, 1.94, .540, "crema", "petrolio", (("Tinozza", OLEO, .060, 1.20, .250, "petrolio"), ("pentole · piatti · regali", OLEO, -.180, 1.40, .100, "carminio")), z=.122, d=.020)


costruisci_tutte()
