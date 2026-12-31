"""Le insegne di Torre Colimena, San Cataldo e Sogliano (ventesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("torrecolimena_da_luciu")
def f():
    """Ristorante: il gozzo di Luciu, tirato in secco sopra la porta."""
    strada((3.2, .95))
    a = [(-1.42, .260), (-.90, .180), (0, .150), (.90, .190), (1.42, .300), (1.26, -.060), (1.00, -.260), (-1.06, -.260), (-1.30, -.040)]
    a = largo_(a, -.002)
    z = pannello(a, pittura("azzurro", .24, legno=True), .050, .010, smusso=.014)
    ritaglia([[(-1.5, .30), (-.90, .110), (0, .080), (.90, .120), (1.5, .33), (1.5, .60), (-1.5, .60)]], a, pittura("bianco", .20, legno=True), z)
    ritaglia([spostata(rett(3, .120), 0, -.250)], a, pittura("carminio", .22, legno=True), z)
    piatta("Da Luciu", LOBSTER, -.280, -.045, z + .001, 1.16, .200, pittura("panna", .10))
    piatta("cucina salentina", LOBSTER, .720, -.070, z + .001, .72, .100, pittura("giallo", .04))
    sagomato([spostata(ovale(.050, .034, 24), 1.080, .180)], .002, pittura("nero", 0), z + .002, .0005)


@insegna("torrecolimena_la_scogriera")
def f():
    """Ristorante: gli scogli in fila e la schiuma sotto, bassi come quelli veri."""
    strada((3.2, .95))
    sab = vero("sandstone_cracks", 1.2, tinge=(.58, .48, .36), forza=.8, luce=1.15)
    pt = [(-1.42, -.200), (1.42, -.200), (1.36, .020), (1.16, .180), (.98, .130), (.80, .270), (.52, .220), (.30, .300), (-.02, .230), (-.26, .310), (-.62, .240), (-.84, .290), (-1.06, .120), (-1.24, .170), (-1.40, .000)]
    z = pannello(largo_(pt, 0), sab, .070, .010, smusso=.022)
    sch = [(-1.44, -.330), (1.44, -.330)] + [(1.44 - 2.88 * k / 90, -.215 + .038 * abs(math.sin(math.pi * k / 7.5))) for k in range(91)]
    pannello(sch, pittura("petrolio", .10), .030, .070, smusso=.008)
    sagomato([riga([(x, y - .012) for x, y in sch[2:]], .026)], .010, pittura("bianco", .04), .1005, .003)
    piatta("La Scogliera", LOBSTER, 0, .040, z, 1.74, .255, pittura("notte", .10))
    piatta("cucina salentina", LOBSTER, 0, -.282, .1012, .80, .070, pittura("panna", .02))


@insegna("torrecolimena_sa_bis")
def f():
    """Ristorante: «Sài?», detto come lo dice uno che sta per raccontarti tutto: con la sua nuvoletta."""
    strada((3.2, .95))
    a = fusa(rett(2.80, .500, .20), [(-1.06, -.20), (-.70, -.20), (-1.20, -.370)], tondo=.008)
    z = pannello(spostata(a, 0, .045), plastica("bianco", .25, .5), .034, .010, filo=plastica("nero"), dentro=.020, spesso=.014, smusso=.006)
    piatta("Sài...", BANGERS, -.640, .050, z, 1.06, .330, pittura("carminio", .04))
    piatta("cucina salentina", BANGERS, .600, .050, z, 1.26, .140, pittura("nero", .02))


@insegna("torrecolimena_principe_sole")
def f():
    """Bar: lo scettro del principe, e in cima invece del giglio c'è il sole."""
    strada((3.2, 1.0))
    oro_ = metallo("oro", .18, .1, .15)
    tornio_x([(0, -1.44), (.036, -1.42), (.046, -1.36), (.026, -1.30), (.026, .70), (.050, .74), (.060, .80), (.030, .86), (0, .86)], oro_, 0, 0, .040)
    for k in range(16):
        g = 22.5 * k
        sagomato([spostata([(.150, -.036), (.340 if k % 2 == 0 else .260, 0), (.150, .036)], 1.080, 0, g)], .012, oro_, .022 + .004 * (k % 2), .004)
    zs = pannello(ovale(.180, .180, 40), pittura("giallo", .08, lucido=.5), .040, .020, x=1.080, smusso=.014)
    for s in (-1, 1):
        sagomato([poligono(14, .018)], .001, pittura("nero", 0), zs, .0003, 1.080 + s * .060, .035)
    sagomato([riga([(1.080 + .085 * math.cos(math.radians(g)), -.005 + .085 * math.sin(math.radians(g))) for g in range(205, 336, 10)], .014)], .001, pittura("nero", 0), zs, .0003)
    z = pannello(nastro(1.90, .420, .13), pittura("bordeaux", .12, lucido=.4), .024, .062, x=-.330, filo=pittura("oro", .04), dentro=.024, spesso=.008, smusso=.005)
    piatta("Principe Sole", BERK, -.330, .050, z, 1.40, .200, pittura("panna", .06), grasso=.002)
    piatta("caffè · aperitivi", BERK, -.330, -.120, z, .80, .082, pittura("ocra", .02))


