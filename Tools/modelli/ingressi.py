"""
Le porte vere dei posti in cui si entra a piedi dalla strada (Scripts/World/StanzeVere.cs). Per ognuno due modelli in Props/:

    ingresso_<tipo>   quello che sta fermo: facciata, vetri, spallette del muro, soglia
    anta_<tipo>       una sola anta, coi cardini nell'origine e larga verso +X: il gioco la gira (e la ripete specchiata se sono due)

    tipi: sala (sale SalentoBet), tabacchi, ferramenta, putea, radio, boutique, barbiere (Galatina), uvs e uvs_kids (la catena di vestiti), caserma (Carabinieri di Galatina), casa (Via Quarto); vetrina (Bar Sport e Pasticceria De Paolis) e portone (nonna Tetta), masseria, cantina e studio (Masseria Li Ragni), solo le ante:
           il resto è nel modello del luogo; dell'officina solo le spallette, la serranda è serranda_1

Convenzioni: facciata a y = 0, strada a -Y, stanza a +Y, x a destra guardando la facciata, pavimento della stanza a z = 0. Le misure sono quelle
di StanzeVere.cs (vano, cardini, filo): si cambiano insieme. Le stanze dietro si aprono con apri_stanze.py.

    blender -b --python Tools/modelli/ingressi.py
"""
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _comune  # noqa: E402
import negozio as N  # noqa: E402
import sala_slot as S  # noqa: E402
from _comune import box, cilindro, esporta_prop, materiale, nuova_scena, srgb, uv_cubo  # noqa: E402

SOTTO = -0.45                 # le soglie scendono sotto il marciapiede, dove la strada è in discesa


def tavolozza():
    c = {"antracite": (52, 53, 60), "nero": (26, 26, 30), "rosso": (196, 30, 40), "acciaio": (146, 148, 154), "cromo": (164, 168, 176), "fumo": (44, 50, 58), "verde": (38, 74, 58), "verde_scuro": (28, 56, 44),
         "ottone": (196, 152, 72), "bianco": (238, 236, 228), "ferro": (58, 54, 50), "salvia": (68, 94, 80), "celeste": (59, 102, 112), "turchese": (38, 79, 105), "blu_radio": (36, 72, 132), "petrolio": (20, 92, 100), "bordo": (112, 26, 36), "ardesia": (47, 46, 48), "azzurro": (70, 142, 208), "blu_arma": (22, 36, 84)}
    M = {k: materiale("ing_" + k, srgb(*v)) for k, v in c.items()}
    for k, t in (("cartelli", "sala_cartelli"), ("noce", "tab_noce"), ("conci", "tab_conci"), ("marmo", "tab_marmo"), ("intonaco", "tab_intonaco"), ("legno", "ing_legno"), ("rovere", "put_rovere"), ("barbiere", "bar_fogli")):
        M[k] = N.tex("ing_t_" + k, t)
    M["vetro"] = materiale("vetro_chiaro", srgb(205, 225, 232), 0.1)
    return M


def pezzo(x0, x1, y0, y1, z0, z1, mat, metri=None):
    o = box("pezzo", ((x0 + x1) / 2, (y0 + y1) / 2, z0), (x1 - x0, y1 - y0, z1 - z0), mat)
    o["spigoli"] = True
    if mat.get("tex"):
        uv_cubo(o, metri or 1.0)
    return o


def spallette(M, x0, x1, alto, y0, y1, mat, soglia="marmo", spesso=0.03):
    """Il taglio nel muro attorno al vano, dalla facciata alla stanza, e la soglia."""
    pezzo(x0 - spesso, x0, y0, y1, SOTTO, alto, mat)
    pezzo(x1, x1 + spesso, y0, y1, SOTTO, alto, mat)
    pezzo(x0 - spesso, x1 + spesso, y0, y1, alto, alto + spesso, mat)
    if soglia:
        pezzo(x0, x1, y0 - 0.06, y1 + 0.02, SOTTO, 0.004, M[soglia])


