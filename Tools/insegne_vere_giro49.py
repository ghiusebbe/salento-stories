"""Le insegne di Casarano, prima parte (quarantanovesimo giro, gennaio 2027): una funzione per insegna.

    python3 Tools/insegne_prove.py disegna <cartella> [--prova] <id...>

Attrezzi in insegne_officina.py, insegne_sagome.py e insegne_rapide.py (pezzi in una riga sola). Metodo e gusto: .claude/skills/salento-grafiche/insegne-vere.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from insegne_officina import *  # noqa: E402,F403
from insegne_sagome import *  # noqa: E402,F403
from insegne_rapide import *  # noqa: E402,F403


@insegna("casarano_le_locante_di_toto")
def f():
    """Ristorante: Totò l'oste è una brocca di terracotta col cappello storto e il tovagliolo al collo."""
    strada((3.2, 1.9))
    x = -.90
    striscia([(x + .36, .30), (x + .66, .22), (x + .60, -.24), (x + .38, -.34)], .10, "terracotta", .07, .03)
    z = molle([(x - .24, .46), (x + .24, .46), (x + .28, .20), (x + .46, -.22), (x + .34, -.62), (x - .34, -.62), (x - .46, -.22), (x - .28, .20)], pittura("terracotta", .10), .13, .03)
    asse(x, .47, .62, .10, "terracotta", .14, .03, .04)
    duro([(x - .30, -.16), (x + .30, -.16), (x + .22, -.52), (x, -.60), (x - .22, -.52)], "bianco", .016, z - .002, .03)
    viso(x, .20, .10, .055, z)
    for s in (-1, 1):
        molle([(x, .05), (x + s * .12, .09), (x + s * .24, .03), (x + s * .12, .02)], "nero", .02, z + .002)
    uovo(x + .04, .56, .40, .06, "nero", .12, .05, 6)
    duro([(x - .20, .56), (x + .26, .60), (x + .20, .86), (x - .18, .84)], "nero", .11, .04, .05)
    scritta("bordeaux", "ocra", LOBSTER, ("La Locanda", "di Totò"), "cucina salentina", legno=True)


@insegna("casarano_corte_iv")
def f():
    """Trattoria: re Quarto di Corte, seduto a tavola col quarto di vino in mano."""
    strada((3.2, 1.9))
    x = -.90
    z = molle([(x - .34, .36), (x, .42), (x + .34, .36), (x + .32, .00), (x, -.20), (x - .32, .00)], "salmone", .12, .04)
    viso(x, .22, .12, .055, z, umore=0)
    molle([(x - .36, .16), (x - .20, .06), (x, .10), (x + .20, .06), (x + .36, .16), (x + .30, -.28), (x, -.48), (x - .30, -.28)], "crema", .06, z - .03)
    segno([(x - .09, -.02), (x, -.06), (x + .09, -.02)], .03, pittura("carminio", 0), z + .036)
    duro([(x - .36, .36), (x + .36, .36), (x + .44, .78), (x + .20, .56), (x, .84), (x - .20, .56), (x - .44, .78)], metallo("oro", .1, .1, .08), .13, .04, .015)
    for u, c in ((-.2, "carminio"), (0, "azzurro"), (.2, "carminio")):
        disco(x + u, .45, .045, c, .03, .165)
    asse(x, -.66, 1.20, .30, "bianco", .12, .03, .02)
    for k in range(6):
        asse(x - .50 + .2 * k, -.66, .10, .29, "carminio", .006, .149, .004)
    duro([(x + .34, -.50), (x + .58, -.50), (x + .52, -.22), (x + .54, -.06), (x + .38, -.06), (x + .40, -.22)], liscio((.50, .06, .10), .04, 1., .1), .10, .09, .03)
    scritta("viola", "giallo", CINZEL, "Corte IV", "cucina salentina", fm=CINZEL)


@insegna("casarano_valente_ristorante_del_salen")
def f():
    """Ristorante: il pezzetto di cavallo più valente del paese, che solleva due fiaschi come pesi."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        striscia([(x + s * .30, -.10), (x + s * .56, .02), (x + s * .50, .36)], .13, "salmone", .09, .04)
        molle([(x + s * .50 - .13, .66), (x + s * .50 + .13, .66), (x + s * .50 + .15, .46), (x + s * .50, .34), (x + s * .50 - .15, .46)], liscio((.08, .24, .12), .05, 1., 0), .10, .05)
        asse(x + s * .50, .74, .08, .18, liscio((.08, .24, .12), .05, 1., 0), .08, .05, .02)
        asse(x + s * .50, .48, .26, .11, "sabbia", .108, .05, .03)
        asse(x + s * .17, -.70, .17, .28, "blu", .09, .03, .04)
    z = molle([(x - .32, .18), (x, .26), (x + .32, .18), (x + .36, -.20), (x + .28, -.58), (x - .28, -.58), (x - .36, -.20)], "bianco", .13, .035)
    for k in range(5):
        asse(x, .08 - .13 * k, .58, .05, "azzurro", .006, z - .002, .01)
    zt = molle([(x - .20, .56), (x, .62), (x + .20, .56), (x + .20, .30), (x, .18), (x - .20, .30)], "salmone", .13, .06)
    viso(x, .44, .08, .042, zt)
    molle([(x - .17, .32), (x, .37), (x + .17, .32), (x + .08, .29), (x, .32), (x - .08, .29)], "nero", .02, zt)
    scritta("rosso", "crema", ALFA, ("Valente", "del Salentu"), "cucina salentina", cn="crema")


@insegna("casarano_malaho")
def f():
    """Ristorante: la maschera tiki che ride davanti a una friseddha col fuoco in testa."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("medio")
    for u, h, g in ((-.30, .30, 18), (-.10, .42, 6), (.10, .40, -8), (.30, .30, -20)):
        pezzo(goccia(0, 0, h, .22, 90), "arancio", .05, .02, x=x + u, y=.50, gradi=g)
        pezzo(goccia(0, 0, h * .6, .12, 90), "giallo", .02, .07, x=x + u, y=.47, gradi=g)
    z = duro([(x - .40, .52), (x + .40, .52), (x + .46, .10), (x + .36, -.62), (x + .18, -.80), (x - .18, -.80), (x - .36, -.62), (x - .46, .10)], le, .12, .04, .07)
    asse(x, .42, .82, .13, "verde", .03, z - .004, .03)
    for k in range(6):
        pezzo([(-.05, -.05), (.05, -.05), (0, .05)], "giallo", .010, z + .026, x=x - .30 + .12 * k, y=.42)
    for s in (-1, 1):
        uovo(x + s * .18, .20, .13, .10, "bianco", .03, z, s * 14)
        disco(x + s * .17, .19, .05, "nero", .010, z + .03)
        asse(x + s * .19, .33, .28, .06, "carminio", .04, z, .02, s * 14)
        for k in range(3):
            asse(x + s * .36, -.06 - .10 * k, .10, .04, "giallo", .010, z, .01, s * -12)
    duro([(x - .06, .16), (x + .06, .16), (x + .12, -.10), (x - .12, -.10)], "ocra", .06, z, .03)
    duro([(x - .30, -.24), (x + .30, -.24), (x + .22, -.56), (x - .22, -.56)], "nero", .008, z, .05)
    for k in range(5):
        for v in (-.29, -.51):
            asse(x - .19 + .095 * k if v > -.4 else x - .15 + .075 * k, v, .07, .09, "crema", .024, z + .006, .012)
    scritta("petrolio", "giallo", KNEWAVE, "Malaho", "cucina salentina", cn="giallo", cm="crema")


@insegna("casarano_da_nonno_pino")
def f():
    """Pizzeria: nonno Pino è proprio un pino: la chioma è una pizza verde, la barba è di muschio."""
    strada((3.2, 1.9))
    x = -.90
    z = duro([(x - .20, .10), (x + .20, .10), (x + .24, -.50), (x + .42, -.84), (x - .42, -.84), (x - .24, -.50)], legno("medio"), .12, .04, .03)
    for k, (u, v, a, b) in enumerate(((-.34, .28, .28, .17), (.34, .28, .28, .17), (-.20, .46, .30, .20), (.20, .46, .30, .20), (0, .62, .32, .20), (0, .36, .36, .20))):
        zz = uovo(x + u, v, a, b, "verde" if k % 2 else "bosco", .11, .03 + .004 * k)
    for u, v in ((-.34, .30), (.30, .32), (-.14, .56), (.16, .60), (0, .38)):
        disco(x + u, v, .060, "carminio", .03, .150)
        disco(x + u + .09, v - .05, .030, "crema", .03, .148)
    viso(x, -.10, .09, .050, z, umore=0)
    for s in (-1, 1):
        anello(x + s * .09, -.10, .082, .016, metallo("oro", .1, .1, .08), .014, z)
        striscia([(x + s * .02, -.20), (x + s * .12, -.19), (x + s * .20, -.25)], .05, "bianco", .03, z)
    molle([(x - .17, -.26), (x, -.22), (x + .17, -.26), (x + .14, -.48), (x, -.62), (x - .14, -.48)], "salvia", .05, z - .002)
    scritta("bosco", "ocra", BERK, ("Da Nonno", "Pino"), "pizze · rustici · panzerotti", legno=True)