@insegna("sancataldo_pasticceria_ibone")
def f():
    """Bar pasticceria: il pasticciotto, visto dall'alto, appena uscito dalla formina."""
    strada((3.2, 1.2))
    cro = granuloso((.66, .35, .10), (.48, .21, .05), 5, .002, .45)
    n = 44
    ond = [((1.42 + .020 * math.cos(n * t)) * math.copysign(abs(math.cos(t)) ** .8, math.cos(t)), (.510 + .020 * math.cos(n * t)) * math.copysign(abs(math.sin(t)) ** .8, math.sin(t))) for t in (2 * math.pi * k / 352 for k in range(352))]
    pannello(ond, cro, .040, .010, smusso=.012)
    z = pannello(ovale(1.33, .440, 100, .8), granuloso((.78, .46, .15), (.62, .31, .08), 4, .001, .4), .040, .048, smusso=.036)
    piatta("Pasticceria", LOBSTER, 0, .175, z, 1.00, .170, pittura("cacao", .06))
    piatta("Ibone", LOBSTER, 0, -.050, z, 1.10, .270, pittura("bordeaux", .06))
    piatta("caffè · aperitivi", LOBSTER, 0, -.275, z, .80, .090, pittura("cacao", .02))


@insegna("sancataldo_il_pescatorino")
def f():
    """Pizzeria: il galleggiante bianco e rosso, che se va sotto è arrivata la pizza."""
    strada((3.2, 1.3))
    a = coricato([(-.86, .06), (-.76, .260), (-.36, .440), (.20, .470), (.70, .360), (1.02, .140), (1.10, .05)])
    tornio_x([(0, -1.44), (.020, -1.43), (.024, -.80), (0, -.80)], pittura("nero", .1), 0, 0, .040)
    tornio_x([(0, 1.05), (.034, 1.06), (.030, 1.42), (.044, 1.44), (0, 1.45)], pittura("giallo", .1), 0, 0, .040)
    z = pannello(a, plastica("bianco", .15, .9), .080, .010, smusso=.050)
    ritaglia([[(.42, -.6), (1.3, -.6), (1.3, .6), (.42, .6)], [(-1.0, -.6), (-.62, -.6), (-.62, .6), (-1.0, .6)]], a, plastica("carminio", .15, .9), z - .0002, .0010, -.050)
    piatta("Il", LOBSTER, -.340, .240, z + .001, None, .120, pittura("notte", .04))
    piatta("Pescatorino", LOBSTER, -.095, .040, z + .001, .92, .230, pittura("notte", .06))
    piatta("pizza al metro", LOBSTER, -.095, -.165, z + .001, .74, .100, pittura("carminio", .02))
    piatta("asporto", LOBSTER, -.095, -.310, z + .001, .36, .080, pittura("carminio", .02))
    tubo([(-1.42, 0, .040), (-1.20, -.36, .020), (-.60, -.56, .016), (.20, -.52, .016), (.90, -.58, .016), (1.40, -.44, .016)], .005, plastica("celeste"))


