"""
L'acqua di una fontana nelle anteprime di Blender: le stesse forme e gli stessi numeri del gioco (World/Fontana.cs e Fontana.Coppe.cs, campo
"fontana" del luogo in world.json), ferme a un istante. Serve a guardare modello e acqua insieme prima di provarli in Unity.
La chiama Tools/anteprima_modello.py con l'opzione "acqua" ("acqua=notte" accende anche i fari). Se cambiano le formule del gioco si cambiano qui.
"""
import math
import os

import bpy
import numpy as np

REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
G, GIRO, TAU = 9.81, 0.22, 2 * math.pi


class Forma:
    def __init__(self):
        self.v, self.uv, self.a, self.f = [], [], [], []

    def punto(self, x, d, z, u, v, alfa):
        self.v.append((x, -d, z))
        self.uv.append((u, v))
        self.a.append(min(1.0, max(0.0, alfa)))

    def rete(self, colonne, righe):
        fila = colonne + 1
        da = len(self.v) - fila * (righe + 1)
        self.f += [(k, k + fila, k + fila + 1, k + 1) for j in range(righe) for i in range(colonne) for k in (da + j * fila + i,)]

    def chiudi(self, nome, mat):
        me = bpy.data.meshes.new(nome)
        me.from_pydata(self.v, [], self.f)
        uv, col = me.uv_layers.new(name="UVMap").data, me.color_attributes.new("alfa", "FLOAT_COLOR", "POINT").data
        for li, l in enumerate(me.loops):
            uv[li].uv = self.uv[l.vertex_index]
        for i, a in enumerate(self.a):
            col[i].color = (a, a, a, 1)
        me.materials.append(mat)
        ob = bpy.data.objects.new(nome, me)
        ob.visible_shadow = False
        bpy.context.scene.collection.objects.link(ob)
        return ob


def materiale(nome, colore, texture=None, forza=1.0, piano=0.0):
    """senza luci, come lo shader Particella: colore per la texture, opacità della texture per quella del vertice."""
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    m.surface_render_method = "BLENDED"
    n, l = m.node_tree.nodes, m.node_tree.links
    n.clear()
    esce, mix = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeMixShader")
    luce, vuoto = n.new("ShaderNodeEmission"), n.new("ShaderNodeBsdfTransparent")
    luce.inputs[0].default_value, luce.inputs[1].default_value = (*colore, 1), forza
    l.new(vuoto.outputs[0], mix.inputs[1])
    l.new(luce.outputs[0], mix.inputs[2])
    l.new(mix.outputs[0], esce.inputs[0])
    if texture is None:
        mix.inputs[0].default_value = piano
        return m
    tex, col, per = n.new("ShaderNodeTexImage"), n.new("ShaderNodeVertexColor"), n.new("ShaderNodeMath")
    tex.image = bpy.data.images.load(texture)
    col.layer_name, per.operation = "alfa", "MULTIPLY"
    l.new(tex.outputs["Alpha"], per.inputs[0])
    l.new(col.outputs[0], per.inputs[1])
    l.new(per.outputs[0], mix.inputs[0])
    return m


def voci(f, campo):
    return [[float(n) for n in v.split(",")] for v in f[campo].split(";")] if f.get(campo) else []


def calice(F, x, d, pelo, bocca, alto, largo, spicchi, fette, veli):
    salita = math.sqrt(2 * alto / G)
    volo = salita + math.sqrt(2 * max(0.02, alto + bocca) / G)
    for velo in range(veli):
        schiuma = velo == 2
        righe = 3 if schiuma else fette
        for j in range(righe + 1):
            u = j / righe
            s = u * volo
            r = largo * (0.75 + u) if schiuma else 0.024 + largo / volo * s * (1 if velo == 0 else 0.86)
            y = 0.010 if schiuma else max(0.0, bocca + G * salita * s - G / 2 * s * s) * (1 if velo == 0 else 0.95)
            if j == 0 and not schiuma:
                y = bocca - 0.04
            a = 0.55 * (1 - u) * (0.6 if j == 0 else 1) if schiuma else 0.95 - 0.53 * u + 0.30 * math.exp(-((s - salita) / 0.06) ** 2)
            for i in range(spicchi + 1):
                t = TAU * i / spicchi
                F.punto(x + r * math.cos(t), d + r * math.sin(t), pelo + y, i / spicchi * (3 if velo == 1 else 2) + velo * 0.37, (0.12 * u if schiuma else s) / GIRO + velo * 0.5, a * 0.7 if velo == 1 else a)
        F.rete(spicchi, righe)


