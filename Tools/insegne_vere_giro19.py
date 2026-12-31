"""Le insegne di Salice Salentino (diciannovesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("salice_lu_turcinieddhu")
def f():
    """Macelleria: il turcinieddhu gigante, avvolto stretto, con le foglie d'alloro ai due capi."""
    strada((3.2, 1.1))
    a = coricato([(-1.16, .20), (-1.10, .33), (-.90, .385), (0, .395), (.90, .385), (1.10, .33), (1.16, .20)])
    for s in (-1, 1):
        for g in (-38, 0, 38):
            sagomato([goccia(0, 0, .40, .150, g + (0 if s > 0 else 180))], .010, pittura("oliva", .12), .010 + .006 * (g == 0), .003, s * 1.05, 0)
    z = pannello(a, dipinto((.42, .16, .06), (.30, .10, .04), usura=.25), .076, .012, smusso=.040)
    for k in range(-11, 12):
        x = .108 * k
        if abs(x) > .02:
            ritaglia([riga([(x - .055, -.45), (x + .055, .45)], .022)], a, dipinto((.60, .30, .13), usura=.1), z - .0005 + .0002 * (k % 2), .0010, -.030)
    zt = pannello(rett(1.86, .470, .235), pittura("panna", .14), .006, z, smusso=.002, filo=pittura("carminio", .05), dentro=.022, spesso=.010)
    piatta("Lu Turcinieddhu", LOBSTER, 0, .045, zt, 1.60, .250, pittura("carminio", .08))
    piatta("carne · fornello", LOBSTER, 0, -.140, zt, .84, .092, pittura("bosco", .02))


@insegna("salice_iperforno")
def f():
    """Elettrodomestici: il microonde acceso, col nome che gira sul piatto."""
    strada((3.2, 1.65), alone=.14)
    z = pannello(rett(2.84, 1.30, .06), metallo("acciaio", .22, .1, .3), .070, .010, smusso=.014)
    pannello(rett(2.06, 1.10, .05), liscio((.018, .018, .022), .1, .9, 0), .010, z, x=-.310, smusso=.004)
    vet = spostata(rett(1.84, .820, .05), -.310, .020)
    LUCI.append(sagomato([vet], .002, acceso((1., .62, .22), .85), z + .0108, .0005))
    zv = z + .0135
    piatta("Iperforno", LOBSTER, -.310, .090, zv, 1.60, .330, pittura("bordeaux", .03))
    sagomato([spostata(ovale(.72, .060, 50), -.310, -.200)], .001, pittura("crema", 0), zv, .0002)
    piatta("frigoriferi · lavatrici", JOSEFINO, -.310, -.310, zv, 1.20, .092, pittura("bordeaux", 0), peso=700)
    zl = pannello(rett(.460, .170, .02), liscio((.010, .016, .012), .1, .9, 0), .003, z, x=1.100, y=.430, smusso=.001)
    LUCI.append(piatta("12:30", BEBAS, 1.100, .425, zl, None, .100, acceso((.10, 1., .45), 1.6)))
    for i in range(3):
        for j in range(3):
            pannello(rett(.110, .086, .02), plastica("bianco", .3, .4), .008, z, x=.965 + .135 * j, y=.230 - .115 * i, smusso=.003)
    pannello(rett(.400, .150, .03), plastica("carminio", .2, .6), .012, z, x=1.100, y=-.440, smusso=.005)
    piatta("APRI", BEBAS, 1.100, -.442, z + .0128, None, .080, pittura("bianco", 0))
    tornito([(0, .020), (.090, .016), (.100, 0)], metallo("cromo", .15, .1, .1), 1.100, -.210, z, "Z")


@insegna("salice_lu_negramaru")
def f():
    """Enoteca: il calice coricato, e il negroamaro che per rispetto non si versa."""
    strada((3.2, 1.4))
    vet = liscio((.62, .70, .70), .06, 1., 0)
    a = coricato([(-.52, .035), (-.46, .24), (-.20, .47), (.24, .56), (.80, .52), (1.42, .40)])
    pannello(a, vet, .030, .010, smusso=.010)
    vino = coricato([(-.44, .02), (-.40, .20), (-.16, .42), (.26, .505), (.80, .465), (1.12, .405)])
    z = pannello(vino, liscio((.085, .006, .022), .06, 1., 0), .014, .036, smusso=.006)
    pannello(coricato([(-1.24, .032), (-.80, .026), (-.46, .050)]), vet, .040, .010, smusso=.012)
    pannello(largo_(coricato([(-1.42, .42), (-1.36, .44), (-1.30, .10), (-1.18, .03)]), 0), vet, .036, .010, smusso=.012)
    piatta("Lu", BERK, -.040, .310, z, None, .150, pittura("ocra", .05), grasso=.002)
    piatta("Negramaru", BERK, .330, .030, z, 1.34, .280, pittura("crema", .06), grasso=.002)
    piatta("vini del Salento", BERK, .360, -.250, z, .96, .105, pittura("ocra", .02))


