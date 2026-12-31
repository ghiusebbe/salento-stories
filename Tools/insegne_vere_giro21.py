"""Le insegne di Melpignano e Soleto (ventunesimo giro, dicembre 2026): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py e insegne_sagome.py. Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403


@insegna("melpignano_praza_cafe")
def f():
    """Bar: l'espadrilla da passeggio in piazza, con la suola di corda."""
    strada((3.2, 1.15))
    a = curva([(-1.40, -.260), (-1.42, .000), (-1.30, .260), (-1.04, .330), (-.70, .270), (-.20, .280), (.40, .200), (1.00, .060), (1.36, -.100), (1.42, -.240)], False, 8) + [(1.42, -.260)]
    a = largo_(a, 0)
    z = pannello(a, stoffa("carminio"), .050, .014, smusso=.024)
    ritaglia([[(-1.6, .5), (-1.12, .5), (-1.02, .10), (-1.14, -.30), (-1.6, -.30)]], a, stoffa("ocra"), z, .0010, -.006)
    cor = corda_()
    pannello(rett(2.90, .190, .08), cor, .066, .010, y=-.330, smusso=.024)
    for k in range(47):
        tubo([(-1.38 + .060 * k, -.415, .060), (-1.36 + .060 * k, -.330, .084), (-1.34 + .060 * k, -.245, .060)], .013, cor)
    piatta("Plaza Cafè", YESEVA, -.300, .035, z + .001, 1.40, .250, pittura("panna", .04, lucido=0))
    piatta("caffè · aperitivi", YESEVA, -.200, -.165, z + .001, .96, .088, pittura("ocra", .02, lucido=0))


@insegna("melpignano_centlal_bar")
def f():
    """Bar: la cornetta del vecchio telefono. Pronto, centrale?"""
    strada((3.2, 1.35))
    ner = plastica("nero", .14, .9)
    a = curva([(-1.42, -.220), (-1.34, .160), (-1.06, .400), (-.50, .480), (.50, .480), (1.06, .400), (1.34, .160), (1.42, -.220), (1.30, -.400), (.94, -.420), (.78, -.320), (.74, -.120), (.56, -.020), (-.56, -.020), (-.74, -.120), (-.78, -.320), (-.94, -.420), (-1.30, -.400)])
    z = pannello(a, ner, .076, .010, smusso=.040)
    for s in (-1, 1):
        for i in range(3):
            for j in range(4):
                sagomato([poligono(12, .014)], .0006, liscio((.004, .004, .004), .9, 0, 0), z, .0001, s * 1.100 + .060 * (j - 1.5), -.200 - .055 * i)
    piatta("Central Bar", LIMELIGHT, 0, .220, z + .001, 1.60, .220, pittura("panna", .04))
    tubo([(-1.30, -.40, .040)] + [(-1.24 + .036 * k, -.520 + .040 * math.sin(1.5 * k), .040 + .026 * math.cos(1.5 * k)) for k in range(56)] + [(.90, -.520, .040), (1.44, -.500, .030)], .012, ner)
    sul_muro("caffè · aperitivi", LIMELIGHT, 0, -.220, 1.10, .130, pittura("carminio", .04))


@insegna("melpignano_taverna_merpigos")
def f():
    """Ristorante: la damigiana coricata, col suo vestito di vimini."""
    strada((3.2, 1.35))
    vet = liscio((.055, .13, .060), .05, 1., .05)
    pannello(coricato([(.60, .400), (.86, .280), (.98, .120), (1.26, .100), (1.30, .130), (1.38, .130), (1.39, .100)]), vet, .070, .012, smusso=.024)
    scatola(.080, .150, .060, granuloso((.62, .42, .24), (.44, .27, .14), 34, .004, .95), 1.410, 0, .016, .014)
    vim = vero("rough_linen", .16, tinge=(.52, .34, .15), forza=.8, luce=1.2)
    a = coricato([(-1.42, .260), (-1.34, .420), (-1.00, .535), (-.30, .565), (.30, .530), (.66, .400), (.72, .330)])
    z = pannello(a, vim, .080, .010, smusso=.040)
    for k in range(9):
        y = -.480 + .120 * k
        ritaglia([riga([(-1.45 + .06 * t, y + .010 * (-1) ** t) for t in range(37)], .012)], a, liscio((.24, .14, .055), .8, 0, .1), z, .003, -.030)
    zt = pannello(rett(1.62, .700, .02), pittura("panna", .10, lucido=0), .004, z + .003, x=-.390, smusso=.001, filo=pittura("bosco", .04), dentro=.024, spesso=.010)
    piatta("Taverna", SANCREEK, -.390, .205, zt, .90, .150, pittura("bosco", .04))
    piatta("Merpigos", OLEO, -.390, -.010, zt, 1.34, .220, pittura("bordeaux", .06))
    piatta("cucina salentina", OLEO, -.390, -.235, zt, .76, .080, pittura("cacao", .02))


