"""Le insegne di Galatone, prima parte (quarantunesimo giro, gennaio 2027): una funzione per insegna.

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


@insegna("galatone_da_santinello")
def f():
    """Trattoria: l'edicola votiva sul muro, col lumino acceso davanti a un piatto di orecchiette."""
    strada((3.2, 1.8))
    x = -.920
    pi = granuloso((.90, .80, .62), (.78, .66, .46), 30, .004, .9)
    a = [(x - .480, -.620), (x + .480, -.620), (x + .480, .300)] + [(x + .480 * math.cos(math.radians(g)), .300 + .480 * math.sin(math.radians(g))) for g in range(10, 180, 10)] + [(x - .480, .300)]
    z = pannello(gi(a), pi, .060, .012, smusso=.022)
    b = [(x - .370, -.520), (x + .370, -.520), (x + .370, .300)] + [(x + .370 * math.cos(math.radians(g)), .300 + .370 * math.sin(math.radians(g))) for g in range(10, 180, 10)] + [(x - .370, .300)]
    zb = pannello(gi(b), pittura("blu", .08, lucido=.2), .006, z, smusso=.002)
    pannello(rett(1.120, .090, .02), pi, .130, .012, x=x, y=-.660, smusso=.026)
    for k in range(5):
        g = math.radians(30 + 30 * k)
        pannello(stella(x + .290 * math.cos(g), .290 + .290 * math.sin(g), 5, .040, .017), pittura("giallo", 0), .005, zb, smusso=.001)
    sagomato(sposta(anello(.190, .060, .022, 40), x, .290), .016, metallo("oro", .1, .1, .1), zb + .004, .006)
    zp = pannello(ovale(.300, .250, 50), pittura("bianco", .03, lucido=.9), .030, zb, x=x, y=-.080, smusso=.013)
    pa = granuloso((.93, .82, .56), (.84, .70, .42), 20, .004, .6)
    for k, (u, v) in enumerate(((0, 0), (.11, .03), (-.11, .03), (.05, .10), (-.06, .11), (.06, -.10), (-.06, -.10), (.15, -.06), (-.15, -.06))):
        pannello(spostata(ovale(.064, .052, 20), x + u, -.080 + v, 40 * k), pa, .030, zp - .004 + .0008 * k, smusso=.014)
        pannello(spostata(ovale(.034, .024, 16), x + u, -.080 + v, 40 * k), pittura("ocra", 0), .003, zp + .026 + .0008 * k, smusso=.001)
    pannello(rett(.110, .150, .02), pittura("carminio", .02, lucido=.9), .060, .080, x=x, y=-.540, smusso=.024)
    LUCI.append(sagomato([goccia(0, 0, .130, .070, 90)], .020, acceso((1., .62, .2), 1.), .100, .008, x, -.440))
    targa(.620, -.040, 1.64, .900, "mattone", "crema", (("Da", LOBSTER, .290, None, .130, "giallo"), ("Santinello", LOBSTER, .060, 1.36, .270, "crema"), ("ciceri e tria · orecchiette", LOBSTER, -.260, 1.40, .115, "giallo")), legno=True)


@insegna("galatone_gli_ozi_di_capua")
def f():
    """Tabacchi: il triclinio romano coi cuscini, libero. Annibale è appena andato a fumare."""
    strada((3.2, 1.75))
    oro_ = metallo("oro", .2, .1, .1)
    ro = stoffa("carminio")
    for x in (-1.100, 1.000):
        tubo([(x - .06, .240, .050), (x + .03, .130, .050), (x - .02, .030, .050)], .034, oro_)
        pannello(poligono(24, .050), oro_, .080, .012, x=x - .02, y=.020, smusso=.022)
    pannello(rett(2.560, .110, .04), vero("lacquered_cherry_wood", .5, tinge=(.50, .25, .10), lucido=.5), .090, .012, y=.240, smusso=.032)
    pannello(rett(2.340, .160, .07), ro, .110, .014, x=.050, y=.350, smusso=.050)
    tubo([(1.200, .260, .060), (1.330, .400, .060), (1.290, .610, .060), (1.160, .620, .060), (1.140, .530, .060)], .050, oro_)
    tubo([(-1.180, .260, .060), (-1.360, .420, .060), (-1.320, .720, .060), (-1.180, .740, .060), (-1.150, .640, .060)], .050, oro_)
    for k, (x, y, c) in enumerate(((-1.000, .520, "ocra"), (-.760, .500, "viola"), (.980, .490, "ocra"))):
        pannello(spostata(ovale(.190, .100, 36, .8), x, y, 24 - 20 * k), stoffa(c), .100, .040 + .012 * k, smusso=.044)
    tornio_x([(0, -.28), (.034, -.28), (.046, .0), (.046, .26), (0, .26)], vero("wood_table_worn", 1., tinge=(.50, .28, .14), luce=1.2), .300, .480, .080, .9)
    pannello(rett(.060, .100, .01), oro_, .104, .034, x=.400, y=.480, smusso=.018)
    LUCI.append(sagomato([ovale(.022, .040, 16)], .060, acceso((1., .34, .08), 1.), .050, .008, .014, .480))
    tubo([(.000, .560, .040), (-.060, .640, .040), (.030, .720, .040), (-.040, .820, .040)], .016, pittura("bianco", 0))
    targa(0, -.400, 2.86, .760, "bosco", "ocra", (("Gli Ozi di Capua", CINZEL, .100, 2.30, .230, "crema"), ("sali e tabacchi", CINZEL, -.220, 1.50, .125, "giallo")))


@insegna("galatone_vecchia_martinica")
def f():
    """Salumeria: il salame vecchio lupo di mare: barba bianca, berretto da capitano, tre anni di cantina."""
    strada((3.2, 1.75))
    x = -.960
    sa = granuloso((.60, .20, .14), (.84, .62, .55), 30, .005, .5)
    z = pannello(rett(.560, 1.500, .270), sa, .130, .014, x=x, y=-.020, smusso=.060)
    bi = granuloso((.96, .95, .92), (.84, .82, .78), 40, .008, .9)
    pannello(gi(curva([(x - .290, .060), (x - .160, -.010), (x, -.060), (x + .160, -.010), (x + .290, .060), (x + .270, -.240), (x + .120, -.420), (x, -.520), (x - .120, -.420), (x - .270, -.240)])), bi, .040, z - .010, smusso=.018)
    segno([(x - .090, -.130), (x, -.160), (x + .090, -.130)], .020, pittura("carminio", 0), z + .030)
    occhi(x, .160, .100, .046, z, (.006, 0))
    pannello(ovale(.050, .060, 20), pittura("mattone", .03, lucido=.5), .040, z - .002, x=x, y=.060, smusso=.018)
    pannello(gi(curva([(x - .330, .380), (x - .380, .600), (x - .200, .760), (x + .200, .760), (x + .380, .600), (x + .330, .380)])), stoffa("bianco"), .150, .020, smusso=.050)
    pannello(rett(.640, .120, .03), stoffa("notte"), .160, .020, x=x, y=.370, smusso=.030)
    pannello(ovale(.300, .070, 30), plastica("nero", .1, .9), .170, .020, x=x, y=.295, smusso=.026)
    figura_("anchor", x, .520, .168, .170, metallo("oro", .1, .1, .1), d=.014)
    for y in (-.560, -.680):
        tubo([(x - .270 + .1 * (y < -.6), y, .080), (x, y, .152), (x + .270 - .1 * (y < -.6), y, .080)], .011, corda_())
    targa(.620, -.060, 1.66, .940, "blu", "ocra", (("Vecchia", SANCREEK, .240, 1.00, .220, "crema"), ("Martinica", SANCREEK, -.030, 1.34, .250, "giallo"), ("salumi · formaggi · pane", SANCREEK, -.320, 1.40, .115, "crema")), legno=True)


