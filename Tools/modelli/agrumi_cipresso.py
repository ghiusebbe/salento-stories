"""
Alberi dei giardini (oggetti ripetuti, JSON leggero per il gioco, con texture di foglie e corteccia):
  arancio_1, arancio_2  arancio amaro dei chiostri e dei giardini murati: chioma tonda di 1,3 m di raggio, alto 3 m, con i frutti
  cipresso_1            cipresso (Cupressus sempervirens) di conventi e cimiteri: colonna scura, alto 13 m

    blender -b --python Tools/modelli/agrumi_cipresso.py
Anteprima in Docs/Salento/modelli/agrumi_cipresso.png. Nel gioco si mettono col campo "arredi" di un luogo.
"""
import math
import os
import random
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comune import _mesh_da_bmesh, esporta_prop, nuova_scena, render_anteprima  # noqa: E402
from _alberi import chioma, mat_tex, mostra, tex_chioma, tex_corteccia, tronco  # noqa: E402

T_ARANCIO = tex_chioma("chioma_arancio", (38, 62, 24), (122, 150, 62), 31, foglia=(8.5, 3.6), n=230)
T_CIPRESSO = tex_chioma("chioma_cipresso", (20, 32, 20), (66, 86, 48), 32, foglia=(6.0, 1.5), n=210, aghi=True)
C_ARANCIO = tex_corteccia("corteccia_arancio", (112, 98, 80), 33)


def arancio(seed, frutti):
    rng = random.Random(seed)
    nuova_scena()
    foglie, corteccia = mat_tex("arancio_foglie", T_ARANCIO, cutout=True), mat_tex("arancio_tronco", C_ARANCIO)
    cima = Vector((rng.uniform(-0.08, 0.08), 0.03, 0.75))
    tronco("tronco", [(0, 0, -0.1), cima * 0.5, cima], [0.10, 0.08, 0.075], corteccia, rng, lati=6, nodi=0.06)
    centro = Vector((cima.x, cima.y, 1.80))
    for k in range(3):
        a = 2 * math.pi * k / 3 + rng.uniform(-0.4, 0.4)
        tronco(f"ramo{k}", [cima, centro + Vector((math.cos(a) * 0.55, math.sin(a) * 0.55, 0.0))], [0.055, 0.025], corteccia, rng, lati=4, nodi=0.03)
    ciuffi = [(centro, (0.90, 0.90, 0.85))]
    for k in range(6):
        a = 2 * math.pi * k / 6 + rng.uniform(-0.3, 0.3)
        ciuffi.append((centro + Vector((math.cos(a) * 0.68, math.sin(a) * 0.68, rng.uniform(-0.40, 0.40))), (0.55, 0.55, 0.50)))
    chioma("chioma", ciuffi, foglie, rng, lato=0.72, densita=1.45)
    arance = bpy.data.materials.new("arancio_frutti")
    arance.diffuse_color = (0.80, 0.25, 0.02, 1)
    arance.use_nodes = True
    arance.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.80, 0.25, 0.02, 1)
    bm = bmesh.new()
    for _ in range(frutti):
        t, u = rng.uniform(0, 2 * math.pi), rng.uniform(-0.75, 0.45)
        q = math.sqrt(1 - u * u) * rng.uniform(1.06, 1.20)
        p = centro + Vector((q * math.cos(t), q * math.sin(t), 0.95 * u))
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.045, matrix=Matrix.Translation(p))
    _mesh_da_bmesh("frutti", bm, arance)


def cipresso(seed):
    rng = random.Random(seed)
    nuova_scena()
    foglie, corteccia = mat_tex("cipresso_foglie", T_CIPRESSO, cutout=True), mat_tex("arancio_tronco", C_ARANCIO)
    tronco("tronco", [(0, 0, -0.2), (0, 0, 1.2), (0, 0, 7.0)], [0.27, 0.20, 0.10], corteccia, rng, lati=7, nodi=0.06)
    profilo = [(1.2, 0.55), (1.8, 0.80), (2.9, 1.05), (4.3, 1.15), (5.7, 1.12), (7.1, 1.02), (8.5, 0.88), (9.8, 0.70), (11.0, 0.48), (12.1, 0.26)]
    nocciolo = bpy.data.materials.new("cipresso_ombra")     # il pieno scuro dentro: la chioma non si vede attraverso
    nocciolo.diffuse_color = (0.012, 0.022, 0.010, 1)
    nocciolo.use_nodes = True
    nocciolo.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = nocciolo.diffuse_color
    bm, lati = bmesh.new(), 7
    giri = [[bm.verts.new((r * 0.80 * math.cos(2 * math.pi * k / lati), r * 0.80 * math.sin(2 * math.pi * k / lati), z)) for k in range(lati)] for z, r in profilo]
    for g, h in zip(giri, giri[1:]):
        for k in range(lati):
            bm.faces.new((g[k], g[(k + 1) % lati], h[(k + 1) % lati], h[k]))
    bm.faces.new(giri[0][::-1])
    bm.faces.new(giri[-1])
    _mesh_da_bmesh("nocciolo", bm, nocciolo)
    bm = bmesh.new()                                       # i rametti: carte alte e strette appoggiate alla colonna, un po' aperte in punta
    uvl = bm.loops.layers.uv.new()
    for _ in range(330):
        z = 1.1 + 11.6 * rng.random() ** 1.15
        r = next(a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]) for a, b in zip([(1.0, 0.55)] + profilo, profilo + [(13.0, 0.06)]) if z <= b[0])
        t = rng.uniform(0, 2 * math.pi)
        fuori = Vector((math.cos(t), math.sin(t), 0))
        w = (Vector((-math.sin(t), math.cos(t), 0)) + fuori * rng.uniform(-0.5, 0.5)).normalized() * rng.uniform(0.30, 0.48) * (0.5 + 0.5 * min(1, r))
        su = (Vector((0, 0, 1)) + fuori * rng.uniform(-0.12, 0.22)) * rng.uniform(0.55, 0.85)
        c = fuori * r * rng.uniform(0.80, 0.98) + Vector((0, 0, z))
        f = bm.faces.new([bm.verts.new(c + w * sx + su * sy) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        for loop, uv in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
            loop[uvl].uv = uv
    ob = _mesh_da_bmesh("chioma", bm, foglie)
    ob["centro_chioma"], ob["raggi_chioma"], ob["doppia"] = [0, 0, 6.5], [1.2, 1.2, 9.0], 1


for n, (seme, frutti) in enumerate(((41, 12), (47, 8)), 1):
    arancio(seme, frutti)
    esporta_prop(f"arancio_{n}")
cipresso(53)
esporta_prop("cipresso_1")

mostra(("arancio_1", "arancio_2", "cipresso_1"), lambda nome: 4)
render_anteprima("agrumi_cipresso", distanza=34, altezza_camera=6, larga=True)