@insegna("melpignano_light_loumge_bar")
def f():
    """Bar: la lampada a lava degli anni Settanta, sdraiata pure lei."""
    strada((3.2, 1.2), sole=.55, cielo=.65, alone=.30)
    cro = metallo("cromo", .16, .1, .15)
    pannello([(-1.42, -.360), (-1.00, -.250), (-.90, -.300), (-.90, .300), (-1.00, .250), (-1.42, .360)], cro, .076, .010, smusso=.024)
    pannello([(1.10, -.170), (1.40, -.110), (1.40, .110), (1.10, .170)], cro, .076, .010, smusso=.022)
    a = largo_([(-.89, -.330), (1.10, -.170), (1.10, .170), (-.89, .330)], 0)
    LUCI.append(sagomato([a], .060, acceso((.10, .012, .30), .45), .014, .020))
    z = .0745
    lav = acceso((1., .26, .05), 1.3)
    gocc = [spostata(ovale(p, q, 30), x, y) for x, y, p, q in ((-.80, -.05, .10, .24), (-.60, .22, .09, .055), (-.44, -.235, .11, .05), (-.05, .205, .10, .045), (.34, -.190, .12, .040), (.62, .150, .07, .045), (.94, -.02, .10, .10), (.80, -.130, .035, .03))]
    for q in dentro(gocc, largo_(a, -.024)):
        LUCI.append(sagomato([q], .004, lav, z, .0015))
    piatta("Light Lounge", SHRIK, .080, .050, z + .0045, 1.36, .180, pittura("panna", 0))
    piatta("bar · caffè · aperitivi", SHRIK, .050, -.105, z + .0045, 1.00, .080, pittura("limone", 0))


@insegna("melpignano_ghirigoro_7_0")
def f():
    """Birreria: un ghirigoro solo, fatto di tubo di ferro senza mai staccare la mano."""
    strada((3.2, 1.55))
    p = [(-1.44, -.250), (-1.20, -.300)]
    p += [(-1.05 + .036 * t - .160 * math.sin(.62 * t), -.330 - .125 * math.cos(.62 * t) + .06) for t in range(4, 62)]
    p += [(1.30, -.300), (1.44, -.120), (1.36, .240), (1.10, .480), (.60, .560), (.10, .520), (-.40, .600), (-.90, .560), (-1.25, .380), (-1.34, .160)]
    tubo([(x, y, .030 + .007 * math.sin(k)) for k, (x, y) in enumerate(p)], .014, pittura("carminio", .10, lucido=.5))
    scritta("Ghirigoro", DAFOE, -.210, .180, .012, 1.96, .450, pittura("nero", .10), d=.024, smusso=.002, grasso=.0)
    scritta("7.0", BOWLBY, 1.030, .130, .012, .44, .200, pittura("carminio", .10), d=.030, smusso=.005)
    sul_muro("birre artigianali · panini", JOSEFINO, 0, -.600, 1.80, .130, pittura("cacao", .04), peso=700)


@insegna("melpignano_salvadore_santo")
def f():
    """Ferramenta: il lucchetto coricato, che nemmeno i santi lo aprono."""
    strada((3.2, 1.35))
    ott = metallo("ottone", .22, .15, .3)
    acc = metallo("cromo", .16, .1, .15)
    tubo([(x, y, .050) for x, y in raccorda([(.50, .330), (1.36, .330), (1.36, -.330), (.50, -.330)], .30, 12)], .062, acc)
    z = pannello(rett(2.16, 1.12, .12), ott, .090, .010, x=-.340, smusso=.030)
    for y in (-.470, .470):
        scatola(2.00, .012, .0010, liscio((.24, .14, .04), .7, 0, .2), -.340, y, z, 0)
    sagomato([fusa(spostata(poligono(28, .075), -1.180, .040), [(-1.215, .02), (-1.145, .02), (-1.125, -.150), (-1.235, -.150)], tondo=.004)], .001, pittura("nero", 0), z, .0002)
    piatta("SALVADORE", ALFA, -.190, .185, z, 1.50, .210, pittura("nero", .05))
    piatta("SANTO", ALFA, -.190, -.085, z, .92, .210, pittura("carminio", .05))
    piatta("ferramenta · casalinghi", ALFA, -.190, -.310, z, 1.36, .092, pittura("nero", .02))


@insegna("melpignano_el_dorato")
def f():
    """Caffè: il lingotto, coi punzoni della zecca. Ventiquattro carati, macinati fini."""
    strada((3.2, 1.2))
    oro_ = metallo("oro", .20, .10, .18)
    pannello([(-1.44, -.500), (1.44, -.500), (1.30, .460), (-1.30, .460)], oro_, .050, .010, smusso=.010)
    z = pannello(largo_([(-1.28, -.370), (1.28, -.370), (1.17, .360), (-1.17, .360)], 0), oro_, .036, .058, smusso=.030)
    scu = pittura("cacao", .02, lucido=.2)
    piatta("EL DORATO", CINZEL, 0, .115, z, 1.86, .250, scu, peso=900, grasso=.004)
    piatta("caffè in ghiaccio · latte di mandorla", JOSEFINO, 0, -.120, z, 1.66, .092, scu, peso=700)
    for x, t in ((-.720, "999,9"), (.720, "24 CT")):
        a = spostata(rett(.360, .110, .05), x, -.270)
        sagomato([a, largo_(a, -.008)[::-1]], .0008, scu, z, .0001)
        piatta(t, OSWALD, x, -.272, z, None, .066, scu, peso=600)
    figura_("coffee-cup", 0, -.265, z, .150, scu)