@insegna("casarano_su_castetthru")
def f():
    """Trattoria: lu casteddhru di tufo con la torre di mezzo che è una pentola e il coperchio che salta."""
    strada((3.2, 1.9))
    x = -.90
    tu = granuloso((.92, .80, .56), (.78, .64, .40), 14, .006, .9)
    for s in (-1, 1):
        asse(x + s * .44, -.34, .30, 1.00, tu, .12, .03, .01)
        for k in (-1, 0, 1):
            asse(x + s * .44 + k * .12, .20, .08, .12, tu, .12, .0305, .01)
        asse(x + s * .44, -.10, .08, .20, "cacao", .006, .176, .03)
        filo([(x + s * .44, .26), (x + s * .44, .58)], .010, "cacao", .08, True)
        pezzo([(0, .0), (s * .24, -.07), (0, -.14)], "carminio", .02, .07, x=x + s * .44, y=.58)
    z = asse(x, -.50, .64, .68, tu, .10, .02, .01)
    duro([(x - .15, -.84), (x + .15, -.84), (x + .15, -.52), (x + .08, -.40), (x - .08, -.40), (x - .15, -.52)], "cacao", .006, z, .03)
    zp = asse(x, .02, .52, .42, "blu", .15, .03, .05)
    asse(x, .24, .58, .07, "blu", .17, .03, .03)
    viso(x, .08, .10, .050, zp, "crema")
    molle([(x - .28, .38), (x + .26, .50), (x + .18, .62), (x - .02, .66), (x - .22, .54)], "blu", .10, .05)
    disco(x - .04, .72, .05, "giallo", .07, .05)
    for u in (-.16, .02, .18):
        disco(x + u, .32, .055, "bianco", .04, .03)
    scritta("bordeaux", "ocra", SANCREEK, ("Lu", "Casteddhru"), "cucina salentina", legno=True)


@insegna("casarano_outside")
def f():
    """Caffè: la porta di casa aperta sul prato: il cornetto sta già uscendo a prendere aria."""
    strada((3.2, 1.9))
    x = -.95
    asse(x - .10, 0, .96, 1.72, legno("scuro"), .08, .012, .02)
    z = asse(x - .10, -.02, .78, 1.56, "celeste", .012, .088, .01)
    disco(x + .06, .48, .13, "giallo", .012, z)
    for u, v, q in ((-.34, .46, .08), (-.26, .50, .10), (-.16, .46, .08)):
        disco(x + u, v, q, "bianco", .012, z)
    molle([(x - .48, -.30), (x - .20, -.18), (x + .10, -.28), (x + .28, -.22), (x + .28, -.78), (x - .48, -.78)], "verde", .012, z, .003)
    duro([(x - .58, .80), (x - .58, -.82), (x - .30, -.70), (x - .30, .68)], "carminio", .05, .11, .01)
    disco(x - .36, -.02, .035, metallo("ottone"), .04, .16)
    cr = crosta()
    for k, (u, v, q) in enumerate(((-.16, -.30, .12), (.02, -.16, .17), (.24, -.10, .20), (.46, -.16, .17), (.62, -.32, .11))):
        uovo(x + u, v, q * .8, q, cr, .13 + .006 * k, .10, -50 + 25 * k)
    viso(x + .24, -.08, .08, .046, .262)
    for s in (0, 1):
        striscia([(x + .14 + .20 * s, -.26), (x + .12 + .28 * s, -.50), (x + .24 + .28 * s, -.54)], .045, "nero", .05, .12)
    scritta("azzurro", "crema", FREDOKA, "Outside", "caffè · cornetti · pasticciotti", x=.78, w=1.32)


@insegna("casarano_la_paolina")
def f():
    """Parrucchiere: la Paolina di marmo, sdraiata coi bigodini in testa e la rivista in mano."""
    strada((3.2, 1.9))
    ma = pittura("bianco", 0, lucido=.9)
    x = -.84
    asse(x, -.62, 1.34, .26, "bordeaux", .15, .02, .08)
    asse(x - .52, -.40, .34, .30, "bordeaux", .14, .025, .10)
    for s in (-1, 1):
        asse(x + s * .54, -.80, .10, .10, metallo("oro", .1, .1, .08), .08, .03, .02)
    z = molle([(x - .34, .10), (x - .16, .14), (x, -.06), (x + .22, .02), (x + .46, -.16), (x + .66, -.36), (x + .62, -.48), (x - .44, -.48), (x - .46, -.20)], ma, .12, .05)
    striscia([(x - .26, .06), (x - .04, .00), (x + .08, .16)], .09, ma, .07, .13)
    duro([(x + .02, .14), (x + .24, .26), (x + .14, .50), (x - .08, .38)], "azzurro", .03, .14, .01)
    duro([(x + .05, .20), (x + .17, .26), (x + .11, .40), (x - .01, .34)], "giallo", .006, .174, .008)
    zt = molle([(x - .46, .50), (x - .26, .54), (x - .14, .40), (x - .16, .20), (x - .30, .10), (x - .46, .22)], ma, .13, .06)
    for k, (u, v) in enumerate(((-.52, .30), (-.52, .46), (-.44, .60), (-.28, .66), (-.13, .58))):
        asse(x + u, v, .20, .12, ("fucsia", "celeste")[k % 2], .12, .07, .05, 30 * k - 30)
    for s in (-1, 1):
        segno([(x - .28 + s * .07 - .035, .36), (x - .28 + s * .07, .34), (x - .28 + s * .07 + .035, .36)], .014, pittura("grigio", 0), zt)
    segno([(x - .33, .22), (x - .28, .20), (x - .23, .22)], .020, pittura("carminio", 0), zt)
    scritta("rosa", "bordeaux", PARISIENNE, "La Paolina", "taglio · piega", x=.76, w=1.34, cn="bordeaux", cm="bordeaux", fm=JOSEFINO)


@insegna("casarano_morum")
def f():
    """Enoteca: il gelso nero, mora gigante che pigia se stessa e riempie il bicchiere."""
    strada((3.2, 1.9))
    x = -.94
    k = 0
    for j, (n, y) in enumerate(((3, .46), (4, .30), (5, .14), (4, -.02), (3, -.18), (2, -.32))):
        for i in range(n):
            zz = disco(x + (i - (n - 1) / 2) * .17, y, .115, "viola" if (i + j) % 2 else "bordeaux", .12, .03 + .0008 * k)
            k += 1
    viso(x, .16, .11, .060, .176, "crema")
    filo([(x, .52), (x + .04, .70), (x + .16, .82)], .022, "verde", .05)
    for g in (150, 20):
        pezzo(goccia(0, 0, .30, .16, 0), "verde", .04, .06, x=x + .02, y=.60, gradi=g)
    ve = liscio((.86, .93, .94), .03, 1., 0)
    u = x + .46
    duro([(u - .17, -.26), (u + .17, -.26), (u + .13, -.58), (u - .13, -.58)], ve, .07, .05, .04)
    duro([(u - .14, -.38), (u + .14, -.38), (u + .11, -.56), (u - .11, -.56)], liscio((.42, .04, .12), .03, 1., 0), .010, .124, .03)
    asse(u, -.68, .04, .18, ve, .05, .05, .01)
    asse(u, -.79, .26, .05, ve, .06, .05, .02)
    filo([(x + .10, -.38), (x + .30, -.22), (u, -.40)], .020, liscio((.42, .04, .12), .03, 1., 0), .12)
    scritta("viola", "ocra", YESEVA, "Morum", "vino sfuso · bottiglie", legno=True)


@insegna("casarano_al_civico_7")
def f():
    """Ristorante: il numero civico di maiolica, col sette che è una forchetta piegata a dovere."""
    strada((3.2, 1.9))
    x = -.92
    z = asse(x, 0, 1.16, 1.50, pittura("bianco", .03, lucido=1.), .07, .012, .06)
    for a, b in ((1.08, 1.42),):
        sagomato([spostata(rett(a, b, .04), x, 0), spostata(rett(a - .05, b - .05, .03), x, 0)[::-1]], .004, pittura("blu", 0), z, .001)
    for u in (-.44, .44):
        for v in (-.61, .61):
            pezzo(stella(0, 0, 4, .09, .03), "blu", .004, z, .001, x=x + u, y=v)
    ac = metallo("acciaio", .05, .1, .08)
    pezzo([(x - .34, .42), (x + .36, .42), (x + .33, .30), (x + .05, -.54), (x - .08, -.50), (x + .18, .30), (x - .34, .30)], ac, .05, z)
    asse(x - .36, .36, .10, .26, ac, .05, z, .02)
    for v in (-.10, -.033, .033, .10):
        asse(x - .46, .36 + v, .16, .032, ac, .04, z + .004, .012)
    filo([(x - .52, .30), (x - .42, .22), (x - .38, .44), (x - .50, .46), (x - .46, .24), (x - .40, .12)], .024, "giallo", z + .05)
    disco(x + .32, -.34, .12, "carminio", .09, z)
    viso(x + .32, -.32, .045, .030, z + .12, "crema")
    scritta("blu", "giallo", YESEVA, "Al Civico 7", "cucina salentina", x=.76, w=1.34)


