"""Le insegne di Corsano (venticinquesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("corsano_mecciccio_s")
def f():
    """Paninoteca: la bottiglia del ketchup, schiacciata troppo forte."""
    strada((3.2, 1.3))
    ros = plastica("rosso", .18, .8)
    a = coricato([(-1.42, .300), (-1.34, .400), (-.90, .390), (-.50, .330), (-.10, .390), (.32, .380), (.46, .200)])
    z = pannello(a, ros, .090, .010, smusso=.040)
    pannello(rett(.090, .480, .02), plastica("bianco", .2, .8), .090, .012, x=.490, smusso=.014)
    pannello([(.53, -.180), (.90, -.040), (.90, .040), (.53, .180)], plastica("bianco", .2, .8), .070, .014, smusso=.018)
    r = random.Random(3)
    sc = [spostata(ovale(.190, .150, 30), 1.180, -.02), riga([(.90, 0), (1.05, .01), (1.20, 0)], .060)]
    sc[1] = sc[1] if area(sc[1]) > 0 else sc[1][::-1]
    for k in range(9):
        g = math.radians(-70 + 17 * k)
        d, q = r.uniform(.20, .27), r.uniform(.030, .060)
        sc.append(spostata(poligono(16, q), 1.180 + .8 * d * math.cos(g), -.02 + d * math.sin(g) * 1.3))
    pannello(fusa(*sc, tondo=.020), liscio((.56, .035, .015), .07, 1., 0), .026, .008, smusso=.011)
    for x, y, q in ((.985, .215, .034), (1.36, .300, .042), (1.06, -.330, .040), (1.40, -.300, .028), (1.20, .400, .024)):
        pannello(poligono(20, q), liscio((.56, .035, .015), .07, 1., 0), .018, .008, x=x, y=y, smusso=.008)
    zt = pannello(rett(1.44, .460, .06), pittura("panna", .08), .004, z + .001, x=-.470, smusso=.001)
    piatta("Mecciccio's", BANGERS, -.470, .060, zt, 1.24, .230, pittura("rosso", .03))
    piatta("hamburger · panini", BANGERS, -.470, -.140, zt, 1.00, .100, pittura("nero", .02))


@insegna("corsano_biuti_stail")
def f():
    """Estetica: la voce del vocabolario, con la pronuncia già fatta."""
    strada((3.2, 1.4))
    z = pannello(rett(2.84, 1.18, .01), pittura("panna", .12, lucido=0), .022, .010, smusso=.003)
    ner = pittura("nero", .03, lucido=0)
    piatta("Biuti & Stail", YESEVA, -.330, .310, z, 1.90, .250, ner)
    piatta("s. f. pl.", CAVEAT, 1.020, .290, z, None, .130, pittura("carminio", .02, lucido=0))
    scatola(2.60, .008, .0008, pittura("carminio", 0, lucido=0), 0, .110, z, 0)
    for k, t in enumerate(("1. bellezza, ma detta bene.", "2. quella cosa che avevi entrando", "    e che uscendo hai di più.")):
        piatta(t, YESEVA, -1.270, -.010 - .140 * k, z, None, .100, ner, ancora="s")
    piatta("bellezza · benessere", YESEVA, 0, -.475, z, 1.30, .105, pittura("fucsia", .03, lucido=0))


@insegna("corsano_arte_regalata")
def f():
    """Regali: il quadro con la cornice d'oro, e il cartellino del prezzo: niente."""
    strada((3.2, 1.6))
    oro_ = metallo("oro", .22, .16, .3)
    for k, (w, h, d) in enumerate(((2.70, 1.30, .050), (2.56, 1.16, .070), (2.44, 1.04, .056))):
        sagomato([rett(w, h, .02), rett(w - .150, h - .150, .01)[::-1]], d, oro_, .012 + .002 * k, .012)
    q = rett(2.32, .920, .004)
    z = pannello(q, pittura("celeste", .10, lucido=.3), .006, .012, smusso=.001)
    for j, (c, y, f) in enumerate((("salvia", -.060, .2), ("oliva", -.170, 1.7), ("bosco", -.300, 3.1))):
        ritaglia([[(-1.3, -.6), (1.3, -.6)] + [(1.3 - .065 * k, y + .055 * math.sin(.24 * k + f)) for k in range(41)]], q, pittura(c, .12), z + .0010 * j, .0010, .002)
    ritaglia([spostata(poligono(30, .100), .860, .250)], q, pittura("giallo", .06), z + .0002, .0008)
    piatta("Arte", PARISIENNE, -.680, .170, z + .003, .74, .330, pittura("bordeaux", .03), grasso=.007)
    piatta("Regalata", PARISIENNE, .240, -.130, z + .003, 1.30, .330, pittura("panna", .03), grasso=.007)
    zc = pannello(etichetta(.720, .260, .10), pittura("panna", .08), .012, .090, x=.960, y=-.600, gradi=-7, smusso=.002)
    piatta("idee regalo", CAVEAT, 1.010, -.605, zc, .48, .120, pittura("carminio", .02), gradi=-7)
    tubo([(.640, -.560, .100), (.560, -.420, .096), (.620, -.330, .070)], .006, corda_())