@insegna("melpignano_fior_di_mollica")
def f():
    """Panificio: le rosette in fila, che coi loro petali di crosta sono fiori davvero."""
    strada((3.2, 1.45))
    cr = [granuloso((.72, .42, .15), (.54, .27, .08), 8, .003, .7), granuloso((.80, .52, .22), (.64, .35, .11), 8, .003, .7)]
    for i, x in enumerate((-1.160, 0, 1.160)):
        y = .300 if i != 1 else .330
        for k in range(5):
            g = 90 + 72 * k
            sagomato([spostata(ovale(.160, .125, 40), .150, 0, 0)], .050 - .0036 * k, cr[k % 2], .012, .030 - .0036 * k, x, y, g)
        sagomato([poligono(30, .085)], .066, cr[1], .012, .026, x, y)
    leg = vero("oak_veneer_01", 1.1, tinge=(.72, .48, .24), forza=.5, luce=1.35)
    z = pannello(rett(2.84, .620, .03), leg, .034, .070, y=-.250, smusso=.008)
    piatta("Fior di Mollica", LECKERLI, 0, -.190, z, 2.06, .280, pittura("bordeaux", .08))
    piatta("pane · friselle · pizzi", LECKERLI, 0, -.435, z, 1.14, .100, pittura("cacao", .03))


@insegna("soleto_sinon")
def f():
    """Pasticceria: la fetta di spumone, a strati, col cuore di mandorle."""
    strada((3.2, 1.55))
    m = lambda k: [(1.42 * k * math.cos(math.radians(g)), -.560 + 1.14 * (k if k > .5 else k * 1.05) * math.sin(math.radians(g))) for g in range(0, 181, 3)]
    z = pannello(m(1), granuloso((.30, .15, .075), (.24, .11, .05), 8, .002, .6), .060, .010, smusso=.018)
    for i, (k, c1, c2) in enumerate(((.86, (.60, .72, .34), (.52, .64, .27)), (.70, (.88, .78, .56), (.84, .72, .48)))):
        ritaglia([m(k)], m(1), granuloso(c1, c2, 9, .001, .6), z + .0012 * i, .0012, .0)
    z += .0030
    r = random.Random(12)
    for k in range(38):
        g, q = math.radians(r.uniform(8, 172)), r.uniform(.745, .83)
        sagomato([ovale(.018, .012, 10)], .002, granuloso((.66, .42, .20), (.50, .28, .12), 30, 0, .8), z - .0008, .0006, 1.42 * q * math.cos(g), -.560 + 1.14 * q * math.sin(g), r.uniform(0, 180))
    piatta("Sinon", LOBSTER, 0, -.170, z, 1.16, .400, pittura("bordeaux", .04))
    piatta("gelati · spumoni", LOBSTER, 0, -.450, z, 1.10, .120, pittura("cacao", .02))


@insegna("soleto_cibarius")
def f():
    """Osteria: il mestolo grande della cucina, coricato e pieno."""
    strada((3.2, 1.35))
    ram = metallo("rame", .20, .12, .25)
    z = pannello(coricato([(-.30, .135), (.20, .150), (.80, .165), (1.22, .170), (1.34, .120), (1.40, .06)]), vero("smoked_walnut_veneer", 1., tinge=(.26, .13, .06), forza=.6, luce=1.2, lucido=.4), .060, .012, smusso=.024)
    sagomato(sposta(anello(.070, .080, .018, 24), 1.400, 0), .020, ram, .024, .006)
    scatola(.080, .330, .080, ram, -.310, 0, .010, .014)
    zc = pannello(ovale(.600, .580, 80), ram, .070, .010, x=-.880, smusso=.026)
    pannello(ovale(.500, .480, 80), liscio((.42, .10, .035), .10, .9, .05), .002, zc, x=-.880, smusso=.0005)
    r = random.Random(2)
    for k in range(13):
        g, q = r.uniform(0, 6.28), .42 * math.sqrt(r.random())
        sagomato([ovale(r.uniform(.030, .055), r.uniform(.028, .045), 16)], .010, pittura(("ocra", "oliva", "crema")[k % 3], .04, lucido=.4), zc + .002, .005, -.880 + q * math.cos(g), q * .95 * math.sin(g), r.uniform(0, 90))
    piatta("CIBARIUS", CINZEL, .460, .002, z, 1.26, .200, pittura("bordeaux", .05), peso=900, grasso=.002)
    sul_muro("cucina di casa", CINZEL, .480, -.320, 1.30, .135, pittura("bordeaux", .04), peso=800)


@insegna("soleto_il_rococo")
def f():
    """Bar: il piatto di porcellana buona, col bordo a onde, l'oro e le roselline."""
    strada((3.2, 1.45))
    por = liscio((.86, .84, .80), .08, 1., .03)
    f_ = lambda w, h, k: [((w + .040 * k * abs(math.sin(5 * t))) * math.cos(t), (h + .040 * k * abs(math.sin(5 * t))) * math.sin(t)) for t in (2 * math.pi * i / 260 for i in range(260))]
    a = f_(1.38, .600, 1.)
    z = pannello(a, por, .034, .012, smusso=.014)
    oro_ = metallo("oro", .18, .1, .15)
    sagomato([largo_(a, -.016), largo_(a, -.036)[::-1]], .0010, oro_, z, .0002)
    zi = pannello(ovale(1.06, .420, 90), pittura("menta", .0, lucido=.6), .0010, z, smusso=.0002)
    sagomato(anello(1.075, .435, .014, 90), .0012, oro_, zi, .0002)
    for x, y in ((-1.21, 0), (1.21, 0), (-.62, .440), (.62, .440), (-.62, -.440), (.62, -.440)):
        for g in (20, 160, 270):
            sagomato([goccia(0, 0, .115, .045, g)], .0008, pittura("bosco", 0), zi + .0014, .0001, x, y)
        for i, (q, c) in enumerate(((.062, "rosa"), (.042, "salmone"), (.020, "carminio"))):
            sagomato([poligono(18, q)], .0010, pittura(c, 0), zi + .0024 + .0011 * i, .0002, x + .004 * i, y)
    piatta("Il Rococò", BERK, 0, .060, zi, 1.46, .300, pittura("bordeaux", .02), grasso=.003)
    piatta("colazioni · aperitivi", BERK, 0, -.200, zi, 1.04, .100, pittura("bosco", 0))