def ingresso_sala(M):
    spallette(M, -1.0, 1.0, 2.45, -0.1, 0.31, M["antracite"])
    for s in (-1, 1):
        a, b = sorted((s * 1.0, s * 3.05))
        pezzo(a, b, -0.06, 0.0, SOTTO, 0.55, M["antracite"])            # zoccolo
        pezzo(a, b, -0.06, 0.0, 2.3, 2.5, M["antracite"])
        pezzo(a, b, -0.075, -0.06, 0.55, 0.59, M["rosso"])
        pezzo(a, b, -0.075, -0.06, 2.26, 2.3, M["rosso"])
        pezzo(a, b, -0.02, 0.0, 0.55, 2.3, M["fumo"])                   # la vetrina: pellicola scura, da fuori non si vede chi gioca
        for x, l in ((1.0, 0.14), (2.0, 0.07), (2.93, 0.12)):
            p, q = sorted((s * x, s * (x + l)))
            pezzo(p, q, -0.1, 0.0, SOTTO, 2.5, M["antracite"])
    for x, che in ((-2.5, "diciotto"), (-1.57, "vincite"), (1.57, "gioca"), (2.5, "torneo")):
        N_figura(M, che, (x, -0.024, 1.43), 0.84, "-y")
    pezzo(-1.03, 1.03, -0.1, 0.0, 2.45, 2.5, M["antracite"])


def N_figura(M, nome, centro, l, verso):
    return S.figura({"cartelli": M["cartelli"]}, nome, centro, l, verso)


def anta_sala(M):
    l, h = 0.97, 2.42
    for x0, x1, z0, z1 in ((0, 0.07, 0.01, h), (l - 0.07, l, 0.01, h), (0.07, l - 0.07, 0.01, 0.16), (0.07, l - 0.07, h - 0.1, h)):
        pezzo(x0, x1, -0.022, 0.022, z0, z1, M["acciaio"])
    pezzo(0.07, l - 0.07, -0.008, 0.008, 0.16, h - 0.1, M["fumo"])
    for y, v in ((-0.011, "-y"), (0.011, "+y")):
        N_figura(M, "targa", (l / 2, y, 1.75), 0.8, v)
        N_figura(M, "virtuali", (l / 2, y, 0.36), 0.8, v)
        s = -1 if y < 0 else 1
        cilindro("maniglione", (l - 0.15, s * 0.07, 0.82), 0.017, 0.75, M["cromo"], lati=8)
        for z in (0.9, 1.46):
            pezzo(l - 0.16, l - 0.14, min(s * 0.01, s * 0.07), max(s * 0.01, s * 0.07), z, z + 0.02, M["cromo"])


def ingresso_tabacchi(M):
    noce, x0, x1 = M["noce"], 0.5, 2.4
    spallette(M, -0.5, 0.5, 2.3, -0.05, 0.1, noce)
    for s in (-1, 1):
        a, b = sorted((s * x0, s * 3.05))
        pezzo(a, b, -0.05, 0.0, SOTTO, 0.14, M["marmo"])
        pezzo(a, b, -0.05, 0.0, 0.14, 0.58, noce)                       # sotto la vetrina: pannelli di legno
        for k in range(3):
            c = s * (x0 + 0.5 + k * 0.78)
            pezzo(c - 0.3, c + 0.3, -0.07, -0.05, 0.22, 0.5, noce, 0.7)
        p, q = sorted((s * x0, s * x1))
        pezzo(p, q, -0.1, 0.1, 0.56, 0.61, M["marmo"])                  # davanzale
        pezzo(p, q, -0.05, 0.06, 2.24, 2.5, noce)
        for x, l in ((0.5, 0.07), (1.42, 0.05), (2.35, 0.07)):
            u, v = sorted((s * x, s * (x + l)))
            pezzo(u, v, -0.05, 0.04, 0.61, 2.26, noce)
        N.quadro("vetro", (s * 1.45, 0.0, 1.43), 1.8, 1.64, M["vetro"], "-y")
        N.quadro("vetro", (s * 1.45, 0.004, 1.43), 1.8, 1.64, M["vetro"], "+y")
        u, v = sorted((s * 2.42, s * 3.05))                             # le lesene ai capi
        pezzo(u, v, -0.05, 0.0, 0.58, 2.5, noce)
        pezzo(min(s * 2.52, s * 2.95), max(s * 2.52, s * 2.95), -0.07, -0.05, 0.72, 2.3, noce, 0.7)
        pezzo(*sorted((s * 2.4, s * 2.425)), 0.0, 0.1, 0.56, 2.3, noce)
    pezzo(-0.53, 0.53, -0.05, 0.06, 2.3, 2.5, noce)


