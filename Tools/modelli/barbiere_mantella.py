"""
La mantella del barbiere (Props/barbiere_mantella.json), quella che Mesciu Rafeli mette a chi si siede (Missions/Barbiere.cs). Non è una simulazione: è il
telo più basso che sta sopra a Uccio seduto, con tutti i suoi vestiti insieme, e ai braccioli della poltrona; poi cade dritto e fa le pieghe. Così copre
mani, cappucci e colletti e non si buca con nessun abito. La posa è quella del gioco (posa_carte.json, Core/PosaCarte.cs).

Origine: a terra, al centro del sedile; chi è seduto guarda +z di Unity (+Y di Blender). Alzata = quanto la poltrona è più alta di una sedia da 45 cm.

    blender -b --python Tools/modelli/barbiere_mantella.py [-- --scatto file.png]      servono gli uccio*.fbx veri (git lfs pull)
"""
import glob
import json
import math
import os
import sys

import bmesh
import bpy
import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [QUI, os.path.join(QUI, "..")]
import _comune  # noqa: E402
import fbx_corpo as FC  # noqa: E402
from _comune import esporta_prop, materiale, nuova_scena, srgb  # noqa: E402

ALZATA, ANCHE = 0.10, 0.3315                       # come in Missions/Barbiere.cs e in PosaCarte
PASSO, LATO = 0.01, 0.75                           # la griglia del telo visto dall'alto
GIRI, ANELLI = 84, 40                              # spicchi e passi lungo la caduta
LUNGA = 0.98                                       # dal collo all'orlo
COLLO = (0.0, 0.112)                               # x, z del centro del collo
LISCIO = 0.10                                      # il telo non scende nei vuoti più stretti del doppio


def corpi():
    d = json.load(open(os.path.join(FC.PERSONAGGI, "..", "posa_carte.json"), encoding="utf-8"))
    rot = {o: d["rot"][i * 4:i * 4 + 4] for i, o in enumerate(d["ossa"])}
    pos = {o: d["pos"][i * 3:i * 3 + 3] for i, o in enumerate(d["ferme"])}
    for f in sorted(glob.glob(os.path.join(FC.PERSONAGGI, "uccio*.fbx"))):
        c = FC.Corpo(f)
        yield c, c.posa(rot, pos) + [0, ALZATA, ANCHE]


def griglia(punti):
    n = int(2 * LATO / PASSO) + 1
    h = np.full((n, n), -1.0)
    i = np.round((punti[:, 0] + LATO) / PASSO).astype(int)
    j = np.round((punti[:, 2] + LATO) / PASSO).astype(int)
    ok = (i >= 0) & (j >= 0) & (i < n) & (j < n)
    np.maximum.at(h, (i[ok], j[ok]), punti[ok, 1])
    return h


def sposta(h, di, dj, vuoto):
    o = np.full_like(h, vuoto)
    n = h.shape[0]
    o[max(di, 0):n + min(di, 0), max(dj, 0):n + min(dj, 0)] = h[max(-di, 0):n + min(-di, 0), max(-dj, 0):n + min(-dj, 0)]
    return o


def telo(h):
    """Chiude i vuoti stretti (fra le gambe, fra braccia e fianchi) con una palla, poi limita la pendenza: dai bordi cade quasi dritto."""
    k = int(LISCIO / PASSO)
    palla = [(a, b, math.sqrt(LISCIO ** 2 - (a * a + b * b) * PASSO ** 2)) for a in range(-k, k + 1) for b in range(-k, k + 1) if (a * a + b * b) * PASSO ** 2 <= LISCIO ** 2]
    su = np.full_like(h, -9.0)
    for a, b, z in palla:
        su = np.maximum(su, sposta(h, a, b, -9) + z)
    giu = np.full_like(h, 9.0)
    for a, b, z in palla:
        giu = np.minimum(giu, sposta(su, a, b, 9) - z)
    h = giu
    h = np.maximum.reduce([sposta(h, a, b, -9) for a in range(-2, 3) for b in range(-2, 3) if a * a + b * b <= 5])      # due centimetri di agio sui fianchi
    for _ in range(80):                            # pendenza massima 5: un passo alla volta, nelle otto direzioni
        prima = h
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)):
            h = np.maximum(h, sposta(h, a, b, -9) - 5 * PASSO * math.hypot(a, b))
        if np.abs(h - prima).max() < 1e-4:
            break
    for _ in range(5):
        h = np.maximum(h, sum(sposta(h, a, b, -1) for a in (-1, 0, 1) for b in (-1, 0, 1)) / 9)
    return h