@insegna("corsano_marcellino")
def f():
    """Bar: il tostapane, con le due fette appena saltate su."""
    strada((3.2, 1.5))
    r = random.Random(2)
    for x, g, y in ((-.560, 5, .430), (.560, -6, .480)):
        f_ = raccorda([(0, -.40), (.330, -.40), (.330, .060), (.400, .130), (.330, .260), (0, .275), (-.330, .260), (-.400, .130), (-.330, .060), (-.330, -.40), (0, -.40)], .05)
        pannello(f_, granuloso((.56, .31, .11), (.44, .22, .07), 9, .002, .8), .040, .012, x=x, y=y - .05, gradi=g, smusso=.008)
        pannello(largo_(f_, -.034), granuloso((.86, .64, .34), (.72, .46, .18), 7, .003, .9), .004, .0505, x=x, y=y - .05, gradi=g, smusso=.001)
    cro = metallo("cromo", .18, .12, .2)
    a = raccorda([(0, -.640), (1.30, -.640), (1.30, -.100), (1.06, .160), (-1.06, .160), (-1.30, -.100), (-1.30, -.640), (0, -.640)], .14)
    pannello(a, cro, .090, .024, smusso=.036)
    for s in (-1, 1):
        scatola(.240, .070, .060, plastica("nero", .2, .7), s * 1.000, -.670, .020, .010)
    scatola(.080, .190, .070, plastica("nero", .2, .7), 1.360, -.150, .030, .016)
    z = pannello(rett(2.16, .560, .08), pittura("carminio", .12, lucido=.5), .012, .110, y=-.240, filo=pittura("panna", .04), dentro=.024, spesso=.010, smusso=.004)
    piatta("Marcellino", LOBSTER, 0, -.170, z, 1.66, .260, pittura("panna", .05))
    piatta("colazioni · aperitivi", LOBSTER, 0, -.415, z, 1.06, .098, pittura("giallo", .02))


@insegna("corsano_il_biscottone")
def f():
    """Panificio: il savoiardo, lungo tre metri, con lo zucchero sopra."""
    strada((3.2, 1.15))
    a = coricato([(-1.43, .010), (-1.39, .240), (-1.20, .420), (-.70, .440), (0, .405), (.70, .440), (1.20, .420), (1.39, .240), (1.43, .010)])
    z = pannello(a, granuloso((.84, .59, .28), (.74, .45, .16), 5, .002, .7), .080, .010, smusso=.050)
    r = random.Random(8)
    zu = liscio((.93, .92, .88), .12, .9, .02)
    for _ in range(330):
        x, y = r.uniform(-1.36, 1.36), r.uniform(-.38, .38)
        if abs(x) < 1.10 and abs(y) < .245 or not O.nel_pieno(x, y, [largo_(a, -.055)]):
            continue
        sagomato([poligono(4, r.uniform(.009, .017))], .010, zu, z - .002, .002, x, y, r.uniform(0, 90))
    piatta("Il Biscottone", ALFA, 0, .060, z + .0005, 2.04, .240, pittura("marrone", .04))
    piatta("pane di grano duro · taralli", ALFA, 0, -.165, z + .0005, 1.60, .096, pittura("marrone", .02))


