"""
Il ritratto ufficiale del Presidente della Repubblica, Sergio Mattarella, che sta in ogni ufficio pubblico (chiesto dall'utente il 2/1/2027). Un disegno a campiture
è stato bocciato («non un disegno di un bambino», «che sembri una foto di un personaggio del gioco»): qui c'è un personaggio 3D fatto come gli anziani del gioco, in posa
davanti alle bandiere, e il quadro è la sua fotografia. Il ritratto ufficiale è servito solo per misurare i lineamenti (PUNTI): nessun suo pixel entra nel progetto.
Resta un ritratto serio appeso al muro: niente caricature, niente battute, niente missioni attorno.

    python3 Tools/modelli/presidente.py <cartella coi modelli> [--bozza]       (dipinge e compone lui; per le foto chiama Blender)

La cartella contiene testa/ e corpo/ con gli scene.gltf di Sketchfab (autore restore50, CC BY 4.0, vedi CREDITI.md):
    testa  "Older Gentleman in a Gray Cardigan"  a4658703666c4b47b878de7d2483efdb
    corpo  "Executive in a Navy Suit"            7a6d2ee920b74a048fb2a21fac8a1c77
Scrive Textures/props/cas_presidente.png.
"""
import math
import os
import subprocess
import sys

import numpy as np

try:
    import bmesh
    import bpy
    from mathutils import Matrix, Vector
except ImportError:                       # lanciato con python3: dipinge e compone, senza Blender
    bpy = None

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.join(QUI, "..", "..")
L, A = 598, 748                                   # il foglio su cui sono presi i punti
PX, CX, CZ = 0.423 / 748, 0.032, 1.546            # metri per punto e centro dell'inquadratura

# (dov'è sul modello, dove va)
PUNTI = [((196, 232), (197, 235)), ((302, 233), (305, 224)), ((182, 235), (175, 242)), ((217, 235), (219, 236)), ((282, 234), (282, 232)), ((332, 235), (332, 231)),      # occhi
         ((175, 210), (165, 226)), ((192, 196), (185, 206)), ((235, 215), (223, 219)), ((262, 212), (257, 210)), ((315, 196), (310, 190)), ((347, 220), (343, 203)),      # sopracciglia
         ((250, 220), (241, 220)), ((235, 295), (247, 287)), ((227, 325), (245, 313)), ((205, 305), (220, 302)), ((280, 302), (281, 300)),                               # naso
         ((200, 350), (205, 356)), ((301, 352), (307, 350)), ((252, 357), (252, 354)), ((252, 380), (252, 373)), ((185, 345), (191, 338)), ((310, 345), (319, 340)),      # bocca e pieghe
         ((255, 437), (250, 432)), ((180, 405), (185, 396)), ((166, 320), (157, 320)), ((162, 270), (143, 270)), ((345, 420), (343, 424)), ((390, 380), (388, 388)),      # mento e guance
         ((460, 240), (436, 228)), ((417, 362), (415, 342)), ((420, 305), (406, 295)), ((470, 270), (447, 252)),                                                         # orecchio
         ((285, 82), (262, 74)), ((195, 100), (172, 105)), ((170, 160), (152, 160)), ((395, 95), (362, 100)), ((392, 150), (373, 150)), ((392, 200), (382, 200)),        # attaccatura
         ((320, 28), (290, 20)), ((235, 45), (207, 35)), ((265, 33), (243, 25)), ((365, 34), (335, 30)), ((207, 65), (165, 47)), ((170, 125), (133, 115)), ((150, 195), (127, 180)), ((405, 45), (375, 48)), ((470, 115), (430, 115)),            # capelli
         ((486, 185), (447, 185)), ((470, 280), (440, 262)), ((255, 480), (255, 480)), ((380, 470), (380, 470)), ((200, 470), (210, 470))]