@insegna("salice_luciola")
def f():
    """Pasticceria: il barattolo con le lucciole dentro, come d'estate da bambini."""
    strada((3.2, 1.3), sole=.45, cielo=.55, alone=.40)
    z = pannello(rett(2.36, 1.00, .22), liscio((.030, .075, .085), .08, 1., 0), .050, .010, x=-.240, smusso=.030)
    pannello(rett(.140, .800, .03), liscio((.10, .17, .18), .08, 1., 0), .050, .010, x=1.000, smusso=.016)
    pannello(rett(.300, .880, .03), metallo("ottone", .2, .15, .3), .070, .010, x=1.220, smusso=.014)
    for k in range(9):
        scatola(.290, .020, .010, metallo("ottone", .2, .15, .3), 1.220, -.36 + .09 * k, .078, .004)
    r = random.Random(23)
    punti = []
    for _ in range(4000):
        x, y = r.uniform(-1.30, .82), r.uniform(-.40, .40)
        if (abs(x + .24) > .86 or abs(y - .0) > .345) and all(math.dist((x, y), p) > .15 for p in punti):
            punti.append((x, y))
        if len(punti) > 17:
            break
    for x, y in punti:
        for g in (150, 210):
            sagomato([goccia(0, 0, .070, .030, g)], .002, liscio((.35, .42, .40), .3, .5, 0), z, .0005, x, y)
        LUCI.append(sagomato([ovale(.026, .018, 16)], .006, acceso((.80, 1., .16), 3.2), z + .002, .002, x + .012, y))
    piatta("Luciola", PACIFICO, -.240, .070, z + .001, 1.40, .380, pittura("limone", .03), grasso=.002)
    piatta("pasticciotti · dolci salentini", JOSEFINO, -.240, -.240, z + .001, 1.52, .092, pittura("panna", .02), peso=700)


@insegna("salice_chiodo_fisso")
def f():
    """Ferramenta: il martello, che quando hai quello ti sembra tutto un chiodo."""
    strada((3.2, 1.45))
    acc = metallo("acciaio", .26, .2, .5)
    z = pannello(coricato([(-.90, .150), (-.20, .170), (.60, .185), (1.20, .215), (1.42, .200)]), vero("oak_veneer_01", 1.0, tinge=(.84, .62, .36), forza=.5, luce=1.4), .060, .010, smusso=.020)
    te = curva([(-1.16, .560), (-.90, .560), (-.86, .30), (-.86, -.26), (-.84, -.40), (-.98, -.62), (-1.24, -.68), (-1.10, -.46), (-1.16, -.26), (-1.18, .30)])
    pannello(largo_(te, 0), acc, .090, .010, smusso=.020)
    pannello(rett(.400, .150, .02), acc, .100, .008, x=-1.030, y=.590, smusso=.016)
    piatta("CHIODO FISSO", BEBAS, .300, .010, z, 1.76, .245, pittura("carminio", .14))
    ferro_ = metallo("alluminio", .3, .3, .4)
    for x, g in ((.10, 0), (.62, 0), (1.14, 0)):
        scatola(.030, .220, .024, ferro_, x, .370, .012, .006)
        scatola(.110, .028, .034, ferro_, x, .490, .010, .008)
    sul_muro("ferramenta · casalinghi", BEBAS, .300, -.380, 1.60, .130, pittura("cacao", .04))


@insegna("salice_tagli_e_ritagli")
def f():
    """Parrucchiere: la lettera anonima, con le parole ritagliate dai giornali."""
    strada((3.2, 1.5))
    z0 = pannello(rotta(2.80, 1.16, .003, .2, 4), pittura("panna", .06, lucido=0), .008, .010, smusso=.001)
    r = random.Random(17)
    fonti = (BOWLBY, LOBSTER, ABRIL, BEBAS, RYE, OSWALD, ALFA, LIMELIGHT, GOTICO, SHRIK)
    tinte = (("nero", "panna"), ("carminio", "panna"), ("giallo", "nero"), ("bianco", "carminio"), ("petrolio", "panna"), ("rosa", "nero"), ("tortora", "bianco"), ("azzurro", "bianco"))
    n = 0
    for parola, x0, y, p in (("TAGLI", -1.040, .260, .262), ("E", .420, .260, .262), ("RITAGLI", -.900, -.130, .300)):
        for i, c in enumerate(parola):
            x, g, h = x0 + p * i, r.uniform(-9, 9), r.uniform(.300, .360)
            a, b = tinte[(n * 3) % 8]
            z = pannello(rotta(p * .94, h, .006, .06, n), pittura(a, .05, lucido=0), .003, z0 + .0016 * (n % 3), x=x, y=y + r.uniform(-.02, .02), gradi=g, smusso=.0006)
            piatta(c, fonti[(n * 7) % 10], x, y, z, p * .64, .215, pittura(b, .03, lucido=0), gradi=g)
            n += 1
    piatta("taglio · piega", "CourierPrime.ttf", .700, -.440, z0 + .001, 1.00, .110, pittura("nero", .02, lucido=0))
    figura_("comb", .980, .270, z0, .480, pittura("carminio", .05), gradi=-18)