@insegna("casarano_rodolfo")
def f():
    """Caffetteria: la renna Rodolfo in ferie: il naso rosso adesso è una ciliegina sul cappuccino."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        striscia([(x + s * .16, .36), (x + s * .30, .62), (x + s * .26, .86)], .06, legno("medio"), .06, .02)
        striscia([(x + s * .27, .56), (x + s * .46, .62), (x + s * .50, .78)], .055, legno("medio"), .06, .021)
        uovo(x + s * .40, .24, .18, .08, "marrone", .07, .03, s * 16)
    z = molle([(x - .26, .34), (x, .44), (x + .26, .34), (x + .26, .06), (x + .20, -.22), (x - .20, -.22), (x - .26, .06)], "marrone", .12, .04)
    occhi(x, .20, .11, .062, z, (0, -.014))
    tazza(x, -.46, .44, "bianco", .07)
    for u, q in ((-.24, .12), (.22, .13), (0, .16)):
        disco(x + u, -.20, q, "bianco", .10, .09 + .004 * (u == 0))
    disco(x, -.05, .10, liscio((.86, .05, .05), .04, 1., .2), .10, z - .01)
    segno([(x - .12, -.50), (x, -.56), (x + .12, -.50)], .026, pittura("marrone", 0), .186)
    scritta("mattone", "crema", OLEO, "Rodolfo", "colazioni · merende")


@insegna("casarano_itaria")
def f():
    """Bar: lo stivale che si sta bevendo un espresso col tacco: proprio da queste parti."""
    strada((3.2, 1.9))
    x = -.96
    z = duro([(x - .30, .84), (x + .14, .84), (x + .12, .10), (x + .20, -.14), (x + .44, -.34), (x + .46, -.66), (x + .32, -.66), (x + .24, -.50), (x + .04, -.44), (x - .34, -.56), (x - .46, -.44), (x - .20, -.14), (x - .24, .20)], "verde", .12, .03, .06)
    fa = [(x - .30, .84), (x + .14, .84), (x + .12, .10), (x + .20, -.14), (x + .44, -.34), (x + .46, -.66), (x + .32, -.66), (x + .24, -.50), (x + .04, -.44), (x - .34, -.56), (x - .46, -.44), (x - .20, -.14), (x - .24, .20)]
    ci = largo_(raccorda(gi(fa), .06), -.016)
    ritaglia([gi([(x - .6, -.9), (x + .6, -.9), (x + .6, .34), (x - .6, .34)])], ci, pittura("bianco", 0), z, .005, .001)
    ritaglia([gi([(x - .6, -.9), (x + .6, -.9), (x + .6, -.16), (x - .6, -.16)])], ci, pittura("carminio", 0), z + .006, .005, .001)
    asse(x - .08, .80, .52, .12, "crema", .14, .03, .04)
    viso(x - .06, .20, .08, .050, z + .006)
    tazza(x + .62, -.52, .17, "bianco", .05)
    for u in (-.05, .06):
        filo([(x + .62 + u, -.36), (x + .66 + u, -.28), (x + .60 + u, -.20), (x + .64 + u, -.12)], .012, "bianco", .04)
    scritta("bianco", "verde", PAYTONE, "Italia", "caffè · aperitivi", x=.80, w=1.28, cn="carminio", cm="verde")


@insegna("casarano_lost_ffound")
def f():
    """Bar: la scatola degli oggetti smarriti: ombrello, guanto, dentiera, e qualcuno che chiede un cocktail."""
    strada((3.2, 1.9))
    x = -.83
    filo([(x - .34, -.10), (x - .48, .46)], .020, "nero", .03, True)
    duro([(x - .48, .74), (x - .34, .30), (x - .62, .30)], "carminio", .07, .03, .03)
    striscia([(x - .10, -.10), (x - .12, .34)], .18, "giallo", .07, .05, True)
    for k, g in enumerate((26, 8, -8, -24)):
        asse(x - .16 + .05 * k, .44, .058, .22, "giallo", .066, .052, .028, g)
    ve = liscio((.86, .93, .94), .03, 1., 0)
    duro([(x + .10, .74), (x + .56, .74), (x + .35, .42), (x + .31, .42)], ve, .07, .05, .02)
    duro([(x + .17, .67), (x + .49, .67), (x + .34, .46), (x + .32, .46)], "fucsia", .010, .124, .01)
    asse(x + .33, .20, .04, .50, ve, .05, .05, .01)
    disco(x + .46, .76, .07, "verde", .05, .09)
    z = duro([(x - .62, .10), (x + .62, .10), (x + .54, -.80), (x - .54, -.80)], granuloso((.76, .58, .36), (.64, .46, .26), 20, .003, .8), .13, .06, .02)
    for s in (-1, 1):
        duro([(x + s * .62, .10), (x + s * .10, .10), (x + s * .16, -.10), (x + s * .67, -.06)], granuloso((.80, .62, .40), (.68, .50, .30), 20, .003, .8), .03, z - .01, .01)
    viso(x, -.34, .15, .070, z, umore=0)
    asse(x, -.60, .34, .10, "bianco", .008, z, .01)
    piatta("FRAGILE", OSWALD, x, -.60, z + .010, .28, .06, pittura("carminio", 0))
    scritta("notte", "giallo", KNEWAVE, ("Lost &", "Ffound"), "cocktail · aperitivi")


@insegna("casarano_nonna_mia")
def f():
    """Osteria: le mani della nonna sono in pasta: sulla spianatoia le orecchiette la guardano adoranti."""
    strada((3.2, 1.9))
    x = -.90
    disco(x, .70, .15, "grigio", .11, .03)
    for s in (-1, 1):
        molle([(x, .58), (x + s * .24, .52), (x + s * .30, .24), (x + s * .20, .20)], "grigio", .08, .03)
    z = molle([(x - .24, .46), (x, .52), (x + .24, .46), (x + .25, .22), (x, .04), (x - .25, .22)], "salmone", .12, .05)
    viso(x, .32, .10, .046, z)
    for s in (-1, 1):
        anello(x + s * .10, .32, .078, .014, metallo("oro", .1, .1, .08), .012, z)
    zb = molle([(x - .34, .02), (x, .10), (x + .34, .02), (x + .46, -.50), (x - .46, -.50)], "blu", .11, .03)
    for i in range(3):
        for j in range(2):
            disco(x - .20 + .20 * i + .08 * j, -.06 - .14 * j, .022, "bianco", .004, zb)
    asse(x, -.64, 1.30, .36, legno("chiaro"), .13, .03, .02)
    for s in (-1, 1):
        striscia([(x + s * .34, -.06), (x + s * .46, -.30), (x + s * .24, -.44)], .12, "salmone", .08, .12)
    for k, (u, v) in enumerate(((-.46, -.56), (-.24, -.68), (0, -.58), (.22, -.70), (.46, -.58), (-.48, -.74), (.48, -.76), (0, -.76))):
        zo = disco(x + u, v, .075, "giallo", .05, .16)
        disco(x + u, v, .045, "ocra", .004, zo, .001)
    scritta("notte", "crema", LECKERLI, "Nonna Mia", "ciceri e tria · orecchiette", legno=True)


@insegna("casarano_mxxds_cafe")
def f():
    """Caffè: la faccina dei messaggi con le ics al posto degli occhi: prima del caffè si sta così."""
    strada((3.2, 1.9))
    x = -.90
    duro([(x - .66, .76), (x + .66, .76), (x + .66, -.50), (x - .10, -.50), (x - .40, -.84), (x - .38, -.50), (x - .66, -.50)], "viola", .05, .012, .10)
    z = disco(x, .13, .52, "giallo", .11, .05)
    for s in (-1, 1):
        for g in (45, -45):
            asse(x + s * .19, .25, .24, .058, "nero", .012, z, .02, g)
    tazza(x + .04, -.20, .22, "bianco", z + .004)
    striscia([(x + .50, -.34), (x + .36, -.30), (x + .28, -.20)], .09, "giallo", .05, .24)
    for k, u in enumerate((-.10, .02, .14)):
        filo([(x + u, -.02), (x + u + .03, .04), (x + u - .01, .10)], .012, "bianco", z + .03)
    scritta("nero", "viola", AUDIO, ("MXXDS", "Cafè"), "caffè · cornetti · pasticciotti", cn="giallo", c2="crema")


@insegna("casarano_la_conchiglia")
def f():
    """Gioielleria: la conchiglia che si apre e dentro non c'è una perla: c'è una sposa, di perla pure lei."""
    strada((3.2, 1.9))
    x = -.90
    for s, c in ((1, "rosa"), (-1, "salmone")):
        for k in range(7):
            g = (20 + 23.3 * k) if s > 0 else -(20 + 23.3 * k)
            r_ = .62 if s > 0 else .52
            p = (x + r_ * math.cos(math.radians(g)), -.16 + r_ * math.sin(math.radians(g)) * (1 if s > 0 else .84))
            striscia([(x, -.16), p], .19 if s > 0 else .17, c if k % 2 else "cipria", .08 + (.02 if s < 0 else 0), .02 + .001 * k, True)
            disco(*p, .105 if s > 0 else .09, c if k % 2 else "cipria", .09 + (.02 if s < 0 else 0), .02 + .0012 * k)
    asse(x, -.66, .30, .14, "salmone", .13, .03, .05)
    z = disco(x, .02, .23, pittura("bianco", 0, lucido=1.), .16, .10)
    viso(x, .04, .08, .040, z)
    pezzo([(-.16, 0), (.16, 0), (.19, .14), (.08, .06), (0, .18), (-.08, .06), (-.19, .14)], metallo("oro", .08, .1, .08), .05, .16, x=x, y=.20)
    scritta("petrolio", "ocra", CINZEL, ("La", "Conchiglia"), "oro · argento", fm=CINZEL)


@insegna("casarano_eurotendone")
def f():
    """Tende: il tendone da sole a righe blu con le stelle d'Europa in fila sulla balza."""
    strada((3.2, 1.9))
    for k in range(13):
        u = -1.32 + .22 * k
        duro([(u - .11, .80), (u + .11, .80), (u * 1.10 + .121, .14), (u * 1.10 - .121, .14)], "blu" if k % 2 == 0 else "crema", .09 + .004 * (k % 2), .05, .004, .012)
        pezzo([(u * 1.10 - .119, .15), (u * 1.10 + .119, .15)] + [(u * 1.10 + .119 * math.cos(math.radians(g)), .02 + .10 * math.sin(math.radians(g))) for g in range(0, -181, -15)], "blu" if k % 2 == 0 else "crema", .05, .10, .012)
        pezzo(stella(0, 0, 5, .062, .026), "giallo" if k % 2 == 0 else "blu", .008, .152, .002, x=u * 1.10, y=.05)
    asse(0, .83, 2.90, .07, metallo("acciaio", .1), .10, .05, .02)
    scritta("azzurro", "giallo", PAYTONE, "Eurotendone", "tende da sole · da casa", x=0, w=2.50, y=-.49, h=.76, cn="crema")
    for s in (-1, 1):
        filo([(s * 1.36, .06), (s * 1.36, -.72)], .012, corda_(), .04, True)
        disco(s * 1.36, -.76, .05, "giallo", .07, .03)


