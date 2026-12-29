#!/usr/bin/env python3
"""
Quanto è alta davvero la costa fuori dai paesi: la prima fascia di terra dal mare, dalla Carta Tecnica Regionale 1:5.000.

    python3 Tools/costa_vera.py          # poi: genera_rilievo.py, bordi_strade.py, segnali_strade.py, luoghi_mossi.py

Il satellite di genera_rilievo.py ha un punto ogni 30 metri: una scogliera la spalma, e la fa bassa in cima e alta in fondo. Qui si prendono
curve di livello, scarpate e punti quotati dei fogli della carta lungo tutta la linea di costa di world.json e si stende una griglia da
10 metri veri. Scrive Tools/ctr_cache/costa.npz (in git): la usa genera_rilievo.py, riva_vera(). Va rilanciato solo se la costa di
world.json arriva dove prima non arrivava. I fogli scaricati (circa 90 MB) restano in Tools/ctr_cache/fogli/, fuori da git.
Dati © Regione Puglia - SIT Puglia (Carta Tecnica Regionale); dove la carta non ha niente ed è mare: Copernicus DEM.
"""
import json
import math
import os
import struct
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor
from functools import partial

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import altezze_ctr  # noqa: E402
import zona  # noqa: E402
from proiezione import LARGHI, LUNGHI, Piega, Proiezione  # noqa: E402

M_LAT, M_LON = 110574.0, 111320.0
FILE = os.path.join(altezze_ctr.CACHE, "costa.npz")
PASSO = 10.0                                 # metri veri fra un punto e l'altro
FASCIA = 420.0                               # metri veri attorno alla linea di costa
SUOLO = ("262", "264", "274", "161")         # curve di livello, scarpate e muri di campo (hanno la quota del suolo), punti quotati
MARE = -999


def carica():
    """La griglia salvata: (metri, dov'è mare, lat0, lon0, metri per grado di longitudine)."""
    with np.load(FILE) as f:
        q = f["dm"]
        lat0, lon0, mx = (float(v) for v in f["dove"])
    return np.where(q == MARE, 0, q).astype(np.float32) / 10.0, q == MARE, lat0, lon0, mx


def linea(mondo, passo=40.0):
    """Dove sta dal vero la costa di world.json: [lat, lon], un punto ogni 40 metri di gioco. Attorno ai paesi di mare la mappa è piegata
    (proiezione.Piega), e il posto vero non è quello scritto in world.json: si tengono tutti e due. I lati lunghissimi sono il bordo della mappa."""
    pro, paesi = Proiezione(mondo), []
    for t in mondo["towns"]:
        f = os.path.join(altezze_ctr.RES, "towns", t["id"] + ".json")
        osm = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
        if osm.get("maskRuns") and t["id"] not in LUNGHI:             # come in genera_rilievo.py
            z = {"radius": float(osm.get("radius") or t["radius"]), "lobi": osm.get("lobi")}
            paesi.append((pro.metri(t["lat"], t["lon"]), partial(zona.raggio, z) if t["id"] in LARGHI else z["radius"]))
    p = [pro.gioco(v["lat"], v["lon"]) for v in mondo["coastline"]]
    q = []
    for a, b in zip(p, p[1:]):
        lungo = math.dist(a, b)
        if lungo < 1500:
            n = max(1, int(lungo / passo))
            q += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
    x, z = np.array(q).T
    mx = M_LON * pro.cos0
    posti = [np.column_stack((pro.lat0 + b / M_LAT, pro.lon0 + a / mx)) for a, b in (Piega(pro, paesi).vero(x, z), pro.allunga(x, z))]
    return np.concatenate(posti), mx


def elementi(costa):
    """Gli elementi 1:5.000 toccati dalla costa."""
    z = zipfile.ZipFile(altezze_ctr.scarica("doc/Grigliato_5000.zip", os.path.join(altezze_ctr.CACHE, "fogli", "Grigliato_5000.zip")))
    s, d = z.read("GRIGLIATO_5000.shp"), z.read("GRIGLIATO_5000.dbf")
    _, inizio, lungo = struct.unpack("<IHH", d[4:12])
    out, p, i, m = set(), 100, 0, FASCIA / 1.6 / M_LAT
    while p < len(s):
        x0, y0, x1, y1 = struct.unpack("<4d", s[p + 12:p + 44])
        (lo0, la0), (lo1, la1) = altezze_ctr.da_utm(x0, y0), altezze_ctr.da_utm(x1, y1)
        if ((costa[:, 0] > la0 - m) & (costa[:, 0] < la1 + m) & (costa[:, 1] > lo0 - m) & (costa[:, 1] < lo1 + m)).any():
            r = inizio + i * lungo + 1 + 254
            out.add(d[r:r + 254].decode("latin1").strip())
        p, i = p + 8 + struct.unpack(">I", s[p + 4:p + 8])[0] * 2, i + 1
    return sorted(out)


