"""Le texture chiuse negli FBX dei veicoli, tirate fuori e ricollegate senza aprire Unity (che non le usa finché non sono estratte).

Fa quello che fa il menu "Salento > Veicoli: estrai le texture dai modelli" (Editor/TextureVeicoli.cs): i PNG vanno in
Assets/Salento/Modelli/TextureVeicoli/<id>/ e il .meta dell'FBX dice quale immagine usa quale file. Serve nel cloud, dopo aver rifatto un
modello che le aveva già estratte: se no Unity rimette le immagini vecchie sulle UV nuove. Lo userData resta vuoto, così prima di
costruire il gioco Unity le rifà comunque da sé.

  blender -b --python Tools/texture_veicoli.py -- 406 ...
"""
import os
import re
import sys
import uuid

import bpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VEICOLI = os.path.join(ROOT, "Assets", "Salento", "Resources", "Salento", "Veicoli")
USCITA = os.path.join(ROOT, "Assets", "Salento", "Modelli", "TextureVeicoli")
STAMPO = os.path.join(USCITA, "406", "targa_406.png.meta")          # le impostazioni di importazione, uguali per tutte


def immagini(fbx):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=fbx)
    for img in bpy.data.images:
        if not img.size[0] or not img.users:
            continue
        nome = os.path.splitext(re.sub(r"\.\d{3}$", "", img.name))[0]
        if img.packed_file:
            dati = img.packed_file.data
        else:
            with open(bpy.path.abspath(img.filepath), "rb") as f:
                dati = f.read()
        if dati[:4] != b"\x89PNG":
            raise SystemExit(f"{fbx}: {nome} non è un PNG")
        yield nome, dati


def estrai(vid):
    fbx = os.path.join(VEICOLI, vid + ".fbx")
    if os.path.getsize(fbx) < 1000:
        raise SystemExit(f"{fbx} è un segnaposto: git lfs pull")
    dove = os.path.join(USCITA, vid)
    with open(STAMPO, encoding="utf-8") as f:
        stampo = f.read()
    nuove = dict(immagini(fbx))
    os.makedirs(dove, exist_ok=True)
    for f in os.listdir(dove):                                      # le immagini del modello di prima
        if f.endswith(".png") and f[:-4] not in nuove:
            os.remove(os.path.join(dove, f))
            if os.path.exists(os.path.join(dove, f + ".meta")):
                os.remove(os.path.join(dove, f + ".meta"))
    voci = ""
    for nome, dati in sorted(nuove.items()):
        png = os.path.join(dove, nome + ".png")
        with open(png, "wb") as f:
            f.write(dati)
        if not os.path.exists(png + ".meta"):
            g = uuid.uuid5(uuid.NAMESPACE_URL, f"salento/TextureVeicoli/{vid}/{nome}").hex
            with open(png + ".meta", "w", encoding="utf-8", newline="\n") as f:
                f.write(re.sub(r"(?m)^guid: \w+", "guid: " + g, stampo, count=1))
        with open(png + ".meta", encoding="utf-8") as f:
            g = re.search(r"(?m)^guid: (\w+)", f.read()).group(1)
        voci += ("  - first:\n      type: UnityEngine:Texture2D\n      assembly: UnityEngine.CoreModule\n"
                 f"      name: {nome}\n    second: {{fileID: 2800000, guid: {g}, type: 3}}\n")
    with open(fbx + ".meta", encoding="utf-8", newline="") as f:
        meta = f.read().replace("\r\n", "\n")
    meta, n = re.subn(r"(?ms)^  externalObjects:.*?(?=^  materials:)", lambda m: "  externalObjects:\n" + voci, meta, count=1)
    if n != 1:
        raise SystemExit(f"{fbx}.meta: non trovo externalObjects")
    meta = re.sub(r"(?m)^  userData:.*$", "  userData: ", meta)
    with open(fbx + ".meta", "w", encoding="utf-8", newline="\n") as f:
        f.write(meta)
    print(f"TEXTURE {vid}: {len(nuove)} immagini ({', '.join(sorted(nuove))})")


for x in sys.argv[sys.argv.index("--") + 1:]:
    estrai(x)
