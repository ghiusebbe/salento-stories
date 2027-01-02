"""
Mesciu Rafeli che taglia, senza Unity: la stanza, la mantella e l'attrezzo del gioco (Props/*.json), Uccio seduto (posa_carte.json) e il barbiere con le
mani messe dagli stessi conti di Missions/Barbiere.Scena.cs, Core/Spuntino.cs e Core/SpingePorta.cs (Presa.Stringi e Presa.Appoggia). Posti, punti della testa
e lunghezza del braccio si leggono dal codice: cambiati lì, si rilancia e si guarda.

    python3 Tools/prova_barbiere.py                                   solo i numeri: quanto la mano resta lontana, quanto si piega il polso
    blender -b -t 2 --python Tools/prova_barbiere.py -- <file.png> <secondi> [barba] [macchinetta] [lato|gioco|faccia|mano|dietro]

"gioco" è la telecamera della scena, "faccia" quella di quando si sceglie. uccio.fbx e folla_anziano_03.fbx sono in Git LFS.
"""
import json
import os
import re
import sys

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import fbx_corpo as F
import mangia_panino as P
import spinge_porta as SP
from prende_lancia import attorno

CS = open(os.path.join(QUI, "..", "Assets", "Salento", "Scripts", "Missions", "Barbiere.Scena.cs"), encoding="utf-8").read()
n, su = P.n, np.array([0, 1.0, 0])
tre = lambda s: np.array([float(x) for x in re.findall(r"(-?[\d.]+)f", s)])
vet = lambda k: tre(re.search(k + r" = new Vector[23]\((.*?)\)", CS).group(1))
punti = lambda k: [tre(x) for x in re.findall(r"new Vector3\((.*?)\)", re.search(k + r" =\s*\{(.*?)\};", CS, re.S).group(1))]
BRACCIO = float(re.search(r"Braccio = ([\d.]+)f", CS).group(1))
SEDILE, AVANTI, DESTRA = vet("s_sedile"), np.array([-1.0, 0, 0]), np.array([0, 0, 1.0])      # chi è seduto guarda gli specchi, a -x


def seduto():
    """Uccio in poltrona: vertici nella stanza, testa e bocca."""
    d = json.load(open(os.path.join(F.PERSONAGGI, "..", "posa_carte.json"), encoding="utf-8"))
    rot = {o: d["rot"][i * 4:i * 4 + 4] for i, o in enumerate(d["ossa"])}
    pos = {o: d["pos"][i * 3:i * 3 + 3] for i, o in enumerate(d["ferme"])}
    c = F.Corpo(os.path.join(F.PERSONAGGI, "uccio.fbx"))
    nella = lambda p: SEDILE + np.outer(p[:, 0], DESTRA) + np.outer(p[:, 1], su) + np.outer(p[:, 2] + 0.3315, AVANTI)
    v = nella(c.posa(rot, pos))
    osso = lambda o: nella((c.M[o][:3, 3] * [1, 1, -1])[None])[0]
    occhi = osso("DEF-neck") + su * 0.2 + AVANTI * 0.05
    return v, occhi, osso("DEF-head") + su * 0.021 + AVANTI * 0.123