@insegna("salice_birrificio_e_basta")
def f():
    """Pub: il fusto d'acciaio coricato. Birrificio, e basta."""
    strada((3.2, 1.45))
    acc = metallo("acciaio", .26, .15, .35)
    z = pannello(rett(2.62, 1.00, .10), acc, .090, .010, smusso=.040)
    for x in (-1.360, 1.360):
        scatola(.120, 1.16, .090, acc, x, 0, .010, .030)
    for x in (-.96, .96):
        scatola(.080, 1.07, .104, acc, x, 0, .010, .030)
    tornito([(0, .06), (.070, .05), (.070, -.02), (0, -.03)], metallo("ottone"), 1.450, 0, .050)
    zt = pannello(rett(1.70, .640, .03), pittura("nero", .22), .003, z, smusso=.001, filo=pittura("giallo", .06), dentro=.026, spesso=.010)
    piatta("BIRRIFICIO", STAAT, 0, .110, zt, 1.44, .250, pittura("giallo", .12))
    piatta("E BASTA.", STAAT, 0, -.095, zt, .66, .120, pittura("panna", .06))
    piatta("birre · panini", STAAT, 0, -.230, zt, .74, .078, pittura("panna", .02))


@insegna("salice_la_diavoletta")
def f():
    """Pizzeria: il tridente rosso, e sul cartello le corna e la coda."""
    strada((3.2, 1.6))
    ros, ner = pittura("carminio", .16, lucido=.4), pittura("nero", .14)
    tornio_x([(0, -1.44), (.026, -1.43), (.026, .96), (0, .97)], ner, 0, -.120, .030)
    fo = [(.94, -.030), (1.00, -.300), (1.20, -.330), (1.20, -.390), (1.42, -.290), (1.20, -.190), (1.20, -.240), (1.08, -.215), (1.06, -.045), (1.26, -.045), (1.26, -.100), (1.45, 0), (1.26, .100), (1.26, .045), (1.06, .045), (1.08, .215), (1.20, .240), (1.20, .190), (1.42, .290), (1.20, .390), (1.20, .330), (1.00, .300), (.94, .030)]
    pannello(spostata(fo, 0, -.120), ros, .030, .016, smusso=.008)
    for s in (-1, 1):
        pannello(curva([(s * .62, .260), (s * .92, .280), (s * 1.02, .460), (s * .98, .640), (s * .84, .480), (s * .64, .400)] if s > 0 else [(s * .62, .260), (s * .92, .280), (s * 1.02, .460), (s * .98, .640), (s * .84, .480), (s * .64, .400)][::-1]), ner, .030, .030, smusso=.012, x=-.260, y=-.02)
    z = pannello(spostata(ovale(1.12, .470, 80, .8), -.260, -.120), ros, .034, .056, filo=pittura("giallo", .05), dentro=.034, spesso=.012, smusso=.010)
    piatta("La Diavoletta", LOBSTER, -.260, -.060, z, 1.70, .310, pittura("panna", .06))
    piatta("pizze · calzoni", LOBSTER, -.260, -.340, z, .92, .110, pittura("giallo", .02))


@insegna("salice_miraggio_donna")
def f():
    """Parrucchiera: le dune, e il nome che trema nell'aria calda."""
    strada((3.2, 1.4))
    a = rett(2.84, 1.16, .02)
    z = pannello(a, pittura("celeste", .12), .012, .010, smusso=.003)
    sagomato([spostata(ovale(.150, .150, 40), 1.040, .330)], .002, pittura("giallo", .04), z, .0006)
    xs = [-1.42 + 2.84 * k / 60 for k in range(61)]
    for i, (y, al, f_, c) in enumerate(((-.130, .10, .6, "crema"), (-.270, .09, 2.9, "sabbia"), (-.400, .05, 5.0, "ocra"))):
        d = [(-1.42, -.580), (1.42, -.580)] + [(x, y + al * math.sin(1.9 * x + f_)) for x in xs[::-1]]
        zz = pannello(d, pittura(c, .12), .010, z + .011 * i, smusso=.003)
    trema = lambda x, y: (x + .016 * math.sin(26 * y), y)
    piatta("Miraggio Donna", YESEVA, -.230, .230, z + .001, 1.94, .270, pittura("bordeaux", .05), piega=trema)
    figura_("palm-tree", 1.120, -.080, zz - .020, .420, pittura("bosco", .05))
    figura_("camel", -1.080, -.060, zz - .018, .360, pittura("marrone", .05))
    piatta("taglio · piega", YESEVA, 0, -.505, zz, .90, .090, pittura("bordeaux", .03))