def anta_tabacchi(M):
    l, h, noce = 0.97, 2.28, M["noce"]
    for x0, x1, z0, z1 in ((0, 0.085, 0.01, h), (l - 0.085, l, 0.01, h), (0.085, l - 0.085, 0.01, 0.4), (0.085, l - 0.085, 1.02, 1.09), (0.085, l - 0.085, h - 0.09, h)):
        pezzo(x0, x1, -0.022, 0.022, z0, z1, noce)
    N.quadro("vetro", (l / 2, -0.002, 1.3), l - 0.16, 1.8, M["vetro"], "-y")
    N.quadro("vetro", (l / 2, 0.002, 1.3), l - 0.16, 1.8, M["vetro"], "+y")
    for s in (-1, 1):
        pezzo(l - 0.065, l - 0.035, min(0, s * 0.07), max(0, s * 0.07), 1.03, 1.06, M["ottone"])
        pezzo(l - 0.17, l - 0.035, min(s * 0.055, s * 0.075), max(s * 0.055, s * 0.075), 1.03, 1.06, M["ottone"])


def ingresso_ferramenta(M):
    """La stessa vetrina del tabacchi, di legno verde."""
    ingresso_tabacchi({**M, "noce": M["salvia"]})


def anta_ferramenta(M):
    anta_tabacchi({**M, "noce": M["salvia"]})


def ingresso_putea(M):
    """E quella dell'alimentari di Nardò, di rovere chiaro come l'insegna."""
    ingresso_tabacchi({**M, "noce": M["rovere"]})


def anta_putea(M):
    anta_tabacchi({**M, "noce": M["rovere"]})


def ingresso_radio(M):
    """Radio Grecìa, a Corigliano: blu."""
    ingresso_tabacchi({**M, "noce": M["blu_radio"]})


def anta_radio(M):
    anta_tabacchi({**M, "noce": M["blu_radio"]})


def ingresso_boutique(M):
    """Abbigliamento Cielo, a Galatina: petrolio."""
    ingresso_tabacchi({**M, "noce": M["petrolio"]})


def anta_boutique(M):
    anta_tabacchi({**M, "noce": M["petrolio"]})


def ingresso_barbiere(M):
    """Il salone di Mesciu Rafeli, a Galatina: bordò, col palo a strisce che sporge accanto alla porta e gli orari sulla lesena."""
    import barbiere_texture as BT
    ingresso_tabacchi({**M, "noce": M["bordo"]})

    def riq(nome):
        x, y, w, h = BT.POSTI[nome]
        return (x + 0.6) / 1024, 1 - (y + h - 0.6) / 512, (x + w - 0.6) / 1024, 1 - (y + 0.6) / 512
    u0, v0, u1, v1 = riq("palo")
    px, py = -2.735, -0.27
    for z in (1.5, 2.16):
        pezzo(px - 0.015, px + 0.015, py, -0.06, z - 0.012, z + 0.012, M["cromo"])
        pezzo(px - 0.05, px + 0.05, -0.085, -0.07, z - 0.05, z + 0.05, M["cromo"])
        N.tornito("palo_coppa", [(0.03, z - 0.045), (0.082, z - 0.02), (0.085, z + 0.02), (0.07, z + 0.035)], M["cromo"], N.T(px, py, 0), 20)
    N.tornito("palo", [(0.066, 1.52), (0.066, 2.14)], M["barbiere"], N.T(px, py, 0), 22, (u0, v0, u1 - u0, v1 - v0))
    N.palla("palo_palla", (px, py, 2.25), 0.068, M["bianco"], 1, 16, 10)
    N.quadro("orari", (2.735, -0.074, 1.62), 0.38, 0.285, M["barbiere"], "-y", riq("orari"))


def anta_barbiere(M):
    anta_tabacchi({**M, "noce": M["bordo"]})


def ingresso_uvs(M):
    """La catena di vestiti (Galatina, Maglie, Nardò, Casarano): ardesia, come la lastra dell'insegna."""
    ingresso_tabacchi({**M, "noce": M["ardesia"]})


def anta_uvs(M):
    anta_tabacchi({**M, "noce": M["ardesia"], "ottone": M["cromo"]})


