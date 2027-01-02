"""
Chi sta in auto, senza Unity: il busto che va in fuori nelle curve e in avanti nelle frenate, la testa che guarda la curva, gli specchietti e dietro, il
passeggero seduto, il gomito fuori dal finestrino. I conti sono quelli veri (Core/InViaggio.Conti.cs, compilato qui); la posa di partenza è quella di
Tools/pilota_moto.py, e le parti di Core/InViaggio.cs che toccano le ossa sono rifatte qui: se si cambia uno si cambia l'altro.

    bash Tools/librerie_unity.sh                                          # una volta per sessione
    blender -b --python Tools/prova_in_viaggio.py -- --controlla [436 ...]     # tutte le auto coi vetri chiari: mani che non arrivano, piedi, teste nel tetto, gomiti
    blender -b --python Tools/prova_in_viaggio.py -- <cartella> [--da s] [--a s] [--fps 15] [--largo 960] [--gomito] 436    # fotogrammi del giro di prova

Servono da Git LFS animazioni.fbx, i personaggi CHI e le auto.
"""
import json
import math
import os
import sys
import types

import bpy
import numpy as np
from mathutils import Matrix, Vector

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import prova_movenze as P  # noqa: E402

RISORSE = os.path.join(os.path.dirname(QUI), "Assets", "Salento", "Resources", "Salento")
CHI = ("folla_uomo_02", "folla_donna_03")
DESTRA, SU, AVANTI = np.eye(3)
PIEDE, COSCIA = 0.11, 0.62                                  # come in InViaggio.cs: piedi del passeggero dal centro del sedile, mani lungo la coscia


def carica(nome):
    with open(os.path.join(QUI, nome + ".py"), encoding="utf-8") as f:
        src = f.read().rsplit("main()", 1)[0]
    m = types.ModuleType(nome)
    m.__file__ = os.path.join(QUI, nome + ".py")
    exec(compile(src, nome, "exec"), m.__dict__)
    return m


pm = carica("pilota_moto")
norma, asse = pm.norma, pm.gira_asse


def piano(v, n):
    return v - n * (v @ n)


def braccio(s, n, polso, gomito_verso, quanto=0.99):
    """InViaggio.Braccio: porta il polso lì, col gomito da quella parte. Restituisce di quanto non ci arriva."""
    a, b, h = "DEF-upper_arm" + n, "DEF-forearm" + n, "DEF-hand" + n
    sp = s.pos(a).copy()
    l1, l2 = np.linalg.norm(s.pos(b) - sp), np.linalg.norm(s.pos(h) - s.pos(b))
    v = polso - sp
    tutto = np.linalg.norm(v)
    d = min(tutto, (l1 + l2) * quanto)
    v = norma(v)
    x = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    piega = sp + v * x + norma(piano(gomito_verso, v)) * math.sqrt(max(l1 * l1 - x * x, 0))
    s.punta(a, b, piega - sp)
    s.punta(b, h, sp + v * d - s.pos(b))
    return tutto - d


def appoggia(s, n, punto, palmo, su, gomito):
    """Presa.Appoggia."""
    lato = 1 if n == ".R" else -1
    b, h, med, ind, mig = (f"DEF-{o}{n}" for o in ("forearm", "hand", "f_middle.01", "f_index.01", "f_pinky.01"))
    palmo = norma(palmo)
    dita = norma(piano(su, palmo))
    pollice = -lato * np.cross(dita, palmo)
    lunga = np.linalg.norm(s.pos(med) - s.pos(h))
    manca = braccio(s, n, punto - dita * lunga * 0.6 - palmo * 0.032, gomito, 0.985)

    def gira_mano():
        f = s.pos(med) - s.pos(h)
        return pm.guarda(dita, palmo) @ pm.guarda(f, lato * np.cross(f, s.pos(ind) - s.pos(mig))).T
    k = norma(s.pos(h) - s.pos(b))
    u = s.pos(ind) - s.pos(mig)
    u, w = piano(u, k), piano(gira_mano() @ u, k)
    s.gira(b, asse(k, math.degrees(math.atan2(np.cross(u, w) @ k, u @ w)) * 0.5))
    s.gira(h, gira_mano())
    for j, d in enumerate(("index", "middle", "ring", "pinky")):
        tesa = norma(dita + pollice * (0.10 - 0.06 * j))
        o = [f"DEF-f_{d}.0{i}{n}" for i in (1, 2, 3)]
        s.punta(o[0], o[1], tesa)
        s.punta(o[1], o[2], tesa)
    o = [f"DEF-thumb.0{i}{n}" for i in (1, 2, 3)]
    for i in (0, 1):
        s.punta(o[i], o[i + 1], norma(dita * (0.45 + 0.25 * i) + pollice * 0.8))
    return manca