@insegna("corsano_luisella")
def f():
    """Estetica: l'occhio chiuso con le ciglia lunghe, di chi si sta rilassando."""
    strada((3.2, 1.4))
    ner = pittura("nero", .05, lucido=.4)
    f_ = lambda x: -.180 - .190 * (1 - (x / 1.34) ** 2)
    for k in range(17):
        x = -1.22 + .1525 * k
        g = -90 + 46 * x / 1.22 * 1.1
        l = .255 - .050 * abs(x) + .04 * (k % 2)
        c = [(-.020, .010), (.020, .010), (.034, -l * .6), (.070, -l), (.004, -l * .6)]
        sagomato([c[::-1] if x > 0 else [(-u, v) for u, v in c]], .018, ner, .010, .004, x, f_(x), (g + 90) * .6)
    a = [(x, f_(x)) for x in [-1.34 + .067 * k for k in range(41)]] + [(x, .250 + .330 * (1 - (x / 1.34) ** 2)) for x in [1.34 - .067 * k for k in range(41)]]
    a = [(-1.42, -.10)] + a[:41] + [(1.42, -.10)] + a[41:]
    z = pannello(largo_(raccorda(a + a[:1], .03), 0), pittura("cipria", .08, lucido=.3), .050, .024, smusso=.018)
    ritaglia([riga([(x, f_(x) + .030) for x in [-1.34 + .067 * k for k in range(41)]], .050)], a, ner, z, .0016, -.004)
    ritaglia([[(x, .09 + .32 * (1 - (x / 1.34) ** 2)) for x in [-1.34 + .067 * k for k in range(41)]] + [(1.5, 1), (-1.5, 1)]], a, pittura("salvia", .10, lucido=.3), z, .0010, -.016)
    piatta("Luisella", PARISIENNE, 0, .140, z + .001, 1.36, .300, pittura("bordeaux", .02), grasso=.006)
    piatta("bellezza · benessere", JOSEFINO, 0, -.130, z + .001, 1.20, .095, pittura("bordeaux", .02), peso=700)


@insegna("corsano_anthologia")
def f():
    """Fiori: la pagina dell'erbario, coi fiori seccati e fermati col nastrino."""
    strada((3.2, 1.2))
    z = pannello(rotta(2.86, 1.04, .004, .06, 4), pittura("crema", .14, lucido=0), .020, .010, smusso=.003)
    vd = pittura("oliva", .08, lucido=0)
    for s, c in ((-1, "viola"), (1, "mattone")):
        x = s * 1.120
        sagomato([riga([(x - s * .06, -.420), (x, -.16), (x + s * .03, .120)], .016)], .003, vd, z, .0008)
        for k, (y, g) in enumerate(((-.30, 40), (-.22, 140), (-.10, 50), (-.02, 135))):
            sagomato([goccia(0, 0, .190, .070, g)], .002, vd, z + .0012 + .0004 * k, .0005, x - s * .02, y)
        for k in range(9):
            sagomato([goccia(0, 0, .170, .080, 40 * k)], .002, pittura(c, .12, lucido=0), z + .0030 + .0021 * k, .0005, x + s * .03, .210)
        sagomato([poligono(20, .050)], .006, pittura("ocra", .06, lucido=0), z + .0220, .002, x + s * .03, .210)
        pannello(rett(.240, .044, .002), liscio((.84, .76, .54), .3, .5, 0), .0010, z + .0062, x=x - s * .02, y=-.360, gradi=s * 8, smusso=.0002)
    piatta("Anthologia", BERK, 0, .120, z, 1.66, .270, pittura("bosco", .04, lucido=0), grasso=.002)
    piatta("fiori · piante", "CourierPrime.ttf", 0, -.130, z, .96, .110, pittura("nero", .02, lucido=0))
    piatta("raccolti a Corsano, tav. XII", CAVEAT, 0, -.350, z, 1.10, .100, pittura("blu", 0, lucido=0))