def ingresso_uvs_kids(M):
    """E quelli per bambini (Copertino, Galatone, Tricase): l'azzurro della prima tessera."""
    ingresso_tabacchi({**M, "noce": M["azzurro"]})


def anta_uvs_kids(M):
    anta_tabacchi({**M, "noce": M["azzurro"], "ottone": M["cromo"]})


def ingresso_caserma(M):
    """Il portone della Compagnia dei Carabinieri di Galatina: gli stipiti di marmo li ha già il palazzo (caserme.py), qui il taglio nel muro e il telaio."""
    spallette(M, -1.0, 1.0, 2.42, -0.02, 0.31, M["marmo"])
    for s in (-1, 1):
        pezzo(*sorted((s * 0.985, s * 1.0)), 0.2, 0.31, 0.0, 2.42, M["blu_arma"])


def anta_caserma(M):
    """Un'anta a vetri, blu, col maniglione: due fanno il portone."""
    l, h, m = 0.975, 2.40, M["blu_arma"]
    for x0, x1, z0, z1 in ((0, 0.08, 0.01, h), (l - 0.08, l, 0.01, h), (0.08, l - 0.08, 0.01, 0.34), (0.08, l - 0.08, 1.0, 1.08), (0.08, l - 0.08, h - 0.09, h)):
        pezzo(x0, x1, -0.022, 0.022, z0, z1, m)
    N.quadro("vetro", (l / 2, -0.002, 1.33), l - 0.15, 2.0, M["vetro"], "-y")
    N.quadro("vetro", (l / 2, 0.002, 1.33), l - 0.15, 2.0, M["vetro"], "+y")
    for s in (-1, 1):
        cilindro("maniglione", (l - 0.13, s * 0.065, 0.85), 0.016, 0.55, M["cromo"], lati=8)
        for z in (0.92, 1.28):
            pezzo(l - 0.138, l - 0.122, *sorted((s * 0.02, s * 0.065)), z, z + 0.018, M["cromo"])


def ingresso_casa(M):
    """Il vano in strada va da -3,35 a -2,05; la stanza, più in là per via del cortile, comincia a -2,99: in mezzo una spalla di conci con la buca delle lettere."""
    a, b = -2.99, -1.985
    pezzo(-3.36, a, 0.03, 0.36, SOTTO, 2.36, M["conci"])
    pezzo(b, -1.95, 0.03, 0.36, SOTTO, 2.36, M["conci"])
    pezzo(a, b, 0.03, 0.36, 2.21, 2.36, M["conci"])
    pezzo(-3.35, -2.05, -0.02, 0.37, SOTTO, 0.004, M["marmo"])
    pezzo(-3.29, -3.06, 0.0, 0.03, 1.15, 1.47, M["verde"])              # buca delle lettere, campanello
    pezzo(-3.26, -3.09, -0.006, 0.0, 1.38, 1.41, M["nero"])
    pezzo(-3.21, -3.14, 0.012, 0.03, 1.6, 1.7, M["ottone"])
    N.palla("campanello", (-3.175, 0.01, 1.65), 0.013, M["bianco"], 1, 8, 5)


def anta_casa(M):
    l, h, v = 0.5, 2.19, M["verde"]
    pezzo(0.0, l, -0.016, 0.016, 0.01, h, v)
    for s in (-1, 1):
        y0, y1 = sorted((s * 0.016, s * 0.028))
        for z0, z1 in ((0.1, 0.62), (0.72, 1.28), (1.38, 2.08)):        # le specchiature: cornice in rilievo, campo più scuro
            for p in ((0.06, 0.09, z0, z1), (l - 0.09, l - 0.06, z0, z1), (0.09, l - 0.09, z0, z0 + 0.03), (0.09, l - 0.09, z1 - 0.03, z1)):
                pezzo(p[0], p[1], y0, y1, p[2], p[3], v)
            pezzo(0.09, l - 0.09, *sorted((s * 0.016, s * 0.019)), z0 + 0.03, z1 - 0.03, M["verde_scuro"])
        N.palla("pomello", (l - 0.035, s * 0.05, 1.02), 0.03, M["ottone"], 1, 10, 6)


def ingresso_officina(M):
    spallette(M, -1.8, 1.8, 2.45, 0.0, 0.31, M["intonaco"], soglia=None)