@insegna("galatone_nevergreen")
def f():
    """Fiori: la pianta che hai annaffiato tu. È rimasta una foglia, e sta pensando se cadere."""
    strada((3.2, 1.75))
    x = -.920
    te = granuloso((.74, .36, .20), (.62, .27, .13), 12, .004, .6)
    pannello(gi([(x - .300, -.180), (x + .300, -.180), (x + .220, -.740), (x - .220, -.740)]), te, .120, .012, smusso=.044)
    pannello(rett(.700, .140, .03), te, .140, .012, x=x, y=-.180, smusso=.036)
    ra = pittura("marrone", .05)
    tubo([(x, -.120, .070), (x + .040, .180, .070), (x - .030, .480, .070), (x + .060, .760, .060)], .030, ra)
    for p in (((.03, .140), (.22, .300), (.34, .500)), ((-.01, .360), (-.20, .480), (-.30, .700)), ((.0, .560), (.16, .640), (.26, .760)), ((.03, .100), (-.20, .200), (-.40, .260))):
        tubo([(x + u, v, .070 - .005 * k) for k, (u, v) in enumerate(p)], .018, ra)
    fo = lambda u, v, l, g, c, zz: pannello(gi(spostata(curva([(0, 0), (l * .45, l * .26), (l, 0), (l * .45, -l * .26)]), u, v, g)), pittura(c, .04, lucido=.4), .020, zz, smusso=.008)
    fo(x + .340, .490, .220, -70, "verde", .080)
    fo(x + .560, -.560, .190, 20, "ocra", .020)
    fo(x - .430, -.720, .190, 160, "marrone", .020)
    fo(x + .440, -.740, .180, -8, "mattone", .026)
    targa(.620, -.020, 1.62, .860, "petrolio", "crema", (("Nevergreen", LOBSTER, .110, 1.38, .280, "crema"), ("fiori · piante", LOBSTER, -.230, .96, .135, "giallo")), legno=True)


@insegna("galatone_sciascia")
def f():
    """Bar: il caffè in ghiaccio, e i cubetti nel bicchiere che ballano il cha cha cha."""
    strada((3.2, 1.75))
    x = -.940
    ve = liscio((.80, .88, .90), .05, 1., 0)
    a = [(x - .400, .560), (x + .400, .560), (x + .300, -.740), (x - .300, -.740)]
    z = pannello(gi(a), ve, .060, .012, smusso=.022)
    zc = pannello(gi([(x - .340, .160), (x + .340, .160), (x + .270, -.680), (x - .270, -.680)]), pittura("cacao", .03, lucido=.8), .012, z, smusso=.004)
    gh = liscio((.86, .94, .98), .08, .9, 0)
    for k, (u, v, g) in enumerate(((-.130, .300, 18), (.150, .020, -20), (-.100, -.340, 12))):
        zg = pannello(spostata(rett(.270, .270, .05), x + u, v, g), gh, .070, zc + .002 + .001 * k, smusso=.026)
        for s in (-1, 1):
            q = spostata([(s * .055, .030)], x + u, v, g)[0]
            sagomato([poligono(18, .020)], .003, pittura("nero", 0), zg, .0005, *q)
        segno(spostata([(-.060, -.030), (0, -.070), (.060, -.030)], x + u, v, g), .016, pittura("carminio", 0), zg, .003)
        for s in (-1, 1):
            tubo([(*q, zc + .050) for q in spostata([(s * .130, .0), (s * .190, .030 * s), (s * .200, .110)], x + u, v, g)], .012, pittura("nero", 0))
    tubo([(x + .120, .400, .050), (x + .300, .800, .050)], .026, pittura("carminio", .03))
    targa(.620, -.030, 1.64, .900, "mattone", "crema", (("Sciascià", SHRIK, .120, 1.34, .270, "crema"), ("caffè in ghiaccio", SHRIK, -.160, 1.20, .115, "giallo"), ("panini", SHRIK, -.320, None, .110, "giallo")))


@insegna("galatone_movida_lenta")
def f():
    """Bar: la lumaca col guscio che è un disco. Balla anche lei, coi suoi tempi."""
    strada((3.2, 1.75))
    co = pittura("salmone", .06, lucido=.6)
    pannello(gi(curva([(-1.420, .000), (-.900, .060), (.200, .060), (.760, .100), (.860, .400), (1.040, .560), (1.260, .480), (1.260, .260), (1.160, .020), (1.060, -.120), (.400, -.150), (-.700, -.140)])), co, .100, .014, smusso=.044)
    for dx, h in ((.960, .840), (1.200, .800)):
        tubo([(1.060 + (dx - 1.060) * .3, .500, .060), (dx, h - .06, .060)], .020, co)
        sagomato([poligono(24, .060)], .020, pittura("bianco", 0), .060, .006, dx, h - .060)
        sagomato([poligono(18, .028)], .006, pittura("nero", 0), .080, .001, dx + .014, h - .060)
    segno([(1.090, .330), (1.170, .290), (1.240, .320)], .022, pittura("bordeaux", 0), .114)
    z = pannello(poligono(90, .480), plastica("nero", .12, 1.), .060, .060, x=-.140, y=.380, smusso=.012)
    for q in (.440, .400, .360, .320, .280, .240):
        sagomato([spostata(poligono(80, q), -.140, .380), spostata(poligono(80, q - .008), -.140, .380)[::-1]], .002, pittura("grigio", 0), z, .0005)
    ze = pannello(poligono(50, .190), pittura("giallo", .04), .006, z, x=-.140, y=.380, smusso=.002)
    sagomato([poligono(20, .026)], .003, pittura("nero", 0), ze, .0005, -.140, .380)
    piatta("33 giri", OSWALD, -.140, .470, ze, None, .050, pittura("nero", 0))
    piatta("all'ora", OSWALD, -.140, .290, ze, None, .050, pittura("nero", 0))
    targa(0, -.480, 2.86, .680, "viola", "crema", (("Movida Lenta", OLEO, .080, 2.00, .260, "crema"), ("aperitivi · musica", OLEO, -.210, 1.30, .130, "giallo")), z=.030)


@insegna("galatone_mimi_e_coco")
def f():
    """Caffetteria: due pappagalli sul trespolo, e uno ripete l'ordinazione dell'altro."""
    strada((3.2, 1.75))
    tubo([(-1.420, .060, .060), (1.420, .060, .060)], .034, vero("wood_table_worn", 1., tinge=(.52, .32, .18), luce=1.2), morbido=False)
    for s, c, c2, t in ((-1, "verde", "giallo", "un caffè"), (1, "celeste", "bianco", "un caffè!")):
        x = s * 1.060
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        pannello(m([(-.050, .080), (.110, .080), (.180, -.180), (.060, -.240)]), pittura("petrolio", .04), .030, .016, smusso=.010)
        z = pannello(m(curva([(-.170, .640), (-.020, .760), (.150, .660), (.200, .400), (.160, .120), (.030, .060), (-.130, .160), (-.170, .400)])), pittura(c, .05, lucido=.5), .100, .050, smusso=.046)
        pannello(m(curva([(.040, .480), (.170, .440), (.200, .180), (.130, .040), (.030, .200)])), pittura("petrolio", .04, lucido=.5), .024, z - .006, smusso=.010)
        zf = pannello(spostata(ovale(.095, .100, 28), x - s * .060, .600), pittura(c2, .03), .008, z - .002, smusso=.003)
        sagomato([poligono(20, .032)], .004, pittura("nero", 0), zf, .001, x - s * .050, .610)
        pannello(m(curva([(-.140, .640), (-.240, .600), (-.250, .480), (-.170, .530), (-.120, .550)])), pittura("arancio", .03, lucido=.6), .050, z - .030, smusso=.018)
        for u in (-.050, .060):
            tubo([(x + s * u, .100, .090), (x + s * u, .060, .104), (x + s * u, .020, .090)], .018, pittura("arancio", 0))
        w, v = -s * .030, (.620 if s < 0 else .400)
        xb = -.420 if s < 0 else .420
        zb = pannello(rett(.700, .200, .09), pittura("bianco", .03), .020, .016, x=xb, y=v, smusso=.006)
        pannello(gi([(xb + s * .300, v + .050), (xb + s * .430, v + .020), (xb + s * .300, v - .030)]), pittura("bianco", .03), .018, .0165, smusso=.005)
        piatta(t, FREDOKA, xb, v, zb, None, .110, pittura("nero", 0))
    targa(0, -.430, 2.64, .700, "marrone", "crema", (("Mimì e Cocò", SANSITA, .090, 1.90, .270, "crema"), ("caffè · cornetti · pasticciotti", SANSITA, -.220, 1.90, .120, "giallo")), z=.044)