ABITO = [((281, 472), (290, 486)), ((230, 511), (248, 523)), ((328, 503), (332, 520)), ((257, 547), (270, 562)), ((299, 547), (317, 565)),                               # cravatta
         ((230, 639), (257, 643)), ((319, 639), (316, 643)), ((226, 699), (239, 703)), ((323, 699), (296, 703)),
         ((155, 490), (208, 470)), ((145, 640), (218, 590)), ((143, 748), (233, 700)), ((417, 388), (396, 398)), ((404, 502), (372, 481)), ((398, 627), (332, 607)),     # camicia
         ((384, 748), (292, 740)), ((279, 465), (287, 480)), ((190, 550), (222, 580)), ((366, 541), (351, 538)),
         ((60, 520), (105, 523)), ((43, 535), (53, 550)), ((486, 484), (460, 497)), ((517, 514), (509, 529)),                                                            # baveri
         ((0, 475), (0, 477)), ((108, 424), (108, 447)), ((129, 400), (191, 416)), ((472, 400), (472, 431)), ((598, 442), (598, 460)), ((431, 365), (401, 389))]         # spalle
CRAVATTA = [[(262, 488), (276, 484), (306, 485), (318, 491), (334, 519), (330, 540), (316, 564), (292, 568), (270, 562), (260, 540), (246, 523)],
            [(271, 563), (292, 569), (315, 564), (322, 610), (317, 645), (297, 703), (284, 750), (236, 750), (240, 703), (256, 645), (268, 600)]]


def leggi(cartella, nome, sotto):
    """Un modello di Sketchfab, alto 1,75 m, con la testa sopra l'origine; resta solo quello che sta sopra la quota `sotto`."""
    prima = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(cartella, nome, "scene.gltf"))
    nuovi = [o for o in bpy.data.objects if o not in prima]
    me = [o for o in nuovi if o.type == "MESH"]
    for o in me:
        m = o.matrix_world.copy()
        o.parent = None
        o.data.transform(m)
        o.matrix_world.identity()
    for o in nuovi:
        if o not in me:
            bpy.data.objects.remove(o)
    with bpy.context.temp_override(active_object=me[0], object=me[0], selected_editable_objects=me, selected_objects=me):
        bpy.ops.object.join()
    ob = me[0]
    ob.name = nome
    ob.matrix_world.identity()
    v = vertici(ob)
    v = (v - [0, 0, v[:, 2].min()]) * 1.75 / (v[:, 2].max() - v[:, 2].min())
    v[:, :2] -= v[v[:, 2] > 1.55][:, :2].mean(0)
    metti(ob, v)
    togli(ob, v[:, 2] < sotto)
    for p in ob.data.polygons:
        p.material_index = 0
    return ob


def vertici(ob):
    v = np.zeros(len(ob.data.vertices) * 3)
    ob.data.vertices.foreach_get("co", v)
    return v.reshape(-1, 3)


def metti(ob, v):
    ob.data.vertices.foreach_set("co", v.ravel())
    ob.data.update()


def togli(ob, quali):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.delete(bm, geom=[w for w, q in zip(list(bm.verts), quali) if q], context="VERTS")
    bm.to_mesh(ob.data)
    bm.free()


def segna(ob, nome, valori, giri):
    """Un valore per vertice, letto poi dai materiali; giri = quante volte si sfuma coi vicini."""
    e = np.zeros(len(ob.data.edges) * 2, int)
    ob.data.edges.foreach_get("vertices", e)
    e = e.reshape(-1, 2)
    for _ in range(giri):
        s, n = valori.copy(), np.ones(len(valori))
        for a, b in ((0, 1), (1, 0)):
            np.add.at(s, e[:, a], valori[e[:, b]])
            np.add.at(n, e[:, a], 1)
        valori = s / n
    ob.data.attributes.new(nome, "FLOAT", "POINT").data.foreach_set("value", valori.astype(np.float32))


def colori(ob):
    """Il colore della texture in ogni vertice (0-1, come si vede)."""
    im = next(n.image for n in ob.data.materials[0].node_tree.nodes if n.type == "TEX_IMAGE" and "aseColor" in n.image.name or n.type == "TEX_IMAGE" and n.outputs[0].links and n.outputs[0].links[0].to_socket.name == "Base Color")
    w, h = im.size
    p = np.array(im.pixels[:], np.float32).reshape(h, w, 4)
    uv = np.zeros(len(ob.data.loops) * 2)
    ob.data.uv_layers[0].data.foreach_get("uv", uv)
    uv = uv.reshape(-1, 2)
    vi = np.zeros(len(ob.data.loops), int)
    ob.data.loops.foreach_get("vertex_index", vi)
    c = np.zeros((len(ob.data.vertices), 3))
    c[vi] = p[(uv[:, 1] % 1 * (h - 1)).astype(int), (uv[:, 0] % 1 * (w - 1)).astype(int), :3]
    return c