def liscio(x):
    x = min(max(x, 0), 1)
    return x * x * (3 - 2 * x)


def penzola(s, n, gomito, mezza, quanto=1):
    """InViaggio.Penzola: il gomito sulla soglia del finestrino e l'avambraccio giù lungo la portiera, larga "mezza" auto."""
    fuori = -1 if n == ".L" else 1
    l2, med = np.linalg.norm(s.pos("DEF-hand" + n) - s.pos("DEF-forearm" + n)), np.linalg.norm(s.pos("DEF-f_middle.01" + n) - s.pos("DEF-hand" + n))
    largo = min(max((mezza + 0.05 - abs(gomito[0])) / 0.22, 0.05), 0.6)
    t = liscio((quanto - 0.35) / 0.65)
    r = 1 - t
    giu = norma(norma(np.array([fuori * 0.42, 0.42, 0.55])) * r * r + norma(np.array([fuori * 0.75, 0, 0.65])) * 3 * r * t + norma(np.array([fuori * largo, -1, 0.45])) * t * t)
    palmo = norma(piano(-DESTRA * fuori - AVANTI * 0.35 - SU * 4.8 * r * t, giu))
    manca = appoggia(s, n, gomito + giu * (l2 + med * 0.6) + palmo * 0.032, palmo, giu - SU * 0.5 * t, gomito - s.pos("DEF-upper_arm" + n) + SU * 0.3)
    k = np.cross(norma(piano(giu - SU * 0.5 * t, palmo)), palmo)
    for d, g in (("index", 14), ("middle", 20), ("ring", 26), ("pinky", 30)):
        for i in (1, 2, 3):
            s.gira(f"DEF-f_{d}.0{i}{n}", asse(k, g))
    return manca


def siedi(s, voce, mezzeria):
    """InViaggio.Siedi: il passeggero, sul sedile accanto a quello di chi guida, con le mani sulle cosce."""
    sella, p = np.array(voce["seat"], float), voce["pedane"]
    s.sposta(pm.ANCHE + [0, sella[1], sella[2]] - s.pos("DEF-hips"))
    for n, lato in ((".R", 1), (".L", -1)):
        pm.gamba(s, n, lato, [lato * PIEDE, p[4], p[5]], 6)
    for osso, parte in (("spine.001", -1), ("neck", 0.5), ("head", 0.2)):
        s.gira("DEF-" + osso, asse(DESTRA, voce.get("schienale", 0) * parte))
    manca = []
    for n, lato in ((".R", 1), (".L", -1)):
        c, g = s.pos("DEF-thigh" + n), s.pos("DEF-shin" + n)
        k = norma(g - c)
        su = norma(piano(SU, k))
        manca.append(appoggia(s, n, c + (g - c) * COSCIA + su * 0.085, -su, k - DESTRA * lato * 0.35, DESTRA * lato - SU * 0.6 - AVANTI * 0.4))
    s.sposta(np.array([-sella[0], 0, 0]))
    return manca


