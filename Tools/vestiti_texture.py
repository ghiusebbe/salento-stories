#!/usr/bin/env python3
"""
Ritocchi alle immagini dei vestiti di Uccio, prima di tagliarli a pezzi (Tools/vestiti_uccio.py). Si può rilanciare: il risultato non cambia.

    python3 Tools/vestiti_texture.py

  - Giubbotto: le mani dell'originale hanno aloni bianchi (la pelle scura schiarita a forza): si prendono quelle della camicia, stesso disegno.
  - Camicia a quadri: nasce infilata nei pantaloni, con l'orlo scuro e strizzato. Ora cade fuori: l'orlo riprende i quadri un giro più su.
"""
import os

import numpy as np
from PIL import Image

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Assets", "Salento", "Resources", "Salento", "Personaggi")
apri = lambda f: np.array(Image.open(os.path.join(P, f)).convert("RGB"))


def salva(a, f):
    if not np.array_equal(a, apri(f)): Image.fromarray(a).save(os.path.join(P, f), optimize=True); print("ritoccata", f)


for t in ("color", "normal"):
    a, b = apri(f"uccio_jeans_tex/m007_body_{t}.png"), apri(f"uccio_camicia_tex/m014_body_{t}.png")
    for x in (slice(0, 212), slice(812, 1024)): a[854:, x] = b[854:, x]
    salva(a, f"uccio_jeans_tex/m007_body_{t}.png")
    q = apri(f"uccio_quadri_tex/m112_body_{t}.png"); x = slice(362, 664)
    for y in range(766, 802): q[y, x] = q[y - 76, x]                 # due quadri più su (38 pixel l'uno)
    for y in range(140, 100, -1): q[y, x] = q[y + 40, x]
    salva(q, f"uccio_quadri_tex/m112_body_{t}.png")
