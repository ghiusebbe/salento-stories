"""Prepara i filmati di calcio per il televisore della sala SalentoBet (RegiaCalcio.cs, CopioneCalcio.cs).

Legge Tools/sorgenti/video_calcio/tagli.json e scrive:
    Assets/Salento/Resources/Salento/Video/Calcio/<id>.mp4   uno spezzone ciascuno, senza audio
    Assets/Salento/Resources/Salento/video_calcio.json       che cosa si vede in ognuno (lo legge la regia)
Gli originali si riscaricano dal link (le panoramiche con Tools/cameraman.py --scarica): restano fuori da git. Chi non li ha tiene il filmato
che c'è già nel gioco e riscrive solo il JSON. Per le sorgenti "panoramica" l'inquadratura la fa Tools/cameraman.py, seguendo la palla.
In quei filmati le divise sono grigie, e sotto l'immagine ci sono le mappe con cui il gioco le colora (RegiaCalcio, Maglie.shader).
C'è un fotogramma intero ogni mezzo secondo: senza, il lettore del telefono non sa saltare a metà filmato e il gol arriva quando vuole.
Gli spezzoni tolti da tagli.json, o con "scartato", vengono cancellati dalla cartella del gioco.

Uso (serve ffmpeg; per le panoramiche anche numpy, opencv-python-headless e onnxruntime, 2-5 minuti a filmato):  python3 Tools/video_calcio.py [--prova] [id ...]
    --prova  controlla tagli.json e i file senza tagliare niente
    id       rifà solo quei filmati (il JSON lo riscrive sempre tutto)
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
SORGENTI = os.path.join(QUI, "sorgenti", "video_calcio")
DATI = os.path.join(RADICE, "Assets", "Salento", "Resources", "Salento")
USCITA = os.path.join(DATI, "Video", "Calcio")
TIPI = {"azione", "tiro", "parata", "angolo", "fallo", "gol", "esultanza", "pubblico"}
CON_MOMENTO = {"gol", "tiro", "parata", "angolo"}
LICENZE_OK = ("CC0", "CC BY", "CC-BY", "PUBBLICO DOMINIO", "PUBLIC DOMAIN")
W, H = 1024, 576     # multipli di 16: certi telefoni sulle altre misure lasciano una riga verde in fondo
ERBA = (106, 112, 70)     # il verde del campo nella maggior parte degli spezzoni: chi ha 'erba' viene riportato a questo
ANTICIPO = 9.5      # CopioneCalcio.Anticipo: quanto prima del gol può cominciare il suo spezzone


def secondi(v):
    """'12:03.5', '1:02:03' oppure un numero."""
    if isinstance(v, (int, float)):
        return float(v)
    s = 0.0
    for parte in str(v).split(":"):
        s = s * 60 + float(parte)
    return s


def buono(percorso):
    """C'è, e non è un segnaposto di Git LFS."""
    return os.path.isfile(percorso) and os.path.getsize(percorso) > 1000