def foglio(v):
    """Dal mondo ai punti del foglio."""
    return np.stack([(v[:, 0] - CX) / PX + L / 2, A / 2 - (v[:, 2] - CZ) / PX], 1)


def piega(v, punti, x0, x1):
    """I lineamenti: ogni punto del modello va dove dicono i punti, e quello che sta in mezzo segue liscio (spline di lastra sottile)."""
    a = np.array([p[0] for p in punti], float)
    d = np.array([p[1] for p in punti], float) - a
    u = lambda r: np.where(r > 0, r * r * np.log(np.maximum(r, 1e-9)), 0) / 1e4
    n = len(a)
    k = u(np.linalg.norm(a[:, None] - a[None], axis=2)) + np.eye(n) * 0.05
    p = np.c_[np.ones(n), a / 100]
    w = np.linalg.solve(np.block([[k, p], [p.T, np.zeros((3, 3))]]), np.r_[d, np.zeros((3, 2))])
    f = foglio(v)
    g = np.clip(f, x0, x1)
    s = u(np.linalg.norm(g[:, None] - a[None], axis=2)) @ w[:n] + np.c_[np.ones(len(g)), g / 100] @ w[n:]
    v = v.copy()
    v[:, 0] += s[:, 0] * PX
    v[:, 2] -= s[:, 1] * PX
    return v


def monta(cartella):
    t = leggi(cartella, "testa", 1.36)
    v = vertici(t)
    perno = np.array([0, 0, 1.50])
    r = np.array((Matrix.Rotation(math.radians(-22), 3, "Z") @ Matrix.Rotation(math.radians(-10), 3, "X") @ Matrix.Rotation(math.radians(15), 3, "Y")))
    v = (v - perno) @ r.T + perno
    c = colori(t)
    f = foglio(v)
    pelle = (c[:, 0] - c[:, 2] > 0.13)
    v = piega(v, PUNTI, [110, 0], [500, 500])
    metti(t, v)
    segna(t, "capelli", ((c[:, 0] - c[:, 2] < 0.13) & (c.mean(1) > 0.3)).astype(float), 2)
    g = foglio(v)
    sotto = np.interp(g[:, 0], [200, 212, 287, 396, 402], [425, 440, 490, 402, 392])             # il giro del colletto: la pelle finisce poco sotto
    togli(t, (g[:, 1] > sotto) | (g[:, 0] > 402) & (g[:, 1] > 346) | (g[:, 0] > 400) & (g[:, 1] > 285) & ~pelle | ((f[:, 1] > 425) & ~pelle) | ((f[:, 1] > 392) & (f[:, 0] > 400) & ~pelle) | (f[:, 1] > 560))

    b = leggi(cartella, "corpo", 1.0)
    v = vertici(b)
    c = colori(b)
    pelle = (c[:, 0] - c[:, 2] > 0.10)
    via = (v[:, 2] > 1.50) & (pelle | (c.max(1) < 0.25) & (np.abs(v[:, 0]) < 0.10) & (v[:, 2] > 1.545)) | (v[:, 2] > 1.58)
    r = np.array(Matrix.Rotation(math.radians(-6), 3, "Z"))
    print("corpo y", v[v[:, 2] > 1.45][:, 1].min(), v[v[:, 2] > 1.45][:, 1].max())
    v = (v - [0.0036, 0, 1.464]) @ r.T * 1.06 + [0.027, CORPO_Y, 1.483]
    metti(b, piega(v, ABITO, [-60, 340], [660, 760]))
    segna(b, "panno", (c.max(1) < 0.3).astype(float), 1)
    togli(b, via)
    return t, b


CORPO_Y = -0.035