def misure(file):
    """[lat, lon, quota] del suolo in un foglio, uno ogni 5 metri lungo le linee."""
    z, out = zipfile.ZipFile(file), []
    for coda in ("_lin", "_poi"):
        if not any(n.lower().endswith(coda + ".shp") for n in z.namelist()):      # un pezzetto di terra senza niente segnato
            continue
        for parti, codice in altezze_ctr.leggi_shp(z, coda):
            if codice[:3] not in SUOLO:
                continue
            for parte in parti:
                q = [parte[0]]
                for a, b in zip(parte, parte[1:]):
                    n = max(1, int(math.dist(a[:2], b[:2]) / 5))
                    q += [[u + (v - u) * k / n for u, v in zip(a, b)] for k in range(1, n + 1)]
                for x, y, h in q:
                    lon, lat = altezze_ctr.da_utm(x, y)
                    out.append((lat, lon, h))
    return np.array(out, np.float64).reshape(-1, 3)


def riempi(q, w):
    """I buchi fra una misura e l'altra: medie sempre più larghe, poi giù fino al passo fine."""
    livelli = [(q * w, w)]
    for _ in range(6):
        a, b = (v[::2, ::2] + v[1::2, ::2] + v[::2, 1::2] + v[1::2, 1::2] for v in livelli[-1])
        a, b = np.where(b > 0, a / np.maximum(b, 1e-9), 0.0), np.minimum(b, 1.0)
        livelli.append((a * b, b))
    g = livelli[-1][0]
    for a, b in livelli[-2::-1]:
        p = np.pad(np.repeat(np.repeat(g, 2, 0), 2, 1), 1, mode="edge")
        p = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
        g = (p[:, :-2] + 2 * p[:, 1:-1] + p[:, 2:]) / 4
        g = a + g * (1 - b)                  # b è 0 o 1 al passo fine, meno di 1 solo in quelli larghi
    return g


def main():
    import genera_rilievo
    with open(os.path.join(altezze_ctr.RES, "world.json"), encoding="utf-8") as f:
        costa, mx = linea(json.load(f))
    nomi = elementi(costa)
    print(len(nomi), "fogli della carta")
    with ThreadPoolExecutor(6) as ex:
        file = list(ex.map(lambda e: altezze_ctr.scarica(f"download/CTR/SHP/{e[:3]}/{e}_ctr.zip", os.path.join(altezze_ctr.CACHE, "fogli", e + "_ctr.zip")), nomi))
    p = np.concatenate([misure(f) for f in file if f])
    lat0, lon0 = costa.min(axis=0) - 0.008
    lat1, lon1 = costa.max(axis=0) + 0.008
    nr, nc = (int(math.ceil(v / 64) * 64) for v in ((lat1 - lat0) * M_LAT / PASSO, (lon1 - lon0) * mx / PASSO))
    r, c = np.floor((p[:, 0] - lat0) * M_LAT / PASSO).astype(int), np.floor((p[:, 1] - lon0) * mx / PASSO).astype(int)
    ok = (r >= 0) & (c >= 0) & (r < nr) & (c < nc) & (p[:, 2] > -1.0)
    i = r[ok] * nc + c[ok]
    n = np.bincount(i, minlength=nr * nc).reshape(nr, nc)
    q = np.bincount(i, p[ok, 2], nr * nc).reshape(nr, nc) / np.maximum(n, 1)
    dem, lat_alto, lon_sx = genera_rilievo.carica_dem(lat0 - 0.01, lat1 + 0.01, lon0 - 0.01, lon1 + 0.01)
    lat, lon = lat0 + (np.arange(nr) + 0.5) * PASSO / M_LAT, lon0 + (np.arange(nc) + 0.5) * PASSO / mx
    mare = np.zeros((nr, nc), bool)
    for a in range(0, nr, 512):
        la, lo = np.meshgrid(lat[a:a + 512], lon, indexing="ij")
        mare[a:a + 512] = genera_rilievo.campiona(dem, (lat_alto - la) * 3600.0, (lo - lon_sx) * 3600.0) <= 0.05
    mare &= n == 0
    q = riempi(q, ((n > 0) | mare).astype(np.float64))
    vicino = np.zeros((nr, nc), bool)
    m = int(FASCIA / PASSO)
    for la, lo in costa:
        a, b = int((la - lat0) * M_LAT / PASSO), int((lo - lon0) * mx / PASSO)
        vicino[max(0, a - m):a + m + 1, max(0, b - m):b + m + 1] = True
    dm = np.where(mare | ~vicino, MARE, np.clip(np.round(np.maximum(q, 0) * 10), 0, 30000)).astype(np.int16)
    np.savez_compressed(FILE, dm=dm, dove=np.array([lat0, lon0, mx]))
    print(f"{ok.sum()} misure, griglia {nr} x {nc}; scritto {os.path.relpath(FILE)} ({os.path.getsize(FILE) / 1e6:.1f} MB)")


if __name__ == "__main__":
    sys.exit(main())