@insegna("salice_savona_market")
def f():
    """Market: la busta della spesa, di quelle che poi si conservano nella busta delle buste."""
    strada((3.2, 1.75))
    a = [(-1.36, -.760), (1.36, -.760), (1.40, .250), (1.10, .300), (1.02, .700), (.56, .700), (.48, .300), (-.48, .300), (-.56, .700), (-1.02, .700), (-1.10, .300), (-1.40, .250)]
    fori = [spostata(rett(.250, .260, .10), s * .790, .480) for s in (-1, 1)]
    pl = plastica("bianco", .28, .6)
    sagomato([largo_(raccorda(a + a[:1], .06), 0)] + [q[::-1] for q in fori], .022, pl, .012, .009)
    z = .0348
    for x0, y0, x1, y1 in ((-1.20, .20, -1.12, -.70), (1.22, .18, 1.10, -.60), (-.70, .30, -.76, .10), (.72, .28, .80, .12)):
        sagomato([riga([(x0 + (x1 - x0) * t / 8 + .015 * math.sin(t), y0 + (y1 - y0) * t / 8) for t in range(9)], .006)], .0006, plastica("tortora"), z, .0001)
    zf = pannello(ovale(1.12, .410, 70), pittura("carminio", .08, lucido=.4), .001, z, y=-.200, smusso=.0002)
    piatta("SAVONA", BOWLBY, 0, -.080, zf, 1.54, .250, pittura("bianco", .05))
    piatta("market", LOBSTER, 0, -.360, zf, .80, .200, pittura("giallo", .03))
    piatta("alimentari · casa · grazie e arrivederci", OSWALD, 0, -.680, z, 1.90, .078, pittura("carminio", .02), peso=600)


@insegna("salice_tuttapasta")
def f():
    """Ristorante: una penna rigata lunga tre metri, e il nome fra le righe."""
    strada((3.2, 1.15))
    pas = granuloso((.86, .62, .24), (.78, .52, .17), 9, .002, .6)
    a = [(-1.42, -.400), (1.02, -.400), (1.42, .400), (-1.02, .400)]
    z = pannello(largo_(a, 0), pas, .070, .010, smusso=.030)
    ritaglia([spostata(ovale(.110, .350, 40), 1.170, 0, -26)], a, dipinto((.36, .19, .05), usura=0), z, .0008, -.012)
    scu = dipinto((.60, .36, .10), usura=.05)
    for y in (-.330, -.275, .275, .330):
        ritaglia([spostata(rett(3.2, .016), 0, y)], [(p[0] - (.17 if p[0] > 0 else 0), p[1]) for p in a], scu, z - .0002, .0010, -.022)
    piatta("Tuttapasta", LILITA, -.120, .060, z + .001, 1.70, .300, pittura("carminio", .08))
    piatta("antipasti · primi · dolci", LILITA, -.170, -.180, z + .001, 1.30, .105, pittura("bosco", .03))


@insegna("salice_blumental")
def f():
    """Fiori: la valle in fiore fra due monti, che è quello che vuol dire il nome."""
    strada((3.2, 1.6))
    pannello([(-1.42, -.100), (-1.02, .560), (-.82, .360), (-.62, .620), (-.05, -.050), (.10, .080), (.66, .640), (.92, .300), (1.12, .480), (1.42, -.100)], pittura("azzurro", .18), .014, .010, smusso=.004)
    for q in ([(-1.02, .560), (-1.16, .330), (-1.05, .380), (-.98, .320), (-.90, .440)], [(-.62, .620), (-.80, .400), (-.68, .440), (-.58, .370), (-.45, .425)], [(.66, .640), (.46, .440), (.60, .470), (.70, .390), (.80, .455)]):
        sagomato([q], .002, pittura("bianco", .04), .0248, .0005)
    xs = [-1.42 + 2.84 * k / 60 for k in range(61)]
    z = pannello([(-1.42, -.660), (1.42, -.660)] + [(x, -.010 + .130 * (x / 1.42) ** 2) for x in xs[::-1]], pittura("bosco", .16), .020, .028, smusso=.005)
    r = random.Random(29)
    cc = ("carminio", "giallo", "bianco", "viola", "rosa", "arancio")
    for k in range(30):
        x = -1.35 + 2.70 * k / 29
        y = -.050 + .130 * (x / 1.42) ** 2 + r.uniform(-.035, .055)
        for i in range(5):
            sagomato([goccia(0, 0, .056, .042, 72 * i + 13 * k)], .004, pittura(cc[k % 6], .03), z + .002 * (k % 3), .001, x, y)
        sagomato([poligono(10, .014)], .003, pittura("ocra", 0), z + .009, .001, x, y)
    piatta("Blumental", OLEO, 0, -.290, z, 1.80, .300, pittura("panna", .06))
    piatta("fiori · piante", OLEO, 0, -.545, z, .92, .100, pittura("giallo", .03))