@insegna("casarano_fri_saund")
def f():
    """Musica: la chitarra uscita di gabbia: le corde sono le sbarre aperte, e il canarino canta libero."""
    strada((3.2, 1.9))
    x = -.90
    le = legno("medio")
    z = molle([(x, -.02), (x + .26, -.02), (x + .30, -.20), (x + .28, -.32), (x + .44, -.56), (x + .24, -.84), (x - .24, -.84), (x - .44, -.56), (x - .28, -.32), (x - .30, -.20), (x - .26, -.02)], le, .12, .03)
    asse(x, .34, .11, .80, "cacao", .10, .05, .02)
    duro([(x - .09, .70), (x + .09, .70), (x + .11, .88), (x - .11, .88)], "cacao", .09, .05, .02)
    disco(x, -.34, .15, "nero", .004, z, .001)
    asse(x, -.66, .28, .05, "nero", .03, z, .02)
    for k in range(4):
        u = -.036 + .024 * k
        e = (-1, -1, 1, 1)[k]
        filo([(x + u, -.66), (x + u + e * (.10 if k in (1, 2) else .17), -.34), (x + u, .0), (x + u, .74)], .006, metallo("acciaio", .05), z + .034)
    for s in (-1, 1):
        for k in range(3):
            disco(x + s * .13, .74 + .06 * k, .024, metallo("ottone"), .06, .06)
    u, v = x + .42, .44
    zc = molle([(u - .20, v), (u - .06, v + .18), (u + .12, v + .16), (u + .20, v), (u + .08, v - .16), (u - .10, v - .14)], "giallo", .10, .04)
    pezzo([(u + .18, v + .08), (u + .34, v + .05), (u + .18, v)], "arancio", .05, .07)
    disco(u + .10, v + .06, .024, "nero", .004, zc)
    molle([(u - .14, v + .02), (u + .02, v + .02), (u - .06, v - .10), (u - .26, v - .12)], "ocra", .03, zc - .004)
    for a, b in ((-.44, .46), (-.56, .14)):
        disco(x + a, b, .055, "verde", .05, .02)
        filo([(x + a + .048, b), (x + a + .048, b + .24), (x + a + .14, b + .18)], .014, "verde", .05, True)
    scritta("verde", "giallo", SHRIK, "Fri Saund", "strumenti · corde")


@insegna("casarano_san_paoro")
def f():
    """Bar: la taranta di San Paolo che balla la pizzica sul bordo della tazza, con quattro paia di scarpe."""
    strada((3.2, 1.9))
    x = -.90
    tazza(x, -.52, .42, "carminio", .03)
    for s in (-1, 1):
        for k in range(4):
            g = 62 - 34 * k
            a = (x + s * .16, .20)
            b = (x + s * (.38 + .03 * k), .20 + .38 * math.sin(math.radians(g)) + .10)
            c = (x + s * (.52 + .02 * (k % 2)), .20 + .46 * math.sin(math.radians(g)) - .06)
            filo([a, b, c], .018, "nero", .09)
            duro([(c[0] - s * .03, c[1] + .03), (c[0] + s * .05, c[1] + .02), (c[0] + s * .13, c[1] - .04), (c[0] - s * .04, c[1] - .04)], "fucsia", .05, .08, .012)
    uovo(x, .10, .24, .20, "nero", .11, .05)
    pezzo(rett(.10, .03, .01), "carminio", .006, .164, .001, x=x, y=.04)
    z = disco(x, .34, .18, "nero", .12, .07)
    viso(x, .36, .08, .050, z, "crema")
    anello(x, .68, .20, .035, metallo("oro", .08, .1, .08), .03, .05, .34)
    scritta("bianco", "carminio", BERK, "San Paolo", "caffè · aperitivi", cn="carminio", cm="nero")


@insegna("casarano_l_artigiana_dei_vapori")
def f():
    """Ristorante: la caffettiera-locomotiva che soffia vapore sulla pasta: ciceri e tria in carrozza."""
    strada((3.2, 1.9))
    x = -.86
    ra = metallo("rame", .1, .1, .1)
    for u, q in ((-.44, .17), (-.06, .17), (.34, .24)):
        zr = disco(x + u, -.66 + (q - .17), q, "nero", .10, .05)
        anello(x + u, -.66 + (q - .17), q * .78, .030, ra, .012, zr)
        disco(x + u, -.66 + (q - .17), .045, ra, .03, zr)
    z = asse(x - .14, -.26, .84, .44, ra, .14, .03, .16)
    for u in (-.40, -.10, .16):
        asse(x + u, -.26, .05, .46, metallo("ottone", .1, .1, .08), .152, .03, .01)
    viso(x - .26, -.20, .08, .046, z)
    asse(x + .40, -.06, .40, .80, "verde", .14, .035, .03)
    asse(x + .40, .36, .54, .08, "bosco", .16, .03, .03)
    asse(x + .40, .08, .22, .26, "giallo", .006, .182, .02)
    duro([(x - .46, -.06), (x - .28, -.06), (x - .22, .24), (x - .52, .24)], ra, .12, .035, .02)
    for k, (u, v, q) in enumerate(((-.36, .36, .10), (-.22, .50, .14), (-.02, .64, .17), (.24, .72, .13))):
        disco(x + u, v, q, "bianco", .07, .02 + .002 * k)
    for k, (u, v) in enumerate(((-.24, .52), (0, .66), (.24, .72))):
        striscia([(x + u - .08, v - .02), (x + u - .03, v + .03), (x + u + .03, v - .02), (x + u + .08, v + .03)], .026, "giallo", .02, .094)
    asse(x, -.87, 1.30, .03, metallo("acciaio", .1), .05, .02, .01)
    scritta("bosco", "ocra", LIMELIGHT, ("L'Artigiana", "dei Vapori"), "ciceri e tria · orecchiette", x=.76, w=1.36)