@insegna("sancataldo_plebea")
def f():
    """Pasticceria: il pacchetto delle paste della domenica, col nastrino arricciato."""
    strada((3.2, 1.45))
    a = curva([(-1.40, -.46), (-1.30, -.56), (1.30, -.56), (1.40, -.46), (1.34, .10), (1.10, .36), (-1.10, .36), (-1.34, .10)], True, 5)
    car = pittura("cipria", .08, lucido=.1)
    z = pannello(a, car, .070, .010, smusso=.030)
    for k in range(9):
        for j in range(4):
            x, y = -1.12 + .28 * k + .14 * (j % 2), -.44 + .22 * j
            if O.nel_pieno(x, y, [largo_(a, -.08)]) and not (abs(x) < .98 and -.34 < y < .20):
                figura_("daisy", x, y, z, .090, pittura("salmone", .04))
    ras = plastica("bordeaux", .25, .6)
    for x in (-1.090, 1.090):
        ritaglia([spostata(rett(.050, 1.2), x, 0)], a, ras, z, .004, -.001)
    ritaglia([spostata(rett(3.0, .050), 0, .265)], a, ras, z + .001, .004, -.001)
    for s in (-1, 1):
        sagomato([curva([(s * .02, .40), (s * .20, .60), (s * .42, .58), (s * .34, .42)]), curva([(s * .08, .42), (s * .21, .53), (s * .34, .53), (s * .28, .45)])[::-1]], .024, ras, .050, .008)
        tubo([(s * (.04 + .040 * t) + .0, .36 + .06 * math.sin(1.5 * t), .100) for t in range(0, 16)], .010, ras)
    pannello(rett(.130, .110, .04), ras, .050, .060, y=.390, smusso=.020)
    zt = pannello(cartiglio(1.78, .500), pittura("panna", .06), .002, z, y=-.090, smusso=.0004, filo=pittura("bordeaux", .02), dentro=.024, spesso=.008)
    piatta("Plebea", PARISIENNE, 0, -.035, zt, 1.10, .270, pittura("bordeaux", .02), grasso=.005)
    piatta("pasticciotti · dolci salentini", JOSEFINO, 0, -.245, zt, 1.20, .074, pittura("bordeaux", 0), peso=700)


@insegna("sancataldo_da_tizio_e_caio")
def f():
    """Trattoria: le due targhette dei convegni, «ciao, sono Tizio» e «ciao, sono Caio». Sempronio non è venuto."""
    strada((3.2, 1.4))
    for s, nome, c, g in ((-1, "Tizio", "carminio", 3), (1, "Caio", "blu", -3)):
        x, y = s * .770, .030 * s
        a = spostata(rett(1.26, .900, .09), x, y, g)
        z = pannello(a, pittura(c, .12, lucido=.4), .020, .012, smusso=.004)
        zb = pannello(spostata(rett(1.16, .540, .01), x + .055 * math.sin(math.radians(g)), y - .070, g), pittura("panna", .04, lucido=0), .0008, z, smusso=.0002)
        piatta("CIAO, SONO", OSWALD, x - .31 * math.sin(math.radians(g)), y + .310, z, .74, .130, pittura("panna", .03), gradi=g, peso=700)
        piatta(nome, CAVEAT, x, y - .070, zb + .001, 1.00, .370, pittura("nero", .02, lucido=0), gradi=g)
        piatta("cucina" if s < 0 else "salentina", OSWALD, x + .40 * math.sin(math.radians(g)), y - .392, z, None, .078, pittura("panna", .02), gradi=g, peso=600)
    sul_muro("e", LOBSTER, 0, .000, None, .120, pittura("cacao", .04))