@insegna("galatone_negroni_sbagliato")
def f():
    """Pub: il bicchiere servito a testa in giù. Sbagliato, ma con la sua fetta d'arancia."""
    strada((3.2, 1.75))
    x = -.920
    ve = liscio((.82, .90, .92), .05, 1., 0)
    pannello(rett(1.060, .060, .02), vero("wood_table_worn", 1., tinge=(.50, .30, .16), luce=1.2), .130, .012, x=x, y=-.780, smusso=.018)
    z = pannello(gi([(x - .410, -.740), (x + .410, -.740), (x + .340, .400), (x - .340, .400)]), ve, .080, .012, smusso=.028)
    zn = pannello(gi([(x - .350, -.700), (x + .350, -.700), (x + .300, .050), (x - .300, .050)]), pittura("rosso", .02, lucido=1.), .014, z, smusso=.005)
    for k, (u, v, g) in enumerate(((-.150, -.140, 15), (.130, -.300, -18), (-.100, -.520, 8))):
        pannello(spostata(rett(.220, .220, .04), x + u, v, g), liscio((.96, .72, .62), .08, .9, 0), .030, zn + .001 * k, smusso=.012)
    for q, c, zz, d in ((.250, "arancio", .100, .030), (.215, "crema", .130, .004), (.195, "arancio", .134, .004)):
        pannello(poligono(50, q), pittura(c, .03, lucido=.6), d, zz + .010, x=x + .330, y=.430, smusso=.001 if d < .01 else .010)
    for k in range(8):
        g = math.pi * k / 4
        sagomato([gi(riga([(x + .330, .430), (x + .330 + .195 * math.cos(g), .430 + .195 * math.sin(g))], .010))], .002, pittura("crema", 0), .1482 + .0004 * k, .0004)
    targa(.640, -.030, 1.60, 1.000, "nero", "arancio", (("Negroni", LIMELIGHT, .250, 1.20, .220, "crema"), ("birre · panini", LIMELIGHT, -.340, 1.10, .125, "giallo")))
    piatta("Sbagliato", LIMELIGHT, .640, -.060, .0443, 1.34, .220, pittura("arancio", .03), gradi=180)


@insegna("galatone_san_bastianello")
def f():
    """Bar: la tazzina martire, trafitta dalle frecce, che guarda in alto e sopporta. È lunedì mattina."""
    strada((3.2, 1.75))
    x = -.900
    bi = pittura("bianco", .03, lucido=.9)
    sagomato([spostata(ovale(.190, .180, 36), x + .420, -.040), spostata(ovale(.125, .115, 36), x + .420, -.040)[::-1]], .040, bi, .040, .018)
    pannello(ovale(.540, .075, 40), bi, .090, .012, x=x, y=-.440, smusso=.030)
    z = pannello(gi(curva([(x - .420, .340), (x + .420, .340), (x + .390, -.140), (x + .200, -.420), (x - .200, -.420), (x - .390, -.140)])), bi, .120, .016, smusso=.052)
    sagomato(sposta(anello(.330, .090, .034, 50), x, .620), .026, metallo("oro", .1, .1, .1), .060, .010)
    occhi(x, .130, .130, .070, z, (.006, .032))
    segno([(x - .100, -.110), (x, -.070), (x + .100, -.110)], .022, pittura("nero", 0), z)
    for u, v, g in ((-.250, -.090, 205), (.220, -.190, -28), (.270, .180, 30), (-.240, .240, 155)):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        tubo([(x + u, v, z - .006), (x + u + .340 * c, v + .340 * s, z + .030)], .013, vero("oak_veneer_01", .5, tinge=(.76, .52, .30)), morbido=False)
        for e in (-1, 1):
            pannello(gi([(x + u + .250 * c, v + .250 * s), (x + u + .340 * c, v + .340 * s), (x + u + .400 * c - e * .060 * s, v + .400 * s + e * .060 * c), (x + u + .310 * c - e * .060 * s, v + .310 * s + e * .060 * c)]), pittura("carminio", .02), .008, z + .022 + (.001 if e > 0 else 0), smusso=.002)
    targa(.680, -.030, 1.50, .900, "bordeaux", "ocra", (("San", BERK, .270, None, .170, "ocra"), ("Bastianello", BERK, .030, 1.28, .240, "crema"), ("caffè · aperitivi", BERK, -.280, 1.10, .125, "ocra")))


@insegna("galatone_antiquata")
def f():
    """Libreria: il calamaio e la penna d'oca, che non si scaricano mai."""
    strada((3.2, 1.8))
    x = -.980
    z = pannello(gi(raccorda([(x, -.060), (x + .160, -.060), (x + .380, -.380), (x + .380, -.740), (x - .380, -.740), (x - .380, -.380), (x - .160, -.060), (x, -.060)], .05)), liscio((.10, .16, .30), .05, 1., .02), .130, .012, smusso=.050)
    pannello(rett(.400, .080, .03), metallo("ottone", .2, .1, .1), .150, .012, x=x, y=-.040, smusso=.030)
    ze = pannello(rett(.440, .230, .02), pittura("crema", .08, lucido=.1), .006, z, x=x, y=-.520, smusso=.002)
    piatta("blu notte", CAVEAT, x, -.520, ze, .340, .100, pittura("notte", 0))
    pe = gi(curva([(x + .060, .080), (x + .020, .320), (x + .140, .640), (x + .440, .840), (x + .420, .560), (x + .300, .280), (x + .130, .080)]))
    pannello(pe, pittura("panna", .05, lucido=.1), .020, .090, smusso=.008)
    tubo([(x + .020, -.060, .090), (x + .090, .140, .112), (x + .230, .480, .114), (x + .420, .800, .108)], .012, pittura("ocra", 0))
    for k in range(6):
        u, v = x + .110 + .050 * k, .190 + .095 * k
        segno([(u + .010, v), (u + .060 - .004 * k, v + .080)], .006, pittura("tortora", 0), .110, .0015)
        segno([(u - .010, v + .020), (u - .030, v + .110)], .006, pittura("tortora", 0), .110, .0015)
    zc = pannello(rett(1.760, 1.000, .02), pittura("crema", .16, lucido=.1), .024, .012, x=.580, y=-.060, smusso=.008)
    for s in (-1, 1):
        tornio_x([(0, -.94), (.060, -.94), (.070, -.88), (.070, .88), (.060, .94), (0, .94)], pittura("panna", .10, lucido=.1), .580, -.060 + s * .500, .050, .8)
    piatta("Antiquata", CINZEL, .580, .080, zc, 1.44, .250, pittura("bordeaux", .04), grasso=.005)
    piatta("libri · eventi", CAVEAT, .580, -.260, zc, 1.00, .170, pittura("notte", .02), grasso=.003)


@insegna("galatone_scapriccio")
def f():
    """Ristorante: il bavaglino, che anche ai grandi ogni tanto serve. Il sugo è quello di oggi."""
    strada((3.2, 1.85))
    bi = stoffa("crema")
    a = gi(curva([(-1.000, .480), (-.560, .700), (-.380, .480), (0, .330), (.380, .480), (.560, .700), (1.000, .480), (1.340, .0), (1.260, -.540), (.700, -.800), (0, -.840), (-.700, -.800), (-1.260, -.540), (-1.340, .0)]))
    z = pannello(a, bi, .050, .014, smusso=.018)
    b = largo_(a, -.050)
    sagomato([b, largo_(a, -.085)[::-1]], .006, pittura("carminio", .03, lucido=.1), z, .002)
    for s in (-1, 1):
        tubo([(s * .520, .690, .040), (s * .340, .840, .040), (s * .120, .800, .040), (s * .010, .740, .050)], .024, stoffa("carminio"))
        tubo([(s * .010, .740, .050), (s * .180, .620, .044), (s * .100, .560, .040)], .020, stoffa("carminio"))
    pannello(poligono(24, .044), stoffa("carminio"), .070, .030, y=.740, smusso=.022)
    su = pittura("rosso", .02, lucido=.9)
    pannello(gi(curva([(.820, .420), (.960, .350), (1.080, .380), (1.100, .240), (1.020, .140), (.900, .190), (.780, .130), (.760, .280)])), su, .006, z + .0005, smusso=.002)
    for x, y, q in ((.680, .060, .034), (1.130, .070, .026), (.700, .440, .022), (-.960, -.420, .040), (-.880, -.500, .020)):
        pannello(poligono(20, q), su, .005, z + .0005, x=x, y=y, smusso=.002)
    piatta("Scapriccio", LECKERLI, -.060, -.080, z, 1.90, .390, pittura("bosco", .05))
    piatta("antipasti · primi · dolci", LECKERLI, 0, -.520, z, 1.50, .130, pittura("bordeaux", .03))


