"""
Il garage del giocatore a Galatina, accanto alla stazione (inventato): tre posti auto in uno stanzone basso
intonacato, con tre serrande sulla strada. Le serrande NON sono nel modello: le muove il gioco.

    blender -b Modelli/galatina_garage.blend --python Modelli/galatina_garage.py
    blender -b Modelli/galatina_garage.blend --python Tools/blender_landmark.py -- esporta

Coordinate: x a destra di chi guarda la facciata, d verso la strada (il filo della facciata è d = 0), z da terra.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy  # noqa: E402

import kit  # noqa: E402
from kit import box  # noqa: E402

ID = "galatina_garage"
L, P, M = 5.5, 7.0, 0.30                 # mezza larghezza, profondità, spessore dei muri
H, TETTO, ALTO = 2.55, 3.45, 3.95        # luce delle porte, solaio, parapetto
PORTE = [(-4.75, -1.85), (-1.45, 1.45), (1.85, 4.75)]
MURO, DENTRO, PIETRA, BASE, SUOLO, FERRO, BIANCO, LEGNO = (
    "intonaco_giallo", "intonaco_panna", "pietra", "zoccolo", "basolato", "ferro", "intonaco_bianco", "legno")


def guscio():
    box(SUOLO, -L, L, -0.30, 0.04, -P, 0.0)
    for x0, x1 in ((-L, -L + M), (L - M, L)):                       # fianchi
        box(MURO, x0, x1, -0.30, ALTO, -P, 0.0)
        xi = x1 if x0 < 0 else x0 - 0.02
        box(DENTRO, xi, xi + 0.02, 0.04, TETTO, -P + M, -M)
    box(MURO, -L + M, L - M, -0.30, ALTO, -P, -P + M)                # fondo
    box(DENTRO, -L + M, L - M, 0.04, TETTO, -P + M, -P + M + 0.02)
    pieni = [(-L + M, PORTE[0][0]), (PORTE[0][1], PORTE[1][0]), (PORTE[1][1], PORTE[2][0]), (PORTE[2][1], L - M)]
    for x0, x1 in pieni:                                            # pilastri della facciata
        box(MURO, x0, x1, -0.30, H, -M, 0.0)
        box(BASE, x0, x1, -0.05, 0.55, 0.0, 0.03)
    for x0, x1 in ((-L, -L + M), (L - M, L)):
        box(BASE, x0, x1, -0.05, 0.55, 0.0, 0.03)
    box(MURO, -L + M, L - M, H, ALTO, -M, 0.0)                       # fascia sopra le porte
    box(DENTRO, -L + M, L - M, H, TETTO, -M - 0.02, -M)
    box(DENTRO, -L + M, L - M, TETTO, TETTO + 0.20, -P + M, -M)      # solaio
    box(PIETRA, -L - 0.08, L + 0.08, ALTO, ALTO + 0.12, -M - 0.08, 0.08)      # coronamento
    box(PIETRA, -L - 0.08, -L + M + 0.08, ALTO, ALTO + 0.12, -P - 0.08, -M - 0.08)
    box(PIETRA, L - M - 0.08, L + 0.08, ALTO, ALTO + 0.12, -P - 0.08, -M - 0.08)
    box(PIETRA, -L + M + 0.08, L - M - 0.08, ALTO, ALTO + 0.12, -P - 0.08, -P + M + 0.08)
    box(PIETRA, -L - 0.05, L + 0.05, TETTO - 0.06, TETTO + 0.08, 0.0, 0.09)   # marcapiano


def porte():
    for x0, x1 in PORTE:
        box(PIETRA, x0 - 0.14, x0, 0.0, H, -0.04, 0.05)
        box(PIETRA, x1, x1 + 0.14, 0.0, H, -0.04, 0.05)
        box(PIETRA, x0 - 0.14, x1 + 0.14, H, H + 0.22, -0.04, 0.07)
        box(FERRO, x0, x1, H, H + 0.26, -M - 0.28, -M - 0.02)          # cassonetto della serranda, dentro
        box(FERRO, x0, x0 + 0.05, 0.04, H, -0.20, -0.14)               # guide
        box(FERRO, x1 - 0.05, x1, 0.04, H, -0.20, -0.14)
        c = (x0 + x1) / 2
        box(FERRO, c - 0.04, c + 0.04, H + 0.42, H + 0.62, 0.0, 0.16)  # lampada sopra la porta
        box(BIANCO, c - 0.11, c + 0.11, H + 0.34, H + 0.44, 0.08, 0.26)


def arredo():
    for x in (-1.65, 1.65):                                           # righe fra i posti
        box(BIANCO, x - 0.04, x + 0.04, 0.04, 0.045, -P + M + 0.5, -0.6)
    for x in (-3.3, 0.0, 3.3):                                        # neon
        box(BIANCO, x - 0.6, x + 0.6, TETTO - 0.08, TETTO, -3.7, -3.55)
    y = -P + M + 0.02
    box(LEGNO, -5.1, -3.0, 0.88, 0.94, y, y + 0.55)                    # banco da lavoro
    for x in (-5.05, -3.11):
        box(FERRO, x, x + 0.06, 0.04, 0.88, y + 0.45, y + 0.51)
    for z in (1.45, 2.05, 2.65):                                       # scaffale
        box(LEGNO, 2.9, 5.1, z, z + 0.04, y, y + 0.32)
    for x in (2.9, 5.06):
        box(FERRO, x, x + 0.04, 0.04, 2.7, y + 0.28, y + 0.32)
    for x, z, w, h, m in ((3.1, 1.49, 0.34, 0.26, "tenda_rossa"), (3.6, 1.49, 0.28, 0.34, FERRO), (4.3, 2.09, 0.5, 0.28, "tenda_verde"),
                          (3.2, 2.09, 0.3, 0.22, LEGNO), (4.6, 1.49, 0.36, 0.2, BASE)):
        box(m, x, x + w, z, z + h, y + 0.02, y + 0.28)


def collisioni():
    """Scatole piene per le collisioni, così come sono: la copia decimata bucherebbe muri e vani."""
    vecchia = bpy.data.collections.get("Collider")
    if vecchia:
        for o in list(vecchia.objects):
            bpy.data.objects.remove(o)
        bpy.data.collections.remove(vecchia)
    coll = bpy.data.collections.new("Collider")
    bpy.context.scene.collection.children.link(coll)
    scatole = [(-L, L, -0.30, 0.04, -P, 0.0), (-L, -L + M, -0.30, ALTO, -P, 0.0), (L - M, L, -0.30, ALTO, -P, 0.0),
               (-L + M, L - M, -0.30, ALTO, -P, -P + M), (-L + M, L - M, H, ALTO, -M, 0.0),
               (-L + M, L - M, TETTO, TETTO + 0.20, -P + M, -M),
               (-L + M, PORTE[0][0], -0.30, H, -M, 0.0), (PORTE[0][1], PORTE[1][0], -0.30, H, -M, 0.0),
               (PORTE[1][1], PORTE[2][0], -0.30, H, -M, 0.0), (PORTE[2][1], L - M, -0.30, H, -M, 0.0)]
    facce = [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    for i, (x0, x1, z0, z1, d0, d1) in enumerate(scatole):
        me = bpy.data.meshes.new(f"urto_{i}")
        me.from_pydata([kit.P(x, z, d) for d in (d0, d1) for z in (z0, z1) for x in (x0, x1)], [], facce)
        coll.objects.link(bpy.data.objects.new(f"urto_{i}", me))


def main():
    kit.start()
    kit.set_origin()
    guscio()
    porte()
    arredo()
    kit.build(ID)
    collisioni()
    print(f"{ID}: {kit.triangles()} triangoli")
    kit.save()


if __name__ == "__main__":
    main()