@insegna("sancataldo_ma_cosa")
def f():
    """Bar: il puzzle a cui manca il pezzo. Il pezzo è lì accanto, ma nessuno lo rimette."""
    strada((3.2, 1.45))
    pz = .470
    cols = ("petrolio", "arancio", "ocra", "carminio", "salvia")
    n = 0
    for i in range(5):
        for j in range(2):
            if (i, j) == (4, 1):
                continue
            cx, cy = -1.180 + pz * i, -.250 + pz * j
            piu, meno = [spostata(rett(pz - .004, pz - .004, .003), cx, cy)], []
            if i < 4 and (i, j) != (3, 1):
                piu.append(spostata(poligono(22, .062), cx + pz / 2 + .036, cy))
            if (i, j) == (3, 1):
                meno.append(spostata(poligono(22, .065), cx + pz / 2 - .036, cy))
            if i > 0:
                meno.append(spostata(poligono(22, .065), cx - pz / 2 + .036, cy))
            if j == 0:
                piu.append(spostata(poligono(22, .062), cx, cy + pz / 2 + .036))
            if j == 1:
                meno.append(spostata(poligono(22, .065), cx, cy - pz / 2 + .036))
            a = max(margine(piu, 0, .003, unione=True), key=len)
            if meno:
                a = max(O.margine([a], 0, .003, meno=meno), key=len)
            z = pannello(a, pittura(cols[(i + 2 * j) % 5], .10, lucido=.4), .026, .012 + .0006 * (n % 2), smusso=.004)
            n += 1
    a = max(margine([rett(pz, pz, .004), spostata(poligono(22, .062), -pz / 2 - .036, 0)], 0, .003, unione=True), key=len)
    zz = pannello(a, pittura("ocra", .10, lucido=.4), .026, .014, x=1.160, y=.330, gradi=-17, smusso=.004)
    piatta("?", LILITA, 1.160, .330, zz, None, .300, pittura("panna", .04), gradi=-17)
    for t, i, j in (("M", 0, 1), ("A", 1, 1), ("C", 0, 0), ("O", 1, 0), ("S", 2, 0), ("A", 3, 0)):
        piatta(t, LILITA, -1.180 + pz * i + .015, -.255 + pz * j, z + .001, None, .260, pittura("panna", .04))
    sul_muro("cocktail · aperitivi", LILITA, -.240, -.600, 1.50, .110, pittura("cacao", .04))


@insegna("sancataldo_lido_jork")
def f():
    """Ristorante: il tetto del taxi giallo, con la scritta accesa e i quadretti."""
    strada((3.2, 1.35), alone=.10)
    z = pannello(largo_(raccorda([(-1.42, -.520), (1.42, -.520), (1.30, -.120), (1.18, -.060), (-1.18, -.060), (-1.30, -.120), (-1.42, -.520)], .04), 0), pittura("giallo", .14, lucido=.6), .060, .010, smusso=.018)
    q = .074
    for i in range(-17, 18):
        for j in range(2):
            if (i + j) % 2 and abs(i) * q < 1.28:
                scatola(q, q, .0006, pittura("nero", .04), q * i, -.440 + q * j, z, 0)
    b = [(-1.02, -.040), (1.02, -.040), (.90, .500), (-.90, .500)]
    zl = luminosa(largo_(b, -.004), "crema", plastica("nero"), .110, .80, .024)
    piatta("LIDO JORK", BOWLBY, 0, .260, zl, 1.56, .230, pittura("nero", .02))
    piatta("si parte da San Cataldo", OSWALD, 0, .055, zl, .98, .078, pittura("carminio", 0), peso=600)
    piatta("cucina salentina", BOWLBY, 0, -.240, z + .001, 1.50, .130, pittura("nero", .04))


