"""Il foglio di disegni del vano dell'autopompa (256 x 256): i colori pieni in basso e i disegni piccoli sopra. Serve pillow, non Blender.

    python3 Modelli/officina/autopompa_vano_foglio.py        scrive Modelli/officina/autopompa_vano.png

Le stesse tabelle le legge autopompa_vano.py per sapere dove sta ogni cosa. Niente marche: solo scritte di servizio."""
import math
import os

QUI = os.path.dirname(os.path.abspath(__file__))
PNG = os.path.join(QUI, "autopompa_vano.png")
LATO = 256
COLORI = {"nero": (20, 20, 22), "gomma": (38, 38, 40), "allu": (182, 183, 180), "acciaio": (132, 134, 138), "grigio": (78, 80, 84), "tubo": (128, 34, 24), "rosso": (170, 20, 17), "ottone": (160, 126, 58),
          "arancio": (222, 92, 18), "giallo": (236, 168, 22), "tela": (200, 190, 164), "tela2": (158, 148, 122), "blu": (28, 62, 140), "bianco": (230, 228, 218), "luce": (255, 250, 232), "verde": (40, 130, 60)}
# nome: x, y dall'alto, largo, alto
DISEGNI = {"rotolo": (0, 0, 96, 96), "disco": (96, 0, 72, 72), "etichetta": (168, 0, 56, 72), "manometro": (224, 0, 32, 32), "strisce": (224, 32, 32, 32),
           "catena": (0, 98, 160, 28), "targa_naspo": (96, 74, 76, 22), "targa_motosega": (174, 74, 76, 22), "targa_disco": (174, 98, 76, 22), "avvia": (0, 130, 48, 48), "parete": (52, 130, 64, 64), "fianco": (120, 130, 64, 48)}


