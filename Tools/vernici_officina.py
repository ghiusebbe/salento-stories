"""
Il formato delle verniciature dell'officina, uno per auto: Assets/Salento/Resources/Salento/VeicoliVernici/<id>.bytes.

Le scrive Modelli/verniciature.py (esporta), le legge il gioco (Scripts/Core/Verniciatura.cs): se cambia uno, cambia l'altro.
Ogni disegno ha un foglio di lato e/o uno dall'alto. In un foglio non ci sono colori ma la distanza dal bordo (0,5 = bordo).
  di lato:    1 strato, 2 strati (secondo colore, terzo colore) o 4 (i due strati del fianco sinistro, i due del destro)
  dall'alto:  1 o 2 strati
"posto": sei numeri che portano dal centro delle ruote (x a destra, y in alto, z avanti) al foglio:
  lungo = p0 + p1 * z;  alto = p2 + p3 * y;  largo = p4 + p5 * x
Qui niente Blender: lo usa anche Tools/validate_salento.py.
"""
import os
import struct
import zlib

import veicoli_lontani

MAGIA, VERSIONE = b"SVER", 1
USCITA = os.path.join(veicoli_lontani.RISORSE, "VeicoliVernici")
LATO, ALTO, SOLO_FIANCHI, SOLO_SOPRA = 1, 2, 4, 8
GIRA = 16          # il foglio di lato gira gli spigoli e veste anche muso e coda (mimetico)


def scrivi(path, impronta, posto, largo, alto, disegni):
    """disegni: nome, segni, riga (spessore del filetto, nei valori del foglio), terzo (r, g, b 0-255), lato e alto = elenchi di bytes."""
    with open(path, "wb") as f:
        f.write(MAGIA + bytes([VERSIONE]) + bytes.fromhex(impronta) + struct.pack("<6fHHB", *posto, largo, alto, len(disegni)))
        for d in disegni:
            fogli = d["lato"] + d["alto"]
            if any(len(x) != largo * alto for x in fogli):
                raise ValueError(f"{d['nome']}: foglio della misura sbagliata")
            crudo = bytearray()
            for x in fogli:                        # differenza dal punto prima: si comprime molto meglio
                crudo += bytes([x[0]]) + bytes((b - a) & 255 for a, b in zip(x, x[1:]))
            z = zlib.compressobj(9, zlib.DEFLATED, -15)
            dati = z.compress(bytes(crudo)) + z.flush()
            nome = d["nome"].encode()
            f.write(bytes([len(nome)]) + nome + struct.pack("<Bf3BBBI", d["segni"], d["riga"], *d["terzo"], len(d["lato"]), len(d["alto"]), len(dati)) + dati)


def leggi(path):
    with open(path, "rb") as f:
        d = f.read()
    if d[:4] != MAGIA or d[4] != VERSIONE:
        raise ValueError("formato sconosciuto")
    *posto, largo, alto, quanti = struct.unpack_from("<6fHHB", d, 37)
    k, disegni = 37 + struct.calcsize("<6fHHB"), []
    for _ in range(quanti):
        n = d[k]
        nome = d[k + 1:k + 1 + n].decode()
        k += 1 + n
        segni, riga, r, g, b, nl, na, lungo = struct.unpack_from("<Bf3BBBI", d, k)
        k += struct.calcsize("<Bf3BBBI")
        crudo = zlib.decompress(d[k:k + lungo], -15)
        k += lungo
        punti = largo * alto
        if len(crudo) != punti * (nl + na) or nl not in (0, 1, 2, 4) or na not in (0, 1, 2) or bool(segni & LATO) != bool(nl) or bool(segni & ALTO) != bool(na):
            raise ValueError(f"{nome}: fogli sbagliati")
        fogli = []
        for i in range(nl + na):
            v, x = 0, bytearray()
            for c in crudo[i * punti:(i + 1) * punti]:
                v = (v + c) & 255
                x.append(v)
            fogli.append(bytes(x))
        disegni.append({"nome": nome, "segni": segni, "riga": riga, "terzo": (r, g, b), "lato": fogli[:nl], "alto": fogli[nl:]})
    if k != len(d):
        raise ValueError("lunghezza sbagliata")
    return {"impronta": d[5:37].hex(), "posto": posto, "largo": largo, "alto": alto, "disegni": disegni}