@insegna("corsano_la_pipa")
def f():
    """Tabacchi: la pipa di radica. Questa qui, tranquilli, è una pipa."""
    strada((3.2, 1.1))
    rad = vero("lacquered_cherry_wood", .9, tinge=(.50, .19, .07), forza=.6, luce=1.3, lucido=.7)
    a = curva([(-1.38, .400), (-.86, .400), (-.80, .180), (-.66, .050), (-.30, .060), (.44, .140), (.44, -.100), (-.30, -.300), (-.80, -.430), (-1.16, -.380), (-1.34, -.160), (-1.42, .120)])
    z = pannello(a, rad, .090, .012, smusso=.040)
    pannello(rett(.620, .080, .03), pittura("nero", .1), .100, .012, x=-1.110, y=.400, smusso=.020)
    pannello(rett(.070, .270, .01), metallo("ottone", .18, .12, .2), .086, .012, x=.460, y=.020, smusso=.014)
    pannello(curva([(.48, -.100), (.90, .010), (1.30, .140), (1.43, .150), (1.42, .240), (1.28, .250), (.90, .170), (.48, .130)]), plastica("nero", .12, .9), .066, .012, smusso=.024)
    for x, y, w, h in ((-1.04, .490, .09, .030),):
        sagomato([ovale(w, h, 20)], .020, acceso((1., .20, .02), .9), .020, .006, x, y - .05)
    piatta("La", YESEVA, -1.100, .120, z + .001, None, .190, pittura("crema", .04))
    piatta("Pipa", YESEVA, -.770, -.140, z + .001, .74, .230, pittura("crema", .04))
    sul_muro("tabacchi · giochi · ricariche", YESEVA, .640, -.430, 1.56, .115, pittura("bordeaux", .04))


@insegna("corsano_oro_et_riposo")
def f():
    """Gioielleria: l'anello che dorme sul suo cuscino di velluto. Zzz."""
    strada((3.2, 1.45))
    oro_ = metallo("oro", .17, .10, .14)
    a = curva([(-1.42, .180), (-.70, .120), (0, .100), (.70, .120), (1.42, .180), (1.34, -.20), (1.42, -.640), (.70, -.580), (0, -.570), (-.70, -.580), (-1.42, -.640), (-1.34, -.20)])
    z = pannello(a, liscio((.055, .020, .16), .7, .2, .05), .090, .012, smusso=.050)
    tubo([(x, y, .056) for x, y in a], .014, oro_, chiuso=True, morbido=False)
    sagomato(sposta(anello(.250, .250, .046, 50), 0, .300), .040, oro_, .012, .014)
    pannello([(-.100, .560), (-.050, .500), (.050, .500), (.100, .560), (.060, .610), (-.060, .610)], liscio((.72, .86, .92), .03, 1., 0), .050, .020, smusso=.016)
    for k, q in enumerate((.090, .120, .150)):
        sul_muro("z", LOBSTER, .400 + .170 * k, .300 + .115 * k, None, q, pittura("blu", .03), gradi=12)
    piatta("Oro et Riposo", PARISIENNE, 0, -.190, z + .001, 1.80, .270, oro_, grasso=.006)
    piatta("oro · argento", JOSEFINO, 0, -.430, z + .001, .80, .090, pittura("crema", .02), peso=700)


@insegna("corsano_caffe_break")
def f():
    """Caffè: il break, nel senso che si è rotta la tazza."""
    strada((3.2, 1.35))
    por = liscio(col("carminio"), .10, .9, .04)
    zig = [(.060, .480), (-.030, .330), (.080, .190), (-.050, .030), (.060, -.130), (-.040, -.290), (.040, -.480)]
    sx = [(-1.10, .480), (-1.06, -.240), (-.92, -.420), (-.74, -.480)] + [(x - .060, y) for x, y in zig[::-1]]
    dx = [(1.06, .480), (1.02, -.240), (.88, -.420), (.70, -.480)] + [(x + .060, y) for x, y in zig[::-1]]
    gi = lambda p: p if area(p) > 0 else p[::-1]
    sagomato([fusa(gi(riga([(1.00 + .36 * math.cos(math.radians(g)), .05 + .300 * math.sin(math.radians(g))) for g in range(-82, 83, 8)], .100)), tondo=.004)], .050, por, .014, .016)
    for p, g in ((sx, 3), (dx, -4)):
        q = [spostata([c], 0, 0, g)[0] for c in gi(p)]
        z = pannello(largo_(q, 0), por, .080, .012, smusso=.016)
    for x, y, q, g in ((-.02, -.57, .050, 10), (.14, -.60, .032, 60), (-.16, -.60, .026, 30)):
        sagomato([poligono(3, q)], .020, por, .010, .004, x, y, g)
    piatta("Caffè", LILITA, -.560, .070, z, .80, .250, pittura("panna", .04), gradi=3)
    piatta("Break", LILITA, .530, .060, z, .78, .250, pittura("panna", .04), gradi=-4)
    piatta("caffè · cornetti", LILITA, -.510, -.190, z, .76, .092, pittura("giallo", .02), gradi=3)
    piatta("pasticciotti", LILITA, .500, -.180, z, .62, .092, pittura("giallo", .02), gradi=-4)


