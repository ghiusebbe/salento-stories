"""
I tagli e le barbe di Modelli/barbiere (Tools/barbe_capelli.py) nella forma che usa il gioco (Core/Taglio.cs). Con Blender:

    blender -b --python-exit-code 1 --python Tools/tagli_in_gioco.py

Scrive in Resources/Salento/Tagli: ciocche dei capelli e delle barbe (<id>.bytes), veli da dipingere sul viso (<id>.png, 512), viso rasato, foglio delle
ciocche; e Scripts/Editor/cranio_uccio.json, da cui PersonaAnimator aggiunge alla testa di Uccio la forma "Corpo_Cranio".
Serve git lfs pull --include="Modelli/barbiere/*". I punti sono quelli della testa a riposo di uccio.fbx, in metri, assi di Unity: Blender (x, y, z) -> (x, z, y).

Il file delle ciocche, piccolo apposta: "TAGL", vertici, triangoli, forme (int32); posizioni (int16, decimi di millimetro); normali (sbyte x3); uv (uint16 x2, 65535 = 1);
triangoli (uint16 x3); poi per ogni forma del viso: nome (byte di lunghezza + ascii), quanti punti muove (int32), quali (uint16) e di quanto (int16 x3, centesimi di mm).
"""
import json
import os
import struct
import uuid

import bpy
import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__)); RADICE = os.path.join(QUI, "..")
DA, A = os.path.join(RADICE, "Modelli", "barbiere"), os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Tagli")
EDITOR = os.path.join(RADICE, "Assets", "Salento", "Scripts", "Editor", "cranio_uccio.json")
META_IMMAGINE = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento", "Textures", "props", "passa_lana.png.meta")


def meta(f, lato=None):
    """Il .meta che Unity scriverebbe da sé: se c'è già non si tocca (il guid deve restare)."""
    if os.path.exists(f + ".meta"): return
    g = uuid.uuid4().hex
    if lato is None:
        t = "fileFormatVersion: 2\nguid: %s\nTextScriptImporter:\n  externalObjects: {}\n  userData: \n  assetBundleName: \n  assetBundleVariant: \n" % g
    else:
        r = open(META_IMMAGINE, encoding="utf-8").read().splitlines()
        cambia = {"guid:": "guid: " + g, "wrapU:": "    wrapU: 1", "wrapV:": "    wrapV: 1", "alphaIsTransparency:": "  alphaIsTransparency: 1"}
        t = "\n".join(next((v for k, v in cambia.items() if x.strip().startswith(k)), x) for x in r) + "\n"
    open(f + ".meta", "w", encoding="utf-8", newline="\n").write(t)


def immagine(nome, lato):
    """Rimpicciolisce tenendo il colore dei peli anche dove l'immagine è trasparente, se no nei bordi verrebbe fuori del nero."""
    im = bpy.data.images.load(os.path.join(DA, nome)); im.alpha_mode = "CHANNEL_PACKED"; w, h = im.size; x = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(x); x = x.reshape(h, w, 4)
    def meta_(q): return (q[::2, ::2] + q[1::2, ::2] + q[::2, 1::2] + q[1::2, 1::2]) / 4
    while x.shape[0] > lato:
        a = meta_(x[..., 3:]); x = np.concatenate([np.where(a > 1e-4, meta_(x[..., :3] * x[..., 3:]) / np.maximum(a, 1e-4), meta_(x[..., :3])), a], -1)
    if x[..., 3].min() < .999:
        c, p = x[..., :3] * x[..., 3:], x[..., 3:].copy(); tinta = c.sum((0, 1)) / max(p.sum(), 1e-6)
        for _ in range(12):
            for asse in (0, 1): c = (np.roll(c, 1, asse) + c + np.roll(c, -1, asse)) / 3; p = (np.roll(p, 1, asse) + p + np.roll(p, -1, asse)) / 3
        x[..., :3] = np.where(x[..., 3:] > .02, x[..., :3], np.where(p > 1e-4, c / np.maximum(p, 1e-4), tinta))
    f = os.path.join(A, nome); o = bpy.data.images.new(nome, x.shape[1], x.shape[0], alpha=True); o.alpha_mode = "CHANNEL_PACKED"; o.pixels.foreach_set(np.ascontiguousarray(x, np.float32).ravel())
    o.filepath_raw = f; o.file_format = "PNG"; o.save(); meta(f, lato); return os.path.getsize(f)