def mano(cartella):
    """Quello che si dipinge sopra, nello spazio del foglio: iridi, sopracciglia grigie, rughe, puntini della cravatta, rosetta. Due immagini: colore con trasparenza, e maschere."""
    from PIL import Image, ImageDraw, ImageFilter
    k = 4
    sopra = Image.new("RGBA", (L * k, A * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(sopra)
    caso = np.random.default_rng(3)

    def ciglia(punti, n, colore, lungo, giu):
        q = np.array(punti, float)
        for _ in range(n):
            t = caso.uniform(0, len(q) - 1.001)
            i = int(t)
            x, y = q[i] + (q[i + 1] - q[i]) * (t - i) + [caso.normal(0, 1), caso.normal(0, 3.2)]
            g = colore + caso.integers(-22, 22)
            d.line([(x * k, y * k), ((x + lungo * caso.uniform(0.6, 1.2)) * k, (y + giu * caso.uniform(-0.3, 1.2)) * k)], fill=(g, g - 3, g - 6, 120), width=3)

    ciglia([(222, 217), (205, 211), (186, 209), (170, 220)], 190, 150, -7, 2)
    ciglia([(258, 211), (285, 199), (312, 193), (341, 204)], 230, 155, 8, 1)
    for cx, cy, r in ((197.5, 235, 8.2), (305, 224, 8.8)):                       # le iridi, grigio azzurre, tagliate dalla palpebra
        o = Image.new("RGBA", sopra.size, (0, 0, 0, 0))
        e = ImageDraw.Draw(o)
        tondo = lambda x, y, q, col: e.ellipse([(x - q) * k, (y - q) * k, (x + q) * k, (y + q) * k], fill=col)
        tondo(cx, cy, r, (44, 54, 64, 255))
        tondo(cx, cy, r - 1.3, (96, 108, 116, 255))
        for g in np.linspace(0, 2 * math.pi, 46):
            c = int(caso.integers(-22, 30))
            e.line([((cx + 3 * math.cos(g)) * k, (cy + 3 * math.sin(g)) * k), ((cx + (r - 1.8) * math.cos(g)) * k, (cy + (r - 1.8) * math.sin(g)) * k)], fill=(108 + c, 122 + c, 130 + c, 255), width=2)
        tondo(cx, cy, 3.5, (12, 12, 14, 255))
        o = o.filter(ImageFilter.GaussianBlur(0.5 * k))
        m = Image.new("L", sopra.size, 0)
        ImageDraw.Draw(m).ellipse([(cx - 17) * k, (cy - 5.6) * k, (cx + 17) * k, (cy + 7.5) * k], fill=255)
        o.putalpha(Image.fromarray((np.array(o.getchannel("A"), float) * np.array(m.filter(ImageFilter.GaussianBlur(0.8 * k)), float) / 255).astype(np.uint8)))
        sopra.alpha_composite(o)
        d = ImageDraw.Draw(sopra)
        d.ellipse([(cx - 4.2) * k, (cy - 4.2) * k, (cx - 1.4) * k, (cy - 1.4) * k], fill=(250, 252, 255, 235))
    rughe = Image.new("RGBA", sopra.size, (120, 70, 55, 0))
    e = ImageDraw.Draw(rughe)
    for q in ([(185, 176), (215, 170), (255, 172), (300, 166), (335, 170)], [(192, 190), (222, 186), (250, 190)], [(276, 184), (310, 179), (340, 184)], [(338, 228), (350, 224), (360, 218)], [(339, 234), (352, 236), (362, 238)],
              [(176, 250), (192, 255), (212, 252)], [(286, 244), (306, 247), (328, 241)], [(350, 300), (348, 322), (340, 345)]):
        e.line([(x * k, y * k) for x, y in q], fill=(120, 70, 55, 80), width=5, joint="curve")
    sopra.alpha_composite(rughe.filter(ImageFilter.GaussianBlur(1.0 * k)))
    # la cravatta: blu a puntini fitti
    cr = Image.new("RGBA", sopra.size, (0, 0, 0, 0))
    e = ImageDraw.Draw(cr)
    for n, q in enumerate(CRAVATTA[::-1]):
        m = Image.new("L", sopra.size, 0)
        ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in q], fill=255)
        t = Image.new("RGB", sopra.size, (30, 40, 84))
        f = ImageDraw.Draw(t)
        for j in range(60):
            for i in range(24):
                x, y = 225 + i * 7.6 + (j % 2) * 3.8 - (0.12 * (j * 4.6 - 100) if n == 0 else 0), 480 + j * 4.6
                f.ellipse([(x - 0.9) * k, (y - 0.9) * k, (x + 0.9) * k, (y + 0.9) * k], fill=(150, 168, 208))
        ombra = np.array(m.filter(ImageFilter.GaussianBlur(9 * k)), float) / 255            # i bordi scendono in ombra, sotto il nodo anche
        o = np.clip((ombra - 0.35) / 0.5, 0, 1)[..., None] * 0.65 + 0.35
        if n == 0:
            o *= np.clip((np.arange(A * k) / k - 560) / 26, 0.25, 1)[:, None, None]
        t = Image.fromarray((np.array(t, float) * o).astype(np.uint8))
        cr.paste(t, (0, 0), m.filter(ImageFilter.GaussianBlur(0.5 * k)))
    sopra.alpha_composite(cr)
    d = ImageDraw.Draw(sopra)                                                     # la rosetta all'occhiello
    for g in range(12):
        x, y = 456 + 6.5 * math.cos(g * math.pi / 6), 552 + 6.5 * math.sin(g * math.pi / 6)
        d.ellipse([(x - 2.4) * k, (y - 2.4) * k, (x + 2.4) * k, (y + 2.4) * k], fill=(190, 166, 96, 255) if g % 2 else (150, 160, 150, 255))
    for r, col in ((6, (40, 84, 60, 255)), (3.6, (206, 184, 120, 255)), (1.8, (150, 40, 40, 255))):
        d.ellipse([(456 - r) * k, (552 - r) * k, (456 + r) * k, (552 + r) * k], fill=col)
    sopra = sopra.resize((L * 2, A * 2), Image.LANCZOS)
    sopra.save(os.path.join(cartella, "sopra.png"))
    m = Image.new("RGB", (L, A))                                                  # R: sopracciglia; G: bianco degli occhi
    e = ImageDraw.Draw(m)
    e.polygon([(162, 232), (168, 214), (186, 200), (208, 204), (228, 214), (224, 224), (204, 219), (184, 216)], fill=(255, 0, 0))
    e.polygon([(252, 216), (262, 203), (290, 189), (318, 184), (346, 196), (348, 212), (316, 204), (286, 208), (262, 220)], fill=(255, 0, 0))
    m.filter(ImageFilter.GaussianBlur(2.5)).save(os.path.join(cartella, "zone.png"))