@insegna("corsano_santa_teresina")
def f():
    """Pasticceria: il centrino di carta sotto le paste, tutto bucherellato."""
    strada((3.2, 1.45))
    pannello(ovale(1.43, .670, 120), pittura("cipria", .10), .020, .008, smusso=.005)
    n = 30
    bor = [((1.33 + .030 * abs(math.sin(n * t / 2))) * math.cos(t), (.575 + .030 * abs(math.sin(n * t / 2))) * math.sin(t)) for t in (2 * math.pi * k / 600 for k in range(600))]
    buchi = []
    for k in range(30):
        t = 2 * math.pi * (k + .5) / 30
        buchi.append(spostata(ovale(.040, .022, 14), 1.265 * math.cos(t), .525 * math.sin(t), math.degrees(t)))
        t = 2 * math.pi * k / 30
        buchi.append(spostata(goccia(-.045, 0, .090, .044, 0), 1.140 * math.cos(t), .440 * math.sin(t), math.degrees(t)))
    sagomato([bor] + [b[::-1] for b in buchi], .010, pittura("bianco", .05, lucido=0), .029, .002)
    z = pannello(ovale(1.02, .350, 90), pittura("panna", .05), .010, .038, smusso=.003, filo=pittura("rosa", .03), dentro=.020, spesso=.009)
    piatta("Santa Teresina", PARISIENNE, 0, .060, z, 1.60, .220, pittura("bordeaux", .02), grasso=.005)
    piatta("pasticciotti · dolci salentini", JOSEFINO, 0, -.145, z, 1.20, .080, pittura("cacao", 0), peso=700)


@insegna("corsano_pro_e_contro")
def f():
    """Bazar: un più e un meno grandi così, e la gente ancora indecisa sulla porta."""
    strada((3.2, 1.35))
    for s, c, t, m in ((-1, "bosco", "Pro", "casalinghi"), (1, "carminio", "Contro", "regali")):
        z = pannello(rett(1.36, 1.06, .07), pittura(c, .14, lucido=.4), .034, .010, x=s * .740, smusso=.008)
        seg = [rett(.300, .070, .01)] + ([rett(.070, .300, .01)] if s < 0 else [])
        pannello(fusa(*seg, tondo=.002), pittura("panna", .05), .026, z, x=s * .740, y=.300, smusso=.005)
        piatta(t, BOWLBY, s * .740, -.050, z, None if s < 0 else 1.14, .230, pittura("panna", .05))
        piatta(m, BOWLBY, s * .740, -.320, z, None, .110, pittura("giallo", .03))
    ze = pannello(poligono(40, .130), pittura("ocra", .10), .030, .050, y=-.050, smusso=.006)
    piatta("e", BOWLBY, 0, -.040, ze, None, .120, pittura("nero", .03))


@insegna("corsano_liberty")
def f():
    """Abbigliamento: il ferro battuto del Liberty vero, steli, riccioli e ninfee."""
    strada((3.2, 1.5))
    fe = pittura("bosco", .14, lucido=.4)
    for s in (-1, 1):
        for d in (0, .055):
            tubo([(s * (1.38 - d), -.640, .030), (s * (1.40 - d), -.10, .034), (s * (1.20 - d), .36, .036), (s * .70, .580 - d, .036), (s * .20, .50 - d, .034), (s * .04, .36 - d * .5, .030)], .013, fe)
        tubo([(s * 1.38, -.620, .032), (s * .90, -.600, .034), (s * .50, -.480, .034), (s * .16, -.560, .032), (0, -.620, .030)], .013, fe)
        for x, y, g, l in ((1.30, -.20, 60, .24), (1.26, .18, 20, .24), (.86, .53, 110, .18), (.50, -.49, -60, .16)):
            sagomato([goccia(0, 0, l, .090, g if s > 0 else 180 - g)], .012, fe, .024, .003, s * x, y)
        for k in range(5):
            sagomato([goccia(0, 0, .190, .090, (90 + 32 * (k - 2)))], .012, pittura("rosa" if k % 2 else "fucsia", .06), .040 + .004 * (4 - abs(k - 2) * 2) + .0006 * k, .003, s * 1.120, .480)
    z = pannello(ovale(1.12, .380, 90, .9), pittura("crema", .12), .030, .050, y=-.060, filo=metallo("ottone"), dentro=.026, spesso=.012, smusso=.006)
    piatta("Liberty", LIMELIGHT, 0, .000, z, 1.40, .300, pittura("bosco", .05))
    piatta("moda · accessori", LIMELIGHT, 0, -.265, z, .96, .095, pittura("fucsia", .02))