def anta_vetrina(M):
    """Porta a vetri di legno del Bar Sport e della pasticceria: le misure di interni.anta_vetri."""
    l, h, m = 0.885, 2.115, M["legno"]
    for x0, x1, z0, z1, y in ((0, 0.085, 0.012, h, 0.022), (l - 0.085, l, 0.012, h, 0.022), (0.085, l - 0.085, 0.012, 0.13, 0.02), (0.085, l - 0.085, 0.63, 0.72, 0.02),
                              (0.085, l - 0.085, 1.44, 1.48, 0.02), (0.085, l - 0.085, h - 0.1, h, 0.02), (0.085, l - 0.085, 0.13, 0.63, 0.01)):
        pezzo(x0, x1, -y, y, z0, z1, m)
    N.quadro("vetro", (l / 2, -0.002, 1.37), l - 0.16, 1.3, M["vetro"], "-y")
    N.quadro("vetro", (l / 2, 0.002, 1.37), l - 0.16, 1.3, M["vetro"], "+y")
    for s in (-1, 1):
        pezzo(0.15, l - 0.15, *sorted((s * 0.01, s * 0.02)), 0.18, 0.57, m)
        cilindro("maniglione", (l - 0.045, s * 0.06, 0.79), 0.012, 0.3, M["ottone"], lati=8)
        for z in (0.81, 1.06):
            pezzo(l - 0.053, l - 0.037, *sorted((0.0, s * 0.06)), z, z + 0.016, M["ottone"])


def anta_portone(M):
    """Il portone di legno di casa di nonna Tetta: tre specchiature per anta, pomello di ottone."""
    l, h, m = 0.705, 2.015, M["legno"]
    pezzo(0.0, l, -0.03, 0.03, 0.012, h, m)
    for s in (-1, 1):
        for z0, z1 in ((0.16, 0.74), (0.84, 1.34), (1.44, 1.92)):
            pezzo(0.1, l - 0.1, *sorted((s * 0.03, s * 0.045)), z0, z1, m)
            pezzo(0.16, l - 0.16, *sorted((s * 0.045, s * 0.056)), z0 + 0.06, z1 - 0.06, m)
        N.palla("pomello", (l - 0.05, s * 0.07, 1.09), 0.032, M["ottone"], 1, 10, 6)


def tavole(M, l, h):
    """Un'anta della masseria: tavole in piedi, tre bandelle di ferro coi chiodi, traverse dalla parte di dentro, l'anello per tirarla."""
    n = round(l / 0.2)
    for i in range(n):
        y = 0.025 if i % 2 else 0.021
        pezzo(l * i / n, l * (i + 1) / n, -y, y, 0.012, h, M["legno"])
    for z in (0.34, 1.10, 1.94):
        for s in (-1, 1):
            pezzo(0.0, l - 0.10, *sorted((s * 0.02, s * 0.030)), z, z + 0.055, M["ferro"])
            for i in range(n - 1):
                pezzo(l * (i + 0.5) / n - 0.011, l * (i + 0.5) / n + 0.011, *sorted((s * 0.030, s * 0.036)), z + 0.016, z + 0.038, M["ferro"])
    for s in (-1, 1):
        pezzo(l - 0.125, l - 0.055, *sorted((s * 0.02, s * 0.032)), 0.90, 1.07, M["ferro"])
        for x0, x1, z0, z1 in ((l - 0.13, l - 0.05, 0.86, 0.876), (l - 0.13, l - 0.05, 0.96, 0.976), (l - 0.13, l - 0.114, 0.86, 0.976), (l - 0.066, l - 0.05, 0.86, 0.976)):
            pezzo(x0, x1, *sorted((s * 0.034, s * 0.048)), z0, z1, M["ferro"])


def anta_masseria(M):
    """I portoni sotto gli archi del salone della Masseria Li Ragni."""
    tavole(M, 1.21, 2.255)


def anta_cantina(M):
    """La porta grande della cantina, nell'ala della masseria."""
    tavole(M, 1.49, 2.265)


