"""
Apre la porta delle stanze in cui si entra a piedi dalla strada (Scripts/World/StanzeVere.cs): dai modelli Props/<stanza>_interno.json toglie la porta
chiusa, la via disegnata dietro i vetri e la serranda, e fora la parete dove serve. I pezzi tolti vanno in <stanza>_interno_porta.json, che si usa
solo nella Gym, dove la porta resta finta. Le porte vere le fa ingressi.py.

Lo richiamano alla fine gli script delle stanze (tabacchi.py, sala_slot.py, casa_interno.py, officina.py); da solo, senza Blender:

    python3 Tools/modelli/apri_stanze.py [stanza...]

Si può rilanciare: una stanza già aperta resta com'è.
"""
import json
import os
import sys

PROPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Assets", "Salento", "Resources", "Salento", "Props")
CAMPI = (("v", 3), ("n", 3), ("uv", 2), ("uv2", 2), ("c", 3))

# porta: (pezzo di nome del materiale, scatola che deve contenere tutto il pezzo: x0, x1, y0, y1, z0, z1), coordinate di Unity
# fora: (materiale, vano: x0, x1, y1), sulla parete d'ingresso
STANZE = {
    "tabacchi_interno": {"porta": [("neon_strada", (-9, 9, -1, 9, -9, 9)), ("tab_t_noce", (-.51, .51, -.1, 2.295, -3.4, -3.2)), ("tab_nero", (.3, .4, .9, 1.3, -3.4, -3.2)),
                                   ("tab_t_cartelli", (-.2, .2, 1.4, 1.8, -3.4, -3.2))]},
    "sala_slot_interno": {"porta": [(m, (-1.01, 1.01, -.1, 2.46, -6.1, -5.84)) for m in ("sala_antracite", "sala_porta", "sala_cromo", "sala_acciaio", "sala_t_cartelli")],
                          "fora": [("sala_t_intonaco", (-1.0, 1.0, 2.45))]},
    "casa_quarto_interno": {"porta": [(m, (-1.2, 0, -.1, 2.21, -5.1, -4.9)) for m in ("casa_t_portoncino", "casa_verde", "casa_ottone", "casa_nero")]},
    # il cassonetto scende sul vano, che in strada è alto 2,45
    "officina_interno": {"porta": [("off_rollershutter_door", (-9, 9, -1, 9, -9, 9))], "fora": [("off_t_parete", (-1.8, 1.8, 2.45))], "chiaro": (("off_t_parete", 1, 4.45, 2.5), ("off_t_terra", 2, -5.3, 2.2)),
                         "giu": (0.8, [("off_ferro", (-2.2, 2.2, 3.2, 3.7, -6.6, -6)), ("off_t_cartelli", (-1.2, 1.2, 3.2, 3.7, -6.6, -6)), ("off_nero", (2, 2.6, 3.2, 3.7, -6.6, -6))])},
}
STANZE["ferramenta_interno"] = {"porta": [("fer_salvia" if m == "tab_t_noce" else m, dove) for m, dove in STANZE["tabacchi_interno"]["porta"]]}      # stesso guscio, infissi verdi
STANZE["putea_interno"] = {"porta": [("put_t_rovere" if m == "tab_t_noce" else m, dove) for m, dove in STANZE["tabacchi_interno"]["porta"]]}            # e di rovere chiaro
STANZE["radio_interno"] = {"porta": [("rad_blu_radio" if m == "tab_t_noce" else m, dove) for m, dove in STANZE["tabacchi_interno"]["porta"]]}            # blu
STANZE["boutique_interno"] = {"porta": [("bou_petrolio" if m == "tab_t_noce" else m, dove) for m, dove in STANZE["tabacchi_interno"]["porta"]]}            # petrolio
STANZE["barbiere_interno"] = {"porta": [("bar_bordo" if m == "tab_t_noce" else m, dove) for m, dove in STANZE["tabacchi_interno"]["porta"]]}            # bordò
STANZE["uvs_interno"] = {"porta": [("uvs_ardesia" if m == "tab_t_noce" else m, dove) for m, dove in STANZE["tabacchi_interno"]["porta"]]}            # ardesia, come l'insegna


def limiti(p):
    v = p["v"]
    return [f(v[k::3]) for k in range(3) for f in (min, max)]


def dentro(p, s):
    a = limiti(p)
    return all(a[2 * k] >= s[2 * k] and a[2 * k + 1] <= s[2 * k + 1] for k in range(3))


def dividi(poligono, asse, dove, segno):
    """(parte oltre il piano, parte di qua); i vertici sono liste di numeri in fila, i primi tre la posizione."""
    fuori, resto = [], []
    for p, q in zip(poligono, poligono[1:] + poligono[:1]):
        a, b = (p[asse] - dove) * segno, (q[asse] - dove) * segno
        if a >= -1e-6:
            fuori.append(p)
        if a <= 1e-6:
            resto.append(p)
        if (a > 1e-6 and b < -1e-6) or (a < -1e-6 and b > 1e-6):
            t = a / (a - b)
            m = [x + (y - x) * t for x, y in zip(p, q)]
            fuori.append(m)
            resto.append(m)
    return fuori, resto