@insegna("galatone_mamma_tua")
def f():
    """Trattoria: lo zoccolo di mamma, in volo. Prende la mira da quarant'anni e non sbaglia."""
    strada((3.2, 1.75))
    le = vero("oak_veneer_01", .6, tinge=(.82, .58, .34), luce=1.2)
    m = lambda p: gi(spostata(p, .560, .440, -10))
    pannello(m(raccorda([(-.500, .060), (-.720, .060), (-.720, -.420), (-.380, -.420), (-.330, -.240), (-.100, -.210), (.120, -.300), (.740, -.280), (.800, -.110), (.100, -.120), (-.240, .030)], .035)), le, .110, .014, smusso=.040)
    z = pannello(m(curva([(-.130, -.080), (-.020, .220), (.260, .330), (.580, .200), (.800, -.040), (.760, -.150), (.100, -.170)])), pittura("carminio", .06, lucido=.8), .130, .016, smusso=.050)
    for k in range(5):
        q = spostata([(-.040 + .170 * k, -.130 + .004 * k)], .560, .440, -10)[0]
        pannello(poligono(16, .020), metallo("ottone", .1, .1, .1), .010, z - .016, x=q[0], y=q[1] + .010, smusso=.006)
    figura_("daisy", .860, .470, z - .003, .200, pittura("crema", 0), d=.006)
    for y, x0, l in ((.740, -1.380, .900), (.600, -1.200, .760), (.460, -1.420, 1.020), (.320, -1.260, .760), (.180, -1.060, .500)):
        pannello(gi([(x0, y), (x0 + l, y - .010), (x0 + l + .030, y - .032), (x0 + l, y - .050)]), pittura("petrolio", .04), .014, .012, smusso=.005)
    targa(0, -.440, 2.86, .740, "marrone", "crema", (("Mamma Tua", BOWLBY, .100, 2.00, .270, "crema"), ("antipasti · primi · dolci", OSWALD, -.220, 1.70, .140, "giallo")), legno=True, z=.030)


@insegna("galatone_visconte_store")
def f():
    """Abbigliamento: lo stemma del visconte: inquartato di gruccia, farfallino, cilindro e bottone."""
    strada((3.2, 1.85))
    x = -.920
    oro_ = metallo("oro", .2, .1, .1)
    a = gi([(x - .500, .460), (x + .500, .460), (x + .500, -.100)] + curva([(x + .480, -.300), (x + .260, -.660), (x, -.840), (x - .260, -.660), (x - .480, -.300)], False, 6) + [(x - .500, -.100)])
    z = pannello(a, oro_, .060, .012, smusso=.022)
    b = largo_(a, -.045)
    zs = z
    for sx, sy, c in ((-1, 1, "bordeaux"), (1, 1, "crema"), (-1, -1, "crema"), (1, -1, "bordeaux")):
        x0, x1 = sorted((x + sx * .010, x + sx * .6)); y0, y1 = sorted((-.120 + sy * .010, -.120 + sy * .9))
        ritaglia([gi([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])], b, pittura(c, .06, lucido=.5), zs, .006, 0)
    zt = zs + .007
    figura_("bow-tie", x + .235, .170, zt, .320, pittura("nero", .02), d=.014)
    figura_("top-hat", x - .220, -.360, zt, .270, pittura("nero", .02), d=.014)
    cr = pittura("crema", .02)
    tubo([(x - .360, .080, zt + .008), (x - .110, .080, zt + .008), (x - .235, .220, zt + .008), (x - .360, .080, zt + .008)], .014, cr, morbido=False)
    tubo([(x - .235, .220, zt + .008), (x - .235, .270, zt + .008), (x - .190, .320, zt + .008), (x - .240, .350, zt + .008), (x - .280, .310, zt + .008)], .014, cr)
    zb = pannello(poligono(40, .120), cr, .014, zt, x=x + .200, y=-.330, smusso=.005)
    for u in (-.035, .035):
        for v in (-.035, .035):
            sagomato([poligono(14, .016)], .002, pittura("nero", 0), zb, .0005, x + .200 + u, -.330 + v)
    figura_("imperial-crown", x, .650, .030, .480, oro_, d=.050)
    targa(.620, -.060, 1.66, .860, "bosco", "ocra", (("Visconte", CINZEL, .190, 1.34, .230, "crema"), ("Store", CINZEL, -.060, None, .160, "ocra"), ("abiti · maglie · jeans", CINZEL, -.300, 1.40, .100, "crema")))


@insegna("galatone_quale")
def f():
    """Bar: il gioco delle tre tazzine. Il caffè sta sotto una. Quale?"""
    strada((3.2, 1.75))
    bi = pittura("bianco", .03, lucido=.9)
    pannello(rett(2.86, .100, .02), stoffa("bosco"), .140, .012, y=-.020, smusso=.030)
    for k, (x, c, dy, g) in enumerate(((-.920, "carminio", 0, 0), (0, "blu", .130, 12), (.920, "carminio", 0, 0))):
        m = lambda p: gi(spostata(p, x, .340 + dy, g))
        sagomato([m(spostata(ovale(.150, .130, 30), .330, .0)), m(spostata(ovale(.095, .078, 30), .330, .0))[::-1]], .036, bi, .040, .016)
        z = pannello(m(curva([(-.340, -.310), (.340, -.310), (.310, .060), (.170, .290), (-.170, .290), (-.310, .060)])), bi, .110, .020, smusso=.050)
        pannello(m(spostata(rett(.300, .050, .02), 0, .300)), bi, .090, .020, smusso=.020)
        sagomato([m([(-.326, -.250), (.326, -.250), (.322, -.190), (-.322, -.190)])], .003, pittura(c, 0), z, .0008)
        u, v = spostata([(0, .030)], x, .340 + dy, g)[0]
        piatta("?", ALFA, u, v, z, None, .260, pittura(c, .02), gradi=g)
    targa(0, -.460, 2.60, .720, "notte", "ocra", (("Quale?", ALFA, .090, 1.40, .280, "crema"), ("caffè · aperitivi", ALFA, -.220, 1.40, .125, "giallo")), z=.030)


@insegna("galatone_mariangiola")
def f():
    """Parrucchiere: la treccia di Mariangiola, lunga quanto la porta e col fiocco in fondo."""
    strada((3.2, 1.6))
    ca = [pittura(c, .04, lucido=.5) for c in ("marrone", "cacao")]
    for k in range(13):
        for s in (-1, 1):
            pannello(gi(spostata(curva([(-.170, 0), (-.060, .090), (.100, .080), (.170, 0), (.060, -.080), (-.100, -.080)]), -1.250 + .180 * k + .050 * s, .470 + s * .062, -s * 34)), ca[(k + (s > 0)) % 2], .080, .020 + .0015 * k + .012 * (s > 0), smusso=.034)
    fi = stoffa("fucsia")
    for s in (-1, 1):
        pannello(gi(curva([(1.120, .470), (1.120 + s * .110, .700), (1.120 + s * .250, .640), (1.120 + s * .200, .480)])), fi, .060, .090 + .004 * (s > 0), smusso=.026)
        pannello(gi([(1.110, .450), (1.120 + s * .060, .470), (1.120 + s * .200, .200), (1.120 + s * .110, .220), (1.120 + s * .050, .180)]), fi, .024, .086 + .003 * (s > 0), smusso=.010)
    pannello(poligono(30, .070), fi, .080, .090, x=1.120, y=.480, smusso=.032)
    targa(-.080, -.300, 2.56, .820, "petrolio", "crema", (("Mariangiola", PLAYBALL, .110, 2.04, .330, "crema"), ("taglio · colore · piega", YESEVA, -.240, 1.60, .130, "rosa")), z=.014)