@insegna("soleto_tozzetti")
def f():
    """Pizzeria: la pizza in teglia tagliata a tozzetti, uno per lettera."""
    strada((3.2, 1.3))
    pannello(rett(2.88, .980, .05), metallo("ferro", .5, .4, .6), .020, .010, smusso=.006)
    sagomato([rett(2.88, .980, .05), rett(2.80, .900, .03)[::-1]], .050, metallo("ferro", .45, .4, .6), .010, .010)
    r = random.Random(15)
    imp = granuloso((.74, .46, .17), (.58, .31, .09), 12, .003, .8)
    for k, c in enumerate("TOZZETTI"):
        x, y, g = -1.190 + .340 * k, .130 + r.uniform(-.012, .012), r.uniform(-4, 4)
        zp = pannello(rotta(.310, .420, .005, .05, k), imp, .034, .032, x=x, y=y, gradi=g, smusso=.012)
        b = spostata(rotta(.262, .370, .006, .05, k + 9), x, y, g)
        z = pannello(b, granuloso((.62, .085, .025), (.50, .05, .015), 16, .002, .5), .003, zp, smusso=.001)
        for j in range(3):
            ritaglia([spostata(ovale(r.uniform(.022, .030), r.uniform(.018, .026), 14), x + (-.105, .105, -.105)[j], y + (-.160, .160, .165)[j])], b, pittura("panna", .04, lucido=.4), z + .0002 * j, .0020, -.006)
        piatta(c, PAYTONE, x, y, z + .0030, None, .215, pittura("panna", .03), gradi=g)
    zt = pannello(rett(2.72, .230, .02), pittura("nero", .12), .012, .032, y=-.295, smusso=.003)
    piatta("pizze · rustici · panzerotti", PAYTONE, 0, -.290, zt, 1.86, .115, pittura("giallo", .03))


@insegna("soleto_amadi")
def f():
    """Parrucchiere: la mazzetta delle tinte, con le ciocche vere da scegliere."""
    strada((3.2, 1.5))
    z = pannello(rett(2.80, .760, .04), pittura("notte", .10, lucido=.5), .034, .030, y=.250, smusso=.008, filo=pittura("oro", .04), dentro=.028, spesso=.008)
    toni = ((.030, .020, .016), (.10, .045, .022), (.22, .095, .038), (.40, .17, .055), (.42, .070, .030), (.62, .34, .12), (.80, .56, .25), (.88, .74, .48), (.55, .10, .32), (.16, .36, .55))
    for k, c in enumerate(toni):
        x = -1.215 + .270 * k
        for j in range(3):
            q = curva([(-.075, .10), (-.095, -.14), (-.070 + .02 * j, -.36), (.015 * (-1) ** k, -.52 - .02 * j), (.075 - .02 * j, -.36), (.095, -.14), (.075, .10)])
            sagomato([[(px * (1 - .28 * j) + .010 * j, py + .02 * j) for px, py in q]], .012, liscio(tuple(min(1, v * (1 + .35 * j)) for v in c), .28, .8, .05), .008 + .008 * j, .006, x, -.130)
        scatola(.150, .050, .012, metallo("oro", .2, .1, .2), x, -.128, .058, .004)
    piatta("Amadì", PLAYBALL, 0, .320, z, 1.20, .340, pittura("panna", .03), grasso=.004)
    piatta("taglio · colore · piega", JOSEFINO, 0, .020, z, 1.34, .092, pittura("ocra", .02), peso=700)