class Nodi:
    def __init__(self, mat):
        self.t = mat.node_tree
        self.b = next(n for n in self.t.nodes if n.type == "BSDF_PRINCIPLED")
        self.base = self.b.inputs["Base Color"].links[0].from_socket if self.b.inputs["Base Color"].links else None
        self.finestra = self.t.nodes.new("ShaderNodeTexCoord").outputs["Window"]

    def immagine(self, file, dati=False):
        n = self.t.nodes.new("ShaderNodeTexImage")
        n.image = bpy.data.images.load(file, check_existing=True)
        if dati:
            n.image.colorspace_settings.name = "Non-Color"
        self.t.links.new(self.finestra, n.inputs[0])
        return n

    def attr(self, nome):
        n = self.t.nodes.new("ShaderNodeAttribute")
        n.attribute_name = nome
        return n.outputs["Fac"]

    def mescola(self, quanto, a, b, come="MIX"):
        n = self.t.nodes.new("ShaderNodeMix")
        n.data_type, n.blend_type = "RGBA", come
        for s, v in zip((n.inputs[0], n.inputs[6], n.inputs[7]), (quanto, a, b)):
            if hasattr(v, "links"):
                self.t.links.new(v, s)
            else:
                s.default_value = v if isinstance(v, float) else (*v, 1)
        return n.outputs[2]

    def contrasto(self, c):
        """I capelli: più bianchi, ma con le ciocche che si vedono."""
        n = self.t.nodes.new("ShaderNodeBrightContrast")
        n.inputs["Bright"].default_value, n.inputs["Contrast"].default_value = 0.10, 0.55
        self.t.links.new(c, n.inputs["Color"])
        return n.outputs[0]

    def hsv(self, c, sat, val):
        n = self.t.nodes.new("ShaderNodeHueSaturation")
        n.inputs["Saturation"].default_value, n.inputs["Value"].default_value = sat, val
        self.t.links.new(c, n.inputs["Color"])
        return n.outputs[0]