@insegna("galatone_tulipano")
def f():
    """Lavanderia: l'oblò della lavatrice, e dentro gira un tulipano. Delicati, trenta gradi."""
    strada((3.2, 1.7))
    x = -.860
    z = pannello(rett(1.240, 1.480, .08), pittura("bianco", .05, lucido=.8), .070, .012, x=x, smusso=.028)
    sagomato([gi(riga([(x - .58, .480), (x + .58, .480)], .010))], .002, pittura("grigio", 0), z, .0005)
    for k, c in enumerate(("rosa", "verde")):
        pannello(poligono(24, .045), plastica(c, .1, .9), .020, z, x=x + .300 + .150 * k, y=.600, smusso=.008)
    pannello(rett(.420, .120, .02), pittura("grigio", .03), .010, z, x=x - .320, y=.600, smusso=.003)
    sagomato([spostata(poligono(70, .500), x, -.120), spostata(poligono(70, .410), x, -.120)[::-1]], .050, metallo("acciaio", .15, .1, .1), z, .020)
    zv = pannello(poligono(70, .412), liscio((.30, .56, .68), .05, 1., .02), .012, z, x=x, y=-.120, smusso=.003)
    m = lambda p: gi(spostata(p, x, -.120, 28))
    tubo([(*q, zv + .012) for q in spostata([(0, .0), (.030, -.160), (-.010, -.320)], x, -.120, 28)], .020, pittura("verde", 0))
    for s in (-1, 1):
        pannello(m([(s * u, v) for u, v in curva([(.010, -.300), (.150, -.120), (.140, .020), (.060, -.120)])]), pittura("verde", .03), .012, zv + .004 + (.001 if s > 0 else 0), smusso=.005)
    for s, c in ((-1, "fucsia"), (1, "fucsia")):
        pannello(m([(s * u, v) for u, v in curva([(.0, .0), (.130, .050), (.160, .300), (.060, .220), (0, .120)])]), pittura(c, .03, lucido=.5), .026, zv + .006 + (.001 if s > 0 else 0), smusso=.010)
    pannello(m(curva([(0, -.010), (.085, .080), (0, .310), (-.085, .080)])), pittura("rosa", .03, lucido=.5), .030, zv + .010, smusso=.012)
    for u, v, q in ((-.260, .060, .046), (-.180, -.240, .032), (.270, -.150, .040), (.200, .200, .026), (-.300, -.110, .024)):
        pannello(poligono(24, q), pittura("bianco", 0, lucido=.9), .016, zv + .002, x=x + u, y=-.120 + v, smusso=.007)
    targa(.680, -.030, 1.54, .860, "bordeaux", "rosa", (("Tulipano", OLEO, .110, 1.24, .280, "crema"), ("lavanderia · stireria", OLEO, -.230, 1.24, .125, "rosa")))


@insegna("galatone_effe_effe")
def f():
    """Parrucchiere: due effe coi denti. Messe schiena a schiena fanno un pettine doppio."""
    strada((3.2, 1.6))
    for s, c in ((-1, "carminio"), (1, "nero")):
        x = -.880 + s * .085
        m = lambda p: gi([(x + s * u, v) for u, v in p])
        pe = plastica(c, .15, .9)
        pannello(m([(-.070, -.700), (.110, -.700), (.110, .700), (-.070, .700)]), pe, .080, .012, smusso=.024)
        for k in range(5):
            pannello(m([(.080, .680 - .066 * k), (.520 - .010 * k, .668 - .066 * k), (.520 - .010 * k, .652 - .066 * k), (.080, .640 - .066 * k)]), pe, .046, .020, smusso=.010)
        for k in range(5):
            pannello(m([(.080, .120 - .066 * k), (.400 - .010 * k, .108 - .066 * k), (.400 - .010 * k, .092 - .066 * k), (.080, .080 - .066 * k)]), pe, .046, .020, smusso=.010)
    targa(.640, -.010, 1.50, .860, "crema", "nero", (("Effe Effe", ALFA, .110, 1.24, .260, "nero"), ("taglio · piega", ALFA, -.230, 1.06, .130, "carminio")))


@insegna("galatone_spilucco")
def f():
    """Pasticceria: il vassoio dei pasticciotti, che dal primo all'ultimo qualcuno ha spiluccato."""
    strada((3.2, 1.6))
    fr = granuloso((.86, .58, .26), (.70, .40, .14), 9, .006, .5)
    cr = pittura("giallo", .02, lucido=.5)
    pannello(rett(2.86, .070, .03), metallo("acciaio", .1, .1, .1), .150, .012, y=.060, smusso=.024)
    for s in (-1, 1):
        tubo([(s * 1.360, .060, .090), (s * 1.460, .110, .090), (s * 1.400, .170, .090), (s * 1.310, .100, .090)], .018, metallo("acciaio", .1, .1, .1))
    r = random.Random(8)
    for k, t in enumerate((1., .74, .48, .24)):
        x = -1.000 + .660 * k
        n = 24
        pi = []
        for j in range(n + 1):
            g = math.radians(180 * j / n)
            pi.append((x + .270 * math.copysign(abs(math.cos(g)) ** .7, math.cos(g)), .110 + .330 * math.sin(g) ** .7 if 0 < j < n else .110))
        X = x - .270 + .540 * t
        if t < 1:
            tagl = [(X - .040, .110), (X + .014, .170), (X - .044, .220), (X + .010, .280), (X - .040, .330), (X + .010, .390), (X - .030, .440), (X - .030, .5)]
            alto = [p for p in pi if p[0] < X - .035]
            yy = alto[0][1]
            pi = [p for p in tagl if p[1] < yy] + alto
        zz = pannello(gi(pi), fr, .110, .030, smusso=.030)
        if t < 1:
            pannello(gi([(X - .090, .135), (X - .050, .170), (X - .084, .220), (X - .054, .280), (X - .090, min(yy, .36) - .030), (X - .130, .250)]), cr, .010, zz - .006, smusso=.003)
        for _ in range(int(14 * (1 - t))):
            pannello(poligono(7, r.uniform(.012, .024)), fr, .020, .164, x=r.uniform(X + .030, x + .300), y=.112, smusso=.006)
    targa(0, -.380, 2.60, .720, "bordeaux", "ocra", (("Spilucco", LOBSTER, .090, 1.60, .310, "crema"), ("pasticciotti · fruttoni", LOBSTER, -.220, 1.50, .130, "giallo")), z=.030)


@insegna("galatone_giannette")
def f():
    """Estetica: la mano con lo smalto appena messo. Adesso per venti minuti non si tocca niente."""
    strada((3.2, 1.9))
    x = -.920
    pe = pittura("salmone", .03, lucido=.3)
    sm = pittura("carminio", .0, lucido=1.)
    pannello(rett(.440, .300, .06), stoffa("bianco"), .110, .010, x=x, y=-.740, smusso=.040)
    pannello(gi(curva([(x - .200, -.640), (x - .290, -.240), (x - .270, .060), (x, .100), (x + .250, .060), (x + .270, -.220), (x + .190, -.640)])), pe, .080, .016, smusso=.036)
    for k, (u, v, l, g) in enumerate(((-.290, .000, .560, 104), (-.100, .060, .680, 94), (.090, .060, .640, 85), (.260, -.010, .480, 74), (.240, -.260, .440, 34))):
        c, s = math.cos(math.radians(g)), math.sin(math.radians(g))
        pannello(spostata(rett(l, .140, .069), x + u * .8 + c * l * .42, v + s * l * .42, g), pe, .074, .018 + .002 * k, smusso=.034)
        pannello(spostata(ovale(.090, .052, 26, .8), x + u * .8 + c * l * .86, v + s * l * .86, g), sm, .016, .018 + .002 * k + .070, smusso=.007)
    sagomato(sposta(anello(.088, .040, .020, 30), x + .070, .300), .020, metallo("oro", .1, .1, .1), .092, .007)
    targa(.660, .050, 1.52, .820, "petrolio", "rosa", (("Giannette", PLAYBALL, .110, 1.30, .300, "crema"), ("bellezza · benessere", YESEVA, -.240, 1.30, .115, "rosa")))


@insegna("galatone_piramide")
def f():
    """Ottica: la piramide con gli occhiali da sole, che quattromila anni di deserto stancano la vista."""
    strada((3.2, 1.75))
    x = -.780
    sa = [granuloso((.92, .76, .46), (.82, .64, .34), 24, .004, .9), granuloso((.78, .60, .34), (.68, .50, .26), 24, .004, .9)]
    for k in range(8):
        y = -.740 + .180 * k
        w0, w1 = .720 * (1 - k / 8), .720 * (1 - (k + 1) / 8)
        d = .090 - .006 * k
        pannello(gi([(x - w0, y), (x + w0 * .25, y), (x + w1 * .25, y + .176), (x - w1, y + .176)]), sa[0], d, .012, smusso=.008)
        pannello(gi([(x + w0 * .25 + .004, y), (x + w0, y), (x + w1, y + .176), (x + w1 * .25 + .004, y + .176)]), sa[1], d, .0121, smusso=.008)
    ne = plastica("nero", .05, 1.)
    for s in (-1, 1):
        pannello(gi(curva([(x + s * .030, .060), (x + s * .400, .080), (x + s * .390, -.140), (x + s * .220, -.220), (x + s * .060, -.140)])), ne, .030, .110 + (.001 if s > 0 else 0), smusso=.011)
        pannello(gi([(x + s * .120, .020), (x + s * .180, .020), (x + s * .120, -.120), (x + s * .080, -.100)]), pittura("ardesia", 0, lucido=.9), .002, .1412, smusso=.0005)
    scatola(.760, .040, .030, ne, x, .060, .112, .008)
    targa(.700, .0, 1.44, .820, "petrolio", "ocra", (("Piramide", CINZEL, .100, 1.20, .220, "crema"), ("occhiali · lenti", CINZEL, -.220, 1.14, .115, "ocra")), z=.014)