@insegna("sancataldo_il_lastrico_solare")
def f():
    """Ristorante: la casa bianca col tetto piatto, l'antenna, la cisterna e i panni stesi."""
    strada((3.2, 1.8))
    cal = dipinto((.86, .83, .76), (.62, .54, .42), usura=.22)
    z = pannello(rett(2.72, .760, .004), cal, .034, .010, y=-.400, smusso=.004)
    scatola(2.86, .090, .060, vero("sandstone_cracks", .9, tinge=(.74, .60, .42), forza=.5, luce=1.3), 0, .020, .010, .008)
    fe = metallo("ferro")
    tubo([(-1.080, .060, .030), (-1.080, .780, .030)], .010, fe)
    for k in range(5):
        tubo([(-1.24 + .02 * k, .740 - .085 * k, .030), (-.92 - .02 * k, .740 - .085 * k, .030)], .006, fe)
    pannello(spostata(rett(.440, .260, .06), 1.040, .260), pittura("azzurro", .24), .060, .010, smusso=.020)
    for s in (-1, 1):
        scatola(.030, .080, .040, fe, 1.040 + s * .150, .100, .010, .004)
        tubo([(s * .640 + .02, .060, .030), (s * .640 + .02, .640, .030)], .012, fe)
    tubo([(-.620 + .128 * k, .600 - .035 * math.sin(math.pi * k / 10), .032) for k in range(11)], .004, corda_())
    for x, w, h, c in ((-.42, .230, .330, "carminio"), (-.10, .200, .250, "panna"), (.16, .200, .300, "ocra"), (.44, .220, .260, "petrolio")):
        pannello(onda(w, h, .006, 2, 24), stoffa(c), .008, .036, x=x, y=.570 - h / 2, smusso=.002)
    piatta("Il Lastrico Solare", YESEVA, 0, -.340, z, 2.24, .250, pittura("blu", .10))
    piatta("cucina di casa", YESEVA, 0, -.610, z, 1.00, .110, pittura("mattone", .05))


@insegna("sogliano_bilbo")
def f():
    """Abbigliamento: il panciotto buono, quello con l'orologio nel taschino."""
    strada((3.2, 1.65))
    ott = metallo("ottone", .18, .15, .2)
    for s in (-1, 1):
        a = [(s * .012, -.480), (s * .20, -.690), (s * 1.30, -.560), (s * 1.38, .420), (s * 1.24, .640), (s * .92, .700), (s * .62, .640), (s * .012, .020)]
        a = a if s > 0 else a[::-1]
        a = largo_(raccorda(a + a[:1], .07), -.002)
        z = pannello(a, stoffa("bosco"), .036, .012 + .004 * (s > 0), smusso=.012)
        ritaglia([riga([(s * .012, .020), (s * .62, .640)], .110)], a, stoffa("bordeaux"), z, .003, -.006)
        O.cuciti(largo_(a, -.030), plastica("ocra", .6, 0), z, .044, .0032)
        scatola(.380, .034, .006, stoffa("bordeaux"), s * .960, -.440, z, .002)
    for k in range(4):
        tornito([(0, .018), (.028, .014), (.034, 0)], ott, .055, -.060 - .125 * k, z, "Z")
    O.catena((.055, -.310, z + .012), (.480, -.480, z + .012), ott, .034, .005)
    O.catena((.480, -.480, z + .012), (.840, -.440, z + .012), ott, .034, .005)
    piatta("Bil", BERK, -.760, .060, z + .001, None, .340, pittura("panna", .03, lucido=0), grasso=.003)
    piatta("bo", BERK, .760, .060, z + .001, None, .340, pittura("panna", .03, lucido=0), grasso=.003)
    piatta("moda donna", BERK, -.760, -.250, z + .001, .74, .100, pittura("ocra", .02, lucido=0))
    piatta("moda uomo", BERK, .760, -.250, z + .001, .72, .100, pittura("ocra", .02, lucido=0))