def materiali(testa, corpo, cartella):
    n = Nodi(testa.data.materials[0])
    zone = n.immagine(os.path.join(cartella, "zone.png"), True)
    sep = n.t.nodes.new("ShaderNodeSeparateColor")
    n.t.links.new(zone.outputs[0], sep.inputs[0])
    sopra = n.immagine(os.path.join(cartella, "sopra.png"))
    pelle = n.mescola(1.0, n.base, (0.93, 1.08, 1.42), "MULTIPLY")
    capelli = n.mescola(1.0, n.contrasto(n.hsv(n.base, 0.35, 1.0)), (1.0, 1.0, 1.03), "MULTIPLY")
    c = n.mescola(n.attr("capelli"), pelle, capelli)
    c = n.mescola(sep.outputs[0], c, n.mescola(0.62, n.hsv(n.base, 0.3, 1.5), (0.27, 0.225, 0.195)))
    c = n.mescola(sopra.outputs[1], c, sopra.outputs[0])
    n.t.links.new(c, n.b.inputs["Base Color"])
    n.b.inputs["Subsurface Weight"].default_value = 0.08
    n.b.inputs["Subsurface Radius"].default_value = (0.006, 0.003, 0.002)
    n.b.inputs["Subsurface Scale"].default_value = 1.0
    n = Nodi(corpo.data.materials[0])
    sopra = n.immagine(os.path.join(cartella, "sopra.png"))
    c = n.mescola(n.attr("panno"), n.base, n.mescola(1.0, n.base, (0.26, 0.30, 0.56), "MULTIPLY"))
    n.t.links.new(n.mescola(sopra.outputs[1], c, sopra.outputs[0]), n.b.inputs["Base Color"])
    for m in (testa.data.materials[0], corpo.data.materials[0]):
        b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
        for s in ("Metallic", "Roughness", "Emission Color"):
            for k in list(b.inputs[s].links):
                m.node_tree.links.remove(k)
        b.inputs["Metallic"].default_value = 0
        b.inputs["Roughness"].default_value = 0.52 if m is testa.data.materials[0] else 0.8
        b.inputs["Emission Strength"].default_value = 0
        b.inputs["Specular IOR Level"].default_value = 0.35 if m is testa.data.materials[0] else 0.12


def materiale(nome, colore, ruvido=0.4, metallo=0.0):
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*colore, 1)
    b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = ruvido, metallo
    return m