@insegna("salice_liana")
def f():
    """Ottica: gli occhiali appesi alla liana, che qualche scimmia ha lasciato lì."""
    strada((3.2, 1.55))
    ver = pittura("oliva", .16)
    lia = curva([(-1.45, .600), (-.90, .440), (-.30, .420), (.30, .520), (.90, .440), (1.45, .620)], False, 12)
    tubo([(x, y, .040) for x, y in lia], .022, ver)
    tubo([(x, y + .030 * math.sin(14 * x), .046) for x, y in lia], .012, pittura("bosco", .1))
    r = random.Random(31)
    for k in range(3, len(lia) - 1, 4):
        x, y = lia[k]
        g = -90 + r.uniform(-60, 60) if k % 8 == 3 else 90 + r.uniform(-60, 60)
        sagomato([goccia(0, 0, .200, .110, g)], .008, pittura(("bosco", "verde", "salvia")[k % 3], .08), .050 + .004 * (k % 3), .003, x, y)
    tar = plastica("marrone", .15, .9)
    for s in (-1, 1):
        a = largo_(curva([(s * .16, .190), (s * .60, .260), (s * 1.24, .240), (s * 1.36, .040), (s * 1.16, -.340), (s * .74, -.440), (s * .32, -.320), (s * .14, -.040)]), 0)
        z = pannello(largo_(a, -.030), pittura("crema", .06, lucido=.6), .010, .020, y=-.160, smusso=.002)
        sagomato(sposta([a, largo_(a, -.066)[::-1]], 0, -.160), .046, tar, .016, .016)
    scatola(.360, .080, .046, tar, 0, -.030, .018, .016)
    for x in (-.70, .70):
        tubo([(x, .420, .050), (x + .03, .260, .056), (x, .100, .050)], .008, corda_())
    piatta("Lia", LOBSTER, -.750, -.230, z, None, .330, pittura("bosco", .05))
    piatta("na", LOBSTER, .750, -.250, z, None, .215, pittura("bosco", .05))
    piatta("occhiali", JOSEFINO, -.750, -.465, z, None, .074, pittura("carminio", .02), peso=700)
    piatta("lenti", JOSEFINO, .750, -.465, z, None, .074, pittura("carminio", .02), peso=700)


@insegna("salice_spedito")
def f():
    """Ottica: il pacco con lo scotch e i timbri. Gli occhiali arrivano spediti."""
    strada((3.2, 1.5))
    car = granuloso((.52, .34, .18), (.46, .29, .145), 60, .001, .95)
    z = pannello(rett(2.80, 1.20, .01), car, .080, .010, smusso=.006)
    a = rett(2.80, 1.20, .01)
    ritaglia([spostata(rett(3.0, .200), 0, .390)], a, liscio((.60, .43, .22), .15, .9, .1), z, .0010, .0005)
    ze = pannello(rett(1.72, .720, .02), pittura("bianco", .05, lucido=.1), .0015, z, x=-.420, y=-.120, gradi=-2, smusso=.0003)
    piatta("SPEDITO", RACING, -.420, .010, ze, 1.46, .280, pittura("notte", .06), gradi=-2)
    piatta("occhiali · lenti", OSWALD, -.430, -.290, ze, .96, .110, pittura("carminio", .03), gradi=-2, peso=600)
    ros = sbiadito(col("carminio"), (.50, .32, .17), .22, 12)
    sagomato([spostata(q, .930, -.130, 9) for q in (rett(.720, .420, .03), rett(.680, .380, .02)[::-1])], .0006, ros, z, .0001)
    piatta("FRAGILE", BLACKOPS, .930, -.070, z, .600, .125, ros, gradi=9)
    figura_("sunglasses", .945, -.215, z, .340, ros, gradi=9)


@insegna("salice_sciarm")
def f():
    """Boutique: la sciarpa di seta stesa al vento, con le frange."""
    strada((3.2, 1.35))
    f_ = lambda x: .075 * math.sin(2.6 * x + .5)
    xs = [-1.24 + 2.48 * k / 60 for k in range(61)]
    a = [(x, f_(x) - .400) for x in xs] + [(x, f_(x) + .400) for x in xs[::-1]]
    z = pannello(a, stoffa("bordeaux"), .024, .014, smusso=.010)
    for y0, c, w in ((.330, "ocra", .020), (.285, "cipria", .010), (-.330, "ocra", .020), (-.285, "cipria", .010)):
        sagomato([riga([(x, f_(x) + y0) for x in xs[1:-1]], w)], .0008, stoffa(c), z, .0001)
    for s in (-1, 1):
        for k in range(21):
            y = f_(s * 1.24) - .385 + .0385 * k
            tubo([(s * 1.225, y, .026), (s * 1.330, y - .010, .026), (s * 1.430, y - .022 + .006 * ((k * 5) % 3), .020)], .0075, stoffa(("bordeaux", "ocra")[k % 5 == 2]))
    ond = lambda x, y: (x, y + f_(x))
    piatta("Sciarm", PARISIENNE, 0, .060, z + .001, 1.64, .400, pittura("panna", .02, lucido=0), grasso=.006, piega=ond)
    piatta("moda donna", JOSEFINO, 0, -.215, z + .001, .80, .100, pittura("ocra", .02, lucido=0), peso=700, piega=ond)


