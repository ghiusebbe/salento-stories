"""
I due pompieri dell'autopompa, dal pompiere Rocketbox Fire_Male_01 (MIT): tuta blu scura a bande gialle e argento.

Via le scritte americane (nome sul petto e sulla schiena, stemmi sulle maniche), "VIGILI DEL FUOCO" sulla schiena, e l'elmo coi colori dei
nostri: nero per i vigili, rosso per capi squadra e capi reparto (circolare sulle uniformi VVF del 2016).

    python3 Tools/pompieri_texture.py <cartella_Microsoft-Rocketbox>
        crea l'avatar "Pompiere_Male_01" accanto agli altri, che genera_folla_rocketbox.py trova come sempre (voce "pompiere_01" della ricetta)
    python3 Tools/pompieri_texture.py <cartella_Microsoft-Rocketbox> --capo
        dopo che pompiere_01 è nel gioco: scrive pompiere_capo_tex, lo stesso corpo con l'elmo rosso e un'altra faccia (quella barbuta di
        Fire_Male_03: le teste Rocketbox hanno lo stesso disegno UV). In gioco è il campo "texture" di personaggi.json
"""
import os
import random
import re
import shutil
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

rb = sys.argv[1]
AV = os.path.join(rb, "Assets", "Avatars", "Professions")
QUI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento", "Personaggi")
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NERO, ROSSO = (40, 41, 45), (196, 22, 26)


def corpo(im):
    """Texture della tuta, 2048 px: la schiena è disegnata a testa in giù."""
    im.paste(im.crop((915, 404, 1140, 464)), (915, 466))                      # il nome sulla schiena: stoffa pulita presa appena più su
    etichetta = np.random.default_rng(3).normal(0, 2.5, (22, 74, 1)) + np.array([58, 60, 63.])
    im.paste(Image.fromarray(np.clip(etichetta, 0, 255).astype(np.uint8)), (831, 1003))      # la targhetta sul petto resta, senza nome
    scritta = Image.new("L", (460, 170), 0)
    d = ImageDraw.Draw(scritta)
    for testo, y, alto in (("VIGILI", 4, 74), ("DEL FUOCO", 88, 74)):
        f = ImageFont.truetype(FONT, alto)
        x0, y0, x1, y1 = d.textbbox((0, 0), testo, font=f)
        riga = Image.new("L", (x1 - x0, y1 - y0), 0)
        ImageDraw.Draw(riga).text((-x0, -y0), testo, font=f, fill=255)
        largo = int(riga.width * 0.72)                                       # lettere strette
        scritta.paste(riga.resize((largo, 66), Image.LANCZOS), (230 - largo // 2, y))
    scritta = scritta.rotate(180).resize((391, 145), Image.LANCZOS)
    im.paste(Image.new("RGB", scritta.size, (206, 204, 190)), (1025 - scritta.width // 2, 462), scritta)
    for cx, y0 in ((314.5, 1189), (1746.5, 1182)):                          # gli stemmi sulle maniche: scudetto rosso con la fiamma, senza parole
        s = Image.new("RGBA", (400, 520), (0, 0, 0, 0))
        d = ImageDraw.Draw(s)
        d.polygon([(62, 60), (130, 28), (200, 18), (270, 28), (338, 60), (372, 130), (356, 220), (300, 380), (250, 470), (200, 492), (150, 470),
                   (100, 380), (44, 220), (28, 130)], fill=(148, 20, 28, 255))
        d.polygon([(200, 430), (120, 390), (88, 310), (104, 240), (134, 268), (138, 180), (190, 96), (206, 170), (244, 214), (262, 176), (306, 250),
                   (314, 320), (280, 392)], fill=(226, 190, 40, 255))
        d.polygon([(200, 420), (156, 380), (158, 320), (196, 250), (240, 320), (244, 380)], fill=(214, 92, 30, 255))
        s = s.resize((86, 112), Image.LANCZOS)
        im.paste(s, (int(cx - 43), y0 + 4), s)
    return im


def elmo(im, colore):
    """La calotta gialla prende il colore, coi suoi graffi; il fregio di metallo, la visiera e il sottocasco restano."""
    a = np.asarray(im, np.float32)
    giallo = np.clip((np.minimum(a[..., 0], a[..., 1]) - a[..., 2] * 1.35) / 45, 0, 1)[..., None]
    luce = np.clip(a[..., :2].mean(2, keepdims=True) / 200, 0, 1.15)
    sporco = 1 + (1 - luce) * (0.9 if sum(colore) < 200 else 0)              # sul nero i graffi si vedono chiari, sul rosso scuri
    return Image.fromarray(np.clip(a * (1 - giallo) + np.array(colore) * (sporco if sum(colore) < 200 else luce) * giallo, 0, 255).astype(np.uint8))


def leggi(avatar, nome):
    return Image.open(os.path.join(AV, avatar, "Textures", nome)).convert("RGB")


def liscia(im, zone):
    """Le scritte cucite si vedono anche nel rilievo: lì la stoffa torna piatta."""
    for z in zone:
        im.paste(im.crop(z).resize((4, 4), Image.BOX).resize((z[2] - z[0], z[3] - z[1]), Image.BICUBIC), z[:2])
    return im


if "--capo" not in sys.argv:
    dst = os.path.join(AV, "Pompiere_Male_01")
    for sotto in ("Export", "Textures"):
        os.makedirs(os.path.join(dst, sotto), exist_ok=True)
        for f in os.listdir(os.path.join(AV, "Fire_Male_01", sotto)):
            shutil.copyfile(os.path.join(AV, "Fire_Male_01", sotto, f), os.path.join(dst, sotto, f.replace("Fire_Male_01", "Pompiere_Male_01")))
    T = os.path.join(dst, "Textures")
    corpo(leggi("Fire_Male_01", "m138_body_color.tga")).save(os.path.join(T, "m138_body_color.tga"))
    elmo(leggi("Fire_Male_01", "m138_helmet_color.tga"), NERO).save(os.path.join(T, "m138_helmet_color.tga"))
    zone = [(915, 466, 1140, 526), (825, 998, 910, 1028), (268, 1188, 361, 1306), (1700, 1181, 1793, 1299)]
    for n in ("normal", "specular"):
        liscia(leggi("Fire_Male_01", f"m138_body_{n}.tga"), zone).save(os.path.join(T, f"m138_body_{n}.tga"))
    print("fatto", dst)
else:
    da, a = os.path.join(QUI, "pompiere_01_tex"), os.path.join(QUI, "pompiere_capo_tex")
    os.makedirs(a, exist_ok=True)
    nuove = {"m138_helmet_color.png": elmo(leggi("Fire_Male_01", "m138_helmet_color.tga"), ROSSO)}
    for n in ("color", "normal", "specular"):
        nuove[f"m138_head_{n}.png"] = leggi("Fire_Male_03", f"m134_head_{n}.tga")
    for f, im in nuove.items():
        lato = Image.open(os.path.join(da, f)).size
        im.resize(lato, Image.LANCZOS).save(os.path.join(a, f))
        # le stesse impostazioni di tutte le texture dei personaggi, con un suo identificativo
        testo = open(os.path.join(QUI, "folla_uomo_07_tex", "m019_body_color.png.meta"), encoding="utf-8").read()
        guid = "%032x" % random.Random("pompieri/capo/" + f).getrandbits(128)
        open(os.path.join(a, f + ".meta"), "w", encoding="utf-8", newline="\n").write(re.sub(r"guid: [0-9a-f]+", "guid: " + guid, testo, count=1))
    print("fatto", a, sorted(nuove))