@insegna("galatone_la_chiazzetta")
def f():
    """Pizzeria: una chiazza di pomodoro, piccola non proprio. Sul bianco non va più via."""
    strada((3.2, 1.75))
    a = gi(curva([(-1.180, .060), (-1.340, .300), (-1.160, .460), (-.900, .400), (-.700, .620), (-.420, .500), (-.100, .660), (.200, .520), (.520, .700), (.760, .480), (1.060, .540), (1.200, .300), (1.420, .180), (1.240, -.060), (1.320, -.340), (1.060, -.460), (.800, -.420), (.620, -.660), (.400, -.520), (.060, -.640), (-.260, -.500), (-.520, -.700), (-.720, -.480), (-1.020, -.540), (-1.100, -.300), (-1.380, -.220)], True, 7))
    z = pannello(a, pittura("rosso", .04, lucido=1.), .060, .012, smusso=.028)
    for x, y, q in ((-1.420, .600, .060), (-1.260, -.680, .050), (1.380, .580, .070), (.180, .790, .040), (1.420, -.620, .040), (.900, -.700, .060)):
        pannello(poligono(28, q), pittura("rosso", .02, lucido=1.), .040, .012, x=x, y=y, smusso=.018)
    for x, y, g in ((-1.060, .300, 30), (1.060, -.260, -40)):
        for s in (-1, 1):
            pannello(spostata(ovale(.130, .050, 24), x + .09 * s * math.cos(math.radians(g)), y + .09 * s * math.sin(math.radians(g)), g + 30 * s), pittura("bosco", .04, lucido=.5), .016, z - .002 + (.002 if s > 0 else 0), smusso=.007)
    piatta("La Chiazzetta", LILITA, 0, .080, z, 1.90, .320, pittura("panna", .03))
    piatta("pizze · calzoni", LILITA, 0, -.280, z, 1.16, .150, pittura("giallo", .02))


@insegna("galatone_lu_furnaru")
def f():
    """Panificio: il forno a cupola, acceso dalle quattro, e fuori la pagnotta che aspetta."""
    strada((3.2, 1.75))
    x = -.860
    pi = granuloso((.88, .80, .66), (.76, .66, .50), 26, .004, .9)
    a = [(x - .640, -.740), (x + .640, -.740)] + [(x + .640 * math.cos(math.radians(g)), -.060 + .640 * math.sin(math.radians(g))) for g in range(0, 181, 9)]
    z = pannello(gi(a), pi, .100, .012, smusso=.036)
    pannello(rett(.220, .300, .02), pi, .080, .0125, x=x + .300, y=.620, smusso=.024)
    tubo([(x + .300, .780, .060), (x + .360, .820, .050), (x + .320, .850, .050)], .016, pittura("bianco", 0))
    ma = granuloso((.74, .34, .20), (.60, .25, .14), 16, .004, .8)
    for k in range(9):
        g = 10 + 20 * k
        pannello(spostata(rett(.130, .110, .010), x + .400 * math.cos(math.radians(g)), -.060 + .400 * math.sin(math.radians(g)), g), ma, .030, z - .004, smusso=.008)
    bo = gi([(x - .335, -.240), (x + .335, -.240)] + [(x + .335 * math.cos(math.radians(g)), -.060 + .335 * math.sin(math.radians(g))) for g in range(0, 181, 10)])
    zb = pannello(bo, pittura("nero", 0, lucido=0), .004, z, smusso=.001)
    for k, (u, h, c) in enumerate(((-.17, .26, (1., .30, .05)), (.0, .36, (1., .50, .10)), (.16, .28, (1., .30, .05)))):
        LUCI.append(sagomato([goccia(0, 0, h, .150, 90)], .010, acceso(c, 1.), zb + .002 * k, .003, x + u, -.100 + .02 * (k == 1)))
    pannello(rett(.860, .080, .02), pi, .150, .012, x=x, y=-.270, smusso=.026)
    pa = granuloso((.84, .58, .28), (.60, .34, .12), 8, .008, .7)
    zp = pannello(gi(curva([(x - .300, -.680), (x - .260, -.500), (x, -.430), (x + .260, -.500), (x + .300, -.680)])), pa, .070, z - .002, smusso=.030)
    for u in (-.12, 0, .12):
        tubo([(x + u - .03, -.610, zp - .002), (x + u + .03, -.500, zp - .002)], .010, pittura("crema", 0), morbido=False)
    targa(.720, -.030, 1.42, .900, "mattone", "crema", (("Lu", LOBSTER, .280, None, .150, "giallo"), ("Furnaru", LOBSTER, .040, 1.16, .290, "crema"), ("pane · friselle · pizzi", LOBSTER, -.290, 1.20, .120, "giallo")), legno=True)


@insegna("galatone_vamos")
def f():
    """Calzature: l'espadrilla con la suola di corda e i nastri, pronta per la fiesta."""
    strada((3.2, 1.6))
    st = stoffa("carminio")
    z = pannello(gi(curva([(-1.360, .100), (-1.380, .480), (-1.240, .640), (-1.060, .540), (-.900, .320), (-.500, .190), (-.060, .300), (.360, .400), (.860, .330), (1.240, .120), (1.380, -.140), (1.360, -.330), (0, -.340), (-1.340, -.330)])), st, .090, .014, smusso=.040)
    co = corda_()
    for k in range(5):
        y = -.370 - .062 * k
        tubo([(-1.400 + .006 * k, y, .070), (0, y - .006, .078), (1.400 - .006 * k, y, .070)], .036, co)
    for k in range(23):
        x = -1.340 + .1218 * k
        tubo([(x, -.290, .092), (x + .030, -.340, .112), (x + .060, -.370, .100)], .010, pittura("crema", 0))
    fi = stoffa("giallo")
    for s in (-1, 1):
        pannello(gi(curva([(.300, .380), (.300 + s * .140, .540), (.300 + s * .320, .500), (.300 + s * .240, .360)])), fi, .040, .090 + (.002 if s > 0 else 0), smusso=.018)
    pannello(poligono(24, .056), fi, .060, .092, x=.300, y=.400, smusso=.026)
    piatta("Vamos", CHANGO, .060, -.010, z, 1.50, .250, pittura("giallo", .04))
    piatta("scarpe · sandali", OSWALD, .060, -.235, z, 1.10, .110, pittura("crema", .02))


@insegna("galatone_ministampe")
def f():
    """Copisteria: la stampante piccola piccola, col foglio lungo lungo."""
    strada((3.2, 1.6))
    x = 1.120
    pl = plastica("crema", .15, .8)
    f1 = gi([(-1.420, -.520), (.960, -.420), (.960, .480), (-1.420, .560)])
    zf = pannello(f1, pittura("bianco", .03, lucido=.1), .014, .060, smusso=.004)
    for k in range(5):
        tubo([(-1.420, .480 - .22 * k, .060), (-1.440, .440 - .22 * k, .066), (-1.420, .400 - .22 * k, .060)], .004, pittura("grigio", 0))
    for s in (-1, 1):
        for k in range(18):
            u = -1.340 + .130 * k
            sagomato([poligono(12, .016)], .0015, pittura("grigio", 0), zf, .0003, u, (.020 + s * (.480 - .030 * (k / 18))) - (0 if s > 0 else -.020))
    pannello(rett(.560, 1.080, .07), pl, .120, .012, x=x, y=.030, smusso=.040)
    pannello(rett(.100, .960, .02), pittura("nero", .02, lucido=.3), .010, .128, x=x - .190, y=.030, smusso=.003)
    LUCI.append(sagomato([poligono(18, .026)], .010, acceso((.2, 1., .3), 1.), .132, .003, x + .130, .420))
    for k, c in enumerate(("carminio", "giallo", "blu")):
        pannello(poligono(20, .036), plastica(c, .1, .9), .014, .130, x=x + .130, y=.280 - .110 * k, smusso=.005)
    piatta("Ministampe", FREDOKA, -.260, .120, zf, 2.00, .290, pittura("bordeaux", .02), peso=700)
    piatta("stampe · fotocopie", FREDOKA, -.260, -.200, zf, 1.50, .150, pittura("blu", .02), peso=600)