@insegna("soleto_atelier_lucciola")
def f():
    """Abbigliamento: la macchina da cucire nera e oro della nonna, col nome sul braccio."""
    strada((3.2, 1.85))
    ner = liscio((.020, .019, .022), .10, 1., .05)
    oro_ = metallo("oro", .18, .1, .2)
    scatola(2.86, .150, .090, vero("smoked_walnut_veneer", 1., tinge=(.36, .18, .08), forza=.6, luce=1.2), 0, -.760, .010, .012)
    a = [(-1.24, -.200), (-1.24, .560), (-1.08, .640), (1.02, .640), (1.12, .540), (1.12, -.540), (1.24, -.680), (-1.24, -.680), (-1.24, -.590), (.46, -.560), (.56, -.440), (.56, -.040), (.42, .060), (-.94, .060), (-.98, -.200)]
    z = pannello(largo_(raccorda(a + a[:1], .05), 0), ner, .070, .014, smusso=.024)
    tubo([(-1.110, -.200, .050), (-1.110, -.520, .050)], .012, metallo("cromo", .15, .1, .1))
    scatola(.150, .024, .040, metallo("cromo", .15, .1, .1), -1.110, -.530, .030, .006)
    sagomato(sposta(anello(.270, .270, .050, 50), 1.200, .330), .040, metallo("cromo", .16, .1, .15), .040, .016)
    sagomato([poligono(24, .060)], .050, metallo("cromo", .16, .1, .15), .040, .014, 1.200, .330)
    tornito([(0, .130), (.050, .125), (.040, .100), (.040, 0), (.055, -.025), (0, -.03)], pittura("carminio", .04), .640, .680, .050)
    tubo([(.640, .760, .070), (.20, .700, .080), (-.70, .690, .080), (-1.10, .600, .080), (-1.110, -.200, .070)], .004, pittura("carminio", 0))
    f1 = [(-1.16, .150), (-1.16, .560), (1.00, .560), (1.00, .150)]
    b = largo_(f1, 0)
    sagomato([b, largo_(b, -.010)[::-1]], .0008, oro_, z, .0001)
    piatta("Atelier Lucciola", PARISIENNE, -.080, .365, z, 1.84, .250, oro_, grasso=.005)
    sul_muro("abiti · maglie", JOSEFINO, -.240, -.160, 1.10, .125, pittura("bordeaux", .04), peso=700)
    sul_muro("jeans", JOSEFINO, -.240, -.370, .42, .125, pittura("bordeaux", .04), peso=700)


@insegna("soleto_orsetti")
def f():
    """Caffetteria: l'orso che fa da cartello, con le orecchie, il muso e la crema di cornetto sul naso."""
    strada((3.2, 1.6))
    mar, chi = pittura("marrone", .16), pittura("sabbia", .10)
    for s in (-1, 1):
        zo = pannello(ovale(.250, .250, 44), mar, .030, .010, x=s * 1.040, y=.440, smusso=.012)
        pannello(ovale(.140, .140, 36), pittura("salmone", .08), .004, zo, x=s * 1.040, y=.450, smusso=.001)
    z = pannello(ovale(1.40, .600, 100, .72), mar, .044, .026, y=-.080, smusso=.018)
    for s in (-1, 1):
        sagomato([ovale(.046, .054, 24)], .010, plastica("nero", .06, 1.), z, .004, s * .300, .340)
        sagomato([poligono(10, .014)], .001, plastica("bianco"), z + .0102, .0002, s * .300 + .014, .360)
    sagomato([curva([(-.080, .290), (0, .305), (.080, .290), (.040, .225), (0, .205), (-.040, .225)])], .014, plastica("nero", .10, 1.), z, .006)
    zm = pannello(ovale(1.18, .300, 80, .72), chi, .012, z, y=-.180, smusso=.005)
    piatta("Orsetti", CHANGO, 0, -.120, zm, 1.60, .260, pittura("cacao", .06))
    piatta("caffè · cornetti · pasticciotti", FREDOKA, 0, -.350, zm, 1.42, .094, pittura("bordeaux", .02))


@insegna("soleto_da_betta")
def f():
    """Macelleria: il prosciutto intero, con l'osso che spunta."""
    strada((3.2, 1.4))
    oss = plastica("crema", .4, .3)
    pannello(fusa(spostata(rett(.60, .110, .04), 1.120, .100, 8), spostata(poligono(24, .085), 1.380, .190), spostata(poligono(24, .085), 1.400, .075), tondo=.02), oss, .044, .012, smusso=.016)
    a = curva([(-1.40, .000), (-1.30, .360), (-.90, .560), (-.30, .560), (.30, .400), (.70, .260), (.98, .220), (1.04, .080), (.96, -.050), (.60, -.120), (.20, -.330), (-.40, -.560), (-1.00, -.500), (-1.32, -.280)])
    pannello(a, pittura("terracotta", .16, lucido=.4), .066, .010, smusso=.030)
    b = curva([(-1.30, .000), (-1.20, .300), (-.86, .470), (-.30, .470), (.20, .320), (.36, .080), (.12, -.260), (-.44, -.460), (-.96, -.410), (-1.22, -.220)])
    z = pannello(b, pittura("panna", .08), .004, .0745, smusso=.001)
    c = largo_(b, -.045)
    z = pannello(c, pittura("carminio", .08, lucido=.3), .003, z, smusso=.0008)
    for k, (x, y, g) in enumerate(((-1.04, .20, 40), (-.10, .37, -12), (-.86, -.32, -18), (.06, -.14, 50))):
        sagomato([goccia(-.09, 0, .20, .024, g)], .0008, pittura("rosa", .02), z, .0001, x, y)
    piatta("Da Betta", LOBSTER, -.480, .080, z + .001, 1.24, .330, pittura("panna", .05))
    piatta("carni fresche", LOBSTER, -.480, -.200, z + .001, .86, .125, pittura("cipria", .02))