def colonna(F, x, d, z, alto, largo, bocca):
    lati, fette = 8, 12
    salita, caduta, grosso = math.sqrt(2 * alto / G), math.sqrt(2 * (alto + bocca) / G), 0.022 + 0.010 * alto
    for j in range(fette + 1):
        u = j / fette
        s = u * salita
        r = (0.020 + (grosso - 0.020) * u) * math.sqrt(min(1, max(0, (1.03 - u) * 5)))
        for i in range(lati + 1):
            t = TAU * i / lati
            F.punto(x + r * math.cos(t), d + r * math.sin(t), z + G * salita * s - G / 2 * s * s, i / lati, s / GIRO, 0.95 - 0.20 * u)
    F.rete(lati, fette)
    for velo in range(2):
        for j in range(fette + 1):
            u = j / fette
            s = u * caduta
            r = grosso * 0.6 + (largo * (1 if velo == 0 else 0.55) - grosso * 0.6) * u ** 1.2
            for i in range(lati + 1):
                t = TAU * (i + velo * 0.5) / lati
                F.punto(x + r * math.cos(t), d + r * math.sin(t), z + alto * (0.985 if velo == 0 else 0.94) - G / 2 * s * s * (1 if velo == 0 else 0.95), i / lati * 2 + velo * 0.4, (salita + s) / GIRO + velo * 0.5, 0.36 - 0.26 * u)
        F.rete(lati, fette)


def arco(F, a, b, alto, grosso=1.0, fette=12):
    a, b = np.array(a), np.array(b)                                      # x, d, z
    salita = math.sqrt(2 * alto / G)
    volo = salita + math.sqrt(2 * max(0.02, alto + a[2] - b[2]) / G)
    piano = np.array([b[0] - a[0], b[1] - a[1], 0]) / volo
    lato = np.cross((0, 0, 1), piano) if np.linalg.norm(piano) > 1e-3 else np.array([1.0, 0, 0])
    lato = lato / np.linalg.norm(lato)
    for nastro in range(2):
        for j in range(fette + 1):
            u = j / fette
            s = u * volo
            v = piano + np.array([0, 0, G * (salita - s)])
            p = a + piano * s + np.array([0, 0, G * salita * s - G / 2 * s * s])
            q = lato if nastro == 0 else np.cross(v, lato) / np.linalg.norm(np.cross(v, lato))
            q = q * (0.018 + (0.012 + 0.022 * volo) * u) * grosso
            for k, e in ((0, p - q), (0.35, p + q)):
                F.punto(*e, nastro * 0.43 + k, s / GIRO, 0.95 - 0.40 * u)
        F.rete(1, fette)
    if alto + a[2] - b[2] > 0.5:
        schiuma(F, b, 0.02, 0.10, 0.42, 12, 0.6)


def ciuffo(F, x, d, z, pelo, alto, largo):
    fili = 7
    for k in range(fili):
        caso = (math.sin(k * 12.9898 + x * 7.823 - d * 3.772) * 4375.85) % 1
        a, r = (k + caso * 0.6) * TAU / (fili - 1), largo * (0.12 if k == 0 else 0.55 + 0.45 * caso)
        arco(F, (x, d, z), (x + r * math.cos(a), d - r * math.sin(a), pelo), alto * (1 if k == 0 else 0.92 - 0.30 * caso), 0.75, 8)


def _rumore(seme):
    """rumore liscio al posto di Mathf.PerlinNoise: stesse macchie, in punti diversi."""
    q = np.random.default_rng(seme).uniform(0.05, 0.95, (64, 64))

    def f(x, y):
        i, j = int(math.floor(x)), int(math.floor(y))
        a, b = x - i, y - j
        a, b = a * a * (3 - 2 * a), b * b * (3 - 2 * b)
        g = lambda m, n: q[(i + m) % 64, (j + n) % 64]
        return 0.5 + 0.75 * ((g(0, 0) * (1 - a) + g(1, 0) * a) * (1 - b) + (g(0, 1) * (1 - a) + g(1, 1) * a) * b - 0.5)
    return f