def area(p):
    s = [0, 0, 0]
    for a, b in zip(p[1:], p[2:]):
        u, w = [a[k] - p[0][k] for k in range(3)], [b[k] - p[0][k] for k in range(3)]
        s = [s[0] + u[1] * w[2] - u[2] * w[1], s[1] + u[2] * w[0] - u[0] * w[2], s[2] + u[0] * w[1] - u[1] * w[0]]
    return sum(x * x for x in s) ** 0.5 / 2


def fora(p, x0, x1, y1):
    campi = [(c, n) for c, n in CAMPI if p.get(c)]
    righe = list(zip(*[p[c][k::n] for c, n in campi for k in range(n)]))
    poligoni = []
    for i in range(0, len(p["t"]), 3):
        resto = [list(righe[j]) for j in p["t"][i:i + 3]]
        pezzi = []
        for asse, dove, segno in ((0, x0, -1), (0, x1, 1), (1, y1, 1)):
            fuori, resto = dividi(resto, asse, dove, segno)
            if len(fuori) > 2 and area(fuori) > 1e-6:
                pezzi.append(fuori)
            if len(resto) < 3 or area(resto) < 1e-6:
                resto = None
                break
        poligoni += pezzi if resto else [[list(righe[j]) for j in p["t"][i:i + 3]]]
    nuovi, t = [], []
    for q in poligoni:
        k = len(nuovi)
        nuovi += q
        for j in range(2, len(q)):
            t += [k, k + j - 1, k + j]
    unici, dove = {}, []
    for r in nuovi:
        r = tuple(round(x, 4) for x in r)
        dove.append(unici.setdefault(r, len(unici)))
    o = 0
    for c, n in campi:
        p[c] = [int(round(x)) if c == "c" else round(x, 4) for r in unici for x in r[o:o + n]]
        o += n
    p["t"] = [dove[j] for j in t]


def schiara(p, asse, fino, x):
    """Parete e pavimento che stavano al buio della serranda: prendono la luce di chi sta di fianco (parete) o più dentro (pavimento)."""
    n = len(p["v"]) // 3
    v = [p["v"][3 * i:3 * i + 3] for i in range(n)]
    buio = {i for i in range(n) if abs(v[i][0]) < x and v[i][asse] < fino}
    fuori = [i for i in range(n) if i not in buio]
    for i in buio:
        j = min(fuori, key=lambda k: abs(v[k][3 - asse] - v[i][3 - asse]) * 3 + abs(v[k][0] - v[i][0]) * (1 if asse == 1 else 3) + abs(v[k][asse] - v[i][asse]) * (3 if asse == 1 else 1))
        p["c"][3 * i:3 * i + 3] = p["c"][3 * j:3 * j + 3]


def apri(nome):
    percorso = os.path.join(PROPS, nome + ".json")
    d = json.load(open(percorso))
    if d.get("aperta"):
        return print("già aperta", nome)
    cosa = STANZE[nome]
    mat = [m["name"] for m in d["materials"]]
    porta = [p for p in d["parts"] if any(m in mat[p["m"]] and dentro(p, s) for m, s in cosa["porta"])]
    resto = [p for p in d["parts"] if not any(p is q for q in porta)]
    for m, asse, fino, x in cosa.get("chiaro", ()):
        for p in resto:
            a = limiti(p)
            if mat[p["m"]] == m and (a[5] < -6.4 or asse == 2) and a[0] < -x and a[1] > x:
                schiara(p, asse, fino, x)
    for m, vano in cosa.get("fora", ()):
        for p in resto:
            a = limiti(p)
            if mat[p["m"]] == m and a[4] < -5.9 and a[5] < -5.9 and a[0] < vano[0] and a[1] > vano[1]:
                fora(p, *vano)
    if "giu" in cosa:
        for p in resto:
            if any(mat[p["m"]] == m and dentro(p, s) for m, s in cosa["giu"][1]):
                p["v"] = [round(x - cosa["giu"][0], 4) if k % 3 == 1 else x for k, x in enumerate(p["v"])]
                p["c"] = [min(255, x * 2) for x in p["c"]]                # era in ombra sotto il soffitto
    json.dump({**d, "parts": resto, "aperta": True}, open(percorso, "w"), separators=(",", ":"))
    usati = sorted({p["m"] for p in porta})
    json.dump({"materials": [d["materials"][m] for m in usati], "parts": [{**p, "m": usati.index(p["m"])} for p in porta]},
              open(os.path.join(PROPS, nome + "_porta.json"), "w"), separators=(",", ":"))
    print("aperta", nome, len(porta), "pezzi tolti:", sorted({mat[p["m"]] for p in porta}))


if __name__ == "__main__":
    for n in [a for a in sys.argv[1:] if a in STANZE] or STANZE:
        apri(n)