@insegna("salice_il_botteghino")
def f():
    """Enoteca: due biglietti del cinema ancora attaccati, posto unico: al banco."""
    strada((3.2, 1.25))
    r_ = .058
    def big(w, h):
        n = 6
        morsi = [spostata(poligono(16, r_), s * w / 2, (j - (n - 1) / 2) * h / n) for j in range(n) for s in (-1, 1)]
        return max(O.margine([rett(w, h, .01)], 0, .002, meno=morsi), key=len)
    z = pannello(big(2.02, .980), pittura("carminio", .14, lucido=.1), .014, .010, x=-.400, smusso=.002)
    z2 = pannello(big(.800, .980), pittura("ocra", .14, lucido=.1), .014, .010, x=1.020, smusso=.002)
    for x, w, zz in ((-.400, 1.78, z), (1.020, .560, z2)):
        b = spostata(rett(w, .840, .02), x, 0)
        sagomato([b, largo_(b, -.012)[::-1]], .0006, pittura("panna", .04), zz, .0001)
    piatta("Il Botteghino", LIMELIGHT, -.400, .100, z, 1.60, .260, pittura("panna", .06))
    piatta("vini del Salento", LIMELIGHT, -.400, -.200, z, 1.12, .115, pittura("ocra", .03))
    piatta("INGRESSO", OSWALD, 1.020, .270, z2, .440, .080, pittura("bordeaux", .02), peso=700)
    piatta("1", ALFA, 1.020, .010, z2, None, .280, pittura("bordeaux", .04))
    piatta("calice", OSWALD, 1.020, -.270, z2, .380, .100, pittura("bordeaux", .02), peso=700)


@insegna("salice_l_angolo_del_sonno")
def f():
    """Fiori: la mascherina per dormire, di raso, coi papaveri ricamati. I papaveri fanno sonno."""
    strada((3.2, 1.5))
    a = curva([(-1.24, .200), (-.80, .440), (0, .360), (.80, .440), (1.24, .200), (1.22, -.220), (.90, -.520), (.42, -.520), (.14, -.300), (0, -.230), (-.14, -.300), (-.42, -.520), (-.90, -.520), (-1.22, -.220)])
    for s in (-1, 1):
        pannello(rett(.260, .090, .01), stoffa("nero"), .012, .010, x=s * 1.330, y=.040, smusso=.004)
    pannello(a, stoffa("viola"), .030, .012, smusso=.016)
    b = largo_(a, -.045)
    z = pannello(b, stoffa("notte"), .012, .040, smusso=.010)
    O.cuciti(largo_(b, -.030), plastica("lilla", .6, 0), z, .044, .0035)
    ros, ver, ner = stoffa("carminio"), stoffa("verde"), stoffa("nero")
    for s in (-1, 1):
        x, y = s * .930, -.260
        sagomato([riga([(x, y - .02), (x - s * .06, y - .12), (x - s * .16, y - .19)], .016)], .002, ver, z, .0005)
        sagomato([goccia(0, 0, .15, .060, -90 - s * 50)], .002, ver, z + .001, .0005, x - s * .02, y - .06)
        for i in range(4):
            sagomato([spostata(ovale(.074, .062, 24), .062, 0, 45 + 90 * i)], .004, ros, z + .003 + .0045 * (i % 2), .001, x + .062 * (math.cos(math.radians(45 + 90 * i)) - 1), y + .062 * math.sin(math.radians(45 + 90 * i)))
        sagomato([poligono(16, .032)], .004, ner, z + .012, .001, x, y)
    piatta("L'Angolo del Sonno", LECKERLI, 0, .125, z + .001, 1.94, .250, pittura("panna", .03, lucido=0))
    piatta("fiori · piante", LECKERLI, 0, -.085, z + .001, .80, .098, pittura("lilla", .02, lucido=0))


@insegna("salice_santo_papa")
def f():
    """Barbiere: il pennello da barba di papà, quello che non si doveva toccare."""
    strada((3.2, 1.3))
    r = random.Random(41)
    for k in range(90):                                                      # le setole, dal chiaro al nero
        g = -24 + 48 * k / 89
        c = ((.80, .70, .54), (.70, .58, .42), (.86, .78, .64))[k % 3]
        l = r.uniform(.74, .80)
        a = [(.02, -.006), (l * .55, -.008), (l, -.002), (l, .002), (l * .55, .008), (.02, .006)]
        m = liscio(c, .8, 0, .1)
        x0, y0 = .64, .0042 * (k - 44.5) * 1.0
        sagomato([spostata(a, x0, y0, g * .62)], .012, m, .020 + .010 * (k % 4), .002)
    oro_ = metallo("oro", .16, .1, .15)
    tornio_x([(0, .520), (.230, .520), (.250, .600), (.230, .700), (0, .700)], oro_, 0, 0, .030, .30)
    a = coricato([(-1.42, .200), (-1.38, .300), (-1.16, .350), (-.70, .310), (-.30, .300), (.20, .330), (.46, .290), (.54, .200)])
    z = pannello(a, plastica("panna", .12, .9), .080, .010, smusso=.040)
    piatta("Santo Papà", PLAYBALL, -.450, .060, z, 1.42, .300, pittura("notte", .04), grasso=.003)
    piatta("barba · capelli", JOSEFINO, -.450, -.165, z, .84, .092, pittura("carminio", .02), peso=700)