def ciocche(nome):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=os.path.join(DA, nome + ".fbx"), use_anim=False)
    o = next(o for o in bpy.data.objects if o.type == "MESH"); me = o.data; n = len(me.vertices); M = np.array(o.matrix_world)
    def leggi(d, che, k, q): a = np.empty(q * k, np.float32); d.foreach_get(che, a); return a.reshape(q, k)
    R = M[:3, :3]; unity = [0, 2, 1]; v = (leggi(me.vertices, "co", 3, n) @ R.T + M[:3, 3])[:, unity]
    giri = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", giri)
    nl = leggi(me.corner_normals, "vector", 3, len(giri)) @ np.linalg.inv(R); nl /= np.maximum(np.linalg.norm(nl, axis=1), 1e-9)[:, None]; nn = np.zeros((n, 3)); nn[giri] = nl[:, unity]
    ul = leggi(me.uv_layers.active.data, "uv", 2, len(giri)); uv = np.zeros((n, 2)); uv[giri] = ul
    if np.abs(uv[giri] - ul).max() > 1e-4: raise SystemExit(nome + ": un punto ha due coordinate, il formato non le tiene")
    me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", t); t = t.reshape(-1, 3)[:, [0, 2, 1]]      # due assi scambiati: si gira anche il verso
    if v[:, 1].min() < 1.2 or v[:, 1].max() > 2.0 or n > 65535: raise SystemExit("%s: fuori posto (%s %s, %d punti)" % (nome, v.min(0), v.max(0), n))
    f = b""; chiavi = me.shape_keys.key_blocks if me.shape_keys else []; quante = 0; base = leggi(chiavi[0].data, "co", 3, n) if chiavi else None
    for k in chiavi[1:]:
        d = ((leggi(k.data, "co", 3, n) - base) @ R.T)[:, unity]; i = np.where(np.abs(d).max(1) > 2e-5)[0]
        if not len(i): continue
        s = k.name.encode("ascii"); f += struct.pack("<B", len(s)) + s + struct.pack("<i", len(i)) + i.astype("<u2").tobytes() + np.rint(d[i] * 1e5).astype("<i2").tobytes(); quante += 1
    dati = b"TAGL" + struct.pack("<iii", n, len(t), quante) + np.rint(v * 1e4).astype("<i2").tobytes() + np.rint(np.clip(nn, -1, 1) * 127).astype("i1").tobytes() + np.rint(np.clip(uv, 0, 1) * 65535).astype("<u2").tobytes() + t.astype("<u2").tobytes() + f
    dove = os.path.join(A, nome + ".bytes"); open(dove, "wb").write(dati); meta(dove)
    print("CIOCCHE %-22s %5d punti %5d triangoli %2d forme %4d KB   x %.3f %.3f  y %.3f %.3f  z %.3f %.3f" % (nome, n, len(t), quante, len(dati) // 1024, *v.min(0)[[0]], *v.max(0)[[0]], v[:, 1].min(), v[:, 1].max(), v[:, 2].min(), v[:, 2].max()))


os.makedirs(A, exist_ok=True)
for f in sorted(os.listdir(DA)):
    if f.endswith(".png"): print("IMMAGINE", f, immagine(f, 1024 if f == "ciocche.png" else 512) // 1024, "KB")
for f in sorted(os.listdir(DA)):
    if f.endswith(".fbx"): ciocche(f[:-4])
c = json.load(open(os.path.join(DA, "cranio.json"), encoding="utf-8"))      # lì x è girata: va dal lato sinistro al destro
json.dump({"vestiti": [{"id": k, "x": -v[0], "y": v[1], "z": v[2]} for k, v in c["vestiti"].items()], "punti": [q for p in c["punti"] for q in (-p[0], p[1], p[2], -p[3], p[4], p[5])]},
          open(EDITOR, "w", encoding="utf-8", newline="\n"), separators=(",", ":"))
meta(EDITOR)
print("CRANIO", len(c["punti"]), "punti")