def colore(nome):
    """Il punto (u, v) di un colore pieno."""
    i = list(COLORI).index(nome)
    return ((i % 8) * 32 + 16) / LATO, 1 - (224 + (i // 8) * 16 + 8) / LATO


def riquadro(nome):
    x, y, l, h = DISEGNI[nome]
    return (x + 0.5) / LATO, 1 - (y + h - 0.5) / LATO, (x + l - 0.5) / LATO, 1 - (y + 0.5) / LATO


def main():
    from PIL import Image, ImageDraw, ImageFont
    K = 4
    im = Image.new("RGB", (LATO * K, LATO * K), COLORI["grigio"])
    d = ImageDraw.Draw(im)
    car = lambda px: ImageFont.truetype(os.path.join(QUI, "..", "..", "Tools", "caratteri", "ArchivoBlack.ttf"), int(px * K))
    def pezzo(nome, fondo):
        x, y, l, h = (v * K for v in DISEGNI[nome])
        d.rectangle([x, y, x + l - 1, y + h - 1], fill=fondo)
        return x, y, l, h
    def tondo(cx, cy, r, c, w=None):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=None if w else c, outline=c if w else None, width=w or 0)
    for i, c in enumerate(COLORI.values()):
        d.rectangle([(i % 8) * 32 * K, (224 + i // 8 * 16) * K, ((i % 8) * 32 + 32) * K, (240 + i // 8 * 16) * K], fill=c)
    # la manichetta arrotolata vista di faccia: piatta e piegata in due, giro su giro
    x, y, l, h = pezzo("rotolo", COLORI["tela2"])
    cx, cy, r = x + l / 2, y + h / 2, l / 2
    k = 0
    while r > 9 * K:
        tondo(cx, cy, r, COLORI["tela"] if k % 2 == 0 else (182, 171, 144))
        tondo(cx, cy, r, (96, 88, 70) if k % 2 else (138, 128, 104), max(2, K // 2 + 1))
        r -= 4.3 * K
        k += 1
    tondo(cx, cy, r, (40, 36, 30))
    # il disco da taglio
    x, y, l, h = pezzo("disco", (60, 60, 63))
    cx, cy = x + l / 2, y + h / 2
    for i in range(44):
        g = i * 2 * math.pi / 44
        d.line([cx + math.cos(g) * 24 * K, cy + math.sin(g) * 24 * K, cx + math.cos(g + 0.16) * 36 * K, cy + math.sin(g + 0.16) * 36 * K], fill=(74, 74, 78), width=K)
    tondo(cx, cy, 20 * K, (190, 60, 30)); tondo(cx, cy, 18 * K, (226, 222, 210)); tondo(cx, cy, 9 * K, (120, 122, 126)); tondo(cx, cy, 4 * K, (30, 30, 32))
    d.text((cx, cy - 13.5 * K), "300 x 3,5", font=car(5.5), fill=(40, 40, 42), anchor="mm")
    d.text((cx, cy + 13.5 * K), "FERRO", font=car(5.5), fill=(170, 30, 20), anchor="mm")
    # l'etichetta dell'estintore
    x, y, l, h = pezzo("etichetta", (232, 230, 222))
    d.rectangle([x, y, x + l, y + 15 * K], fill=(168, 20, 16))
    d.text((x + l / 2, y + 7.5 * K), "ESTINTORE", font=car(8), fill="white", anchor="mm")
    d.text((x + l / 2, y + 20 * K), "POLVERE 6 kg", font=car(6.6), fill=(30, 30, 30), anchor="mm")
    for i in range(3):
        a = x + (4 + i * 17) * K
        d.rectangle([a, y + 27 * K, a + 14 * K, y + 41 * K], fill=(40, 62, 120))
        d.polygon([(a + 3 * K, y + 39 * K), (a + 7 * K, y + 29 * K), (a + 11 * K, y + 39 * K)], fill=(240, 150, 40) if i != 1 else (235, 235, 230))
    for i in range(6):
        d.line([x + 4 * K, y + (47 + i * 4) * K, x + (50 - (i * 7) % 16) * K, y + (47 + i * 4) * K], fill=(110, 110, 108), width=int(1.3 * K))
    # il manometro
    x, y, l, h = pezzo("manometro", COLORI["nero"])
    cx, cy = x + l / 2, y + h / 2
    tondo(cx, cy, 15 * K, (190, 190, 186)); tondo(cx, cy, 13 * K, (238, 236, 228))
    d.arc([cx - 11 * K, cy - 11 * K, cx + 11 * K, cy + 11 * K], 300, 405, fill=(190, 30, 20), width=3 * K)
    d.arc([cx - 11 * K, cy - 11 * K, cx + 11 * K, cy + 11 * K], 135, 300, fill=(50, 50, 52), width=K)
    d.line([cx, cy, cx - 7 * K, cy + 6 * K], fill=(20, 20, 20), width=2 * K); tondo(cx, cy, 2.4 * K, (20, 20, 20))
    x, y, l, h = pezzo("strisce", COLORI["giallo"])
    for i in range(-1, 3):
        d.polygon([(x + i * 16 * K, y + h), (x + i * 16 * K + 8 * K, y + h), (x + i * 16 * K + 8 * K + h, y), (x + i * 16 * K + h, y)], fill=COLORI["nero"])
    d.rectangle([x + l, y, x + l + 40 * K, y + h], fill=COLORI["grigio"])
    # la barra della motosega, con la catena attorno: la punta a sinistra
    x, y, l, h = pezzo("catena", COLORI["nero"])
    d.rounded_rectangle([x + 5 * K, y + 4 * K, x + l + 30 * K, y + h - 4 * K], radius=10 * K, fill=(172, 174, 176))
    for i in range(20):
        for a in (y + 1 * K, y + h - 4 * K):
            d.rectangle([x + (9 + i * 8) * K, a, x + (13 + i * 8) * K, a + 3 * K], fill=(150, 150, 152))
    d.text((x + 88 * K, y + h / 2), "40 cm", font=car(9), fill=(60, 62, 66), anchor="mm"); tondo(x + 15 * K, y + h / 2, 3 * K, (90, 92, 96))
    for i in range(4):
        d.ellipse([x + (118 + i * 9) * K, y + 11 * K, x + (124 + i * 9) * K, y + 17 * K], fill=(70, 72, 76))
    d.rectangle([0, 126 * K, LATO * K, 130 * K], fill=COLORI["grigio"])
    for n, a, b in (("targa_naspo", "NASPO A.P.", "60 m - 40 bar"), ("targa_motosega", "MOTOSEGA", "miscela 4%"), ("targa_disco", "TRONCATRICE", "usare occhiali")):
        x, y, l, h = pezzo(n, (236, 234, 226))
        d.rectangle([x + K, y + K, x + l - 1 - K, y + h - 1 - K], outline=(168, 20, 16), width=K)
        d.text((x + l / 2, y + 7.5 * K), a, font=car(8), fill=(168, 20, 16), anchor="mm")
        d.text((x + l / 2, y + 15.5 * K), b, font=car(5.8), fill=(40, 40, 42), anchor="mm")
    # il coperchio dell'avviamento: feritoie a raggi
    x, y, l, h = pezzo("avvia", COLORI["arancio"])
    cx, cy = x + l / 2, y + h / 2
    tondo(cx, cy, 21 * K, (40, 40, 43))
    for i in range(14):
        g = i * 2 * math.pi / 14
        d.line([cx + math.cos(g) * 9 * K, cy + math.sin(g) * 9 * K, cx + math.cos(g + 0.3) * 20 * K, cy + math.sin(g + 0.3) * 20 * K], fill=(206, 84, 18), width=3 * K)
    tondo(cx, cy, 8 * K, (206, 84, 18)); tondo(cx, cy, 5 * K, (40, 40, 43))
    # alluminio dei pannelli, con i fori per appendere
    x, y, l, h = pezzo("parete", (176, 177, 174))
    for i in range(4):
        for j in range(4):
            tondo(x + (8 + i * 16) * K, y + (8 + j * 16) * K, 2.4 * K, (92, 94, 96))
    d.rectangle([116 * K, 130 * K, 120 * K, 200 * K], fill=COLORI["grigio"])
    # fianco dei motori: alette
    x, y, l, h = pezzo("fianco", (48, 49, 52))
    for i in range(8):
        d.rectangle([x + 4 * K, y + (3 + i * 5.6) * K, x + l - 5 * K, y + (5.6 + i * 5.6) * K], fill=(104, 106, 110))
    im.resize((LATO, LATO), Image.LANCZOS).save(PNG, optimize=True)
    print("scritto", os.path.relpath(PNG))


if __name__ == "__main__":
    main()