@insegna("soleto_la_putea_dei_sapori")
def f():
    """Alimentari: i vasetti sott'olio in fila sulla mensola, con le etichette scritte a mano."""
    strada((3.2, 1.7))
    leg = vero("wood_table_worn", 1.0, tinge=(.52, .32, .16), forza=.7, luce=1.3)
    z = pannello(rett(2.88, .520, .01), leg, .050, .010, y=-.480, smusso=.008)
    scatola(2.92, .060, .120, leg, 0, -.200, .010, .008)
    r = random.Random(30)
    dati = (("carciofi", (.42, .44, .16), (.32, .34, .10)), ("pampasciuni", (.62, .30, .26), (.46, .16, .16)), ("olive", (.16, .19, .07), (.09, .07, .06)), ("pomodori", (.62, .10, .03), (.42, .05, .02)), ("capperi", (.24, .32, .12), (.16, .24, .08)))
    for k, (t, c1, c2) in enumerate(dati):
        x = -1.130 + .565 * k
        zv = pannello(rett(.460, .620, .07), liscio(tuple(v * .8 + .06 for v in c1), .05, 1., 0), .050, .020, x=x, y=.150, smusso=.020)
        b = spostata(rett(.400, .540, .05), x, .150)
        for j in range(20):
            sagomato([ovale(r.uniform(.036, .058), r.uniform(.032, .05), 14)], .002, liscio((c1, c2)[j % 2], .15, .8, 0), zv + .0011 * j - .001, .0004, x + r.uniform(-.15, .15), .150 + r.uniform(-.21, .21))
        pannello(rett(.420, .110, .02), pittura(("carminio", "ocra", "bosco")[k % 3], .10), .066, .014, x=x, y=.515, smusso=.012)
        ze = pannello(rett(.380, .170, .01), pittura("panna", .05, lucido=0), .002, zv + .0240, x=x, y=.130, gradi=r.uniform(-3, 3), smusso=.0005)
        piatta(t, CAVEAT, x, .130, ze, .310, .090, pittura("blu", 0, lucido=0))
    piatta("La Putea dei Sapori", OLEO, 0, -.415, z, 2.30, .230, pittura("crema", .08))
    piatta("prodotti tipici", OLEO, 0, -.640, z, .84, .100, pittura("ocra", .03))


@insegna("soleto_gighi")
def f():
    """Bar: la bustina dello zucchero, strappata da una parte."""
    strada((3.2, 1.4))
    r = random.Random(9)
    st = [(1.16 + r.uniform(-.035, .035), -.500 + 1.0 * k / 16) for k in range(17)]
    a = [(-1.42, -.500)] + st + [(-1.42, .500)]
    z = pannello(a, pittura("panna", .06, lucido=.2), .040, .010, smusso=.014)
    for x in [-1.40 + .024 * k for k in range(6)]:
        scatola(.005, .960, .0008, pittura("tortora", 0), x, 0, z, 0)
    ritaglia([spostata(rett(3, .150), 0, .400), spostata(rett(3, .150), 0, -.400)], a, pittura("azzurro", .05), z + .0009, .0006, -.004)
    piatta("Gighi", SHRIK, -.110, .060, z + .001, 1.36, .360, pittura("carminio", .05))
    piatta("caffè leccese · rustici", SHRIK, -.110, -.230, z + .001, 1.20, .100, pittura("blu", .02))
    piatta("ZUCCHERO: 1 · 2 · 3 · BASTA", OSWALD, -.110, .394, z + .0018, 1.30, .078, pittura("panna", .02), peso=600)
    zu = liscio((.90, .90, .88), .25, .5, 0)
    for k in range(80):
        q = r.uniform(.008, .017)
        scatola(q, q, q, zu, 1.20 + abs(r.gauss(0, .10)), -.40 - .02 * r.random() + r.gauss(-.05, .045), .006 + .002 * (k % 5), .002, r.uniform(0, 90))


@insegna("soleto_maniglia")
def f():
    """Barbiere: la maniglia di ottone della porta. Si abbassa e si entra."""
    strada((3.2, 1.35))
    ott = metallo("ottone", .18, .14, .22)
    pannello(rett(.560, 1.14, .10), ott, .030, .010, x=-1.120, smusso=.012)
    for y in (-.480, .480):
        O.bullone(-1.120, y, .040, .030, metallo("ottone", .3, .2, .4))
    sagomato([fusa(spostata(poligono(28, .055), -1.120, -.250), [(-1.145, -.26), (-1.095, -.26), (-1.080, -.390), (-1.160, -.390)], tondo=.004)], .001, pittura("nero", 0), .0406, .0002)
    a = curva([(-1.32, .130), (-1.24, .330), (-1.06, .370), (-.80, .300), (-.20, .310), (.60, .300), (1.10, .270), (1.38, .180), (1.42, .020), (1.32, -.060), (1.16, .010), (.70, -.030), (-.10, -.040), (-.80, -.030), (-1.06, -.080), (-1.26, -.040)])
    z = pannello(a, ott, .070, .060, smusso=.034)
    piatta("Maniglia", YESEVA, .130, .135, z, 1.60, .240, pittura("notte", .04))
    sul_muro("barba · capelli", YESEVA, .280, -.280, 1.40, .150, pittura("notte", .04))