@insegna("sogliano_bibrios_cafe")
def f():
    """Bar: la scheda della biblioteca, coi timbri dei prestiti. Si presta il caffè, si restituisce la tazza."""
    strada((3.2, 1.5))
    z = pannello(rett(2.80, 1.22, .02), pittura("crema", .16, lucido=0), .020, .010, smusso=.003)
    ros, blu_ = pittura("carminio", .02, lucido=0), pittura("celeste", .02, lucido=0)
    scatola(2.70, .007, .0006, ros, 0, .180, z, 0)
    for k in range(5):
        scatola(2.70, .004, .0006, blu_, 0, .060 - .125 * k, z, 0)
    scatola(.005, .700, .0007, ros, .420, -.190, z + .0002, 0)
    sagomato([poligono(24, .034)], .0008, pittura("cacao", 0), z, .0001, 0, -.555)
    piatta("Biblios Cafè", "CourierPrime.ttf", -.330, .390, z, 1.90, .210, pittura("nero", .06, lucido=0))
    piatta("N. 821.4", "CourierPrime.ttf", 1.080, .400, z, .46, .080, pittura("carminio", 0, lucido=0))
    for k, t in enumerate(("caffè ristretto", "cornetto alla crema", "aperitivo (rinnovato)", "un altro caffè")):
        piatta(t, CAVEAT, -1.280, .120 - .125 * k, z + .001, None, .080, pittura("blu", 0, lucido=0), ancora="s")
    tim = sbiadito(col("carminio"), (.86, .77, .58), .22, 12)
    for x, y, t, g in ((.740, .090, "PRESO", -5), (1.080, -.050, "BEVUTO", 4), (.780, -.190, "RESO", 7), (1.060, -.330, "ANCORA!", -6)):
        a = spostata(rett(.360, .110, .012), x, y, g)
        sagomato([a, largo_(a, -.009)[::-1]], .0006, tim, z + .0008, .0001)
        piatta(t, OSWALD, x, y, z + .001, .28, .066, tim, gradi=g, peso=700)


@insegna("sogliano_da_nicora")
def f():
    """Pizzeria: la rotella tagliapizza, larga tre metri."""
    strada((3.2, 1.35))
    acc = metallo("acciaio", .22, .1, .3)
    z = pannello(coricato([(-.36, .10), (-.20, .150), (.30, .185), (.90, .205), (1.30, .190), (1.42, .10)]), vero("lacquered_cherry_wood", 1.0, tinge=(.50, .19, .08), forza=.5, lucido=.6, luce=1.3), .080, .010, smusso=.036)
    pannello([(-1.02, -.055), (-.24, -.110), (-.24, .110), (-1.02, .055)], acc, .024, .062, smusso=.006)
    scatola(.080, .330, .094, metallo("ottone"), -.280, 0, .008, .014)
    zr = pannello(ovale(.560, .560, 80), acc, .016, .024, x=-.880, smusso=.008)
    sagomato(sposta(anello(.545, .545, .050, 80), -.880, 0), .001, metallo("cromo", .15, .1, .1), zr, .0003)
    for s in (-1, 1):
        t_ = "rustici" if s > 0 else "pizze"
        piatta(t_, SANSITA, -.880, s * .260, zr, None, .130, pittura("carminio", .04))
    tornito([(0, .030), (.050, .024), (.062, 0)], metallo("ottone"), -.880, 0, .086, "Z")
    piatta("Da Nicora", SANSITA, .580, .030, z, 1.34, .240, pittura("panna", .05))
    sul_muro("cucina salentina", SANSITA, .600, -.360, 1.40, .150, pittura("bordeaux", .04))


@insegna("sogliano_tramonto")
def f():
    """Estetica: la boccetta di smalto coricata, col tramonto dentro."""
    strada((3.2, 1.05))
    a = spostata(rett(1.90, .800, .10), -.450, 0)
    z = pannello(a, liscio(col("arancio"), .06, 1., 0), .080, .010, smusso=.030)
    for k, c in enumerate(("giallo", "arancio", "salmone", "fucsia", "viola")):
        ritaglia([spostata(rett(2.2, .162), -.450, .320 - .160 * k)], a, liscio(col(c), .08, 1., 0), z - .0002, .0008, -.030)
    ritaglia([spostata([(.26 * math.cos(math.radians(g)), .26 * math.sin(math.radians(g))) for g in range(0, 181, 6)], -1.060, -.080)], a, pittura("limone", .02), z + .0008, .0006, -.03)
    pannello(rett(.090, .420, .02), plastica("bianco", .15, .9), .060, .010, x=.540, smusso=.012)
    pannello(coricato([(.590, .230), (.64, .260), (1.36, .190), (1.42, .150)]), liscio((.030, .025, .035), .08, 1., .05), .080, .010, smusso=.030)
    piatta("Tramonto", PARISIENNE, -.320, .080, z + .0018, 1.28, .330, pittura("panna", .02), grasso=.007)
    piatta("bellezza · benessere", JOSEFINO, -.320, -.225, z + .0018, 1.20, .095, pittura("panna", .02), peso=700)