@insegna("salice_casa_tua")
def f():
    """Enoteca: il citofono del palazzo. Fra tanti cognomi ce n'è uno solo che risponde sempre."""
    strada((3.2, 1.4), alone=.05)
    z = pannello(rett(2.80, 1.12, .05), metallo("ottone", .24, .2, .35), .040, .010, smusso=.010)
    for k in range(5):
        for j in range(7):
            sagomato([poligono(14, .017)], .0006, liscio((.02, .015, .01), .9, 0, 0), z, .0001, -1.240 + .058 * j, .190 - .058 * k)
    ner = pittura("nero", 0)
    LUCI.append(sagomato([spostata(rett(1.36, .420, .02), -.060, .180)], .006, acceso(col("crema"), .62), z, .001))
    piatta("Casa Tua", PLAYBALL, -.060, .190, z + .0065, 1.20, .270, pittura("bordeaux", .02), grasso=.002)
    piatta("vini · taglieri", PLAYBALL, -.060, -.240, z, 1.10, .150, pittura("nero", .03), grasso=.002)
    piatta("suonare e poi entrare", OSWALD, -.060, -.430, z, 1.00, .070, ner, peso=600)
    for k, (t, y) in enumerate((("Scala A", .380), ("Scala B", .130), ("Portiere", -.120), ("Garage", -.370))):
        zz = pannello(rett(.420, .130, .01), pittura("panna", 0), .003, z, x=.960, y=y, smusso=.0006)
        piatta(t, OSWALD, .960, y, zz, None, .064, ner, peso=500)
        tornito([(0, .018), (.036, .014), (.044, 0)], metallo("cromo", .15, .1, .1), 1.270, y, z, "Z")
    tornito([(0, .026), (.066, .020), (.078, 0)], metallo("cromo", .15, .1, .1), -1.070, -.320, z, "Z")


@insegna("salice_la_roscia_te_lu_fucarire")
def f():
    """Ristorante: il braciere di rame della nonna, coi carboni accesi. La «roscia» è la brace."""
    strada((3.2, 1.6), sole=.7, cielo=.8, alone=.26)
    ram = metallo("rame", .22, .2, .4)
    r = random.Random(37)
    for k in range(46):
        x, y = r.uniform(-1.12, 1.12), .200 + abs(r.gauss(0, .10))
        y = min(y, .200 + .30 * math.sqrt(max(0, 1 - (x / 1.2) ** 2)))
        q = r.uniform(.070, .115)
        a = [(q * r.uniform(.8, 1.15) * math.cos(t), q * r.uniform(.8, 1.15) * math.sin(t)) for t in (2 * math.pi * i / 7 for i in range(7))]
        if k % 3:
            LUCI.append(sagomato([a], .024, acceso(((.85, .035, .004), (1., .11, .010))[k % 2], .75), .014 + .007 * (k % 6), .010, x, y))
        else:
            sagomato([a], .030, granuloso((.10, .08, .075), (.035, .028, .026), 20, .004, .95), .014 + .007 * (k % 6), .012, x, y)
    for s in (-1, 1):
        sagomato(sposta(anello(.130, .110, .034, 30), s * 1.340, .020), .030, ram, .016, .012)
    a = [(-1.24, .160), (1.24, .160), (1.10, -.200), (.78, -.500), (.50, -.580), (-.50, -.580), (-.78, -.500), (-1.10, -.200)]
    z = pannello(largo_(raccorda(a + a[:1], .05), 0), ram, .080, .010, smusso=.030)
    scatola(2.64, .080, .104, ram, 0, .180, .010, .022)
    piatta("La Roscia", BERK, 0, .010, z + .001, 1.30, .210, pittura("crema", .03), grasso=.004)
    piatta("te lu Fucalire", BERK, 0, -.230, z + .001, 1.40, .195, pittura("crema", .03), grasso=.004)
    piatta("cucina salentina", BERK, 0, -.440, z + .001, .92, .098, pittura("crema", .02), grasso=.002)


@insegna("salice_il_sigaretto")
def f():
    """Caffetteria: il sigaretto è un biscotto arrotolato, pucciato nel cioccolato da una parte."""
    strada((3.2, 1.05))
    a = rett(2.84, .670, .080)
    z = pannello(a, granuloso((.74, .50, .24), (.64, .40, .17), 12, .002, .7), .076, .010, smusso=.016)
    for k in range(-7, 5):
        x = .260 * k
        ritaglia([riga([(x - .14, -.45), (x + .14, .45)], .012)], a, dipinto((.40, .22, .08), usura=0), z - .0002, .0008, -.024)
    cio = [(.880 + .040 * math.sin(9 * y + .5), y) for y in (-.45 + .9 * k / 30 for k in range(31))]
    q = largo_(a, .004)
    for w in dentro([cio + [(1.6, .45), (1.6, -.45)]], q):
        sagomato([w], .092, liscio((.085, .032, .014), .18, .9, .05), .008, .016)
    zt = pannello(rett(1.90, .460, .03), pittura("panna", .08), .006, z, x=-.300, smusso=.002, filo=pittura("cacao", .03), dentro=.020, spesso=.008)
    piatta("Il Sigaretto", SHRIK, -.300, .055, zt, 1.52, .215, pittura("carminio", .05))
    piatta("colazioni · merende", SHRIK, -.300, -.130, zt, .96, .078, pittura("cacao", .02))