def occhiali(testa):
    """Senza montatura: due lenti, il ponte d'acciaio, le stanghette scure."""
    bpy.context.view_layer.update()
    mondo = lambda p: ((p[0] - L / 2) * PX + CX, CZ - (p[1] - A / 2) * PX)

    def davanti(p):
        x, z = mondo(p)
        ok, q, _, _ = testa.ray_cast(Vector((x, -1, z)), Vector((0, 1, 0)))
        return q.y if ok else 9

    def liscia(p, chiusa, n=10):
        p = [np.array(q, float) for q in p]
        m = len(p)
        g = lambda i: p[i % m] if chiusa else p[min(max(i, 0), m - 1)]
        return [0.5 * (2 * g(i) + (g(i + 1) - g(i - 1)) * t + (2 * g(i - 1) - 5 * g(i) + 4 * g(i + 1) - g(i + 2)) * t * t + (3 * g(i) - g(i - 1) - 3 * g(i + 1) + g(i + 2)) * t ** 3)
                for i in range(m if chiusa else m - 1) for t in np.arange(n) / n] + ([] if chiusa else [p[-1]])

    lenti = [liscia([(150, 232), (172, 225), (210, 221), (226, 224), (226, 245), (212, 265), (184, 272), (160, 265), (148, 250)], True), liscia([(262, 219), (290, 210), (330, 205), (344, 209), (344, 234), (328, 257), (300, 264), (276, 255), (262, 236)], True)]
    inclina = -math.tan(math.radians(20))
    q = min(davanti(p) - inclina * (p[0] - 245) * PX for lente in lenti for p in lente) - 0.0015
    y = lambda p: q + inclina * (p[0] - 245) * PX
    acciaio, scuro = materiale("acciaio", (0.55, 0.60, 0.66), 0.25, 0.9), materiale("stanga", (0.02, 0.025, 0.05), 0.3, 0.3)
    orlo = materiale("orlo", (0.62, 0.66, 0.70), 0.15)
    vetro = materiale("vetro", (1, 1, 1), 0.02)
    t = vetro.node_tree
    mix, tr, gl = t.nodes.new("ShaderNodeMixShader"), t.nodes.new("ShaderNodeBsdfTransparent"), t.nodes.new("ShaderNodeBsdfGlossy")
    gl.inputs["Roughness"].default_value = 0.03
    mix.inputs[0].default_value = 0.05
    tr.inputs[0].default_value = (0.96, 0.975, 0.98, 1)
    t.links.new(tr.outputs[0], mix.inputs[1])
    t.links.new(gl.outputs[0], mix.inputs[2])
    t.links.new(mix.outputs[0], t.nodes["Material Output"].inputs[0])

    def filo(punti, r, mat, ys=None, chiuso=False):
        c = bpy.data.curves.new("filo", "CURVE")
        c.dimensions = "3D"
        c.bevel_depth, c.bevel_resolution = r, 3
        s = c.splines.new("POLY")
        s.points.add(len(punti) - 1)
        for i, p in enumerate(punti):
            x, z = mondo(p)
            s.points[i].co = (x, ys[i] if ys is not None else y(p), z, 1)
        s.use_cyclic_u = chiuso
        c.materials.append(mat)
        o = bpy.data.objects.new("filo", c)
        bpy.context.scene.collection.objects.link(o)

    for lente in lenti:
        filo(lente, 0.00032, orlo, chiuso=True)
        bm = bmesh.new()
        bm.faces.new([bm.verts.new((mondo(p)[0], y(p), mondo(p)[1])) for p in lente])
        me = bpy.data.meshes.new("lente")
        bm.to_mesh(me)
        me.materials.append(vetro)
        o = bpy.data.objects.new("lente", me)
        o.visible_shadow = False
        bpy.context.scene.collection.objects.link(o)
    ponte = liscia([(214, 223), (228, 221), (243, 216), (258, 217), (274, 217)], False)
    filo(ponte, 0.0010, acciaio, [y(p) - 0.0012 for p in ponte])
    filo([(330, 206), (344, 205)], 0.0013, acciaio, [y((337, 206)) - 0.001] * 2)
    stanga = liscia([(343, 205), (364, 208), (386, 216), (400, 225), (409, 236)], False)
    filo(stanga, 0.0011, scuro, [min(y((343, 205)) + 0.055 * i / len(stanga), davanti(p) - 0.0015) for i, p in enumerate(stanga)])
    filo([(150, 234), (138, 233)], 0.0012, acciaio, [y((150, 234)) - 0.001, y((150, 234)) + 0.004])
    filo([(139, 233), (133, 234), (146, 242)], 0.0010, scuro, [y((150, 234)) + 0.003, y((150, 234)) + 0.01, y((150, 234)) + 0.03])