@insegna("casarano_nuovo_ranch")
def f():
    """Abbigliamento: il cavallo che ha comprato lui gli stivali, il cappello e la cintura."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        molle([(x + s * .14, .50), (x + s * .24, .74), (x + s * .26, .46)], "marrone", .06, .03)
    z = molle([(x - .20, .54), (x + .20, .54), (x + .22, .24), (x + .17, -.10), (x, -.20), (x - .17, -.10), (x - .22, .24)], "marrone", .12, .05)
    zm = uovo(x, -.08, .19, .15, "sabbia", .05, z - .014)
    for s in (-1, 1):
        uovo(x + s * .07, -.04, .022, .032, "cacao", .004, zm)
    segno([(x - .09, -.13), (x, -.17), (x + .09, -.13)], .020, pittura("cacao", 0), zm)
    occhi(x, .28, .12, .054, z, (0, 0))
    uovo(x, .58, .46, .07, legno("medio"), .12, .06)
    molle([(x - .22, .58), (x + .22, .58), (x + .19, .84), (x + .05, .78), (x, .74), (x - .05, .78), (x - .19, .84)], legno("medio"), .11, .05)
    asse(x, .63, .42, .05, "carminio", .125, .05, .01)
    asse(x, -.32, .62, .14, "cacao", .07, .03, .03)
    uovo(x, -.32, .15, .11, metallo("ottone", .1, .1, .08), .04, .10)
    pezzo(stella(0, 0, 5, .07, .028), "carminio", .010, .142, .003, x=x, y=-.32)
    for s in (-1, 1):
        u = x + s * .22
        duro([(u - .11, -.44), (u + .11, -.44), (u + .10, -.66), (u + (.26 if s > 0 else .10), -.74), (u + (.26 if s > 0 else .10), -.80), (u - (.26 if s < 0 else .10), -.80), (u - (.26 if s < 0 else .10), -.74), (u - .10, -.66)], "carminio", .10, .03, .025)
        pezzo(stella(0, 0, 5, .055, .022), "giallo", .008, .134, .002, x=u, y=-.56)
    scritta("cacao", "ocra", SANCREEK, ("Nuovo", "Ranch"), "moda donna · uomo", legno=True)


@insegna("casarano_labrador")
def f():
    """Abbigliamento: il labrador steso per lungo col maglione a collo alto, e il nome infilato nei quadri."""
    strada((3.2, 1.6))
    x = -.96
    pe = pittura("ocra", .02, lucido=.3)
    for s in (-1, 1):
        molle([(x + s * .24, .58), (x + s * .44, .48), (x + s * .48, .12), (x + s * .34, .02), (x + s * .26, .22)], "marrone", .07, .07)
    z = molle([(x - .30, .58), (x, .66), (x + .30, .58), (x + .30, .20), (x + .18, -.04), (x - .18, -.04), (x - .30, .20)], pe, .12, .05)
    occhi(x, .38, .13, .056, z, (0, .004))
    zm = uovo(x, .12, .18, .14, "crema", .05, z - .012)
    uovo(x, .20, .08, .055, "nero", .04, zm - .004)
    segno([(x - .08, .08), (x, .05), (x + .08, .08)], .016, pittura("nero", 0), zm)
    asse(x, -.12, .50, .18, "carminio", .14, .05, .06)
    for k in range(7):
        asse(x - .18 + .06 * k, -.12, .016, .16, "bordeaux", .004, .194, .006)
    zc = duro([(x - .46, -.18), (x + .46, -.18), (x + .54, -.74), (x - .54, -.74)], "carminio", .10, .04, .06)
    for j in range(2):
        for k in range(4):
            pezzo([(0, .09), (.09, 0), (0, -.09), (-.09, 0)], "crema" if (j + k) % 2 else "blu", .006, zc, .002, x=x - .30 + .20 * k, y=-.36 - .20 * j)
    scritta("viola", "crema", SANSITA, "Labrador", "abiti · maglie · jeans", y=0)


@insegna("casarano_geix")
def f():
    """Sport: il geco con la fascia in fronte che corre su per il muro: scarpe a ventosa."""
    strada((3.2, 1.05))
    x = -.92
    ve = "verde"
    striscia([(x - .24, -.04), (x - .44, .14), (x - .56, -.06), (x - .46, -.18)], .07, ve, .06, .03)
    for u, s, a in ((.20, 1, .12), (.20, -1, .02), (-.10, 1, -.02), (-.10, -1, -.12)):
        striscia([(x + u, s * .06), (x + u + a, s * .22), (x + u + a + .10, s * .30)], .07, ve, .06, .03)
        for g in (-50, 0, 50):
            uovo(x + u + a + .13 + .07 * math.cos(math.radians(g + s * 40)), s * .33 + .07 * math.sin(math.radians(g + s * 40)), .040, .026, "carminio", .05, .035, g + s * 40)
    z = molle([(x - .28, .00), (x - .10, .13), (x + .16, .13), (x + .28, .02), (x + .16, -.12), (x - .10, -.13)], ve, .10, .03)
    for k in range(4):
        disco(x - .14 + .10 * k, .02 * (-1) ** k, .030, "giallo", .004, z)
    zt = uovo(x + .42, .02, .22, .19, ve, .12, .04)
    occhi(x + .44, .08, .11, .055, zt, (.014, 0))
    segno([(x + .36, -.06), (x + .46, -.10), (x + .56, -.05)], .020, pittura("bosco", 0), zt)
    striscia([(x + .22, .13), (x + .42, .20), (x + .62, .13)], .05, "carminio", .03, zt - .02)
    scritta("arancio", "crema", BANGERS, "Geix", "articoli sportivi", y=0, x=.74, w=1.36)


@insegna("casarano_da_tonnino")
def f():
    """Trattoria: il tonnino che fa capolino dalla sua scatoletta e saluta col fazzoletto."""
    strada((3.2, 1.55))
    x = -.92
    me = metallo("acciaio", .1, .1, .1)
    uovo(x - .10, .36, .56, .20, me, .03, .02, 14)
    anello(x - .46, .44, .09, .025, me, .02, .05)
    z = molle([(x - .26, -.20), (x - .28, .20), (x - .10, .52), (x + .10, .56), (x + .28, .24), (x + .26, -.20)], "blu", .13, .05)
    molle([(x - .16, -.20), (x - .18, .10), (x, .20), (x + .18, .10), (x + .16, -.20)], "grigio", .010, z - .002, .003)
    viso(x + .02, .30, .11, .056, z, "crema")
    pezzo([(x + .02, .50), (x + .14, .70), (x + .22, .42)], "giallo", .06, .04)
    striscia([(x + .22, .10), (x + .42, .22), (x + .46, .40)], .08, "blu", .06, .06)
    duro([(x + .40, .40), (x + .62, .46), (x + .60, .64), (x + .42, .60)], "bianco", .03, .07, .02)
    asse(x, -.40, 1.14, .44, me, .15, .06, .10)
    zz = asse(x, -.40, 1.16, .28, "giallo", .156, .06, .03)
    for k in range(4):
        striscia([(x - .50 + .22 * k, -.42), (x - .445 + .22 * k, -.38), (x - .39 + .22 * k, -.42), (x - .335 + .22 * k, -.38), (x - .28 + .22 * k, -.42)], .03, "azzurro", .004, zz)
    scritta("blu", "giallo", LILITA, "Da Tonnino", "crudi · fritture di mare", y=0)


@insegna("casarano_vanita_feriale")
def f():
    """Borse: la borsetta elegante in pausa pranzo: fermaglio dorato, e dentro spunta la schiscetta."""
    strada((3.2, 1.9))
    x = -.90
    filo([(x - .34, .12), (x - .30, .60), (x, .78), (x + .30, .60), (x + .34, .12)], .034, "bordeaux", .05)
    duro([(x - .30, .44), (x + .04, .50), (x + .06, .10), (x - .30, .10)], "azzurro", .07, .03, .03)
    asse(x - .13, .46, .42, .07, "crema", .09, .03, .03, 9)
    striscia([(x + .18, .10), (x + .24, .40), (x + .34, .46)], .08, "giallo", .06, .035)
    z = molle([(x - .48, .16), (x, .20), (x + .48, .16), (x + .58, -.40), (x + .40, -.76), (x - .40, -.76), (x - .58, -.40)], "carminio", .14, .04)
    molle([(x - .48, .16), (x, .20), (x + .48, .16), (x + .40, -.16), (x, -.28), (x - .40, -.16)], "bordeaux", .03, z - .01)
    for s in (-1, 1):
        disco(x + s * .05, -.24, .055, metallo("oro", .08, .1, .08), .05, z + .01)
    viso(x, -.02, .13, .056, z + .022, "crema")
    for k in range(11):
        u = -.44 + .088 * k
        asse(x + u, -.68 + .05 * abs(u) ** 2, .05, .010, "crema", .003, z, .003)
    scritta("rosa", "bordeaux", PLAYBALL, ("Vanità", "Feriale"), "borse · accessori", cn="bordeaux", c2="carminio", cm="bordeaux")


@insegna("casarano_origliani")
def f():
    """Ristorante: la porta di cucina con l'orecchio appiccicato: si origlia che cosa bolle in pentola."""
    strada((3.2, 1.6))
    x = -.94
    z = asse(x, 0, .96, 1.50, legno("chiaro"), .06, .012, .02)
    for v, h in ((.38, .52), (-.34, .68)):
        asse(x, v, .74, h, legno("medio"), .014, z, .01)
    disco(x - .38, -.02, .045, metallo("ottone"), .07, z)
    zz = molle([(x - .10, .40), (x + .12, .46), (x + .28, .28), (x + .24, .02), (x + .10, -.14), (x + .04, -.34), (x - .12, -.34), (x - .16, -.10), (x - .20, .16)], "salmone", .07, .09)
    filo([(x - .10, .24), (x + .08, .34), (x + .18, .20), (x + .12, .00), (x + .02, -.08)], .024, "cipria", zz - .006)
    filo([(x - .08, .06), (x + .04, .14), (x + .06, .02), (x - .04, -.10), (x - .04, -.22)], .020, "cipria", zz - .006)
    for k in range(3):
        q = .12 + .10 * k
        filo([(x + .46 + q * math.cos(math.radians(g)), .08 + q * 1.1 * math.sin(math.radians(g))) for g in range(-40, 41, 10)], .014, "carminio", .02)
    scritta("bordeaux", "crema", YESEVA, "Origliani", "cucina salentina", y=0, x=.80, w=1.26)


@insegna("casarano_mica_male")
def f():
    """Boutique: il voto della maestra: un sei più più in rosso, e il vestitino fa l'inchino."""
    strada((3.2, 1.9))
    x = -.90
    z = asse(x, 0, 1.24, 1.64, pittura("bianco", .02, lucido=.1), .03, .012, .01)
    for k in range(11):
        asse(x, -.70 + .14 * k, 1.22, .008, "celeste", .002, z, .002)
    asse(x - .44, 0, .010, 1.62, "carminio", .002, z + .001, .002)
    za = duro([(x - .22, .44), (x - .08, .44), (x - .04, .36), (x + .04, .36), (x + .08, .44), (x + .22, .44), (x + .17, .10), (x + .40, -.60), (x - .30, -.60), (x - .17, .10)], "viola", .05, z, .03)
    asse(x, .09, .36, .07, "giallo", .055, z, .02)
    for u, v in ((-.12, -.16), (.06, -.10), (.20, -.30), (-.02, -.36), (-.18, -.44), (.20, -.50), (.06, -.52)):
        disco(x + u, v, .034, "giallo", .003, za, .001)
    viso(x, .26, .07, .038, za, "crema")
    piatta("6++", CAVEAT, x + .34, .58, z + .002, .44, .26, pittura("rosso", 0), peso=700, gradi=8)
    filo([(x + .12, .44), (x + .34, .41), (x + .56, .46)], .012, "rosso", z)
    scritta("viola", "giallo", PARISIENNE, "Mica Male", "moda donna")