def velo(F, x, d, z, raggio, fondo, rumore):
    fette, n, giri = 6, min(110, max(16, round(raggio * TAU / 0.17))), max(1, round(raggio * TAU / 0.75))
    caduta = math.sqrt(2 * max(0.02, z - fondo) / G)
    for j in range(fette + 1):
        u = j / fette
        s = u * caduta
        r = raggio + 0.012 + 0.16 * s
        for i in range(n + 1):
            c, q = math.cos(TAU * i / n), math.sin(TAU * i / n)
            fitto = min(1, max(0, (rumore(20 + x + c * raggio * 1.6, 20 + d + q * raggio * 1.6) - 0.28) / 0.38))
            filo = rumore(60 + c * raggio * 5.5, 60 + x + q * raggio * 5.5)
            F.punto(x + c * r, d + q * r, z - G / 2 * s * s, i / n * giri, s / GIRO, (0.12 + 0.46 * fitto) * (0.12 + 1.08 * min(1, max(0, (filo - 0.36) / 0.32))) * (1 - 0.40 * u))
    F.rete(n, fette)
    schiuma(F, (x, d, fondo), raggio - 0.16, raggio + 0.16 * caduta, raggio + 0.46, n // 2, 0.42)


def schiuma(F, o, dentro, pieno, fuori, n, alfa):
    for j, r in enumerate((dentro, pieno, fuori)):
        for i in range(n + 1):
            t = TAU * i / n
            F.punto(o[0] + r * math.cos(t), o[1] + r * math.sin(t), o[2] + 0.010, round(max(1, pieno * 8)) * i / n, j * 0.35, alfa if j == 1 else 0)
    F.rete(n, 2)


def disco(F, x, d, z, giro):
    o = len(F.v)
    for p in giro:
        F.punto(p[0], p[1], z, 0, 0, 1)
    F.punto(x, d, z, 0, 0, 1)
    F.f += [(o + i, o + (i + 1) % len(giro), o + len(giro)) for i in range(len(giro))]


def acqua(f, notte=False):
    """f = campo "fontana" del luogo."""
    cartella = os.path.join(REPO, "Assets/Salento/Resources/Salento/Effetti")
    faro = voci(f, "coloreFari")[0] if f.get("coloreFari") else (0.62, 1.0, 0.86)
    chiaro = tuple(0.65 * a + 0.35 * b for a, b in zip((0.72, 0.72, 0.70), faro)) if f.get("coloreFari") else (0.50, 0.72, 0.66)
    bianca = materiale("fontana_velo", chiaro if notte else (0.92, 0.95, 0.97), os.path.join(cartella, "acqua.png"), 0.75 if notte else 1.0)
    piatta = bpy.data.materials.new("fontana_acqua")                      # il pelo dell'acqua: qui lucido e basta, nel gioco ha le onde del mare
    piatta.use_nodes, piatta.surface_render_method = True, "BLENDED"
    b = piatta.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value, b.inputs["Roughness"].default_value, b.inputs["Alpha"].default_value = (0.10, 0.20, 0.17, 1), 0.08, 0.16 if f.get("limpida") else 0.72
    coppe, giro = voci(f, "specchi"), voci(f, "specchio")
    F = Forma()
    if len(giro) > 2:                                                     # di qualunque forma, anche a rene: una faccia sola
        o = len(F.v)
        for x, d in giro:
            F.punto(x, d, f["acqua"], 0, 0, 1)
        F.f.append(tuple(range(o, o + len(giro))))
    else:
        disco(F, 0, 0, f["acqua"], [(f["raggio"] * math.cos(TAU * i / 48), f["raggio"] * math.sin(TAU * i / 48)) for i in range(48)])
    for x, d, z, r in coppe:
        disco(F, x, d, z, [(x + r * math.cos(TAU * i / 32), d + r * math.sin(TAU * i / 32)) for i in range(32)])
    F.chiudi("fontana_acqua", piatta)
    pelo = lambda x, d, z: max([f["acqua"]] + [c[2] for c in coppe if c[2] <= z and math.hypot(x - c[0], d - c[1]) < c[3]])
    F, rumore = Forma(), _rumore(3)
    for x, d in voci(f, "getti"):
        calice(F, x, d, f["acqua"], f["ugello"] - f["acqua"], f["alto"], f["largo"], 18, 14, 3)
    for x, d, z, alto, largo in voci(f, "zampilli"):
        p = pelo(x, d, z)
        ciuffo(F, x, d, z, p, alto, largo) if alto < 1.2 else colonna(F, x, d, z, alto, largo, z - p)
    for a in voci(f, "archi"):
        arco(F, a[:3], a[3:6], a[6])
    for v in voci(f, "veli"):
        velo(F, *v, rumore)
    F.chiudi("fontana_veli", bianca)
    print("acqua:", len(F.f) * 2, "triangoli")
    if not notte or not f.get("fari"):
        return
    fari, alone = voci(f, "fari"), materiale("fontana_alone", faro, os.path.join(cartella, "alone.png"), 1.6)
    # nel gioco l'alone si somma; qui basta la sua luminosità come opacità
    n, l = alone.node_tree.nodes, alone.node_tree.links
    per = next(x for x in n if x.type == "MATH")
    l.new(next(x for x in n if x.type == "TEX_IMAGE").outputs["Color"], per.inputs[0])
    F = Forma()
    for x, d, r in fari:
        o = len(F.v)
        for i in range(20):
            c, s = math.cos(TAU * i / 20), math.sin(TAU * i / 20)
            F.punto(x + r * c, d + r * s, f["acqua"] + 0.006, 0.5 + c / 2, 0.5 + s / 2, 0.8)
        F.punto(x, d, f["acqua"] + 0.006, 0.5, 0.5, 0.8)
        F.f += [(o + i, o + (i + 1) % 20, o + 20) for i in range(20)]
    for x, d, z, r in voci(f, "lampade"):                                 # il bagliore dei faretti: tre quadretti incrociati
        for a, b in (((r, 0, 0), (0, r, 0)), ((r, 0, 0), (0, 0, r)), ((0, r, 0), (0, 0, r))):
            o = len(F.v)
            for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
                F.punto(*(q + a[k] * (2 * u - 1) + b[k] * (2 * v - 1) for k, q in enumerate((x, d, z))), u, v, 0.7)
            F.f.append((o, o + 1, o + 2, o + 3))
    F.chiudi("fontana_aloni", alone)
    if f.get("acceso"):                                                   # quello che i faretti illuminano: la sua texture sommata a sé stessa
        mt = materiale("fontana_acceso", faro, os.path.join(REPO, "Assets/Salento/Resources/Salento/Textures", f["accesoTex"] + ".png"))
        n, l = mt.node_tree.nodes, mt.node_tree.links
        per, somma, luce = n.new("ShaderNodeMix"), n.new("ShaderNodeAddShader"), next(x for x in n if x.type == "EMISSION")
        per.data_type, per.blend_type = "RGBA", "MULTIPLY"
        per.inputs[0].default_value, per.inputs[7].default_value = 1, (*faro, 1)
        l.new(next(x for x in n if x.type == "TEX_IMAGE").outputs["Color"], per.inputs[6])
        l.new(per.outputs[2], luce.inputs[0])
        l.new(next(x for x in n if x.type == "VERTEX_COLOR").outputs[0], luce.inputs[1])
        l.new(luce.outputs[0], somma.inputs[0])
        l.new(next(x for x in n if x.type == "BSDF_TRANSPARENT").outputs[0], somma.inputs[1])
        l.new(somma.outputs[0], next(x for x in n if x.type == "OUTPUT_MATERIAL").inputs[0])
        F, punti, file = Forma(), voci(f, "acceso"), f["accesoFile"]
        for k, (x, d, z, u, v, forza) in enumerate(punti):
            F.punto(x, d, z, u, v, forza)
            if k % 5 and k // 5 % file:
                F.f.append((k, k - 1, k - 6, k - 5))
        F.chiudi("fontana_acceso", mt)
    luci = voci(f, "luce") or [(fari[0][0], fari[0][1], f["acqua"] + 0.2, f["raggio"] * 1.9)]
    for x, d, z, portata in luci:
        luce = bpy.data.objects.new("fontana_faro", bpy.data.lights.new("fontana_faro", "POINT"))
        luce.location, luce.data.color, luce.data.energy = (x, -d, z), faro, 9 * portata ** 2 / len(luci)
        luce.data.use_shadow = False                                      # nel gioco sono senza ombre
        bpy.context.scene.collection.objects.link(luce)