def muovi(s, r, gomito=None, lato_fuori=".L"):
    """InViaggio.LateUpdate: r sono le uscite dei conti. Le mani tornano dove stavano. Restituisce di quanto non ci arrivano."""
    mani = {n: (s.pos("DEF-hand" + n).copy(), s.r[s.nomi.index("DEF-hand" + n)].copy()) for n in (".R", ".L")}

    def giro(gira, avanti, lato, k):
        return asse(SU, gira * k) @ asse(DESTRA, avanti * k) @ asse(AVANTI, -lato * k)
    for o in ("spine.001", "spine.002"):
        s.gira("DEF-" + o, giro(r[0], r[1], r[2], 0.5))
    for o, k in (("neck", 0.4), ("head", 0.6)):
        s.gira("DEF-" + o, giro(r[3], r[4] - 0.5 * r[1], r[5], k))
    manca = []
    for n in (".R", ".L"):
        dove, come = mani[n]
        manca.append(braccio(s, n, dove, s.pos("DEF-forearm" + n) - (s.pos("DEF-upper_arm" + n) + dove) / 2))
        i = s.nomi.index("DEF-hand" + n)
        s.gira("DEF-hand" + n, come @ s.r[i].T)
        if gomito is not None and n == lato_fuori and r[6] > 0:
            k = liscio(r[6] / 0.5)
            ossa = [j for j in s.sotto[s.nomi.index("DEF-upper_arm" + n)]]
            locale = lambda: {j: Matrix(s.r[s.padre[j]].T @ s.r[j]).to_quaternion() for j in ossa}
            prima = locale()
            manca[-1] = max(manca[-1], penzola(s, n, *gomito, r[6]))
            if k < 1:
                dopo = locale()
                for j in ossa:                               # i padri vengono prima dei figli
                    vuole = s.r[s.padre[j]] @ np.array(prima[j].slerp(dopo[j], k).to_matrix())
                    s.gira(s.nomi[j], vuole @ s.r[j].T)
    return manca


# ---------------------------------------------------------------- il giro di prova: secondi, velocità voluta (m/s), curva (gradi al secondo), freccia
GIRO = [(0, 0, 0, 0), (1.5, 0, 0, 1), (3.5, 8, 0, 1), (5, 8, 32, 1), (7.5, 14, 0, 0), (11, 14, -26, 0), (13, 14, 24, 0), (15, 14, 0, 0), (16.5, 0, 0, 0),
        (20.5, 0, 0, 0), (21, -2.5, -12, 0), (24.5, 0, 0, 0), (26, 0, 0, 0)]

DRITTO = [(0, 8, 0, 0), (9, 8, 30, 0), (11, 8, 0, 0)]       # con --gomito: un rettilineo, poi una curva


def giro(fps, sec=26, strada=GIRO):
    """Il mezzo: accelera a 2,5 m/s², frena a 7; la curva entra e esce in mezzo secondo."""
    v, w, fuori = 0.0, 0.0, []
    for i in range(int(sec * fps)):
        t = i / fps
        _, vv, ww, fr = [g for g in strada if g[0] <= t][-1]
        a = max(-7.0, min(2.5 if vv > v and vv > 0 else 7.0, (vv - v) * 4))
        v += a / fps
        w += (ww - w) * min(1, 5 / fps)
        fuori.append((v, w, a, fr))
    return fuori


def auto(i):
    """Le mesh dell'auto importata e i vetri davanti: {nome: (min, max)} in coordinate Unity."""
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    nuovi = pm.importa(os.path.join(RISORSE, "Veicoli", i + ".fbx"))
    bpy.context.view_layer.update()
    lati = {}
    for o in nuovi:
        if o.type == "MESH" and o.name.startswith(("Vetro_Lato0", "Vetro_Lato1")):
            p = np.array([o.matrix_world @ v.co for v in o.data.vertices])
            p = np.stack([-p[:, 0], p[:, 2], -p[:, 1]], 1)
            lati[".L" if p[:, 0].mean() < 0 else ".R"] = p
    return nuovi, lati


def soglia(p):
    """CarParts.Finestrino: il filo basso del vetro: quanto in fuori (tre centimetri in più li mette InViaggio), quanto alto, e da dove a dove va."""
    lo, hi = p.min(0), p.max(0)
    return np.array([lo[0] - 0.03 if lo[0] + hi[0] < 0 else hi[0] + 0.03, lo[1] + 0.08 * (hi[1] - lo[1]), 0]), lo[2], hi[2]