@insegna("casarano_dulcinea")
def f():
    """Pasticceria: il mulino a vento con le pale di cialda: don Chisciotte qui non carica, ordina."""
    strada((3.2, 1.9))
    x = -.90
    z = duro([(x - .26, .26), (x + .26, .26), (x + .40, -.80), (x - .40, -.80)], "crema", .12, .03, .03)
    molle([(x - .34, .24), (x + .34, .24), (x + .20, .48), (x, .58), (x - .20, .48)], "cacao", .14, .035)
    for u, v, l in ((-.24, .14, .12), (-.08, .10, .18), (.08, .14, .10), (.24, .12, .16)):
        asse(x + u, v + .06 - l / 2, .10, l + .06, "cacao", .136, .034, .05)
    duro([(x - .12, -.80), (x + .12, -.80), (x + .12, -.50), (x, -.40), (x - .12, -.50)], "marrone", .010, z, .02)
    viso(x, -.14, .11, .050, z)
    ci = granuloso((.92, .70, .38), (.78, .54, .24), 20, .004, .6)
    for k in range(4):
        g = 28 + 90 * k
        c, s_ = math.cos(math.radians(g)), math.sin(math.radians(g))
        filo([(x, .26), (x + .58 * c, .26 + .58 * s_)], .016, legno("medio"), .19, True)
        zz = pezzo(rett(.40, .17, .01), ci, .03, .195, .008, x=x + .38 * c - .09 * s_, y=.26 + .38 * s_ + .09 * c, gradi=g)
        for j in range(3):
            pezzo(rett(.012, .16, .003), "marrone", .003, zz, .001, x=x + (.28 + .10 * j) * c - .09 * s_, y=.26 + (.28 + .10 * j) * s_ + .09 * c, gradi=g)
    disco(x, .26, .07, "carminio", .07, .22)
    scritta("bordeaux", "crema", DAFOE, "Dulcinea", "pasticciotti · dolci salentini", x=.76, w=1.36)


@insegna("casarano_seconda_pagina")
def f():
    """Edicola: il giornale aperto a pagina due, che legge se stesso con gli occhiali."""
    strada((3.2, 1.6))
    x = -.86
    ca = pittura("panna", .05, lucido=.1)
    for s in (-1, 1):
        z = duro([(x + s * .01, .56), (x + s * .62, .64), (x + s * .62, -.60), (x + s * .01, -.68)], ca, .05 + .01 * (s > 0), .03, .01)
        for k in range(5):
            duro([(x + s * .08, -.18 - .09 * k), (x + s * .54, -.13 - .09 * k), (x + s * .54, -.155 - .09 * k), (x + s * .08, -.205 - .09 * k)], "grigio", .002, z, .002, .0005)
        anello(x + s * .28, .20, .18, .030, "nero", .03, z)
        occhi(x + s * .28, .20, .0001, .07, z + .001, (0, -.02))
        pezzo(rett(.10, .30, .05), "salmone", .05, .07, x=x + s * .62, y=-.16)
    filo([(x - .10, .22), (x, .26), (x + .10, .22)], .016, "nero", z + .02)
    piatta("2", ALFA, x + .52, .52, z + .001, None, .12, pittura("carminio", 0))
    piatta("IERI", OSWALD, x - .34, .50, z, None, .09, pittura("nero", 0))
    scritta("bosco", "crema", ALFA, ("Seconda", "Pagina"), "giornali · riviste", y=0, x=.76, w=1.34)


@insegna("casarano_scampoli")
def f():
    """Tessuti: i rotoli in piedi uno accanto all'altro come canne d'organo, ognuno con la sua coda fuori."""
    strada((3.2, 1.9))
    for k, (c, c2, h) in enumerate((("carminio", "crema", 1.10), ("giallo", "marrone", .92), ("petrolio", "giallo", 1.18), ("rosa", "bordeaux", .86), ("verde", "crema", 1.02), ("viola", "rosa", .94), ("arancio", "crema", 1.14), ("azzurro", "bianco", .98))):
        u = -1.26 + .36 * k
        z = asse(u, .86 - h / 2 - (1.18 - h) * .5 - .02, .30, h, c, .13, .03, .05)
        y0 = .84 - (1.18 - h) * .5
        uovo(u, y0 - .04, .13, .04, "sabbia", .10, .066)
        uovo(u, y0 - .04, .05, .016, "cacao", .006, .168)
        for j in range(4):
            if k % 2:
                asse(u, y0 - .22 - .15 * j, .28, .030, c2, .004, z, .004)
            else:
                for e in (-1, 1):
                    disco(u + e * .065, y0 - .20 - .15 * j - .04 * (e > 0), .026, c2, .004, z, .001)
    scritta("bordeaux", "crema", LOBSTER, "Scampoli", "stoffe · tende · corredi", x=0, w=2.70, y=-.54, h=.66, z=.10)


@insegna("casarano_korea")
def f():
    """Bar: il bicchiere di caffè in ghiaccio col cappello di paglia coreano e le bacchette per i cubetti."""
    strada((3.2, 1.9))
    x = -.90
    z = duro([(x - .34, .34), (x + .34, .34), (x + .24, -.80), (x - .24, -.80)], liscio((.84, .92, .94), .03, 1., 0), .10, .03, .04)
    zz = duro([(x - .29, .18), (x + .29, .18), (x + .21, -.75), (x - .21, -.75)], liscio((.20, .09, .04), .04, 1., 0), .014, z - .002, .03)
    for u, v, g in ((-.13, .10, 14), (.12, .14, -18), (.02, -.08, 30)):
        asse(x + u, v, .18, .18, liscio((.90, .96, .98), .03, 1., 0), .05, zz - .004, .03, g)
    viso(x, -.34, .10, .054, zz, "crema")
    duro([(x - .66, .36), (x + .66, .36), (x + .20, .58), (x + .13, .84), (x - .13, .84), (x - .20, .58)], "nero", .12, .05, .03)
    asse(x, .56, .44, .05, "carminio", .126, .05, .01)
    for g, d in ((0, 0), (1, .08)):
        filo([(x + .22 + d, .02), (x + .60 + d * .4, -.60 + d)], .018, "carminio", .15, True)
    scritta("carminio", "blu", CHANGO, "Korea", "caffè in ghiaccio · panini", cn="bianco", cm="crema")


@insegna("casarano_acher")
def f():
    """Elettronica: il televisore pirata: benda sull'occhio, antenne a sciabola e il pappagallo telecomando."""
    strada((3.2, 1.9))
    x = -.90
    for s in (-1, 1):
        striscia([(x + s * .06, .44), (x + s * .22, .66), (x + s * .46, .80)], .05, metallo("acciaio", .05, .1, .08), .04, .03)
        asse(x + s * .09, .48, .16, .05, metallo("ottone"), .06, .03, .02, s * -40)
    asse(x, -.04, 1.20, .98, legno("scuro"), .14, .02, .10)
    z = asse(x - .10, -.02, .84, .76, liscio((.12, .30, .36), .06, .9, 0), .05, .13, .12)
    sagomato([poligono(28, .085)], .006, pittura("bianco", 0), z, .001, x + .06, .12)
    sagomato([poligono(20, .042)], .004, pittura("nero", 0), z + .006, .001, x + .06, .12)
    duro([(x - .40, .22), (x - .16, .22), (x - .17, .06), (x - .28, .0), (x - .39, .06)], "nero", .020, z, .03)
    filo([(x - .50, .24), (x - .28, .21), (x + .08, .34)], .012, "nero", z)
    segno([(x - .28, -.18), (x - .10, -.26), (x + .08, -.18)], .030, pittura("crema", 0), z)
    for v in (.24, .04):
        disco(x + .46, v, .060, metallo("ottone"), .05, .16)
    for k in range(4):
        asse(x + .46, -.16 - .06 * k, .14, .022, "nero", .006, .162, .004)
    for s in (-1, 1):
        asse(x + s * .36, -.62, .09, .26, legno("scuro"), .08, .03, .02, s * 12)
    zz = asse(x + .58, .58, .18, .46, "verde", .08, .05, .07, -8)
    occhi(x + .58, .68, .036, .026, zz)
    pezzo([(x + .54, .63), (x + .62, .63), (x + .58, .55)], "giallo", .03, zz)
    for j in range(3):
        for e in (-1, 1):
            disco(x + .59 + e * .035, .52 - .06 * j, .018, "carminio" if e > 0 else "giallo", .010, zz)
    scritta("nero", "verde", AUDIO, "Acher", "elettronica · casa", x=.80, w=1.28, cn="verde", cm="crema")


@insegna("casarano_gran_convalescenza")
def f():
    """Bar: il rustico leccese a letto, col termometro in bocca e la borsa calda: il dottore ha detto caffè."""
    strada((3.2, 1.9))
    x = -.86
    le = legno("scuro")
    asse(x - .58, -.14, .10, 1.20, le, .12, .03, .03)
    asse(x + .58, -.34, .10, .80, le, .12, .03, .03)
    asse(x, -.52, 1.10, .22, le, .09, .03, .02)
    asse(x, -.34, 1.08, .20, "bianco", .11, .03, .06)
    asse(x - .36, -.10, .36, .36, "celeste", .10, .035, .12)
    z = disco(x - .20, .02, .28, crosta(), .13, .06)
    for k in range(12):
        disco(x - .20 + .27 * math.cos(math.radians(30 * k)), .02 + .27 * math.sin(math.radians(30 * k)), .05, crosta(), .10, .062)
    for s in (-1, 1):
        segno([(x - .20 + s * .10 - .05, .05), (x - .20 + s * .10, .02), (x - .20 + s * .10 + .05, .05)], .020, pittura("cacao", 0), z)
    filo([(x - .18, -.08), (x + .10, .06)], .022, "bianco", z + .01, True)
    disco(x + .11, .065, .030, "carminio", .04, z)
    zc = molle([(x - .10, -.14), (x + .20, -.04), (x + .56, -.14), (x + .60, -.60), (x - .18, -.60)], "azzurro", .07, .13)
    for i, (u, v, c) in enumerate(((.04, -.24, "giallo"), (.26, -.20, "carminio"), (.46, -.28, "giallo"), (.10, -.46, "carminio"), (.34, -.44, "crema"))):
        asse(x + u, v, .15, .15, c, .008, zc, .01)
    duro([(x - .40, .26), (x - .02, .26), (x - .06, .46), (x - .36, .46)], "carminio", .12, .08, .06)
    tazza(x + .42, .30, .16, "bianco", .05)
    for u in (-.05, .05):
        filo([(x + .42 + u, .46), (x + .45 + u, .54), (x + .40 + u, .62), (x + .44 + u, .70)], .012, "bianco", .04)
    scritta("azzurro", "crema", BERK, ("Gran", "Convalescenza"), "caffè leccese · rustici", x=.76, w=1.36)