@insegna("galatone_vamos_junior")
def f():
    """Calzature: le scarpine col velcro e la lucetta sotto il tallone, che si accende a ogni passo."""
    strada((3.2, 1.6))
    for k, (x, y, c, c2) in enumerate(((-1.020, .060, "celeste", "giallo"), (-.740, -.300, "carminio", "bianco"))):
        m = lambda p: gi([(x + u, y + v) for u, v in p])
        zz = .012 + .040 * k
        z = pannello(m(curva([(-.380, .360), (-.160, .400), (-.060, .240), (.200, .160), (.420, .060), (.440, -.100), (-.400, -.120), (-.420, .100)])), pittura(c, .05, lucido=.7), .090, zz, smusso=.038)
        pannello(m(spostata(rett(.900, .110, .05), .010, -.160)), plastica("bianco", .1, .9), .110, zz, smusso=.034)
        for j in range(2):
            pannello(spostata(rett(.250, .070, .03), x - .020 + .130 * j, y + .190 - .070 * j, 62), pittura(c2, .02, lucido=.6), .020, z - .010, smusso=.008)
        LUCI.append(sagomato([rett(.110, .050, .02)], .006, acceso((1., .24, .1) if k == 0 else (.3, 1., .4), 1.), zz + .108, .002, x - .330, y - .160))
        pannello(stella(x - .260, y + .080, 5, .070, .030), pittura(c2, 0), .008, z, smusso=.002)
    targa(.640, -.010, 1.54, .900, "petrolio", "giallo", (("Vamos", CHANGO, .220, 1.10, .190, "giallo"), ("Junior", LILITA, -.030, None, .190, "crema"), ("scarpe · borse", LILITA, -.300, 1.00, .130, "giallo")))


@insegna("galatone_colibri")
def f():
    """Gioielleria: il colibrì fermo a mezz'aria, smalto e oro, che beve da un anello."""
    strada((3.2, 1.7))
    oro_ = metallo("oro", .15, .1, .1)
    ve = pittura("verde", .0, lucido=1.)
    x = -1.020
    pannello(gi([(x - .040, -.160), (x + .060, -.200), (x - .060, -.660), (x - .160, -.520), (x - .260, -.620), (x - .160, -.300)]), pittura("petrolio", 0, lucido=1.), .030, .014, smusso=.012)
    for k, (l, g, c) in enumerate(((.66, 118, "petrolio"), (.60, 136, "celeste"), (.50, 154, "petrolio"))):
        pannello(gi(spostata(curva([(0, .030), (l * .6, .100), (l, 0), (l * .5, -.050), (0, -.040)]), x + .040, .060, g)), pittura(c, 0, lucido=1.), .024, .050 - .008 * k, smusso=.010)
    z = pannello(gi(curva([(x - .120, -.260), (x - .100, .060), (x + .060, .240), (x + .220, .280), (x + .300, .180), (x + .220, .060), (x + .140, -.120), (x + .020, -.280)])), ve, .080, .050, smusso=.036)
    pannello(gi(curva([(x + .120, .120), (x + .220, .070), (x + .130, -.120), (x + .030, -.220), (x + .030, -.060)])), pittura("carminio", 0, lucido=1.), .016, z - .006, smusso=.007)
    sagomato([poligono(18, .024)], .006, pittura("nero", 0, lucido=.9), z - .001, .002, x + .200, .200)
    tubo([(x + .280, .200, .090), (x + .480, .190, .084), (x + .640, .140, .080)], .014, oro_)
    X = .0
    sagomato([spostata(poligono(60, .230), X - .220, -.120), spostata(poligono(60, .180), X - .220, -.120)[::-1]], .040, oro_, .030, .016)
    pannello(gi([(X - .320, .190), (X - .270, .240), (X - .170, .240), (X - .120, .190), (X - .220, .070)]), pittura("rosa", 0, lucido=1.), .050, .034, smusso=.018)
    targa(.800, -.040, 1.32, .860, "bordeaux", "ocra", (("Colibrì", YESEVA, .110, 1.08, .270, "crema"), ("gioielli · orologi", YESEVA, -.230, 1.08, .110, "ocra")))


@insegna("galatone_l_angolo_umano")
def f():
    """Bomboniere: il sacchetto di tulle col nastro e i confetti. Cinque, come si usa."""
    strada((3.2, 1.75))
    x = -.920
    tu = stoffa("bianco")
    pannello(gi(curva([(x - .110, .200), (x - .420, .560), (x - .240, .600), (x - .140, .720), (x, .600), (x + .140, .720), (x + .240, .600), (x + .420, .560), (x + .110, .200)])), tu, .050, .020, smusso=.018)
    pannello(gi(curva([(x - .100, .170), (x - .400, -.060), (x - .500, -.420), (x - .330, -.680), (x, -.720), (x + .330, -.680), (x + .500, -.420), (x + .400, -.060), (x + .100, .170)])), tu, .100, .014, smusso=.044)
    for k, (u, v, g, c) in enumerate(((-.190, -.240, 30, "rosa"), (.160, -.220, -20, "celeste"), (-.020, -.390, 10, "panna"), (-.260, -.510, -24, "celeste"), (.220, -.500, 32, "rosa"))):
        pannello(spostata(ovale(.140, .085, 32), x + u, v, g), pittura(c, .02, lucido=.9), .050, .100 + .002 * k, smusso=.022)
    na = pittura("carminio", .02, lucido=.6)
    for s in (-1, 1):
        pannello(gi(curva([(x, .190), (x + s * .140, .330), (x + s * .320, .290), (x + s * .260, .140), (x + s * .100, .130)])), na, .040, .110 + (.002 if s > 0 else 0), smusso=.018)
        pannello(gi([(x, .180), (x + s * .060, .190), (x + s * .260, -.080), (x + s * .170, -.060), (x + s * .130, -.130)]), na, .016, .104 + (.002 if s > 0 else 0), smusso=.006)
    pannello(rett(.140, .120, .04), na, .060, .110, x=x, y=.190, smusso=.024)
    targa(.620, -.040, 1.62, .900, "bordeaux", "rosa", (("L'Angolo", PLAYBALL, .230, None, .230, "crema"), ("Umano", PLAYBALL, -.040, None, .250, "crema"), ("bomboniere · confetti", YESEVA, -.310, 1.36, .115, "rosa")))


@insegna("galatone_mielino")
def f():
    """Abbigliamento: la gruccia intinta nel miele, che cola piano sul nome."""
    strada((3.2, 1.8))
    ac = metallo("ottone", .15, .1, .1)
    tubo([(0, .480, .050), (0, .600, .050), (.090, .670, .050), (.100, .790, .050), (0, .840, .050), (-.100, .780, .050)], .026, ac)
    o = [(0, .500), (.300, .440), (1.360, .060), (1.430, -.040), (1.340, -.110), (1.180, -.060), (0, .230), (-1.180, -.060), (-1.340, -.110), (-1.430, -.040), (-1.360, .060), (-.300, .440)]
    pannello(gi(curva(o, True, 6)), vero("oak_veneer_01", .6, tinge=(.72, .48, .26), luce=1.2), .080, .014, smusso=.032)
    mi = liscio((.96, .58, .08), .05, 1., .04)
    g_ = [(-1.060, .190), (-.500, .400), (0, .530), (.500, .400), (1.060, .190), (1.080, -.140), (1.010, -.160), (.960, .010), (.760, .060), (.720, -.150), (.650, -.200), (.580, -.120), (.540, .120), (.300, .190), (.260, .060), (.190, .060), (.140, .220), (-.200, .210), (-.240, -.060), (-.310, -.130), (-.380, -.050), (-.420, .150), (-.680, .080), (-.720, -.060), (-.790, -.060), (-.840, .040), (-1.000, .0), (-1.060, -.060)]
    pannello(gi(curva(g_, True, 5)), mi, .070, .050, smusso=.030)
    targa(0, -.540, 2.30, .620, "blu", "ocra", (("Mielino", LOBSTER, .085, 1.40, .270, "giallo"), ("moda donna · uomo", LOBSTER, -.180, 1.14, .115, "crema")), z=.014)


