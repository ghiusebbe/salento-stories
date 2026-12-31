"""
La granata in Blender: la stessa forma di Core/Granata.Forma.cs (che nel gioco la costruisce da sé), per la figura della ruota delle armi e per le anteprime.

  blender -b --python Tools/granata_icona.py -- <granata.glb>             con gli spigoli smussati, da fotografare
  ASSE=1,-0.22,0.12 blender -b --python Tools/icone_armi.py -- <granata.glb> Tools/sorgenti/hud/armi/granata.png
  python3 Tools/genera_hud.py armi

Se cambi una misura qui cambiala anche nel C#, e viceversa. Coordinate come in Unity (y in su), girate alla fine per Blender.
"""
import sys

import numpy as np

SPICCHI, FILE = 8, 5
LARGO, ALTO, SOLCO = 0.032, 0.043, 0.86
VERDE, FERRO = (0.27, 0.32, 0.17), (0.52, 0.50, 0.44)


def pelle(a, y, quanto):
    r = LARGO * quanto * (1 - (abs(y) / (ALTO * 1.12)) ** 2.6) ** (1 / 2.6)
    return np.array([r * np.cos(a), y, r * np.sin(a)])


def forma():
    """Le facce, ognuna coi suoi punti già in ordine: [(corpo, [a, b, c, d])], con la normale verso fuori nel sistema di Blender."""
    facce = []

    def faccia(corpo, punti, fuori):
        q = [np.array([p[0], p[2], p[1]]) for p in punti]               # x, z, y: scambiare due assi gira la mano, come fra Unity e Blender
        f = np.array([fuori[0], fuori[2], fuori[1]])
        n = sum(np.cross(q[i] - q[0], q[i + 1] - q[0]) for i in range(1, len(q) - 1))
        facce.append((corpo, q if n @ f >= 0 else q[::-1]))

    giro = lambda s: s * 2 * np.pi / SPICCHI
    su = np.array([0, 1.0, 0])
    for f in range(FILE):
        y0, y1 = -ALTO + 2 * ALTO * f / FILE, -ALTO + 2 * ALTO * (f + 1) / FILE
        my = (y1 - y0) * 0.16
        for s in range(SPICCHI):
            a0, a1 = giro(s), giro(s + 1)
            ma = (a1 - a0) * 0.13
            p = [pelle(a0, y0, SOLCO), pelle(a1, y0, SOLCO), pelle(a1, y1, SOLCO), pelle(a0, y1, SOLCO)]
            q = [pelle(a0 + ma, y0 + my, 1), pelle(a1 - ma, y0 + my, 1), pelle(a1 - ma, y1 - my, 1), pelle(a0 + ma, y1 - my, 1)]
            fuori = sum(q) / 4
            faccia(True, q, fuori)
            for i in range(4):
                j = (i + 1) % 4
                faccia(True, [p[i], p[j], q[j], q[i]], fuori)
    for y, v in ((-ALTO, -su), (ALTO, su)):
        faccia(True, [pelle(giro(s), y, SOLCO) for s in range(SPICCHI)], v)
    for r, y0, y1 in ((0.0115, ALTO - 0.002, ALTO + 0.014), (0.015, ALTO + 0.014, ALTO + 0.023)):
        c = [np.array([r * np.cos(giro(s)), 0, r * np.sin(giro(s))]) for s in range(SPICCHI)]
        for s in range(SPICCHI):
            u, v = c[s], c[(s + 1) % SPICCHI]
            faccia(False, [u + su * y0, v + su * y0, v + su * y1, u + su * y1], u + v)
        faccia(False, [k + su * y1 for k in c], su)
    leva = np.array([(-0.010, 0.0685), (0.020, 0.0685), (0.037, 0.049), (0.041, 0.012), (0.038, -0.016)])
    P = lambda q, x: np.array([x, q[1], q[0]])
    M = 0.0075
    for a, b in zip(leva, leva[1:]):
        t = (b - a) / np.linalg.norm(b - a)
        n = np.array([-t[1], t[0]]) * 0.0016
        faccia(False, [P(a + n, -M), P(a + n, M), P(b + n, M), P(b + n, -M)], P(n, 0))
        faccia(False, [P(a - n, -M), P(a - n, M), P(b - n, M), P(b - n, -M)], P(-n, 0))
        for x in (M, -M):
            faccia(False, [P(a + n, x), P(a - n, x), P(b - n, x), P(b + n, x)], [x, 0, 0])
    G, centro = 10, np.array([0, ALTO + 0.010, -0.027])

    def anello(i, k):
        a, b = i * 2 * np.pi / G, k * 0.5 * np.pi
        r = 0.0125 + 0.0018 * np.cos(b)
        return np.array([0.0018 * np.sin(b), r * np.sin(a), r * np.cos(a)])
    for i in range(G):
        for k in range(4):
            faccia(False, [centro + anello(i + x, k + y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))], anello(i + .5, k + .5) - anello(i + .5, k + 2.5))
    return facce


def oggetto(bpy, liscia=False):
    """Il modello in Blender. liscia: spigoli smussati, per la foto; se no com'è nel gioco."""
    facce = forma()
    v, idx, dove = [], [], {}
    for _, q in facce:
        for p in q:
            k = tuple(np.round(p, 6))
            if k not in dove:
                dove[k] = len(v)
                v.append(p)
    idx = [[dove[tuple(np.round(p, 6))] for p in q] for _, q in facce]
    m = bpy.data.meshes.new("granata")
    m.from_pydata([tuple(p) for p in v], [], idx)
    for nome, col, ruvido, metallo in (("corpo", VERDE, .55, .0), ("ferro", FERRO, .4, .0)):
        mat = bpy.data.materials.new("granata_" + nome)
        mat.use_nodes = True
        b = mat.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*[c ** 2.2 for c in col], 1)
        b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = ruvido, metallo
        m.materials.append(mat)
    for p, (corpo, _) in zip(m.polygons, facce):
        p.material_index = 0 if corpo else 1
    o = bpy.data.objects.new("granata", m)
    bpy.context.scene.collection.objects.link(o)
    if liscia:
        s = o.modifiers.new("smusso", "BEVEL")
        s.width, s.segments, s.limit_method, s.angle_limit = 0.0022, 3, "ANGLE", 0.35
        m.shade_smooth()
        o.modifiers.new("normali", "WEIGHTED_NORMAL").keep_sharp = True
    return o


if __name__ == "__main__":
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    oggetto(bpy, liscia=True)
    print(sum(len(q) - 2 for _, q in forma()), "triangoli nel gioco")
    bpy.ops.export_scene.gltf(filepath=sys.argv[sys.argv.index("--") + 1], export_apply=True)