def lavora(t, barba, macchinetta, occhi, bocca):
    """(il barbiere, dove tiene l'attrezzo, asse, palmo, la punta): Barbiere.Mano."""
    testa = occhi - AVANTI * 0.03
    d = vet("s_daFianco" if barba else "s_daDietro")
    p = SEDILE * [1, 0, 1] + DESTRA * d[0] + AVANTI * d[1]
    verso = testa - p
    lui = P.Chi(p, np.degrees(np.arctan2(verso[0], verso[2])))
    lui.anima(*F.Clip("Gesto_Fermo_Loop").a(t % 2))
    P.busto(lui, 7)
    av, de = n(verso * [1, 0, 1]), None
    de = np.cross(su, av)
    centro, q = (bocca - AVANTI * 0.07, punti("s_puntiBarba")) if barba else (testa, punti("s_punti"))
    passo = t / 1.1
    k = int(passo)
    u = np.clip((passo - k - 0.7) / 0.3, 0, 1)
    a = n(P.slerp(n(q[k % len(q)]), n(q[(k + 1) % len(q)]), u * u * (3 - 2 * u)))
    punta = centro + (de * a[0] + su * a[1] - av * a[2]) * (0.085 if barba else 0.115)
    m = re.search(r"asse = \(avanti \* ([\d.]+)f - destra \* ([\d.]+)f \+ su \* ([\d.]+)f\)", CS)
    asse = n(av * float(m.group(1)) - de * float(m.group(2)) + su * float(m.group(3)))
    m = re.search(r"dita = Vector3.ProjectOnPlane\(avanti \* ([\d.]+)f \+ su \* ([\d.]+)f - destra \* (-?[\d.]+)f, asse\)", CS)
    dita = n(P.piano(av * float(m.group(1)) + su * float(m.group(2)) - de * float(m.group(3)), asse))
    palmo = np.cross(dita, asse)
    dove = punta - asse * (0.12 if macchinetta else 0.155)
    spalla = lui.nella(lui.P["DEF-upper_arm.R"])
    v = dove - spalla
    lungo = np.linalg.norm(v)
    dove = spalla + v * min(1, BRACCIO / lungo)
    giro = lambda w: w @ lui.gira.T
    manca, polso = lui.stringi(lui.sua(dove), giro(asse), giro(palmo), 0.021 if macchinetta else 0.014, 1, 1)
    sin = SP.Mano(lui.c, "L")
    spalla_sua = occhi + DESTRA * 0.165 - AVANTI * 0.115 - su * 0.172
    manca2 = sin.appoggia(lui.W, lui.P, lui.sua(spalla_sua), giro(n(av * 0.15 - DESTRA * 0.35 - su)), su + np.array([1.0, 0, 0]) * 0.25, 1)
    for o in sin.o:
        lui.rel[o] = (lui.W[lui.c.su[o]].T @ lui.W[o], lui.rel[o][1])
        lui.toccate.add(o)
    print("t %.2f  dalla spalla %.2f  punta corta di %.1f cm  polso %.0f  sinistra: manca %.1f cm, polso %.0f" % (t, lungo, 100 * max(0, lungo - BRACCIO), polso, 100 * manca2, sin.storto))
    return lui, dove, asse, palmo, punta