def leggi(h, x, z):
    u, w = (x + LATO) / PASSO, (z + LATO) / PASSO
    n = h.shape[0] - 2
    i, j = min(max(int(u), 0), n), min(max(int(w), 0), n)
    a, b = min(max(u - i, 0), 1), min(max(w - j, 0), 1)
    return (h[i, j] * (1 - a) + h[i + 1, j] * a) * (1 - b) + (h[i, j + 1] * (1 - a) + h[i + 1, j + 1] * a) * b


def densi(v, t):
    """Tanti punti su ogni triangolo: la griglia non deve avere buchi."""
    a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]
    out = []
    for u in np.linspace(0, 1, 7):
        for w in np.linspace(0, 1 - u, 7):
            out.append(a * u + b * w + c * (1 - u - w))
    return np.concatenate(out)


def costruisci():
    h = None
    pelle = []
    for c, v in corpi():
        corpo = c.t[c.m == next(i for i, m in enumerate(c.mat) if "body" in m)]
        g = griglia(densi(v, corpo))
        h = g if h is None else np.maximum(h, g)
        pelle.append(v[np.unique(c.t[c.m == next(i for i, m in enumerate(c.mat) if "head" in m)])])
    pelle = np.concatenate(pelle)
    for s in (-1, 1):                              # braccioli e fianchi della poltrona (barbiere.py)
        x, z = np.meshgrid(np.arange(0.245, 0.331, 0.01) * s, np.arange(-0.2, 0.235, 0.01))
        h = np.maximum(h, griglia(np.c_[x.ravel(), np.full(x.size, 0.815), z.ravel()]))
    h = telo(h)
    righe = []
    for k in range(GIRI):
        a = k * math.tau / GIRI                    # 0 = davanti
        sx, sz = math.sin(a), math.cos(a)
        # il collare: su un piano inclinato, alto dietro, a filo della pelle
        rel = pelle - [COLLO[0], 0, COLLO[1]]
        r = np.hypot(rel[:, 0], rel[:, 2])
        piano = 1.302 - 0.5 * rel[:, 2]
        vicino = (np.abs(pelle[:, 1] - piano) < 0.022) & (r < 0.1) & ((rel[:, 0] * sx + rel[:, 2] * sz) > 0.9 * r)
        r0 = (r[vicino].max() if vicino.any() else 0.058) + 0.007
        righe.append((a, sx, sz, r0))
    r0 = np.array([q[3] for q in righe])
    for _ in range(6):
        r0 = np.maximum(r0, (np.roll(r0, 1) + r0 + np.roll(r0, -1)) / 3) * 0.5 + 0.5 * (np.roll(r0, 1) + r0 + np.roll(r0, -1)) / 3
    punti = []
    for (a, sx, sz, _), rr in zip(righe, r0):
        alto = 1.302 - 0.5 * rr * sz
        prof = [(rr + 0.001, alto + 0.012), (rr + 0.004, alto - 0.010)]
        q, y = rr + 0.012, alto - 0.018
        while q < 0.62:                            # la caduta, dal collare in fuori
            cima = leggi(h, COLLO[0] + q * sx, COLLO[1] + q * sz) + 0.013
            prof.append((q, max(min(y, max(cima, y - 0.05)), cima, 0.06)))
            y = prof[-1][1]
            q += 0.004
        p = np.array(prof[2:])
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
        dietro = 0.5 - 0.5 * math.cos(a)           # 1 = alla schiena: lì finisce dentro lo schienale
        lunga = LUNGA - 0.42 * max(0.0, (dietro - 0.55) / 0.45)
        colonna = prof[:2]
        for i in range(ANELLI):
            f = lunga * (i / (ANELLI - 1)) ** 1.05
            q, y = np.interp(f, s, p[:, 0]), np.interp(f, s, p[:, 1])
            pend = np.interp(f + 0.02, s, p[:, 1]) - np.interp(max(f - 0.02, 0), s, p[:, 1])
            cade = min(1, abs(pend) / 0.036)       # le pieghe: dove il telo pende, sempre più fonde verso l'orlo
            q += cade * max(0, f - 0.2) * (0.026 * (1 + math.sin(a * 13 + 0.7 * math.sin(a * 3))) + 0.012 * (1 + math.sin(a * 22 + 1.3)))
            y += (1 - cade) * 0.0035 * math.sin(a * 17 + f * 9)
            colonna.append((q, y))
        punti.append([(COLLO[0] + q * sx, y, COLLO[1] + q * sz) for q, y in colonna])
    p = np.array(punti)
    p[:, 2:] = (np.roll(p, 1, 0) + 2 * p + np.roll(p, -1, 0))[:, 2:] / 4      # via i gradini fra uno spicchio e l'altro
    return p