def controlla(voci, banco, persone):
    male = gomiti = 0
    fps = 30
    corse = {}
    for guida, mezz in ((1, 1), (0, -1)):
        banco("I", 7, mezz, guida)
        corse[guida] = [banco("N", 1 / fps, v, w, a, f, 0) for v, w, a, f in giro(fps)]
    n = np.array(corse[1])
    print(f"[viaggio] chi guida: busto di lato {np.abs(n[:, 2]).max():.0f} gradi, avanti {n[:, 1].max():.0f}, testa {np.abs(n[:, 3]).max():.0f}, giro più svelto della testa {np.abs(np.diff(n[:, 3])).max() * fps:.0f} gradi/s")
    for i, v in voci.items():
        _, vetri = auto(i)
        mezz = -np.sign(v["seat"][0])
        testa = []
        peggio = {}
        for guida in (1, 0):
            s = persone[1 - guida]
            s.riparti()
            manca = [0]
            if guida:
                pm.in_sella(s, v["seat"], v["manubrio"], v.get("gambe", 0), v["pedane"], v["schienale"])
            else:
                manca = siedi(s, v, mezz)
            fermo = [m.copy() for m in s.r], [p.copy() for p in s.p]
            fuori = max(manca)
            for r in corse[guida][::5]:
                s.r, s.p = [m.copy() for m in fermo[0]], [p.copy() for p in fermo[1]]
                fuori = max(fuori, *muovi(s, r))
            peggio[guida] = fuori * 100
            s.r, s.p = fermo
            testa.append(s.pos("DEF-head"))
        s = persone[0]
        n = ".L" if mezz > 0 else ".R"
        g = None
        if n in vetri:
            so, da, a = soglia(vetri[n])
            sp = s.pos("DEF-upper_arm" + n)
            g = banco("G", sp, so, np.linalg.norm(s.pos("DEF-forearm" + n) - sp), da, a)
            gomiti += g[0] > 0
        ko = max(peggio.values()) > 2
        male += ko
        print(f"[viaggio] {i} {v['modello']}: le mani non arrivano di cm {peggio[1]:.1f} (guida) {peggio[0]:.1f} (passeggero)"
              + (f", gomito {'sì' if g[0] else 'no'}: soglia {100 * (so[1] - sp[1]):.0f} cm dalla spalla, in fuori {100 * (abs(so[0]) - abs(sp[0])):.0f}" if g is not None else ", niente vetro") + ("  MALE" if ko else ""))
    print(f"[viaggio] {len(voci)} auto, {male} da guardare, gomito fuori in {gomiti}")


def scena(largo, alto):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light, sh.color_type, sh.show_cavity, sh.show_shadows = "STUDIO", "TEXTURE", True, False
    sc.display.render_aa = "8"
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x, sc.render.resolution_y = largo, alto
    sc.render.image_settings.file_format = "PNG"
    sc.world = bpy.data.worlds.new("cielo")
    sc.world.color = (0.55, 0.68, 0.8)
    cam = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    sc.collection.objects.link(cam)
    cam.data.clip_start = 0.02
    sc.camera = cam
    return sc, cam


def tinte(tinta):
    """Workbench colora solo con le immagini: a chi non ne ha una se ne dà una di un colore."""
    for m in bpy.data.materials:
        if not m.use_nodes or m.get("fatto"):
            continue
        m["fatto"] = 1
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if b is None:
            continue
        l = b.inputs["Base Color"].links
        if l and l[0].from_node.type == "TEX_IMAGE":
            m.node_tree.nodes.active = l[0].from_node
            continue
        q = tinta if m.name.startswith("vernice") else list(b.inputs["Base Color"].default_value)[:3]
        im = bpy.data.images.new("t_" + m.name, 4, 4)
        im.pixels = [*[x ** (1 / 2.2) for x in q], 1] * 16
        n = m.node_tree.nodes.new("ShaderNodeTexImage")
        n.image = im
        m.node_tree.nodes.active = n