@insegna("corsano_frutta_e_premura")
def f():
    """Frutta e verdura: l'arancia di corsa, con l'aria dietro."""
    strada((3.2, 1.35))
    a = [(-1.43, .300), (.52, .300), (.52, -.330), (-1.43, -.330), (-1.24, -.200), (-1.36, -.080), (-1.18, .030), (-1.34, .160)][::-1]
    zp = pannello(a, pittura("bosco", .14, lucido=.3), .030, .012, smusso=.007)
    for y, x0, x1 in ((.460, -.90, .60), (.390, -.30, .70), (-.430, -1.10, .55), (-.510, -.40, .66)):
        sagomato([[(x0, y), (x1, y - .018), (x1, y + .018)]], .012, pittura("arancio", .05), .010, .002)
    zo = pannello(ovale(.520, .500, 70), granuloso((.90, .34, .025), (.84, .28, .02), 60, .003, .45), .090, .012, x=.880, smusso=.060)
    sagomato([poligono(5, .034)], .012, pittura("bosco", .05), zo - .004, .004, .900, .360)
    pannello(goccia(0, 0, .300, .130, 24), pittura("verde", .08, lucido=.4), .014, .100, x=.900, y=.420, smusso=.004)
    piatta("Frutta", OLEO, -.480, .140, zp, 1.00, .210, pittura("panna", .05))
    piatta("e Premura", OLEO, -.440, -.110, zp, 1.28, .210, pittura("panna", .05))
    piatta("frutta", OLEO, .880, .060, zo - .0005, None, .130, pittura("bosco", .02))
    piatta("verdura", OLEO, .880, -.130, zo - .0005, None, .130, pittura("bosco", .02))


@insegna("corsano_valla")
def f():
    """Ristorante: «va' là», e le orme ci vanno da sole."""
    strada((3.2, 1.5))
    ter = pittura("mattone", .12)
    for k in range(7):
        s = 1 if k % 2 else -1
        x, y = -1.210 + .404 * k, .500 + .085 * s
        o = curva([(-.070, -.030), (.030, -.060), (.120, -.050), (.160, 0), (.120, .046), (.030, .046), (-.070, .030)])
        pannello(o, ter, .018, .010, x=x, y=y, gradi=s * 8, smusso=.005)
        pannello(curva([(-.105, -.034), (-.105, .034), (-.170, .034), (-.195, 0), (-.170, -.034)][::-1]), ter, .018, .010, x=x, y=y, gradi=s * 8, smusso=.005)
    z = pannello(largo_(freccia(2.88, .860, .34, .86), -.002), pittura("crema", .14), .034, .012, y=-.220, filo=pittura("mattone", .05), dentro=.030, spesso=.012, smusso=.008)
    piatta("Vallà", SHRIK, -.080, -.130, z, 1.26, .330, pittura("mattone", .06))
    piatta("antipasti · primi · dolci", SHRIK, -.080, -.425, z, 1.44, .105, pittura("bosco", .03))