def scatto(a):
    import bpy
    from mathutils import Matrix, Vector
    file, t, barba, macch = os.path.abspath(a[0]), float(a[1]), "barba" in a, "macchinetta" in a
    v, occhi, bocca = seduto()
    vista = next((k for k in ("lato", "faccia", "mano", "dietro", "gioco") if k in a), "gioco")
    testa = occhi - AVANTI * 0.03
    da, verso = {"gioco": (testa + AVANTI * 1.0 - DESTRA * 0.62 + su * 0.06, testa + DESTRA * 0.16 - su * 0.03), "lato": (testa + AVANTI * 1.1 + DESTRA * 1.5 + su * 0.25, testa + DESTRA * 0.25 - su * 0.3),
                 "faccia": (testa + AVANTI * 0.9 + DESTRA * 0.3, testa - su * 0.03), "mano": (testa + AVANTI * 0.75 + DESTRA * 0.55 + su * 0.12, testa + DESTRA * 0.17 - su * 0.16), "dietro": (testa - AVANTI * 1.25 - DESTRA * 0.5 + su * 0.3, testa - su * 0.35)}[vista]
    dati = lambda p: ",".join("%.3f" % x for x in p)
    campo = {"gioco": 46, "lato": 46, "faccia": 34, "mano": 34, "dietro": 50}[vista]
    lente = 18 / (np.tan(np.radians(campo / 2)) * 1.6)
    sys.argv = ["x", "--", "barbiere_interno", file, dati(da), dati(verso), "%.2f" % lente]
    testo = open(os.path.join(QUI, "guarda_interno.py"), encoding="utf-8").read().replace("bpy.ops.render.render(write_still=True)", "")
    g = {"__file__": os.path.join(QUI, "guarda_interno.py"), "__name__": "g"}
    exec(compile(testo, "guarda_interno.py", "exec"), g)

    def posa(nome, M):
        prima = set(bpy.data.objects)
        g["carica"](nome)
        for o in set(bpy.data.objects) - prima:
            o.matrix_world = M
            c = g["json"].load(open(os.path.join(g["DATI"], "Props", nome + ".json"), encoding="utf-8"))["materials"]
            m = bpy.data.materials.new(nome)                      # qui le luci servono: niente luce cotta
            m.use_nodes = True
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Base Color"].default_value = (*(x ** 2.2 for x in next(x["color"] for x in c if x["name"] == o.data.materials[0].name.split(".")[0])), 1)
            b.inputs["Roughness"].default_value = 0.85
            tex = next(x.get("tex") for x in c if x["name"] == o.data.materials[0].name.split(".")[0])
            if tex:
                im = m.node_tree.nodes.new("ShaderNodeTexImage")
                im.image = bpy.data.images.load(os.path.join(g["DATI"], "Textures", tex + ".png"), check_existing=True)
                m.node_tree.links.new(im.outputs[0], b.inputs["Base Color"])
            o.data.materials[0] = m
            o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
            if nome != "barbiere_mantella":
                continue
            o.data.validate()
            o.data.update()
    B = lambda p: Vector((p[0], p[2], p[1]))

    def matrice(dove, x, y, z):                    # assi di Unity -> Blender: le colonne sono x, z, y
        m = Matrix.Identity(4)
        for k, c in enumerate((x, z, y)):
            m.col[k][:3] = B(c)
        m.translation = B(dove)
        return m
    posa("barbiere_mantella", matrice(SEDILE * [1, 0, 1], DESTRA, su, AVANTI))
    corpi = [("uccio", v)]
    if vista not in ("faccia", "dietro"):
        lui, dove, asse, palmo, _ = lavora(t, barba, macch, occhi, bocca)
        c = F.Corpo(os.path.join(F.PERSONAGGI, "folla_anziano_03.fbx"))
        for o in lui.toccate:
            lui.rot[o] = F.a_quat(lui.rel[o][0])
        corpi.append(("folla_anziano_03", lui.nella(c.posa(lui.rot, lui.pos))))
        posa("barbiere_macchinetta" if macch else "barbiere_forbici", matrice(dove, np.cross(-palmo, asse), -palmo, asse))
    for nome, v in corpi:
        prima = set(bpy.data.objects)
        bpy.ops.import_scene.fbx(filepath=os.path.join(F.PERSONAGGI, nome + ".fbx"), use_anim=False)
        nuovi = [o for o in bpy.data.objects if o not in prima]
        o = next(o for o in nuovi if o.type == "MESH")
        o.modifiers.clear()
        if o.data.shape_keys:
            o.shape_key_clear()
        o.parent = None
        o.matrix_world.identity()
        for x in nuovi:
            if x is not o:
                bpy.data.objects.remove(x)
        o.data.vertices.foreach_set("co", v[:, [0, 2, 1]].astype(np.float32).ravel())
        o.data.normals_split_custom_set([(0, 0, 0)] * len(o.data.loops))
        o.data.update()
        for m in o.data.materials:
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Roughness"].default_value, b.inputs["Metallic"].default_value = 0.8, 0
            for l in list(b.inputs["Alpha"].links):
                m.node_tree.links.remove(l)
            b.inputs["Alpha"].default_value = 1
            for x in m.node_tree.nodes if nome != "uccio" else ():                  # la giacca sua, come fa CharacterRandomizer
                f = os.path.join(F.PERSONAGGI, "barbiere_tex", os.path.basename(x.image.filepath)) if x.type == "TEX_IMAGE" and x.image else ""
                if os.path.exists(f):
                    x.image = bpy.data.images.load(f)
    for d, e in ((AVANTI * -1 - su * 0.7, 1.6), (su * -1 + AVANTI * 0.4, 1.1), (DESTRA * -1 - su * 0.3, 0.6)):
        l = bpy.data.objects.new("l", bpy.data.lights.new("l", "SUN"))
        l.data.energy, l.data.use_shadow = e, False
        l.rotation_euler = B(d).to_track_quat("-Z", "Y").to_euler()
        bpy.context.scene.collection.objects.link(l)
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    if "--" in sys.argv:
        scatto(sys.argv[sys.argv.index("--") + 1:])
    else:
        _, occhi, bocca = seduto()
        for barba in (False, True):
            print("barba" if barba else "capelli")
            for t in np.arange(0, 6.1, 0.55):
                lavora(t, barba, barba, occhi, bocca)
