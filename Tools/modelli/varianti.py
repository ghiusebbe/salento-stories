#!/usr/bin/env python3
"""
La stessa stanza con altri colori e altri cartelli, senza rifarla: stesse forme, stessa luce (luce_mappa.py), solo qualche materiale diverso. Scrive
Props/<variante>.json, che pesa niente: "come" = la stanza di partenza, "cambia" = i materiali che cambiano. In gioco lo legge PropLibrary.cs.

    python3 Tools/modelli/varianti.py                                      (va bene anche dentro Blender; da rilanciare quando si rifà la stanza)

Una variante nuova: una voce in VARIANTI, poi la sua Forma in StanzeVere.cs, gli ingombri in StanzaFerma.cs e la porta in ingressi.py.
"""
import json
import os

PROPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Assets", "Salento", "Resources", "Salento", "Props")
CHIARO = 0.925                # come in finiture.py: quanto è chiara in media la grana

VARIANTI = {
    # gli Uvs Kids: l'azzurro, il giallo e il rosso delle tessere dell'insegna al posto dell'ardesia
    "uvs_kids_interno": ("uvs_interno", {
        "uvs_ardesia": {"rgb": (70, 142, 208)},
        "uvs_stoffa_ardesia": {"rgb": (70, 142, 208)},
        "uvs_stoffa_accento": {"rgb": (255, 196, 52)},
        "uvs_accento": {"rgb": (196, 56, 52)},
        "uvs_t_fogli": {"tex": "props/uvs_kids_fogli"},
        "neon_uvs_fogli": {"tex": "props/uvs_kids_fogli"},
    }),
}


def variante(nome):
    """{"come": stanza, "cambia": [materiali interi, pronti per il gioco]}"""
    come, cambi = VARIANTI[nome]
    with open(os.path.join(PROPS, come + ".json"), encoding="utf-8") as f:
        materiali = {m["name"]: m for m in json.load(f)["materials"]}
    fuori = []
    for chi, c in cambi.items():
        m = dict(materiali[chi])
        if "rgb" in c:
            grana = CHIARO if m.get("tex") else 1
            m["color"] = [round(min(1, v / 255 / grana), 4) for v in c["rgb"]]
        if "tex" in c:
            m["tex"] = c["tex"]
        fuori.append(m)
    return {"come": come, "cambia": fuori}


def colora(nome):
    """Dentro Blender, con la stanza di partenza aperta e già in LM.anteprima(): le dà i colori della variante, per le immagini."""
    import bpy
    from _comune import srgb
    for c in variante(nome)["cambia"]:
        m = bpy.data.materials[c["name"]]
        tinta = (*srgb(*(v * 255 for v in c["color"]))[:3], 1)
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE":
                n.image = bpy.data.images.load(os.path.join(PROPS, "..", "Textures", c["tex"] + ".png"), check_existing=True)
            elif n.type == "MIX_RGB":
                n.inputs[2].default_value = tinta
            elif n.type == "SCRIPT":
                n.inputs["Base"].default_value = tinta


if __name__ == "__main__":
    for nome in VARIANTI:
        with open(os.path.join(PROPS, nome + ".json"), "w", encoding="utf-8") as f:
            json.dump(variante(nome), f, ensure_ascii=False, separators=(",", ":"))
        print("VARIANTE", nome)