def sfondo(sc, cartella, bozza):
    """La sala dietro, sfocata come in una foto: la parete di legno dorato e le due bandiere della caserma (gli stessi teli di stoffa.py)."""
    import json
    props = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props")
    fatti = []

    def aggiungi(nome, punti, facce, mat, uv=None):
        me = bpy.data.meshes.new(nome)
        me.from_pydata(punti, [], facce)
        if uv:
            lay = me.uv_layers.new()
            for p in me.polygons:
                p.use_smooth = True
                for lo in p.loop_indices:
                    lay.data[lo].uv = uv[me.loops[lo].vertex_index]
        me.materials.append(mat)
        o = bpy.data.objects.new(nome, me)
        sc.collection.objects.link(o)
        fatti.append(o)

    legno, scuro = materiale("parete", (0.52, 0.38, 0.22), 0.5), materiale("fascia", (0.27, 0.17, 0.09), 0.5)
    aggiungi("parete", [(-1, 0.9, 1), (1, 0.9, 1), (1, 0.9, 2), (-1, 0.9, 2)], [(0, 1, 2, 3)], legno)
    for x in (0.075, 0.135, 0.175):
        aggiungi("fascia", [(x, 0.88, 1), (x + 0.012, 0.86, 1), (x + 0.012, 0.86, 2), (x, 0.88, 2)], [(0, 1, 2, 3)], scuro)
    tela = materiale("tela", (1, 1, 1), 0.85)
    n = tela.node_tree.nodes.new("ShaderNodeTexImage")
    n.image = bpy.data.images.load(os.path.join(props, "cas_bandiere.png"), check_existing=True)
    tela.node_tree.links.new(n.outputs[0], tela.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    for quale, u0, x, z, g in (("italia", 0.0, -0.150, 1.15, 0.52), ("europa", 0.5, -0.088, 1.15, 0.52)):
        r = np.array(json.load(open(os.path.join(RADICE, "Tools", "sorgenti", "caserma_interno", f"drappo_{quale}.json"))))
        m, k = r.shape[:2]
        p = r.reshape(-1, 3)
        p = (p - [(p[:, 0].min() + p[:, 0].max()) / 2, p[:, 1].mean(), p[:, 2].min()]) * g + [x, 0.55 if quale == "italia" else 0.62, z]
        aggiungi(quale, p.tolist(), [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(m - 1) for i in range(k - 1)], tela,
                 [(u0 + 0.004 + i / (k - 1) * 0.492, 0.004 + j / (m - 1) * 0.992) for j in range(m) for i in range(k)])
    altri = [o for o in sc.objects if o not in fatti and o.type in ("MESH", "CURVE")]
    for o in altri:
        o.hide_render = True
    sc.render.resolution_percentage = 50
    sc.cycles.samples = 16
    sc.render.filepath = os.path.join(cartella, "dietro.png")
    bpy.ops.render.render(write_still=True)
    sc.render.resolution_percentage = 100
    sc.cycles.samples = 12 if bozza else 80
    for o in altri:
        o.hide_render = False
    for o in fatti:
        o.hide_render = True


def scena():
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = L, A
    sc.view_settings.view_transform = "Standard"
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.36, 0.36, 0.38, 1)
    cam = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = PX * A
    cam.location = (CX, -3, CZ)
    cam.rotation_euler = (math.pi / 2, 0, 0)
    for p, forza, lato, col in (((-0.9, -1.5, 2.3), 25, 0.7, (1, 0.97, 0.93)), ((1.3, -1.2, 1.7), 5, 1.0, (0.92, 0.96, 1)), ((0.7, 0.9, 2.3), 7, 0.4, (1, 0.95, 0.88))):       # principale, schiarita, controluce
        d = bpy.data.lights.new("l", "AREA")
        d.energy, d.size, d.color = forza, lato, col
        o = bpy.data.objects.new("l", d)
        o.location = p
        o.rotation_euler = (Vector((0.02, 0, 1.55)) - Vector(p)).to_track_quat("-Z", "Y").to_euler()
        sc.collection.objects.link(o)
    return sc


if __name__ == "__main__" and bpy:
    a = sys.argv[sys.argv.index("--") + 1:]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    testa, corpo = monta(a[0])
    materiali(testa, corpo, a[0])
    occhiali(testa)
    sc = scena()
    sfondo(sc, a[0], "--bozza" in a)
    sc.render.film_transparent = True
    sc.render.filepath = os.path.join(a[0], "persona.png")
    bpy.ops.render.render(write_still=True)
elif __name__ == "__main__":
    from PIL import Image, ImageFilter
    a = [os.path.abspath(sys.argv[1]), *sys.argv[2:]]
    mano(a[0])
    subprocess.run(["blender", "-b", "--python-exit-code", "1", "--python", os.path.abspath(__file__), "--", *a], check=True)
    im = Image.open(os.path.join(a[0], "dietro.png")).convert("RGB").resize((L, A), Image.BICUBIC).filter(ImageFilter.GaussianBlur(5))
    chi = Image.open(os.path.join(a[0], "persona.png"))
    im.paste(chi, (0, 0), chi)
    im.save(os.path.join(a[0], "ritratto.png"))
    if "--bozza" not in a:
        im.resize((512, 512), Image.LANCZOS).save(os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props", "cas_presidente.png"))