@insegna("galatone_pc_not")
def f():
    """Elettronica: il computer malato, col termometro in bocca e la borsa dell'acqua in testa."""
    strada((3.2, 1.75))
    x = -.880
    pl = plastica("crema", .18, .6)
    pannello(rett(.640, .070, .02), pl, .130, .012, x=x, y=-.760, smusso=.022)
    pannello(gi([(x - .150, -.540), (x + .150, -.540), (x + .200, -.740), (x - .200, -.740)]), pl, .080, .012, smusso=.024)
    z = pannello(rett(1.220, .980, .08), pl, .110, .012, x=x, y=-.060, smusso=.040)
    zv = pannello(rett(1.000, .740, .06), pittura("blu", .03, lucido=.9), .008, z, x=x, y=-.030, smusso=.003)
    cr = pittura("crema", 0)
    for s in (-1, 1):
        segno([(x + s * .300, .170), (x + s * .220, .130), (x + s * .130, .150)], .026, cr, zv, .003)
        segno([(x + s * .290, .070), (x + s * .210, .020), (x + s * .130, .070)], .026, cr, zv, .003)
    segno([(x - .160, -.230), (x - .060, -.170), (x + .060, -.230), (x + .160, -.180)], .028, cr, zv, .003)
    tubo([(x + .100, -.200, zv + .016), (x + .520, -.060, zv + .030)], .030, liscio((.90, .95, .96), .05, 1., 0), morbido=False)
    tubo([(x + .100, -.200, zv + .034), (x + .380, -.106, zv + .050)], .010, pittura("rosso", 0), morbido=False)
    pannello(gi(curva([(x - .420, .460), (x - .380, .640), (x - .100, .680), (x - .060, .780), (x + .100, .780), (x + .120, .680), (x + .380, .640), (x + .430, .450), (x, .400)])), pittura("carminio", .04, lucido=.3), .110, .034, smusso=.046)
    pannello(rett(.220, .050, .02), plastica("nero", .2, .7), .080, .040, x=x + .020, y=.800, smusso=.020)
    targa(.680, -.030, 1.50, .860, "viola", "crema", (("PC Not", PAYTONE, .110, 1.16, .280, "crema"), ("computer · riparazioni", PAYTONE, -.230, 1.26, .115, "giallo")))


@insegna("galatone_biondo")
def f():
    """Casalinghi: la pentola con la chioma bionda: sono vermicelli, e vanno pettinati."""
    strada((3.2, 1.75))
    x = -.900
    ac = metallo("acciaio", .15, .1, .08)
    r = random.Random(3)
    gi_ = [pittura("giallo", .02, lucido=.4), pittura("ocra", .02, lucido=.4)]
    for k in range(34):
        u = -.380 + .760 * k / 33
        s = 1 if u > 0 else -1
        h = .600 + .180 * math.cos(u * 3.4) + r.uniform(-.03, .03)
        tubo([(x + u * .5, .160, .060), (x + u * .7, h, .070 + .014 * (k % 3)), (x + u + s * .190, h - .060, .084 + .014 * (k % 3)), (x + u * .7 + s * .400, .060 + r.uniform(-.10, .04), .100 + .010 * (k % 3))], .020, gi_[k % 2])
    for s in (-1, 1):
        tubo([(x + s * .440, -.180, .060), (x + s * .600, -.170, .060), (x + s * .600, -.340, .060), (x + s * .440, -.350, .060)], .034, plastica("nero", .2, .8))
    z = pannello(gi(raccorda([(x, .120), (x + .480, .120), (x + .460, -.700), (x - .460, -.700), (x - .480, .120), (x, .120)], .08)), ac, .130, .014, smusso=.050)
    pannello(rett(1.020, .070, .03), ac, .150, .012, x=x, y=.110, smusso=.028)
    occhi(x, -.170, .140, .066, z, (0, .006))
    segno([(x - .150, -.380), (x, -.450), (x + .150, -.380)], .026, pittura("nero", 0), z)
    targa(.680, -.060, 1.48, .860, "notte", "giallo", (("Biondo", OLEO, .110, 1.14, .300, "giallo"), ("pentole · piatti · regali", OLEO, -.240, 1.26, .120, "crema")))


@insegna("galatone_lalla")
def f():
    """Parrucchiere: la spazzola che diventa un microfono, e dallo specchio nessuno protesta."""
    strada((3.2, 1.8))
    y = .360
    z = pannello(gi(curva([(-1.400, y), (-1.300, y + .230), (-.800, y + .260), (-.260, y + .180), (.0, y + .070), (.560, y + .090), (1.060, y + .070), (1.120, y), (1.060, y - .070), (.560, y - .090), (.0, y - .070), (-.260, y - .180), (-.800, y - .260), (-1.300, y - .230)])), pittura("fucsia", .05, lucido=.9), .100, .014, smusso=.040)
    pannello(ovale(.520, .185, 50, .9), pittura("rosa", .03, lucido=.3), .020, z - .004, x=-.820, y=y, smusso=.009)
    for j in range(5):
        for k in range(11):
            u, v = -1.240 + .084 * k, -.130 + .065 * j
            if (u + .820) ** 2 / .47 ** 2 + v ** 2 / .16 ** 2 < 1:
                pannello(poligono(12, .014), plastica("nero", .2, .7), .040, z + .010, x=u, y=y + v, smusso=.007)
    for x, v, h in ((.300, .640, 1), (.700, .560, 0), (1.240, .600, 1)):
        m = pittura("notte", .02)
        pannello(spostata(ovale(.060, .044, 20), x, v - .020, 20), m, .024, .012, smusso=.009)
        tubo([(x + .050, v, .026), (x + .050, v + .180, .026)], .012, m, morbido=False)
        if h:
            pannello(gi([(x + .044, v + .186), (x + .150, v + .110), (x + .150, v + .070), (x + .044, v + .130)]), m, .016, .014, smusso=.005)
    targa(.060, -.380, 2.60, .700, "bordeaux", "rosa", (("Lalla", LECKERLI, .080, 1.16, .300, "crema"), ("taglio · piega", LECKERLI, -.215, 1.10, .130, "rosa")))


@insegna("galatone_tecnocellula")
def f():
    """Telefonia: la cellula sul vetrino del microscopio, e per nucleo ha uno smartphone."""
    strada((3.2, 1.7))
    x = -.860
    a = gi(curva([(x - .600, .060), (x - .480, .440), (x - .160, .680), (x + .220, .600), (x + .520, .460), (x + .600, .060), (x + .520, -.360), (x + .220, -.660), (x - .160, -.600), (x - .500, -.420)], True, 8))
    z = pannello(a, pittura("menta", .05, lucido=.9), .080, .012, smusso=.040)
    zi = pannello(largo_(a, -.080), pittura("petrolio", .05, lucido=.9), .008, z - .002, smusso=.003)
    zt = pannello(spostata(rett(.380, .640, .06), x, .0, -14), plastica("nero", .1, 1.), .050, zi, smusso=.020)
    pannello(spostata(rett(.330, .540, .03), x, .0, -14), liscio((.42, .78, .90), .05, 1., .02), .004, zt, smusso=.001)
    for j in range(3):
        for k in range(2):
            u, v = spostata([(-.075 + .150 * k, .150 - .150 * j)], x, .0, -14)[0]
            pannello(spostata(rett(.095, .095, .025), u, v, -14), pittura(("giallo", "carminio", "verde", "bianco", "viola", "arancio")[2 * j + k], 0), .004, zt + .004, smusso=.001)
    for u, v, l, g, c in ((-.360, .220, .110, 50, "giallo"), (.350, .260, .100, -40, "salmone"), (.370, -.180, .110, 60, "giallo"), (-.330, -.260, .100, -30, "salmone"), (-.020, .490, .090, 10, "rosa"), (.080, -.480, .090, -10, "rosa")):
        zo = pannello(spostata(ovale(l, l * .55, 26), x + u, v, g), pittura(c, .02, lucido=.8), .026, zi - .002, smusso=.011)
        segno(spostata([(-l * .6, 0), (-l * .2, l * .2), (l * .2, -l * .2), (l * .6, 0)], x + u, v, g), .012, pittura("bordeaux", 0), zo, .002)
    targa(.680, -.010, 1.50, .860, "petrolio", "menta", (("Tecnocellula", AUDIO, .110, 1.34, .200, "crema"), ("smartphone · ricariche", AUDIO, -.220, 1.30, .100, "giallo")))


costruisci_tutte()