@insegna("sogliano_stella_cadente")
def f():
    """Bistrot: la stella è caduta davvero, nella scodella di ciceri e tria."""
    strada((3.2, 1.75))
    oro_ = pittura("giallo", .10, lucido=.5)
    for k, (dx, dy) in enumerate(((0, 0), (-.13, .05), (.12, -.05))):
        sagomato([[(.06 + dx, .40 + dy), (.13 + dx, .46 + dy), (.86 + dx * 1.2 - .1 * abs(k), .80 - .02 * k)]], .006, pittura(("ocra", "arancio", "giallo")[k], .06), .008 + .003 * k, .002)
    st = [((.330 if k % 2 == 0 else .145) * math.cos(math.radians(72 + 36 * k)), .270 + (.330 if k % 2 == 0 else .145) * math.sin(math.radians(72 + 36 * k))) for k in range(10)]
    pannello(largo_(st, .004), oro_, .040, .024, smusso=.012)
    r = random.Random(3)
    pas = granuloso((.84, .64, .30), (.76, .52, .22), 14, .002, .7)
    for k in range(26):
        x = -1.06 + 2.12 * k / 25
        y = .120 + .050 * math.cos(1.3 * x) + r.uniform(-.02, .03)
        if k % 3 == 0:
            sagomato([ovale(.050, .046, 16)], .040, granuloso((.80, .58, .26), (.70, .46, .18), 20, .002, .7), .034, .018, x, y)
        else:
            tubo([(x - .11, y - .02, .040), (x - .03, y + .045, .050 + .005 * (k % 3)), (x + .06, y - .005, .050), (x + .12, y + .030, .040)], .017, pas)
    a = [(-1.36, .110), (1.36, .110), (1.18, -.260), (.72, -.560), (.46, -.620), (-.46, -.620), (-.72, -.560), (-1.18, -.260)]
    a = a[::-1]
    z = pannello(largo_(raccorda(a + a[:1], .08), 0), liscio(col("panna"), .12, .9, .08), .080, .012, smusso=.030)
    scatola(2.80, .060, .100, liscio(col("blu"), .12, .9, .05), 0, .110, .010, .022)
    piatta("Stella Cadente", LOBSTER, 0, -.110, z, 1.86, .280, pittura("blu", .05))
    piatta("ciceri e tria · orecchiette", LOBSTER, 0, -.390, z, 1.24, .105, pittura("mattone", .02))


@insegna("sogliano_da_simoncino")
def f():
    """Macelleria: la stadera di una volta, col piatto da una parte e il peso dall'altra."""
    strada((3.2, 1.65))
    ott, fe = metallo("ottone", .2, .15, .3), metallo("ferro")
    scatola(2.84, .070, .040, ott, 0, .400, .030, .010)
    for k in range(27):
        scatola(.006, .036 if k % 5 else .056, .0010, pittura("nero", 0), -.280 + .060 * k, .400, .0702, 0)
    sagomato(sposta(anello(.075, .100, .022, 30), -.560, .580), .024, fe, .036, .008)
    scatola(.030, .150, .030, fe, -.560, .460, .034, .006)
    for s in (-1, 1):
        tubo([(-.920, .370, .050), (-.920 + s * .420, -.170, .050)], .007, fe)
    pannello(largo_(curva([(-1.42, -.160), (-.42, -.160), (-.60, -.330), (-.92, -.400), (-1.24, -.330)])[::-1], 0), ott, .056, .012, smusso=.022)
    tubo([(.980, .370, .050), (.980, .260, .050)], .010, fe)
    pannello(curva([(.86, .230), (1.10, .230), (1.20, .060), (1.14, -.120), (.98, -.180), (.82, -.120), (.76, .060)]), fe, .070, .012, smusso=.034)
    piatta("5 kg", OSWALD, .980, .030, .0830, None, .100, pittura("panna", .04), peso=700)
    z = pannello(rett(1.86, .480, .03), pittura("carminio", .16, lucido=.4), .030, .072, x=.120, y=-.430, filo=pittura("ocra", .05), dentro=.026, spesso=.009, smusso=.006)
    piatta("Da Simoncino", SANSITA, .120, -.375, z, 1.56, .200, pittura("panna", .06))
    piatta("carne · fornello", SANSITA, .120, -.560, z, .88, .090, pittura("ocra", .02))