def anta_studio(M):
    """La porta a vetri dello studio di Scrascia, in cima alla scala: le misure di interni.anta_vetri."""
    l, h, m = 0.61, 2.235, M["legno"]
    for x0, x1, z0, z1, y in ((0, 0.085, 0.012, h, 0.022), (l - 0.085, l, 0.012, h, 0.022), (0.085, l - 0.085, 0.012, 0.13, 0.02), (0.085, l - 0.085, 0.63, 0.72, 0.02),
                              (0.085, l - 0.085, 1.52, 1.56, 0.02), (0.085, l - 0.085, h - 0.1, h, 0.02), (0.085, l - 0.085, 0.13, 0.63, 0.01)):
        pezzo(x0, x1, -y, y, z0, z1, m)
    N.quadro("vetro", (l / 2, -0.002, 1.43), l - 0.16, 1.42, M["vetro"], "-y")
    N.quadro("vetro", (l / 2, 0.002, 1.43), l - 0.16, 1.42, M["vetro"], "+y")
    for s in (-1, 1):
        pezzo(0.15, l - 0.15, *sorted((s * 0.01, s * 0.02)), 0.18, 0.57, m)
        cilindro("maniglione", (l - 0.045, s * 0.06, 0.79), 0.012, 0.3, M["ottone"], lati=8)
        for z in (0.81, 1.06):
            pezzo(l - 0.053, l - 0.037, *sorted((0.0, s * 0.06)), z, z + 0.016, M["ottone"])


def riquadri(M, l, h, m, quadri, z0=0.012, sp=0.022, pomo="ottone", bordo=0.09):
    """Un'anta a specchiature rilevate da tutte e due le parti, col pomo."""
    pezzo(0.0, l, -sp, sp, z0, h, M[m])
    for s in (-1, 1):
        for a, b in quadri:
            pezzo(bordo, l - bordo, *sorted((s * sp, s * (sp + 0.014))), a, b, M[m])
            pezzo(bordo + 0.05, l - bordo - 0.05, *sorted((s * (sp + 0.014), s * (sp + 0.026))), a + 0.05, b - 0.05, M[m])
        cilindro("gambo", (l - 0.05, s * (sp + 0.02), 1.03), 0.012, 0.03, M[pomo], lati=6)
        N.palla("pomo", (l - 0.05, s * (sp + 0.045), 1.045), 0.030, M[pomo], 1, 10, 6)


def anta_avvocato(M):
    """Il portone di noce dello studio Carrozzo, a Lecce."""
    riquadri(M, 1.12, 2.37, "noce", ((0.19, 0.77), (0.91, 1.43), (1.57, 2.20)), sp=0.035, bordo=0.11)


def anta_cartapesta(M):
    """Il portone verde della bottega della cartapesta."""
    riquadri(M, 1.12, 2.00, "salvia", ((0.12, 0.66), (0.78, 1.26), (1.38, 1.86)))


def anta_bottega(M):
    """La porta piccola della cartapesta, a un'anta sola."""
    riquadri(M, 1.05, 2.285, "salvia", ((0.12, 0.70), (0.84, 1.34), (1.48, 2.12)))


def anta_fornace(M):
    """La porta azzurra della bottega delle ceramiche di Cutrofiano."""
    riquadri(M, 0.88, 2.085, "celeste", ((0.16, 0.90), (1.06, 1.92)))


def anta_cappella(M):
    """La porta turchese della Cappella di San Paolo, a Galatina: quattro specchiature, come nelle foto."""
    riquadri(M, 0.665, 2.588, "turchese", ((0.10, 0.42), (0.52, 1.32), (1.40, 1.70), (1.80, 2.48)))


FATTI = [ingresso_barbiere, anta_barbiere, ingresso_radio, anta_radio, ingresso_boutique, anta_boutique, ingresso_uvs, anta_uvs, ingresso_uvs_kids, anta_uvs_kids, ingresso_caserma, anta_caserma, ingresso_ferramenta, anta_ferramenta, ingresso_putea, anta_putea, ingresso_sala, anta_sala, ingresso_tabacchi, anta_tabacchi, ingresso_casa, anta_casa, ingresso_officina, anta_vetrina, anta_portone, anta_masseria, anta_cantina, anta_studio, anta_avvocato, anta_cartapesta, anta_bottega, anta_fornace, anta_cappella]

if __name__ == "__main__":
    voglio = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []                  # "-- anta_vetrina ...": solo quelli
    for f in FATTI:
        if voglio and f.__name__ not in voglio:
            continue
        nuova_scena()
        _comune._materiali.clear()
        f(tavolozza())
        esporta_prop(f.__name__)