@insegna("corsano_paoletta")
def f():
    """Ottica: gli occhiali a gatto, con la catenella di perline per non perderli."""
    strada((3.2, 1.35))
    mon = liscio((.34, .025, .060), .08, 1., .05)
    def lente(s, d):
        p = curva([(.14, .110), (.50, .250), (1.02, .300), (1.40, .440), (1.27, .060), (1.00, -.240), (.52, -.270), (.19, -.120)])
        p = largo_(p, d)
        return p if s > 0 else [(-x, y) for x, y in p[::-1]]
    for s in (-1, 1):
        sagomato([lente(s, 0), lente(s, -.070)[::-1]], .056, mon, .020, .014)
        z = pannello(lente(s, -.060), pittura("panna", .08, lucido=.6), .010, .020, smusso=.001)
        for k in range(3):
            sagomato([poligono(4, .018)], .006, metallo("cromo", .1, .1, .05), .0755, .003, s * (1.285 - .052 * k), .345 - .016 * k)
    tubo([(-.160, .060, .050), (0, .130, .060), (.160, .060, .050)], .034, mon)
    pu = [(-1.36, .30), (-1.43, -.10), (-1.10, -.48), (-.50, -.57), (0, -.50), (.50, -.57), (1.10, -.48), (1.43, -.10), (1.36, .30)]
    cc = ("ocra", "petrolio", "panna")
    for k, (x, y, _) in enumerate(O.perle([curva(pu, False, 10)], .054)):
        sagomato([poligono(12, .019)], .028, plastica(cc[k % 3], .1, .9), .008, .010, x, y)
    piatta("Paol", LOBSTER, -.700, .060, z, .62, .220, pittura("bordeaux", .04))
    piatta("etta", LOBSTER, .700, .060, z, .56, .220, pittura("bordeaux", .04))
    piatta("occhiali", LOBSTER, -.700, -.110, z, None, .090, pittura("petrolio", .02))
    piatta("lenti", LOBSTER, .700, -.110, z, None, .090, pittura("petrolio", .02))


@insegna("corsano_focu_nosciu")
def f():
    """Pizzeria: il fuoco di casa, coi ceppi sotto e il nome nella fiamma."""
    strada((3.2, 1.15), alone=.14)
    for j, (c, q, n, h) in enumerate((("carminio", .0, 17, .62), ("arancio", .5, 16, .50), ("giallo", 0, 15, .36))):
        for k in range(n):
            x = (-1.16 + .03 * j) + (2.32 - .06 * j) * (k + q * .5) / (n - 1)
            hh = h * (1 - .34 * (x / 1.25) ** 2) * (1.0 if (k + j) % 2 else .78)
            sagomato([goccia(-.05, 0, hh, .210, 90 + 9 * (-1) ** k)], .012, pittura(c, .08, lucido=.4), .010 + .015 * j + .004 * (k % 3), .003, x, -.050)
    cor = vero("wood_table_worn", .5, tinge=(.26, .15, .08), forza=.9, luce=1.1)
    tag = vero("oak_veneer_01", .4, tinge=(.80, .58, .34), forza=.5, luce=1.3)
    for x, y, g in ((-.72, -.410, 4), (.72, -.410, -4)):
        pannello(rett(1.40, .170, .05), cor, .080, .060, x=x, y=y, gradi=g, smusso=.034)
        s = -1 if x < 0 else 1
        pannello(ovale(.050, .085, 26), tag, .084, .060, x=x + s * .690, y=y + .048 * (-1), smusso=.006)
    z = pannello(rett(2.04, .440, .05), pittura("nero", .16), .026, .090, y=-.040, filo=pittura("arancio", .05), dentro=.024, spesso=.010, smusso=.006)
    piatta("Focu Nosciu", BERK, 0, .030, z, 1.66, .220, pittura("giallo", .05), grasso=.002)
    piatta("forno a legna", BERK, 0, -.155, z, .84, .088, pittura("arancio", .02))


@insegna("corsano_romolo_e_sarti")
def f():
    """Abbigliamento: due pezze cucite insieme, con l'ago ancora infilato. Non erano gemelle."""
    strada((3.2, 1.4))
    z = pannello(rotta(1.56, .980, .006, .06, 2), stoffa("bordeaux"), .024, .010, x=-.640, smusso=.004)
    pannello(rotta(1.56, .980, .006, .06, 5), stoffa("sabbia"), .024, .0135, x=.640, smusso=.004)
    fi = plastica("ocra", .6, .1)
    for k in range(9):
        y = -.400 + .100 * k
        tubo([(-.170, y - .03, z + .002), (-.05, y, z + .016), (.110, y + .03, z + .004)], .010, fi)
    acc = metallo("cromo", .14, .1, .1)
    ag = coricato([(-.700, .003), (-.30, .016), (.50, .024), (.66, .030), (.72, .014)])
    sagomato([spostata(ag, .440, .540, -12), spostata(ovale(.050, .010, 16), .440 + .60 * math.cos(math.radians(-12)), .540 + .60 * math.sin(math.radians(-12)), -12)[::-1]], .020, acc, .050, .006)
    tubo([(1.03, .415, .066), (1.24, .520, .060), (1.42, .420, .050), (1.34, .10, .046), (1.43, -.30, .044), (1.30, -.560, .030)], .008, fi)
    O.cuciti(spostata(rett(1.20, .860, .01), -.780, 0), fi, z, .044, .0035)
    piatta("Romolo", CINZEL, -.790, .080, z + .001, 1.00, .200, pittura("panna", .03, lucido=0), peso=900)
    piatta("moda", CINZEL, -.790, -.180, z + .001, None, .110, pittura("ocra", .02, lucido=0), peso=800)
    piatta("e Sarti", CINZEL, .700, .080, z + .004, .96, .200, pittura("bordeaux", .03, lucido=0), peso=900)
    piatta("accessori", CINZEL, .700, -.180, z + .004, None, .110, pittura("bosco", .02, lucido=0), peso=800)