@insegna("sogliano_il_cerino")
def f():
    """Tabacchi: la scatolina dei cerini mezza aperta, con le teste rosse in fila."""
    strada((3.2, 1.2))
    pannello(rett(1.10, .760, .01), pittura("tortora", .10, lucido=0), .050, .010, x=.880, smusso=.004)
    pannello(rett(.960, .640, .01), pittura("cacao", .05, lucido=0), .002, .0600, x=.900, smusso=.0005)
    cer = liscio((.88, .84, .74), .4, .5, .05)
    r = random.Random(7)
    for k in range(9):
        y, l = -.272 + .068 * k, r.uniform(.66, .78)
        tubo([(.44, y, .080), (.44 + l, y + r.uniform(-.008, .008), .080)], .015, cer, morbido=False)
        sagomato([ovale(.046, .029, 18)], .034, pittura("carminio", .06, lucido=.3), .066, .015, .44 + l + .020, y)
    a = spostata(rett(1.90, .880, .01), -.490, 0)
    z = pannello(a, pittura("giallo", .16, lucido=.3), .096, .010, smusso=.008)
    for y in (-.395, .395):
        ritaglia([spostata(rett(2.0, .090), -.490, y)], a, granuloso((.20, .10, .07), (.12, .06, .04), 60, .001, .95), z)
    piatta("Il Cerino", SHRIK, -.490, .080, z + .001, 1.50, .310, pittura("carminio", .06))
    piatta("tabacchi · giochi · ricariche", OSWALD, -.490, -.215, z + .001, 1.36, .092, pittura("notte", .02), peso=600)


@insegna("sogliano_domus_argentea")
def f():
    """Bazar: il vassoio d'argento coi manici, quello che si tira fuori solo per le feste."""
    strada((3.2, 1.3))
    arg = metallo("cromo", .20, .12, .20)
    arg2 = metallo("acciaio", .18, .1, .2)
    for s in (-1, 1):
        tubo([(s * 1.10, .240, .036), (s * 1.34, .230, .050), (s * 1.44, .080, .056), (s * 1.44, -.080, .056), (s * 1.34, -.230, .050), (s * 1.10, -.240, .036)], .030, arg)
    n = 26
    bor = [((1.28 + .018 * math.cos(n * t)) * math.cos(t), (.550 + .018 * math.cos(n * t)) * math.sin(t)) for t in (2 * math.pi * k / 312 for k in range(312))]
    z = pannello(bor, arg2, .024, .012, smusso=.008)
    sagomato([bor, ovale(1.170, .440, 100)[::-1]], .026, arg2, .034, .011)
    for k in range(76):
        t = 2 * math.pi * k / 76
        O.borchia(1.130 * math.cos(t), .405 * math.sin(t), z, .009, arg2)
    piatta("Domus Argentea", CINZEL, 0, .050, z, 1.72, .200, pittura("notte", .02), peso=800)
    piatta("casalinghi · regali", CINZEL, 0, -.170, z, 1.10, .085, pittura("bordeaux", 0), peso=800)


costruisci_tutte()