def main():
    a = sys.argv[sys.argv.index("--") + 1:]

    def opzione(nome, altrimenti):
        if nome not in a:
            return altrimenti
        k = a.index(nome)
        valore = a[k + 1]
        del a[k:k + 2]
        return valore
    da, fino, fps, largo = float(opzione("--da", 0)), float(opzione("--a", 26)), int(opzione("--fps", 15)), int(opzione("--largo", 960))
    vista = opzione("--vista", "davanti")
    fuori = "--gomito" in a
    a = [x for x in a if x != "--gomito"]
    with open(os.path.join(RISORSE, "veicoli.json"), encoding="utf-8-sig") as f:
        voci = {str(v["model"]): v for v in json.load(f)["veicoli"] if v.get("schienale") and v["seat"][0]}
    banco = P.Banco(P.prepara("InViaggio.Conti.cs", "prova_in_viaggio.cs"))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    clip = pm.clip_seduta()
    persone = [pm.Persona(c, clip) for c in CHI]
    if "--controlla" in a:
        ids = [x for x in a if x != "--controlla"]
        return controlla({k: v for k, v in voci.items() if not ids or k in ids}, banco, persone)
    cartella, i = a
    os.makedirs(cartella, exist_ok=True)
    v = voci[i]
    nuovi, vetri = auto(i)
    sc, cam = scena(largo, largo * 9 // 16)
    for o in nuovi:
        o.hide_render = o.name.startswith("Vetro") or "collider" in o.name.lower()
    tinte((0.35, 0.05, 0.05))
    mezz = -np.sign(v["seat"][0])
    mezza = next(o for o in nuovi if o.name == "Scocca").dimensions.x / 2
    B = lambda q: Vector((-q[0], -q[2], q[1]))
    petto = np.array([0, v["seat"][1] + 1.0, v["seat"][2] - 0.25])
    dove, mira, cam.data.lens = {"davanti": (petto + [0.35, 0.35, 2.3], petto + [0, 0.02, 0], 50), "fianco": (petto + [-2.6, 0.25, 0.9], petto + [-0.2, 0, 0.1], 55),
                                 "sopra": (petto + [0, 1.9, 1.6], petto, 40)}[vista]
    cam.location = B(dove)
    cam.rotation_euler = (B(mira) - B(dove)).to_track_quat("-Z", "Y").to_euler()
    corse = {}
    strada = giro(60, strada=DRITTO if fuori else GIRO)
    for guida in (1, 0):
        banco("I", 7 if guida else 3, mezz if guida else -mezz, guida)
        corse[guida] = [banco("N", 1 / 60, *q, fuori and guida) for q in strada]
    fermi = []
    for guida in (1, 0):
        s = persone[1 - guida]
        s.riparti()
        pm.in_sella(s, v["seat"], v["manubrio"], v.get("gambe", 0), v["pedane"], v["schienale"]) if guida else siedi(s, v, mezz)
        fermi.append(([m.copy() for m in s.r], [p.copy() for p in s.p]))
    n = ".L" if mezz > 0 else ".R"
    for k in range(int(da * fps), int(fino * fps)):
        for o in [o for o in bpy.data.objects if o.name.startswith("Pilota")]:
            bpy.data.objects.remove(o, do_unlink=True)
        for guida in (1, 0):
            s = persone[1 - guida]
            s.r, s.p = [m.copy() for m in fermi[1 - guida][0]], [p.copy() for p in fermi[1 - guida][1]]
            r = corse[guida][min(int(k / fps * 60), len(strada) - 1)]
            g = None
            if guida and fuori and n in vetri:
                so, d0, d1 = soglia(vetri[n])
                sp = s.pos("DEF-upper_arm" + n)
                e = banco("G", sp, so, np.linalg.norm(s.pos("DEF-forearm" + n) - sp), d0, d1)
                g = (e[1:], mezza) if e[0] else None
            muovi(s, r, g, n)
            s.in_scena()
        tinte((0.35, 0.05, 0.05))
        sc.render.filepath = os.path.join(cartella, f"{k - int(da * fps):04d}.png")
        bpy.ops.render.render(write_still=True)


main()
