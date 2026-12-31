"""
Il formato dei pezzi dell'officina, uno per auto: Assets/Salento/Resources/Salento/VeicoliPezzi/<id>.bytes.

Li scrive il sarto (blender -b --python Modelli/tuning.py -- esporta), li legge il gioco (Scripts/Core/PezziOfficina.cs): se cambia
uno, cambia l'altro. Coordinate del gioco, dal centro delle quattro ruote: x a destra, y in alto, z avanti, in metri.
Qui niente Blender: lo usa anche Tools/validate_salento.py.
"""
import os
import struct

import veicoli_lontani

MAGIA, VERSIONE = b"SPEZ", 1
USCITA = os.path.join(veicoli_lontani.RISORSE, "VeicoliPezzi")
MATERIALI = ("vernice", "plastica_tuning", "cromo_tuning", "lente_tuning")     # stesso ordine in PezziOfficina.cs


def scrivi(path, impronta, pezzi):
    """pezzi: dizionari con nome, zona, padre, pos, nor, uv (o None), tri = [(materiale, [indici])]."""
    def testo(s):
        b = s.encode()
        return bytes([len(b)]) + b
    scala = max(abs(c) for p in pezzi for v in p["pos"] for c in v)
    with open(path, "wb") as f:
        f.write(MAGIA + bytes([VERSIONE]) + bytes.fromhex(impronta) + struct.pack("<fB", scala, len(pezzi)))
        for p in pezzi:
            n = len(p["pos"])
            if n > 65000:
                raise ValueError(f"{p['nome']}: troppi vertici ({n})")
            f.write(testo(p["nome"]) + testo(p["zona"]) + testo(p["padre"]))
            f.write(struct.pack("<HBB", n, 1 if p["uv"] else 0, len(p["tri"])))
            for mat, ii in p["tri"]:
                f.write(struct.pack("<BI", MATERIALI.index(mat), len(ii)))
            f.write(struct.pack(f"<{n * 3}h", *(round(c / scala * 32767) for v in p["pos"] for c in v)))
            f.write(struct.pack(f"<{n * 3}b", *(round(c * 127) for v in p["nor"] for c in v)))
            if p["uv"]:
                f.write(struct.pack(f"<{n * 2}f", *(c for v in p["uv"] for c in v)))
            for _, ii in p["tri"]:
                f.write(struct.pack(f"<{len(ii)}H", *ii))


def leggi(path):
    with open(path, "rb") as f:
        d = f.read()
    if d[:4] != MAGIA or d[4] != VERSIONE:
        raise ValueError("formato sconosciuto")
    k = 37

    def prendi(fmt):
        nonlocal k
        v = struct.unpack_from("<" + fmt, d, k)
        k += struct.calcsize("<" + fmt)
        return v

    def testo():
        n = prendi("B")[0]
        return prendi(f"{n}s")[0].decode()
    scala, quanti = prendi("fB")
    pezzi = []
    for _ in range(quanti):
        p = {"nome": testo(), "zona": testo(), "padre": testo()}
        n, uv, sotto = prendi("HBB")
        conta = [prendi("BI") for _ in range(sotto)]
        a = prendi(f"{n * 3}h")
        p["pos"] = [tuple(c * scala / 32767 for c in a[i:i + 3]) for i in range(0, n * 3, 3)]
        a = prendi(f"{n * 3}b")
        p["nor"] = [tuple(c / 127 for c in a[i:i + 3]) for i in range(0, n * 3, 3)]
        a = prendi(f"{n * 2}f") if uv else ()
        p["uv"] = [a[i:i + 2] for i in range(0, len(a), 2)]
        p["tri"] = [(MATERIALI[m], list(prendi(f"{q}H"))) for m, q in conta]
        if any(i >= n for _, ii in p["tri"] for i in ii):
            raise ValueError(f"{p['nome']}: indici fuori posto")
        pezzi.append(p)
    if k != len(d):
        raise ValueError("lunghezza sbagliata")
    return {"impronta": d[5:37].hex(), "pezzi": pezzi}