@insegna("corsano_o_effe")
def f():
    """Abbigliamento: l'abbottonatura del cappotto: un bottone è la O, e gli altri fanno il resto."""
    strada((3.2, 1.1))
    a = rett(2.88, .960, .03)
    z = pannello(a, stoffa("petrolio"), .034, .010, smusso=.012)
    O.cuciti(rett(2.78, .860, .02), plastica("ocra", .6, 0), z, .044, .0034)
    cor = liscio((.84, .74, .54), .12, .9, .05)
    for k, (x, t) in enumerate(((-1.040, "O"), (-.340, "&"))):
        zb = pannello(poligono(60, .300 if k == 0 else .210), cor if k == 0 else liscio((.24, .11, .045), .10, .9, .05), .034, z, x=x, y=.040, smusso=.012)
        q = .300 if k == 0 else .210
        sagomato(sposta(anello(q - .030, q - .030, .020, 50), x, .040), .008, cor if k == 0 else liscio((.24, .11, .045), .10, .9, .05), zb - .002, .003)
        if k == 0:
            for s in (-1, 1):
                for w in (-1, 1):
                    sagomato([poligono(16, .030)], .001, pittura("cacao", 0), zb, .0002, x + .065 * s, .040 + .065 * w)
                tubo([(x - .065, .040 + .065 * s, zb + .003), (x + .065, .040 - .065 * s, zb + .012)], .012, plastica("ocra", .6, 0))
        else:
            piatta(t, YESEVA, x, .045, zb, None, .220, pittura("crema", .03))
    piatta("Effe", YESEVA, .620, .090, z + .001, 1.20, .340, pittura("crema", .03, lucido=0))
    piatta("abiti · maglie · jeans", YESEVA, .620, -.230, z + .001, 1.30, .110, pittura("ocra", .02, lucido=0))


@insegna("corsano_quell_altra")
def f():
    """Parafarmacia: il blister, e manca sempre quella che ti serve: no, non quella, quell'altra."""
    strada((3.2, 1.4))
    z = pannello(rett(2.86, 1.16, .07), metallo("alluminio"), .014, .010, smusso=.003)
    cc = ("fucsia", "fucsia", "fucsia", "fucsia", "fucsia", "fucsia", "fucsia")
    for k in range(7):
        x = -1.170 + .390 * k
        b = spostata(rett(.300, .190, .09), x, .360)
        sagomato([largo_(b, .022), b[::-1]], .012, liscio((.70, .74, .76), .08, 1., 0), z, .004)
        if k == 4:
            sagomato([b], .0010, pittura("nero", 0, lucido=0), z, .0002)
            for g in range(7):
                sagomato([goccia(.02, 0, .090, .040, 51 * g)], .003, metallo("alluminio"), z + .002 + .0006 * g, .001, x, .360)
        else:
            s_ = spostata(rett(.260, .150, .072), x, .360)
            zz = pannello(s_, plastica(cc[k], .12, .9), .044, z, smusso=.022)
            ritaglia([[(x, .2), (x + .3, .2), (x + .3, .6), (x, .6)]], s_, plastica("panna", .12, .9), zz - .0006, .0014, -.024)
    zt = pannello(rett(2.66, .700, .03), pittura("panna", .08), .003, z, y=-.190, smusso=.0006)
    piatta("Quell'Altra", LILITA, 0, -.100, zt, 1.96, .290, pittura("fucsia", .04))
    piatta("cosmesi · benessere", LILITA, 0, -.390, zt, 1.24, .115, pittura("petrolio", .03))


costruisci_tutte()