@insegna("salice_underkids")
def f():
    """Giocattoli: il sottomarino di legno, coi bambini che guardano dagli oblò."""
    strada((3.2, 1.75))
    aran, gia = pittura("arancio", .16, legno=True), pittura("acqua", .14, legno=True)
    pannello([(.98, .10), (1.40, .46), (1.42, .30), (1.42, -.34), (1.40, -.50), (.98, -.14)], aran, .030, .010, smusso=.010)
    pannello([(-.40, .300), (.36, .300), (.28, .640), (-.30, .640)], aran, .044, .010, smusso=.012)
    tubo([(.02, .620, .036), (.02, .820, .036), (-.16, .820, .036)], .030, gia)
    a = coricato([(-1.42, .10), (-1.30, .300), (-.90, .420), (0, .440), (.70, .360), (1.10, .180), (1.18, .06)])
    z = pannello(a, gia, .056, .014, smusso=.026, y=-.050)
    for k, (x, c, h) in enumerate(((-1.060, "salmone", "marrone"), (.790, "cipria", "nero"))):
        sagomato(sposta(anello(.170, .170, .036, 40), x, -.020), .014, pittura("panna", .06), z - .001, .005)
        zo = pannello(spostata(poligono(36, .136), x, -.020), pittura("notte", 0), .001, z, smusso=.0002)
        b = spostata(poligono(36, .134), x, -.020)
        ritaglia([spostata(ovale(.092, .100, 30), x, -.050)], b, pittura(h, 0), zo, .0006)
        ritaglia([spostata(ovale(.080, .080, 30), x, -.075)], b, pittura(c, 0), zo + .001, .0006)
        for s in (-1, 1):
            sagomato([poligono(10, .011)], .0006, pittura("nero", 0), zo + .002, .0001, x + .030 * s, -.062)
    piatta("Underkids", FREDOKA, -.130, .010, z, 1.40, .280, pittura("panna", .05))
    piatta("giochi · giocattoli", FREDOKA, -.130, -.250, z, 1.04, .108, pittura("notte", .02))
    r = random.Random(5)
    for k in range(9):
        q = r.uniform(.026, .055)
        sagomato(anello(q, q, .010, 24), .006, pittura("azzurro", .04), .004, .002, -1.36 + .10 * (k % 3) + r.uniform(-.03, .03), .42 + .10 * (k // 3) + r.uniform(-.02, .02))


@insegna("salice_goccia_a_goccia")
def f():
    """Parafarmacia: il contagocce di vetro coricato, e una goccia alla volta sulla punta."""
    strada((3.2, 1.35))
    pannello(coricato([(-1.42, .10), (-1.36, .240), (-1.12, .300), (-.86, .240), (-.76, .190)]), plastica("bosco", .35, .5), .080, .010, smusso=.036)
    scatola(.120, .470, .090, plastica("bianco", .3, .5), -.730, 0, .010, .016)
    vet = coricato([(-.68, .210), (.70, .210), (.84, .180), (.98, .080), (1.40, .050), (1.43, .040)], False)
    vet = largo_(vet, 0)
    z = pannello(vet, liscio((.60, .78, .76), .05, 1., 0), .050, .010, smusso=.018)
    liq = coricato([(-.66, .172), (.68, .172), (.81, .145), (.95, .050), (1.38, .026)], False)
    pannello(liq, liscio((.42, .66, .62), .05, 1., 0), .002, z - .001, smusso=.0005)
    piatta("Goccia a Goccia", FREDOKA, .040, .005, z + .003, 1.24, .170, pittura("bosco", .02))
    acq = liscio((.10, .52, .48), .04, 1., 0)
    for x, y, q in ((1.390, -.220, .8), (1.390, -.460, 1.1)):
        sagomato([[(px * q, py * q) for px, py in curva([(0, .14), (.050, .02), (.062, -.045), (0, -.105), (-.062, -.045), (-.050, .02)])]], .022, acq, .014, .010, x, y)
    sul_muro("cosmesi · benessere", COMFORTAA, 0, -.440, 1.70, .140, pittura("bosco", .03))


@insegna("salice_mellone")
def f():
    """Supermercato: la fetta di mellone, che qui è l'anguria, coi semi e tutto."""
    strada((3.2, 1.35))
    mez = lambda a, b: [(a * math.cos(math.radians(t)), .470 + b * math.sin(math.radians(t))) for t in range(180, 361, 3)]
    pannello(mez(1.42, .980), pittura("bosco", .14, lucido=.4), .060, .010, smusso=.014)
    zc = pannello(mez(1.36, .915), pittura("menta", .06), .003, .068, smusso=.001)
    pol = mez(1.30, .850)
    z = pannello(pol, pittura("rosso", .10), .003, zc, smusso=.001)
    for x, y, g in ((-1.08, .32, 30), (-.86, .02, 40), (-.52, -.250, 60), (0, -.315, 90), (.52, -.250, 120), (.86, .02, 140), (1.08, .32, 150)):
        sagomato([goccia(-.045, 0, .090, .046, g)], .003, plastica("nero", .15, .9), z, .001, x, y)
    piatta("Mellone", TITAN, 0, .200, z + .001, 1.60, .310, pittura("panna", .05))
    piatta("spesa di tutti i giorni", TITAN, 0, -.080, z + .001, 1.26, .110, pittura("limone", .02))


costruisci_tutte()