@insegna("casarano_civico_sedici_bis")
def f():
    """Abbigliamento: la targhetta del 16 bis che ha messo la giacca: il bis sta nel taschino."""
    strada((3.2, 1.9))
    x = -.84
    z = duro([(x - .30, .66), (x + .30, .66), (x + .60, .46), (x + .52, -.80), (x - .52, -.80), (x - .60, .46)], "petrolio", .10, .02, .06)
    zz = duro([(x - .20, .66), (x + .20, .66), (x + .06, -.30), (x - .06, -.30)], "bianco", .012, z, .01)
    for s in (-1, 1):
        duro([(x + s * .20, .68), (x + s * .36, .56), (x + s * .30, .36), (x + s * .05, -.30), (x + s * .14, .30)], "acqua", .030, z, .012)
        striscia([(x + s * .54, .40), (x + s * .60, -.10), (x + s * .56, -.56)], .17, "petrolio", .09, .018)
    for v in (-.42, -.60):
        disco(x, v, .038, metallo("oro", .1, .1, .08), .03, z)
    zt = uovo(x, .36, .25, .25, pittura("bianco", 0, lucido=1.), .09, z + .02)
    anello(x, .36, .22, .020, "blu", .004, zt)
    piatta("16", ALFA, x, .36, zt, .30, .20, pittura("blu", 0))
    asse(x + .32, .02, .24, .05, "acqua", .012, z, .008)
    duro([(x + .22, .04), (x + .42, .04), (x + .40, .18), (x + .32, .14), (x + .24, .18)], "bianco", .014, z, .01)
    piatta("bis", CAVEAT, x + .32, .09, z + .016, .14, .09, pittura("carminio", 0), peso=700)
    scritta("petrolio", "crema", JOSEFINO, ("Civico", "Sedici Bis"), "abiti · maglie · jeans", x=.78, w=1.34)


@insegna("casarano_susciamaki")
def f():
    """Ristorante: il sushi col naso rosso e il fazzoletto: suscia forte, e il wasabi non aiuta."""
    strada((3.2, 1.75))
    x = -.90
    ri = granuloso((.97, .96, .92), (.86, .83, .76), 26, .010, .8)
    z = asse(x, -.30, .90, .52, ri, .13, .03, .16)
    molle([(x - .52, -.12), (x - .30, .14), (x + .30, .16), (x + .54, -.06), (x + .46, -.18), (x, -.06), (x - .46, -.20)], "salmone", .15, .035)
    for k in range(5):
        striscia([(x - .34 + .16 * k, -.06), (x - .26 + .16 * k, .09)], .022, "crema", .004, .189, True)
    occhi(x, -.24, .18, .056, z, (0, .006))
    disco(x, -.32, .070, "carminio", .06, z - .01)
    duro([(x - .22, -.36), (x + .22, -.36), (x + .30, -.70), (x + .06, -.60), (x - .08, -.72), (x - .28, -.62)], "celeste", .05, z + .004, .03)
    for s in (-1, 1):
        disco(x + s * .25, -.48, .075, "salmone", .06, z + .03)
    for u, v, q in ((-.44, .42, .07), (-.38, .68, .05), (.40, .42, .08), (.56, .62, .05)):
        pezzo(goccia(0, 0, q * 2, q * 1.2, 90), "verde" if u < 0 else "celeste", .03, .02, x=x + u, y=v)
    piatta("ecciù!", KNEWAVE, x + .04, .66, .012, .52, .16, pittura("carminio", 0))
    scritta("nero", "carminio", LILITA, "Susciamaki", "sushi · cucina giapponese")


@insegna("casarano_donna_co_gnata")
def f():
    """Abbigliamento: le due cognate schiena contro schiena, con lo stesso identico vestito."""
    strada((3.2, 1.9))
    for s in (-1, 1):
        x = -.90 + s * .32
        for e in (-1, 1):
            asse(x + e * .07, -.72, .05, .26, "salmone", .06, .03, .02)
            duro([(x + e * .07 - .05, -.82), (x + e * .07 + .05 + .04 * s, -.82), (x + e * .07 + .04, -.76), (x + e * .07 - .04, -.76)], "nero", .07, .035, .01)
        z = duro([(x - .13, .26), (x + .13, .26), (x + .10, -.06), (x + .28, -.62), (x - .28, -.62), (x - .10, -.06)], "carminio", .10, .03, .03)
        for u, v in ((-.05, .14), (.06, .04), (-.02, -.18), (.10, -.26), (-.10, -.34), (.04, -.44), (-.16, -.52), (.18, -.50)):
            disco(x + u, v, .028, "bianco", .003, z, .001)
        striscia([(x + s * .13, .20), (x + s * .26, .0), (x + s * .12, -.10)], .065, "salmone", .06, .05)
        disco(x + s * -.02, .62, .20, "marrone" if s < 0 else "giallo", .09, .025)
        disco(x - s * .10, .80, .09, "marrone" if s < 0 else "giallo", .09, .026)
        zt = molle([(x - .14, .60), (x, .66), (x + .14, .60), (x + .13, .40), (x, .28), (x - .13, .40)], "salmone", .10, .05)
        for e in (-1, 1):
            segno([(x + e * .06 - .03, .50 + .012 * s * e), (x + e * .06 + .03, .50 + .012 * s * e)], .018, pittura("nero", 0), zt)
        segno([(x - .05, .38), (x, .40), (x + .05, .38)], .018, pittura("carminio", 0), zt)
    scritta("bosco", "crema", OLEO, ("Donna", "& Co.Gnata"), "moda donna · uomo", x=.80, w=1.28)


@insegna("casarano_sfizi_senza_vizi")
def f():
    """Ristorante: la polpetta angioletto sulla forchetta, e la salsiccia diavoletto che la tenta."""
    strada((3.2, 1.75))
    x = -.90
    ac = metallo("acciaio", .05, .1, .08)
    a = x - .25
    for s in (-1, 1):
        for k in range(3):
            uovo(a + s * (.25 + .02 * k), .20 - .07 * k, .15 - .02 * k, .055, "bianco", .05, .02 + .002 * k, s * (26 - 22 * k))
    z = disco(a, .10, .25, granuloso((.56, .32, .16), (.40, .20, .10), 10, .010, .7), .13, .05)
    viso(a, .12, .09, .046, z, "crema")
    anello(a, .48, .17, .030, metallo("oro", .08, .1, .08), .03, .05, .34)
    for u in (-.09, 0, .09):
        asse(a + u, -.22, .034, .20, ac, .05, .05, .012)
    asse(a, -.34, .24, .10, ac, .05, .05, .04)
    asse(a, -.60, .07, .46, ac, .05, .05, .03)
    b = x + .36
    striscia([(b - .06, -.60), (b + .12, -.28), (b + .04, .08), (b - .04, .30)], .25, "mattone", .13, .04)
    disco(b - .05, .32, .125, "mattone", .13, .041)
    disco(b - .07, -.62, .125, "mattone", .13, .041)
    occhi(b - .03, .24, .065, .040, .175, (-.012, 0))
    segno([(b - .10, .12), (b - .02, .09), (b + .06, .14)], .020, pittura("crema", 0), .174)
    for s in (-1, 1):
        pezzo([(b - .05 + s * .04, .40), (b - .05 + s * .12, .36), (b - .05 + s * .16, .58)], "carminio", .06, .06)
    filo([(b - .06, -.70), (b + .16, -.76), (b + .30, -.60)], .016, "carminio", .05)
    pezzo([(b + .24, -.62), (b + .38, -.62), (b + .32, -.46)], "carminio", .05, .04)
    scritta("crema", "carminio", SANSITA, ("Sfizi", "senza Vizi"), "cucina di casa", x=.78, w=1.32, cn="carminio", c2="bosco", cm="marrone")


@insegna("casarano_corallina")
def f():
    """Borse: la borsa di corallo rosso col pesciolino che ci ha fatto casa."""
    strada((3.2, 1.9))
    x = -.90
    co = liscio((.86, .18, .12), .12, .8, .1)
    rami = (((-.34, .02), (-.40, .34), (-.24, .58), (.02, .68), (.26, .56), (.40, .32), (.34, .02)),)
    for p in rami:
        striscia([(x + u, v) for u, v in p], .08, co, .08, .04)
    for p in (((-.37, .30), (-.54, .40), (-.56, .56)), ((-.24, .56), (-.34, .74), (-.28, .84)), ((.10, .66), (.16, .80), (.10, .86)), ((.38, .34), (.56, .44), (.54, .62)), ((.28, .54), (.42, .68), (.40, .80))):
        striscia([(x + u, v) for u, v in p], .055, co, .07, .042)
        disco(x + p[-1][0], p[-1][1], .038, co, .07, .0425)
    z = duro([(x - .50, .04), (x + .50, .04), (x + .58, -.72), (x - .58, -.72)], "acqua", .14, .04, .08)
    for s in (-1, 1):
        for p in (((.44, -.66), (.36, -.40), (.44, -.16)), ((.38, -.44), (.26, -.32), (.28, -.18)), ((.40, -.30), (.50, -.20), (.48, -.08))):
            striscia([(x + s * u, v) for u, v in p], .05, co, .024, z - .002)
    pe = molle([(x - .22, -.34), (x - .04, -.20), (x + .16, -.24), (x + .24, -.34), (x + .16, -.44), (x - .04, -.48)], "giallo", .05, z)
    pezzo([(x - .18, -.34), (x - .34, -.22), (x - .30, -.34), (x - .34, -.46)], "arancio", .03, z + .002)
    for u in (-.02, .07):
        striscia([(x + u, -.23), (x + u + .02, -.34), (x + u, -.45)], .028, "bianco", .003, pe)
    disco(x + .16, -.30, .024, "nero", .003, pe, .001)
    asse(x, .00, .96, .05, metallo("oro", .1, .1, .08), .15, .04, .02)
    scritta("petrolio", "salmone", YESEVA, "Corallina", "borse · accessori", cn="crema", cm="salmone")