@insegna("soleto_pietro_regalato")
def f():
    """Market: una pietra col fiocco. Pietro, regalato."""
    strada((3.2, 1.6))
    pie = vero("sandstone_cracks", 1.4, tinge=(.62, .58, .52), forza=.75, luce=1.2)
    a = curva([(-1.38, -.260), (-1.40, .060), (-1.16, .320), (-.60, .420), (.10, .440), (.80, .400), (1.24, .220), (1.41, -.080), (1.30, -.440), (.90, -.600), (0, -.640), (-.90, -.590)])
    z = pannello(a, pie, .080, .010, smusso=.044)
    ras = plastica("carminio", .20, .7)
    ritaglia([spostata(rett(.150, 1.6), .860, 0, 4)], a, ras, z - .002, .010, -.004)
    for s in (-1, 1):
        x0 = .840
        ala = curva([(x0 + s * .03, .44), (x0 + s * .20, .66), (x0 + s * .46, .68), (x0 + s * .48, .50), (x0 + s * .24, .42)])
        buc = curva([(x0 + s * .12, .48), (x0 + s * .23, .59), (x0 + s * .39, .61), (x0 + s * .40, .53), (x0 + s * .24, .48)])
        sagomato([ala, buc[::-1]], .040, ras, .060, .014)
        pannello([(x0 + s * .02, .42), (x0 + s * .10, .42), (x0 + s * .30, .16), (x0 + s * .21, .19), (x0 + s * .16, .10)], ras, .010, z + .010, smusso=.004)
    pannello(rett(.150, .130, .04), ras, .060, .066, x=.840, y=.440, smusso=.022)
    piatta("Pietro", LOBSTER, -.310, .150, z, 1.02, .290, pittura("notte", .10))
    piatta("Regalato", LOBSTER, -.310, -.180, z, 1.30, .280, pittura("carminio", .08))
    piatta("alimentari · casa", LOBSTER, -.310, -.455, z, .96, .110, pittura("notte", .04))


@insegna("soleto_roast_mitt")
def f():
    """Ristorante: il barbecue tondo della domenica, col coperchio alzato e la brace accesa."""
    strada((3.2, 1.95), alone=.12)
    ner = liscio((.022, .020, .020), .16, .9, .1)
    fe = metallo("alluminio")
    for s in (-1, 1):
        tubo([(s * .62, -.420, .030), (s * .90, -.900, .030)], .024, fe)
    sagomato(sposta(anello(.090, .090, .034, 26), .900, -.840), .040, ner, .020, .010)
    cop = [(1.36 * math.cos(math.radians(g)), .330 + .560 * math.sin(math.radians(g))) for g in range(0, 181, 4)]
    zc = pannello(cop, ner, .076, .010, smusso=.030)
    pannello(rett(.420, .070, .034), vero("oak_veneer_01", .5, tinge=(.66, .42, .20), luce=1.2), .050, .030, y=.905, smusso=.016)
    LUCI.append(sagomato([rett(2.56, .090, .01)], .004, acceso((1., .16, .02), 1.5), .020, .001, 0, .250))
    for k in range(34):
        scatola(.012, .100, .012, fe, -1.24 + .0752 * k, .245, .026, .003)
    con = [(1.38 * math.cos(math.radians(g)), .180 + .700 * math.sin(math.radians(g))) for g in range(180, 361, 4)]
    z = pannello(con, ner, .080, .010, smusso=.030)
    scatola(2.84, .050, .094, fe, 0, .170, .008, .012)
    piatta("ROAST MITT", BOWLBY, 0, .560, zc, 1.60, .220, pittura("arancio", .06))
    piatta("bombette", BOWLBY, 0, -.040, z, 1.10, .160, pittura("panna", .05))
    piatta("carne alla brace", BOWLBY, 0, -.270, z, 1.16, .110, pittura("arancio", .03))


@insegna("soleto_shh")
def f():
    """Giocattoli: il tamburo di latta. Il nome è la preghiera dei genitori."""
    strada((3.2, 1.7))
    leg = vero("oak_veneer_01", .7, tinge=(.86, .66, .40), forza=.5, luce=1.4)
    for s in (-1, 1):
        tubo([(s * .20, .700, .100), (s * 1.24, .480, .100)], .024, leg, morbido=False)
        sagomato([ovale(.090, .070, 26)], .070, leg, .068, .028, s * .150, .710, -12 * s)
    a = [(-1.26, -.560), (1.26, -.560), (1.26, .360), (-1.26, .360)]
    z = pannello(a, pittura("carminio", .14, lucido=.6), .066, .010, smusso=.010)
    n = 9
    pt = [(-1.24 + 2.48 * k / n, .330 if k % 2 else -.530) for k in range(n + 1)]
    for (x0, y0), (x1, y1) in zip(pt, pt[1:]):
        tubo([(x0, y0, z + .005), (x1, y1, z + .005)], .010, plastica("panna"), morbido=False)
    blu_ = pittura("blu", .12, lucido=.6)
    for y in (.400, -.590):
        pannello(rett(2.72, .150, .04), blu_, .096, .008, y=y, smusso=.018)
    zt = pannello(ovale(.900, .350, 80), pittura("giallo", .08, lucido=.5), .018, z + .008, y=-.095, smusso=.004)
    piatta("Shh!", BANGERS, 0, -.045, zt, 1.00, .370, pittura("blu", .04))
    piatta("giochi · giocattoli", BANGERS, 0, -.305, zt, .84, .080, pittura("carminio", .02))