def mesh(M, punti):
    """Blender: x, z, y, come legge esporta_prop. Collare e orlo bordò, in un oggetto loro (l'esportazione tiene un materiale per oggetto)."""
    bm = bmesh.new()
    n = punti.shape[1]
    v = [[bm.verts.new((x, z, y)) for x, y, z in col] for col in punti]
    for k in range(GIRI):
        a, b = v[k], v[(k + 1) % GIRI]
        for i in range(n - 1):
            f = bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
            f.smooth, f.material_index = True, 1 if i < 2 or i == n - 2 else 0
    me = bpy.data.meshes.new("mantella")
    bm.normal_update()
    if sum(f.normal.z for f in bm.faces) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces[:])
    rovescio = bmesh.ops.duplicate(bm, geom=bm.faces[:])["geom"]
    rf = [g for g in rovescio if isinstance(g, bmesh.types.BMFace)]
    bmesh.ops.reverse_faces(bm, faces=rf)
    via = [f for f in rf if max(q.co.z for q in f.verts) > 0.72]
    bmesh.ops.delete(bm, geom=via, context="FACES")
    bm.normal_update()
    for q in {q for f in rf if f.is_valid for q in f.verts}:      # due millimetri sotto: se no le due facce sfarfallano
        q.co += q.normal * 0.002
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    for k, nome in enumerate(("telo", "bordo")):
        q = me.copy()
        b = bmesh.new()
        b.from_mesh(q)
        bmesh.ops.delete(b, geom=[f for f in b.faces if f.material_index != k], context="FACES")
        for f in b.faces:
            f.material_index = 0
        b.to_mesh(q)
        b.free()
        q.materials.append(M[nome])
        _comune._collega(bpy.data.objects.new("mantella", q))


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    nuova_scena()
    M = {"telo": materiale("mantella_telo", srgb(232, 226, 210)), "bordo": materiale("mantella_bordo", srgb(112, 26, 36))}
    p = costruisci()
    mesh(M, p)
    print("MANTELLA alta", p[..., 1].min().round(3), p[..., 1].max().round(3), "larga", p[..., 0].min().round(3), p[..., 0].max().round(3), "z", p[..., 2].min().round(3), p[..., 2].max().round(3))
    esporta_prop("barbiere_mantella")
    if "--scatto" in args:
        for c, v in corpi():
            if c.nome not in args:
                continue
            me = bpy.data.meshes.new("corpo")
            me.from_pydata([(x, z, y) for x, y, z in v], [], [tuple(t) for t in c.t.tolist()])
            for f in me.polygons:
                f.use_smooth = True
            me.materials.append(materiale("corpo", srgb(90, 130, 190)))
            _comune._collega(bpy.data.objects.new("corpo", me))
        from barbiere import poltrona, tavolozza
        poltrona(tavolozza(), 0, 0, False)
        for o in bpy.data.objects:                 # la poltrona guarda -x: qui +Y
            if o.name.split(".")[0] not in ("mantella", "corpo") and o.type == "MESH":
                o.data.transform(__import__("mathutils").Matrix.Rotation(-math.pi / 2, 4, "Z"))
        from mathutils import Vector
        s = bpy.context.scene
        s.render.engine = "BLENDER_EEVEE_NEXT"
        s.world = s.world or bpy.data.worlds.new("w")
        s.world.use_nodes = True
        s.world.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.36, 0.4, 1)
        for d, e in (((0.6, -0.5, -1), 3.0), ((-0.8, -0.4, -0.5), 1.0)):
            l = bpy.data.objects.new("sole", bpy.data.lights.new("sole", "SUN"))
            l.data.energy, l.rotation_euler = e, Vector(d).to_track_quat("-Z", "Y").to_euler()
            s.collection.objects.link(l)
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
        s.collection.objects.link(cam)
        s.camera, cam.data.lens = cam, 40
        s.render.resolution_x, s.render.resolution_y = 560, 640
        base = args[args.index("--scatto") + 1]
        for k, da in enumerate(((-0.5, 1.9, 1.6), (1.5, 0.9, 1.3), (-1.2, -1.5, 1.7))):
            cam.location = da
            cam.rotation_euler = (Vector((0, 0.1, 0.9)) - Vector(da)).to_track_quat("-Z", "Y").to_euler()
            s.render.filepath = base.replace(".png", f"_{k}.png")
            bpy.ops.render.render(write_still=True)