def main():
    argomenti = [a for a in sys.argv[1:] if not a.startswith("--")]
    prova = "--prova" in sys.argv
    with open(os.path.join(SORGENTI, "tagli.json"), encoding="utf-8") as f:
        dati = json.load(f)
    errori = []
    partite = {p["id"] for p in dati.get("partite", [])}
    sorgenti = {}
    filtri = {}   # per sorgente: il filtro che cancella il logo di chi ha girato il video
    for s in dati.get("sorgenti", []):
        sid = s.get("id", "")
        lic = s.get("licenza", "").upper()
        if not lic.startswith(LICENZE_OK) or "NC" in lic or "ND" in lic:
            errori.append(f"sorgente '{sid}': licenza '{s.get('licenza')}' non va bene (serve CC0 o CC BY, senza NC né ND)")
        for campo in ("file", "link", "autore"):
            if not s.get(campo):
                errori.append(f"sorgente '{sid}': manca '{campo}'")
        if not s.get("scartato") and s.get("partita") not in partite:
            errori.append(f"sorgente '{sid}': 'partita' deve essere una di quelle in 'partite' ({', '.join(sorted(partite))})")
        sorgenti[sid] = s
        # "logo": lo cancella (delogo); "ritaglio": tiene solo quel rettangolo (via tabelloni e strisce di sponsor)
        filtri[sid] = ""
        for chiave, filtro in (("logo", "delogo=x={}:y={}:w={}:h={},"), ("ritaglio", "crop=x={}:y={}:w={}:h={},")):
            v = s.get(chiave)
            if v is None:
                continue
            if isinstance(v, list) and len(v) == 4 and all(isinstance(n, int) for n in v):
                filtri[sid] += filtro.format(*v)
            else:
                errori.append(f"sorgente '{sid}': '{chiave}' va scritto [x, y, larghezza, altezza] in pixel del video")

    fatti, clip, visti = {}, [], set()
    for i, t in enumerate(dati.get("tagli", [])):
        nome, sid, tipo = t.get("id", ""), t.get("sorgente"), t.get("tipo")
        dove = f"taglio {i + 1} ({nome})"
        if not nome or nome in visti:
            errori.append(f"{dove}: l'id manca o c'è già")
            continue
        visti.add(nome)
        if sid not in sorgenti:
            errori.append(f"{dove}: sorgente '{sid}' sconosciuta")
            continue
        if t.get("scartato") or sorgenti[sid].get("scartato"):
            continue
        if tipo not in TIPI:
            errori.append(f"{dove}: tipo '{tipo}' sconosciuto (vanno bene: {', '.join(sorted(TIPI))})")
            continue
        da, a = secondi(t.get("da", 0)), secondi(t.get("a", 0))
        t0, t1 = t.get("tieni", [0, a - da])
        if t1 - t0 < 1.5 or t1 - t0 > 40 or t0 < 0 or t1 > a - da + 0.01:
            errori.append(f"{dove}: dura {t1 - t0:.1f} s (deve stare fra 1,5 e 40, e dentro il taglio)")
            continue
        if t.get("bianchi") not in ("dx", "sx"):
            errori.append(f"{dove}: 'bianchi' dice verso dove attacca la squadra che nella ripresa è in bianco: dx o sx")
        if t.get("attacca") not in (None, "bianchi", "altri") or tipo == "gol" and not t.get("attacca"):
            errori.append(f"{dove}: 'attacca' è chi ha la palla: bianchi o altri (per un gol è obbligatorio)")
        m = secondi(t.get("momento", 0)) - t0
        if tipo in CON_MOMENTO and not 0.5 <= m <= t1 - t0:
            errori.append(f"{dove}: serve 'momento', quando la palla entra o viene parata, in secondi dall'inizio del taglio e dentro 'tieni'")
        if tipo == "gol" and m < ANTICIPO:
            errori.append(f"{dove}: prima del gol servono almeno {ANTICIPO} secondi (ce ne sono {m:.1f})")
        originale, mira = os.path.join(SORGENTI, sorgenti[sid]["file"]), None
        if sorgenti[sid].get("panoramica"):
            mira = {"partita": sorgenti[sid]["file"].split(".")[0], "zoom": t.get("zoom", 1),
                    "mira": [[q[0] - t0, *q[1:]] for q in t["mira"]] if "mira" in t else None}
        if buono(originale):
            fatti[nome] = (originale, da + t0, t1 - t0, filtri[sid], mira)
        elif os.path.exists(os.path.join(USCITA, nome + ".mp4")) and nome not in argomenti:
            fatti[nome] = None      # si tiene quello del gioco
        else:
            errori.append(f"{dove}: manca il video originale. Scaricalo dal link (le panoramiche: python3 Tools/cameraman.py --scarica <partita>)")
        if "erba" in t and fatti.get(nome):      # tinta diversa dagli altri: una curva per canale, che lascia fermi il nero e il bianco
            src, t_da, dura, logo, mira = fatti[nome]
            fatti[nome] = (src, t_da, dura, logo + "curves=" + ":".join(
                f"{c}='0/0 {v / 255:.3f}/{e / 255:.3f} 1/1'" for c, v, e in zip("rgb", t["erba"], ERBA)) + ",", mira)
        clip.append({"nome": nome, "tipo": tipo, "partita": sorgenti[sid].get("partita"),
                     "bianchi": 1 if t.get("bianchi") == "dx" else -1,
                     "attacca": {"bianchi": 1, "altri": -1}.get(t.get("attacca"), 0),
                     "momento": round(m, 2) if tipo in CON_MOMENTO else 0, "durata": round(t1 - t0, 2)})
    for n in argomenti:
        if n not in fatti:
            errori.append(f"'{n}' non è fra i tagli")

    if errori:
        print("\n".join("ERRORE: " + e for e in errori))
        print(f"{len(errori)} errori")
        return 1
    print(f"{len(fatti)} spezzoni, {sum(c['durata'] for c in clip):.0f} secondi: " + ", ".join(sorted({c['tipo'] for c in clip})))
    if prova:
        print("0 errori")
        return 0

    def taglia(nome):
        src, da, dura, filtri, mira = fatti[nome]
        dest = os.path.join(USCITA, nome + ".mp4")
        codifica = ["-c:v", "libx264", "-profile:v", "main", "-preset", "slow", "-pix_fmt", "yuv420p", "-crf", "34", "-keyint_min", "12",
                    "-sc_threshold", "0", "-threads", "1", "-movflags", "+faststart", dest]
        ffmpeg = ["ffmpeg", "-v", "error", "-y", "-threads", "1"]
        if mira:
            import cameraman
            p = subprocess.Popen(ffmpeg + ["-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H * 3 // 2}", "-r", str(cameraman.FPS), "-i", "-",
                                           "-vf", f"{filtri}null", "-g", "12"] + codifica, stdin=subprocess.PIPE)
            for f in cameraman.gira(mira["partita"], da, da + dura, W, H, mira["mira"], mira["zoom"]):
                p.stdin.write(f.tobytes())
            p.stdin.close()
            if p.wait():
                raise RuntimeError(f"ffmpeg non ha scritto {nome}")
        else:
            mezzo = "" if fotogrammi(src) >= 24 else "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=fdiff:scd_threshold=8,"
            vf = (f"{filtri}hqdn3d=1.5:1.5:4:4,{mezzo}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
                  f"crop={W}:{H},cas=0.45,fps=30,pad={W}:{H * 3 // 2}:0:0:gray")      # mappe vuote: le divise restano com'erano
            subprocess.run(ffmpeg + ["-ss", f"{da:.2f}", "-i", src, "-t", f"{dura:.2f}", "-an", "-vf", vf, "-g", "15"] + codifica, check=True)
        return f"  {nome}  {os.path.getsize(dest) // 1024} KB"

    os.makedirs(USCITA, exist_ok=True)
    with ThreadPoolExecutor(max(1, os.cpu_count() or 1)) as squadra:
        for riga in squadra.map(taglia, [n for n in argomenti or sorted(fatti) if fatti[n]]):
            print(riga, flush=True)
    with open(os.path.join(DATI, "video_calcio.json"), "w", encoding="utf-8") as f:
        righe = lambda l: "[\n" + ",\n".join("    " + json.dumps(x, ensure_ascii=False) for x in l) + "\n  ]"
        f.write('{\n  "partite": ' + righe(dati["partite"]) + ',\n  "clip": ' + righe(clip) + "\n}\n")
    for vecchio in os.listdir(USCITA):
        nome = vecchio.split(".")[0]
        if nome not in fatti:
            os.remove(os.path.join(USCITA, vecchio))
            print(f"  tolto {vecchio}")
    print("0 errori")
    return 0


def fotogrammi(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", src],
                       capture_output=True, text=True, check=True).stdout.strip().strip(",")
    n, _, d = r.partition("/")
    return float(n) / float(d or 1)


if __name__ == "__main__":
    sys.exit(main())