@insegna("soleto_subtotal_coffee")
def f():
    """Bar: la calcolatrice da banco. Il totale lo sa solo la cassiera."""
    strada((3.2, 1.45))
    z = pannello(rett(2.84, 1.24, .08), plastica("sabbia", .4, .3), .056, .010, smusso=.018)
    zd = pannello(rett(1.72, .420, .02), liscio((.30, .36, .26), .12, .8, .05), .003, z, x=-.460, y=.310, smusso=.001)
    ner = pittura("nero", 0, lucido=0)
    piatta("SUBTOTAL", AUDIO, -.460, .335, zd, 1.50, .200, ner)
    piatta("COFFEE = 0,80", PIXEL, -.460, .160, zd, .90, .056, ner)
    pannello(rett(.720, .250, .02), liscio((.050, .020, .030), .08, 1., 0), .002, z, x=.920, y=.380, smusso=.0005)
    tasti = ("7", "8", "9", "4", "5", "6", "1", "2", "3")
    for k in range(9):
        x, y = -1.180 + .235 * (k % 3), -.040 - .180 * (k // 3)
        zk = pannello(rett(.195, .140, .03), plastica("bianco", .3, .5), .016, z, x=x, y=y, smusso=.006)
        piatta(tasti[k], OSWALD, x, y, zk, None, .080, ner, peso=600)
    for k, (t, c) in enumerate((("caffè in ghiaccio", "carminio"), ("panini", "petrolio"), ("resto mancia", "ocra"))):
        zk = pannello(rett(1.72, .140, .03), plastica(c, .3, .5), .016, z, x=.420, y=-.040 - .180 * k, smusso=.006)
        piatta(t, OSWALD, .420, -.040 - .180 * k, zk, None, .092, pittura("panna", 0), peso=600)
    piatta("scontrino?", OSWALD, .920, .380, z + .003, None, .080, pittura("rosso", 0), peso=600)


@insegna("soleto_la_cicceria")
def f():
    """Macelleria: il panino visto di fianco, tre metri di carne in mezzo."""
    strada((3.2, 1.35))
    pan_ = granuloso((.72, .40, .13), (.58, .28, .07), 6, .002, .5)
    su = [(-1.30, .130), (1.30, .130)] + [(1.32 * math.cos(math.radians(g)), .180 + .400 * math.sin(math.radians(g))) for g in range(0, 181, 5)]
    z = pannello(largo_(su, 0), pan_, .070, .010, smusso=.036)
    r = random.Random(44)
    for k in range(26):
        g, q = math.radians(r.uniform(20, 160)), r.uniform(.55, .85)
        sagomato([goccia(-.022, 0, .046, .022, r.uniform(0, 180))], .006, pittura("crema", .02), z - .002, .002, 1.25 * q * math.cos(g), .200 + .380 * q * math.sin(g))
    ins = [(-1.40 + 2.80 * k / 90, .150 + .020 * math.sin(.9 * k)) for k in range(91)] + [(1.40 - 2.80 * k / 90, .060 + .034 * math.sin(.75 * k)) for k in range(91)]
    pannello(ins[::-1], pittura("verde", .06), .080, .012, smusso=.004)
    zc = pannello(rett(2.84, .400, .16), granuloso((.26, .10, .045), (.18, .06, .025), 14, .004, .7), .096, .008, y=-.120, smusso=.036)
    pannello(largo_(raccorda([(0, -.520), (1.18, -.520), (1.28, -.280), (-1.28, -.280), (-1.18, -.520), (0, -.520)], .09), 0), pan_, .070, .010, smusso=.014)
    piatta("La Cicceria", LILITA, 0, -.110, zc, 1.80, .270, pittura("panna", .05))
    piatta("carni fresche", LILITA, 0, .330, z, .90, .125, pittura("bordeaux", .03))


@insegna("soleto_arte_informe")
def f():
    """Fiori: lo schizzo di colore sul muro, che a guardarlo bene ha i petali."""
    strada((3.2, 1.55))
    r = random.Random(52)
    pz = [ovale(1.02, .400, 80)]
    for k in range(17):
        g = 2 * math.pi * k / 17 + r.uniform(-.08, .08)
        d, q = r.uniform(1.10, 1.32), r.uniform(.045, .105)
        x, y = d * math.cos(g), d * .455 * math.sin(g)
        pz += [spostata(ovale(q, q, 22), x, y), [(x * .6 - .06 * math.sin(g), y * .6 + .06 * math.cos(g)), (x * .6 + .06 * math.sin(g), y * .6 - .06 * math.cos(g)), (x + .022 * math.sin(g), y - .022 * math.cos(g)), (x - .022 * math.sin(g), y + .022 * math.cos(g))][::-1]]
    z = pannello(fusa(*pz, tondo=.022), plastica("fucsia", .10, 1.), .030, .010, smusso=.014)
    for x, y, q, c in ((-1.32, .50, .050, "fucsia"), (1.30, -.52, .044, "fucsia"), (1.38, .44, .032, "giallo"), (-1.36, -.50, .036, "giallo"), (.40, .60, .034, "acqua")):
        sagomato([poligono(22, q)], .020, plastica(c, .10, 1.), .008, .009, x, y)
    for x, y, c, d in ((-.880, .080, "giallo", "arancio"), (.900, -.080, "acqua", "giallo")):
        for i in range(6):
            sagomato([goccia(0, 0, .165, .100, 60 * i + 10)], .006, plastica(c, .12, .9), z + .0050 * (i % 2), .002, x, y)
        sagomato([poligono(18, .042)], .010, plastica(d, .12, .9), z + .010, .004, x, y)
    piatta("Arte", KNEWAVE, -.060, .200, z + .001, .86, .250, pittura("panna", .02))
    piatta("Informe", KNEWAVE, 0, -.040, z + .001, 1.16, .240, pittura("panna", .02))
    piatta("fiori · piante", KNEWAVE, 0, -.255, z + .001, .80, .105, pittura("giallo", .02))


costruisci_tutte()