@insegna("casarano_preziosina")
def f():
    """Gioielleria: la gallina Preziosina, che cova l'uovo con l'orologio dentro: segna l'ora dell'uovo."""
    strada((3.2, 1.9))
    x = -.84
    for k, g in enumerate((150, 130, 112)):
        striscia([(x - .30, .10), (x - .30 + .40 * math.cos(math.radians(g)), .10 + .56 * math.sin(math.radians(g)))], .13, ("carminio", "arancio", "giallo")[k], .07, .03 + .003 * k, True)
    z = molle([(x - .46, .12), (x - .10, .08), (x + .10, .30), (x + .14, .60), (x + .34, .66), (x + .46, .44), (x + .44, .00), (x + .24, -.28), (x - .20, -.30), (x - .44, -.14)], "crema", .13, .04)
    for u, v in ((.20, .70), (.30, .74), (.39, .68)):
        disco(x + u, v, .060, "carminio", .07, .05)
    pezzo([(x + .42, .56), (x + .60, .48), (x + .43, .42)], "giallo", .06, .07)
    uovo(x + .43, .34, .04, .07, "carminio", .05, .09)
    occhi(x + .32, .54, .0001, .05, z, (.012, 0))
    molle([(x - .28, .02), (x + .04, .06), (x + .14, -.08), (x - .02, -.20), (x - .22, -.16)], "sabbia", .03, z - .004)
    for k in range(9):
        striscia([(x - .46 + .11 * k, -.30 - .03 * (k % 2)), (x - .34 + .10 * k, -.44 + .03 * (k % 2))], .035, "ocra", .05, .05, True)
    oro = metallo("oro", .06, .1, .08)
    zu = uovo(x + .02, -.58, .24, .29, oro, .12, .07)
    sagomato([poligono(40, .15)], .006, pittura("bianco", 0), zu, .002, x + .02, -.60)
    for k in range(12):
        disco(x + .02 + .122 * math.cos(math.radians(30 * k)), -.60 + .122 * math.sin(math.radians(30 * k)), .009, "nero", .002, zu + .006, .0005)
    filo([(x + .02, -.60), (x + .02, -.51)], .008, "nero", zu + .010, True)
    filo([(x + .02, -.60), (x + .08, -.63)], .008, "nero", zu + .010, True)
    scritta("cacao", "ocra", PLAYBALL, "Preziosina", "gioielli · orologi", legno=True)


@insegna("casarano_dosetto")
def f():
    """Caffè: il dosatore del caffè macinato con la levetta al posto del naso: uno scatto, una tazzina."""
    strada((3.2, 1.9))
    x = -.90
    molle([(x - .30, .84), (x + .30, .84), (x + .22, .46), (x - .22, .46)], liscio((.84, .90, .90), .04, 1., 0), .10, .03)
    duro([(x - .25, .74), (x + .25, .74), (x + .19, .50), (x - .19, .50)], granuloso((.28, .15, .08), (.16, .08, .04), 9, .016, .6), .012, .132, .03)
    asse(x, .44, .50, .08, metallo("acciaio", .08, .1, .08), .13, .03, .03)
    z = asse(x, .12, .62, .58, "carminio", .15, .03, .12)
    occhi(x, .22, .15, .065, z, (0, -.010))
    asse(x, .10, .09, .07, metallo("acciaio", .08, .1, .08), .05, z, .02)
    filo([(x, .10), (x + .30, .08), (x + .54, .04)], .022, metallo("acciaio", .08, .1, .08), z + .05, True)
    disco(x + .56, .035, .055, "nero", .07, z + .01)
    segno([(x - .12, -.04), (x, -.09), (x + .12, -.04)], .026, pittura("crema", 0), z)
    duro([(x - .12, -.16), (x + .12, -.16), (x + .06, -.30), (x - .06, -.30)], metallo("acciaio", .08, .1, .08), .10, .04, .02)
    for u, v in ((-.03, -.36), (.03, -.40), (0, -.34)):
        disco(x + u, v, .018, "cacao", .03, .08)
    tazza(x, -.60, .22, "bianco", .05)
    uovo(x, -.80, .36, .05, "bianco", .09, .04)
    scritta("petrolio", "crema", PAYTONE, "Dosetto", "caffè · cornetti · pasticciotti")


@insegna("casarano_l_auretta")
def f():
    """Lavanderia: l'arietta col fiato lungo: una nuvola soffia e i calzini vanno in fila nel vento."""
    strada((3.2, 1.8))
    x = -1.02
    for k, (u, v, q) in enumerate(((-.24, .16, .20), (-.08, .36, .24), (.16, .30, .22), (.22, .06, .20), (0, .02, .24), (-.16, -.02, .18))):
        disco(x + u, v, q, "bianco", .11, .03 + .002 * k)
    z = disco(x, .16, .22, "bianco", .12, .04)
    occhi(x + .02, .26, .09, .050, z, (.018, 0))
    for s in (-1, 1):
        disco(x + .02 + s * .17, .14, .050, "rosa", .003, z, .001)
    disco(x + .08, .09, .055, "azzurro", .03, z - .01)
    for v0, v1, l in ((.14, .36, 2.0), (.04, .02, .7), (-.02, -.24, .8)):
        filo([(x + .36, v0), (x + .36 + l * .35, (v0 + v1) / 2 + .05), (x + .36 + l * .7, v1), (x + .36 + l, v1 + .05)], .014, "celeste", .03)
    for k, (c, c2) in enumerate((("carminio", "crema"), ("giallo", "blu"), ("verde", "crema"), ("viola", "giallo"))):
        u, v, g = -.38 + .46 * k, .62 + .05 * (k % 2), -18 + 10 * (k % 2)
        a = gi(raccorda([(-.07, .16), (.07, .16), (.07, -.02), (.22, -.06), (.22, -.17), (-.01, -.17), (-.07, -.10)], .03))
        zz = pezzo(a, c, .06, .04, x=u, y=v, gradi=g + 30)
        pezzo(rett(.15, .05, .01), c2, .066, .0395, .012, x=u - .14 * math.sin(math.radians(g + 30)), y=v + .14 * math.cos(math.radians(g + 30)), gradi=g + 30)
    for k in range(3):
        disco(x - .20 + .20 * k, -.50 - .10 * (k % 2), .06 + .02 * (k == 1), liscio((.80, .92, .96), .03, 1., 0), .05, .02)
    scritta("celeste", "bianco", PARISIENNE, "L'Auretta", "lavaggio · stiro", y=-.34, x=.64, w=1.56, cn="blu", cm="blu")


@insegna("casarano_soffitta_allagata")
def f():
    """Libreria: la soffitta col tetto a punta e l'acqua a mezza parete: i libri hanno imparato a nuotare."""
    strada((3.2, 1.6))
    x = -.84
    duro([(x - .60, .16), (x + .60, .16), (x + .60, -.72), (x - .60, -.72)], "sabbia", .05, .012, .01)
    z = duro([(x - .54, .12), (x + .54, .12), (x, .58)], "sabbia", .05, .0125, .01)
    for s in (-1, 1):
        striscia([(x, .68), (x + s * .62, .15)], .10, legno("scuro"), .12, .02, True)
    disco(x, .28, .12, "celeste", .012, z)
    for g in (0, 90):
        asse(x, .28, .24, .020, legno("scuro"), .010, z + .012, .004, g)
    for k, (u, v, g, c) in enumerate(((-.32, -.06, 12, "carminio"), (.06, .00, -8, "verde"), (.38, -.08, 16, "giallo"))):
        zl = asse(x + u, v, .30, .24, c, .07, .07, .02, g)
        asse(x + u, v - .11, .28, .03, "crema", .060, .075, .004, g)
        viso(x + u, v + .03, .06, .034, zl, "nero" if c == "giallo" else "crema")
    ac = liscio((.16, .48, .66), .04, .9, 0)
    p = [(x - .56 + .07 * k, -.20 + .035 * (-1) ** k) for k in range(17)]
    pezzo(curva(p, False, 6) + [(x + .56, -.68), (x - .56, -.68)], ac, .11, .05, .014)
    for v, d in ((-.36, 0), (-.52, .08)):
        for k in range(3):
            filo([(x - .40 + .32 * k + d, v), (x - .33 + .32 * k + d, v + .03), (x - .26 + .32 * k + d, v), (x - .19 + .32 * k + d, v + .03)], .010, "celeste", .162)
    scritta("petrolio", "crema", YESEVA, ("Soffitta", "Allagata"), "libri · eventi", y=0, x=.76, w=1.36)


costruisci_tutte()
