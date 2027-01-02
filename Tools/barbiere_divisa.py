#!/usr/bin/env python3
"""
La giacca chiara di Mesciu Rafeli, dalle texture dell'anziano con la coppola (Rocketbox m106, MIT):

    python3 Tools/barbiere_divisa.py

Scrive Resources/Salento/Personaggi/barbiere_tex/m106_body_color.png: in gioco il personaggio con "texture": "Salento/Personaggi/barbiere_tex"
(personaggi.json) la usa al posto della sua (CharacterRandomizer). Restano le pieghe; la tuta marrone diventa giacca da barbiere e pantaloni scuri, i guanti
da lavoro diventano mani. Che cosa è mano, gamba o giacca lo dicono le ossa a cui è attaccato ogni triangolo. Serve folla_anziano_03.fbx vero (git lfs pull).
"""
import os

import numpy as np
from PIL import Image, ImageDraw

import fbx_corpo as F
from avieri_divisa import allarga, pieghe

DA, OUT, NOME = os.path.join(F.PERSONAGGI, "folla_anziano_03_tex"), os.path.join(F.PERSONAGGI, "barbiere_tex"), "m106_body_color.png"
GIACCA, CALZONI, PELLE = (196, 208, 214), (62, 64, 72), (190, 132, 104)


def main():
    a = np.asarray(Image.open(os.path.join(DA, NOME)).convert("RGB"), float)
    L = a.shape[0]
    c = F.Corpo(os.path.join(F.PERSONAGGI, "folla_anziano_03.fbx"))
    peso = {"mano": np.zeros(len(c.v)), "gamba": np.zeros(len(c.v)), "piede": np.zeros(len(c.v)), "giacca": np.zeros(len(c.v))}
    for osso, (i, w, _) in c.w.items():
        chi = "mano" if any(k in osso for k in ("hand", "DEF-f_", "thumb")) else "piede" if any(k in osso for k in ("foot", "toe")) else "gamba" if any(k in osso for k in ("thigh", "shin")) else "giacca"
        peso[chi][i] += w
    nomi = list(peso)
    di = np.argmax(np.stack([peso[k] for k in nomi]), 0)
    corpo = c.mat.index("m106_body")
    # ogni isola della texture è una cosa sola: l'orlo della giacca è attaccato alle cosce, ma resta giacca
    isola = np.arange(len(c.uvc))
    _, uguali = np.unique(np.round(c.uvc, 4), axis=0, return_inverse=True)
    uguali = uguali.ravel()
    su = np.arange(uguali.max() + 1)

    def capo(x):
        while su[x] != x:
            su[x] = su[su[x]]
            x = su[x]
        return x
    for t in c.c[c.m == corpo]:
        x, y, z = (capo(uguali[k]) for k in t)
        su[y] = x
        su[capo(z)] = x
    conta = {}
    for t, v in zip(c.c[c.m == corpo], c.t[c.m == corpo]):
        conta.setdefault(capo(uguali[t[0]]), np.zeros(4))[:] += np.bincount(di[v], minlength=4)
    maschere = {k: Image.new("L", (L, L)) for k in nomi}
    for t in c.c[c.m == corpo]:
        k = nomi[int(np.argmax(conta[capo(uguali[t[0]])]))]
        q = [(float(u) * L, (1 - float(w)) * L) for u, w in c.uvc[t]]
        ImageDraw.Draw(maschere[k]).polygon(q, fill=255, outline=255)
    m = {k: allarga(np.asarray(v) > 127, 9) for k, v in maschere.items()}
    chiaro = a.mean(2)
    tela = (a[..., 0] - a[..., 2] > 8) & (chiaro < 110)                    # la stoffa marrone; camicia, bottoni e scarpe restano
    tela = allarga(tela, 3)
    f = pieghe(a, np.zeros((L, L), bool))[..., None]
    fuori = a.copy()
    fuori = np.where((m["giacca"] & tela)[..., None], np.array(GIACCA) * f ** 1.15, fuori)
    fuori = np.where((m["gamba"] & tela)[..., None], np.array(CALZONI) * f, fuori)
    fuori = np.where(m["mano"][..., None], np.array(PELLE) * np.clip(f, 0.72, 1.18), fuori)
    os.makedirs(OUT, exist_ok=True)
    Image.fromarray(np.clip(fuori, 0, 255).astype(np.uint8)).save(os.path.join(OUT, NOME))
    print("scritta", os.path.relpath(os.path.join(OUT, NOME)), {k: round(float(v.mean()), 3) for k, v in m.items()})


if __name__ == "__main__":
    main()
