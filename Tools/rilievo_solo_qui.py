#!/usr/bin/env python3
"""
Tiene il rilievo nuovo solo attorno a un luogo e rimette tutto il resto com'era nell'ultimo commit.

    python3 Tools/genera_rilievo.py
    python3 Tools/rilievo_solo_qui.py lecce_stadio 500        (id del luogo, raggio in metri di gioco)

Serve nelle sessioni cloud: lì genera_rilievo.py, rilanciato per un luogo solo, cambia anche migliaia di nodi lontani (soprattutto le scogliere
fra Otranto e Leuca). Solo per luoghi fuori dai paesi: muri e terrapieni dei paesi, in coda al file, restano quelli di prima.
"""
import json
import os
import struct
import subprocess
import sys

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
from proiezione import Proiezione  # noqa: E402

RES = "Assets/Salento/Resources/Salento/"
ROOT = os.path.join(QUI, "..")


def main():
    luogo, raggio = sys.argv[1], float(sys.argv[2])
    mondo = json.load(open(os.path.join(ROOT, RES, "world.json"), encoding="utf-8"))
    p = next(q for q in mondo["pois"] if q["id"] == luogo)
    if p.get("town"):
        sys.exit("solo per luoghi fuori dai paesi")
    o = p.get("offset", {})
    x, z = Proiezione(mondo).gioco(p["lat"], p["lon"])
    x, z = x + o.get("x", 0), z + o.get("y", 0)
    prima = subprocess.run(["git", "show", "HEAD:" + RES + "rilievo.bytes"], cwd=ROOT, capture_output=True, check=True).stdout
    dopo = open(os.path.join(ROOT, RES, "rilievo.bytes"), "rb").read()
    if prima[:24] != dopo[:24]:
        sys.exit("la griglia è cambiata: qui non si può unire")
    nx, nz, x0, z0, lato = struct.unpack("<iifff", prima[4:24])
    a, b = (np.frombuffer(d, "<i2", nx * nz, 24).reshape(nz, nx) for d in (prima, dopo))
    gx, gz = np.meshgrid(x0 + np.arange(nx) * lato, z0 + np.arange(nz) * lato)
    d = np.hypot(gx - x, gz - z)
    bordo = np.abs(a.astype(int) - b)[(d > raggio - 2 * lato) & (d < raggio)].max()
    nuovo = np.where(d < raggio, b, a).astype("<i2")
    with open(os.path.join(ROOT, RES, "rilievo.bytes"), "wb") as f:
        f.write(prima[:24] + nuovo.tobytes() + prima[24 + 2 * nx * nz:])
    print(f"{luogo}: {(nuovo != a).sum()} nodi nuovi, {((a != b) & (d >= raggio)).sum()} lontani rimessi com'erano; gradino sul bordo {bordo / 100:.2f} m")


main()
