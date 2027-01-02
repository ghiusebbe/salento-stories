"""Il cameraman dei filmati di calcio: da una ripresa fissa di tutto il campo (SoccerTrack v2, panoramiche 4K) ricava un'inquadratura
da diretta TV, che segue la palla e stringe sull'azione; e prepara le divise, che il gioco colora coi colori delle squadre. Lo usa Tools/video_calcio.py per le sorgenti con "panoramica".

Gli originali pesano 300 MB l'uno e restano fuori da git: si riscaricano. Uso (servono ffmpeg, numpy, opencv-python-headless, pyarrow, onnxruntime):
    python3 Tools/cameraman.py --scarica 118578 [...]   video e posizioni dei giocatori in Tools/sorgenti/video_calcio/
    python3 Tools/cameraman.py --palla 118578 [...]     cerca la palla in tutta la partita (circa 5 minuti l'una) e stampa quando va verso una porta
Il modello che trova spalle, gomiti, fianchi e ginocchia (RTMPose, Apache 2.0, 20 MB) si scarica da solo la prima volta.
Poi si scrive il taglio in tagli.json e si lancia video_calcio.py.
"""
import os
import subprocess
import sys
import urllib.request

import cv2
import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
SORGENTI = os.path.join(QUI, "sorgenti", "video_calcio")
ORIGINE = "https://huggingface.co/datasets/trackbench/soccertrack_v2/resolve/main/"
FPS = 25
PW, PH = 4096, 1010      # la parte della panoramica che si usa
# La telecamera del campo di Tsukuba, trovata su una ventina di punti del campo (incroci delle righe, pali): posizione in metri dal centro
# (x lungo il campo, y verso il lato lontano, z in alto), tre angoli, pixel per radiante, centro, scala verticale. Errore di pochi pixel.
CAM = (-1.356014, -50.559049, 6.824705, -0.0037069, -0.2777417, 0.0114452, 1539.9217, 2016.2670, 507.3045, 1.1753383)


POSA = "https://download.openmmlab.com/mmpose/v1/projects/rtmposev1/onnx_sdk/rtmpose-s_simcc-body7_pt-body7_420e-256x192-acd4a1ef_20230504.zip"
# uno in piedi, in frazioni dell'altezza dai piedi: spalle, gomiti, polsi, fianchi, ginocchia, caviglie
IN_PIEDI = np.array([[-.09, -.8], [.09, -.8], [-.13, -.64], [.13, -.64], [-.13, -.5], [.13, -.5],
                     [-.055, -.51], [.055, -.51], [-.06, -.28], [.06, -.28], [-.06, -.06], [.06, -.06]], np.float32)


def _giri():
    (cy, cp, cr), (sy, sp, sr) = np.cos(CAM[3:6]), np.sin(CAM[3:6])
    return (np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
            @ np.array([[cr, 0, sr], [0, 1, 0], [-sr, 0, cr]]))


GIRI, POSTO = _giri(), np.array(CAM[:3])


def raggi(xy):
    """Pixel della panoramica -> direzione nel mondo."""
    lon, lat = (xy[..., 0] - CAM[7]) / CAM[6], -(xy[..., 1] - CAM[8]) / CAM[6] / CAM[9]
    return np.stack([np.sin(lon) * np.cos(lat), np.cos(lon) * np.cos(lat), np.sin(lat)], -1) @ GIRI.T


def terra(xy):
    """Pixel della panoramica -> metri sul campo (x da -52,5 a 52,5; y da -34, la riga vicina, a 34)."""
    d = raggi(np.asarray(xy, float))
    return POSTO[:2] + d[..., :2] * (-POSTO[2] / np.minimum(d[..., 2], -1e-3))[..., None]


def percorso(partita, fine):
    return os.path.join(SORGENTI, partita + fine)


def scarica(partita):
    for nome, dove in ((f"videos/{partita}.mp4", percorso(partita, ".mp4")), ("boxes.parquet", percorso("giocatori", ".parquet"))):
        if not os.path.exists(dove):
            print("scarico", nome, flush=True)
            urllib.request.urlretrieve(ORIGINE + nome, dove + ".parte")
            os.replace(dove + ".parte", dove)


def giocatori(partita):
    """[fotogramma, giocatore, (x, y dei piedi, altezza)] in pixel; NaN dove non si vede."""
    fatto = percorso(partita, ".giocatori.npy")
    if not os.path.exists(fatto):
        import pyarrow.compute as pc
        import pyarrow.parquet as pq
        t = pq.read_table(percorso("giocatori", ".parquet"), columns=["sequence", "frame", "track_id", "x", "y", "w", "h", "class_name"])
        t = t.filter(pc.and_(pc.equal(t["sequence"], partita), pc.equal(t["class_name"], "player")))
        f, k, x, y, w, h = (t[c].to_numpy() for c in ("frame", "track_id", "x", "y", "w", "h"))
        nomi, k = np.unique(k, return_inverse=True)
        a = np.full((f.max() + 1, len(nomi), 3), np.nan, np.float32)
        a[f, k] = np.stack([x + w / 2, y + h, h], -1)
        np.save(fatto, a)
    return np.load(fatto)


def leggi(partita, da, quanti, passo=1):
    """I fotogrammi uno alla volta, in yuv420 (un quarto della memoria del colore pieno)."""
    # in certe partite il video parte un attimo dopo l'inizio del file: qui il secondo 0 è sempre il primo fotogramma, come per i giocatori
    parte = float(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=start_time", "-of", "csv=p=0",
                                           percorso(partita, ".mp4")]).decode().split(",")[0])
    filtro = f"crop={PW}:{PH}:0:0" + (f",select='not(mod(n,{passo}))'" if passo > 1 else "")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{da + parte if da else 0:.3f}", "-i", percorso(partita, ".mp4"), "-vf", filtro, "-fps_mode", "passthrough",
                          "-frames:v", str(quanti), "-f", "rawvideo", "-pix_fmt", "yuv420p", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    peso = PW * PH * 3 // 2
    try:
        while len(b := p.stdout.read(peso)) == peso:
            yield cv2.cvtColor(np.frombuffer(b, np.uint8).reshape(PH * 3 // 2, PW), cv2.COLOR_YUV2BGR_I420)
    finally:
        p.stdout.close()
        p.kill()
        p.wait()


def sfondo(partita):
    """Il campo vuoto: la mediana di tanti momenti della partita."""
    fatto = percorso(partita, ".sfondo.png")
    if not os.path.exists(fatto):
        pezzi = [next(leggi(partita, s, 1)) for s in range(4, 236, 13)]
        cv2.imwrite(fatto, np.median(np.stack(pezzi), 0).astype(np.uint8))
    return cv2.imread(fatto)


def _griglia(passo=8):
    return terra(np.stack(np.meshgrid(np.arange(0, PW, passo), np.arange(0, PH, passo)), -1))


def candidati(partita):
    """Per ogni fotogramma le macchie chiare che si muovono e sono grandi come una palla a quella distanza: x, y, quanto somiglia, misura."""
    fatto = percorso(partita, ".palla.npy")
    if os.path.exists(fatto):
        return np.load(fatto)
    cv2.setNumThreads(1)
    vuoto = cv2.GaussianBlur(sfondo(partita), (0, 0), 1)
    suolo = _griglia()
    dentro = ((np.abs(suolo[..., 0]) < 54.5) & (suolo[..., 1] > -33.3) & (suolo[..., 1] < 36)).astype(np.uint8)
    dentro = cv2.resize(dentro, (PW, PH), interpolation=cv2.INTER_NEAREST)
    dentro[:-45] |= dentro[45:].copy()           # anche la palla per aria, oltre la riga lontana
    dentro *= 255
    gente, righe = giocatori(partita), []
    for k, f in enumerate(leggi(partita, 0, len(gente))):
        b, g, r = cv2.split(cv2.subtract(cv2.GaussianBlur(f, (0, 0), 1), vuoto))
        d = cv2.min(cv2.min(b, g), r)
        m = cv2.bitwise_and(cv2.threshold(d, 28, 255, cv2.THRESH_BINARY)[1], dentro)
        n, _, st, c = cv2.connectedComponentsWithStats(m, connectivity=8)
        w, h, a = st[:, 2], st[:, 3], st[:, 4]
        tieni = (a >= 5) & (w <= 34) & (h <= 34) & (np.maximum(w, h) <= 2.6 * np.minimum(w, h) + 2)
        tieni[0] = False
        c, a = c[tieni], a[tieni]
        if not len(c):
            continue
        t = terra(c)
        misura = CAM[6] * .22 / np.hypot(np.hypot(*(t - POSTO[:2]).T), POSTO[2])
        q = gente[k]
        q = q[~np.isnan(q[:, 0])]
        dx, cy = np.abs(c[:, :1] - q[None, :, 0]), c[:, 1:]
        addosso = ((dx < q[:, 2] * .24) & (cy < q[:, 1] - q[:, 2] * .2) & (cy > q[:, 1] - q[:, 2] * 1.02)).any(1)
        lontani = np.sort(np.hypot(*(terra(q[:, :2])[None] - t[:, None]).transpose(2, 0, 1)), 1)[:, :6].mean(1)
        x, y = c.astype(int).T
        voto = d[y, x] / 100. - .9 * addosso + .9 * np.exp(-lontani / 14) - .5
        buoni = np.abs(np.log(np.sqrt(a * 1.27) / misura) - .03) < .78
        righe += [(k, *c[i], voto[i], misura[i]) for i in np.nonzero(buoni)[0]]
    righe = np.array(righe, np.float32)
    np.save(fatto, righe)
    return righe


def _senza_fissi(c):
    """Via i puntini che luccicano sempre nello stesso posto: paletti, spettatori, palloni di riserva oltre la riga, dischetti."""
    caselle, qui = np.unique((c[:, 1:3] / 6).round().astype(int), axis=0, return_inverse=True)
    qui = qui.ravel()
    volte = np.bincount(np.unique(np.c_[qui, c[:, 0].astype(int)], axis=0)[:, 0], minlength=len(caselle))
    t = terra(caselle * 6.)
    fuori = (np.abs(t[:, 0]) > 53) | (np.abs(t[:, 1]) > 32.6)
    c = c.copy()
    c[:, 3] -= .5 * fuori[qui]
    return c[(volte < np.where(fuori, 4, 22) * FPS)[qui]]


def palla(partita, da, a):
    """Il cammino più credibile della palla fra due istanti: posizioni in pixel (dove non si vede: in mezzo fra prima e dopo) e se si vede."""
    c, k0, n = _senza_fissi(candidati(partita)), int(round(da * FPS)), int(round((a - da) * FPS))
    c = c[(c[:, 0] >= k0) & (c[:, 0] < k0 + n)]
    pos = np.full((n, 2), np.nan)
    if len(c):
        f = c[:, 0].astype(int) - k0
        inizio = np.searchsorted(f, np.arange(n + 1))
        punti, prima = np.full(len(c), -1e9), np.full(len(c), -1)
        testa = (-1e9, -1)                      # il cammino migliore finora: dopo un buco lungo si può ripartire da dovunque
        for k in range(n):
            i0, i1 = inizio[k], inizio[k + 1]
            testa = (testa[0] - .3, testa[1])
            if i0 == i1:
                continue
            j0, qui = inizio[max(0, k - 12)], slice(i0, i1)
            base, chi = np.full(i1 - i0, -.45 * k if k < 40 else -18.), np.full(i1 - i0, -1)
            if testa[1] >= 0:
                meglio = testa[0] - 4 > base
                base[meglio], chi[meglio] = testa[0] - 4, testa[1]
            if j0 < i0:
                salto = k - f[j0:i0]
                passo = np.hypot(c[qui, 1][:, None] - c[j0:i0, 1], c[qui, 2][:, None] - c[j0:i0, 2]) / c[qui, 4][:, None] / salto
                v = np.where(passo < 7.5, punti[j0:i0] - .06 * passo - .35 * (salto - 1), -1e9)
                m = v.argmax(1)
                v = v[np.arange(len(m)), m]
                meglio = v > base
                base[meglio], chi[meglio] = v[meglio], m[meglio] + j0
            punti[qui], prima[qui] = base + .6 + c[qui, 3], chi
            m = i0 + punti[qui].argmax()
            if punti[m] > testa[0]:
                testa = (punti[m], m)
        i = testa[1]
        while i >= 0:
            pos[f[i]] = c[i, 1:3]
            i = prima[i]
    visti = ~np.isnan(pos[:, 0])
    i = np.arange(n)
    for j in (0, 1):
        pos[:, j] = np.interp(i, i[visti], pos[visti, j]) if visti.any() else PW / 2 if j == 0 else 300
    return pos, visti


def verso_la_porta(partita):
    """Quando la palla arriva vicino a una porta: (secondo, lato, velocità in m/s)."""
    n = len(giocatori(partita))
    pos, visti = palla(partita, 0, n / FPS)
    t = terra(pos)
    v = np.zeros(n)
    v[3:-3] = np.hypot(*(t[6:] - t[:-6]).T) / (6 / FPS)
    dentro = visti & (np.abs(t[:, 0]) > 44) & (np.abs(t[:, 1]) < 10)
    trovati, ultimo = [], -99
    for k in np.nonzero(dentro)[0]:
        if k - ultimo > 3 * FPS:
            trovati.append([k, k])
        trovati[-1][1] = ultimo = k
    return [(a / FPS, b / FPS, "dx" if t[a, 0] > 0 else "sx", float(v[max(0, a - 15):b + 1].max())) for a, b in trovati], visti.mean()


def liscia(a, quanto):
    r = int(quanto * 3)
    k = np.exp(-.5 * (np.arange(-r, r + 1) / quanto) ** 2)
    return np.convolve(np.pad(a, r, "edge"), k / k.sum(), "valid")


def _scritta(vuoto):
    """La scritta dell'università sull'erba davanti alla riga vicina: dove sta, e l'erba lì accanto da metterci sopra."""
    suolo = _griglia(2)
    fascia = ((suolo[..., 1] < -34.35) & (suolo[..., 1] > -45) & (np.abs(suolo[..., 0]) < 50)).astype(np.uint8)
    fascia = cv2.resize(fascia, (PW, PH), interpolation=cv2.INTER_NEAREST) > 0
    chiaro = (cv2.GaussianBlur(vuoto.min(2).astype(np.float32), (0, 0), 1.5) > 78) & fascia
    chiaro = cv2.dilate(cv2.morphologyEx(chiaro.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((13, 13))) > 0
    h, s, v = cv2.split(cv2.cvtColor(cv2.GaussianBlur(vuoto, (0, 0), 2), cv2.COLOR_BGR2HSV))
    erba = cv2.erode(((h > 38) & (h < 92) & (s > 70) & (v > 38)).astype(np.uint8), np.ones((9, 9))) > 0
    chiaro &= fascia
    buona, manca, pulito = erba & ~chiaro & fascia, chiaro.copy(), vuoto.copy()
    # la luce è quella dell'erba attorno, i fili d'erba quelli di un pezzo lì accanto
    piccola, sua = (cv2.resize(i, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA) for i in
                    (vuoto * buona[..., None].astype(np.float32), buona.astype(np.float32)))
    luce, conta = 0, np.zeros(sua.shape, np.float32)
    for largo in (3.5, 12, 45, 160):        # dove accanto non c'è erba buona si guarda più lontano
        c = cv2.GaussianBlur(sua, (0, 0), largo)
        resto = (1 - conta) * np.clip(c / .05, 0, 1) if largo < 160 else 1 - conta
        luce = luce + cv2.GaussianBlur(piccola, (0, 0), largo) / (c[..., None] + 1e-6) * resto[..., None]
        conta = conta + resto
    luce = cv2.resize(luce.astype(np.float32), (PW, PH), interpolation=cv2.INTER_LINEAR)
    fili = vuoto - luce
    for dx in [x * verso for x in range(40, 700, 30) for verso in (1, -1)]:
        qui = manca & np.roll(buona, dx, 1)
        pulito[qui] = (luce + np.roll(fili, dx, 1)).clip(0, 255)[qui]
        manca &= ~qui
    chiaro &= ~manca
    y, x = np.nonzero(chiaro)
    zona = np.s_[y.min():y.max() + 1, x.min():x.max() + 1]
    return zona, cv2.GaussianBlur(chiaro.astype(np.float32), (0, 0), 2)[zona][..., None], pulito[zona].astype(np.float32), vuoto[zona].astype(np.int16)


def squadre(partita):
    """Di ogni giocatore, guardandogli la schiena per tutta la partita: 1 = in blu, 2 = in bianco, 0 = portieri.
    Si guardano solo i punti diversi dal campo vuoto; col cielo coperto il bianco tira al blu, quindi conta quanto è chiaro. In una singola azione
    si può sbagliare (ombra, controluce): in quattro minuti no, e i dieci più blu di tutti sono sempre gli stessi."""
    fatto = percorso(partita, ".squadre.npy")
    if os.path.exists(fatto):
        return np.load(fatto)
    gente, vuoto, passo = giocatori(partita), sfondo(partita), 50
    voti = np.zeros((gente.shape[1], 3))
    for k, f in enumerate(leggi(partita, 0, len(gente) // passo, passo)):
        for i, (x, y, h) in enumerate(gente[min(k * passo, len(gente) - 1), :, :3]):
            if np.isnan(x):
                continue
            z = slice(max(0, int(y - h * .85)), max(1, int(y - h * .45))), slice(max(0, int(x - h * .14)), max(1, int(x + h * .14)))
            pezzo = f[z].reshape(-1, 3)
            if not pezzo.size:
                continue
            pezzo = pezzo[cv2.absdiff(f[z], vuoto[z]).reshape(-1, 3).max(1) > 28]
            if len(pezzo) < 5:
                continue
            b, g, r = np.median(pezzo.astype(np.float32), 0)
            bianco = min(b, g, r) > 95 and max(b, g, r) - min(b, g, r) < 78 and b - r < .36 * b
            voti[i, 2 if bianco else 1 if b - r > 45 and b > g + 8 else 0] += 1
    voti /= np.maximum(voti.sum(1, keepdims=True), 1)
    chi = np.where(voti[:, 0] > .6, 0, 2)
    chi[np.argsort(-voti[:, 1])[:10]] = 1
    if sorted(chi) != [0] * 2 + [1] * 10 + [2] * 10:
        print(f"ATTENZIONE: {partita}, squadre poco chiare: {chi.tolist()}")
    np.save(fatto, chi)
    return chi


def luci(partita):
    """Quanto è chiara in quella partita la stoffa blu e quella bianca ben illuminate: il resto sono pieghe e ombre."""
    fatto = percorso(partita, ".luci.npy")
    if not os.path.exists(fatto):
        gente, vuoto, chi, passo = giocatori(partita), sfondo(partita), squadre(partita), 400
        visti = {1: [], 2: []}
        for k, f in enumerate(leggi(partita, 0, len(gente) // passo, passo)):
            for i, (x, y, h) in enumerate(gente[min(k * passo, len(gente) - 1), :, :3]):
                if np.isnan(x) or not chi[i] or y - h < 0 or x - h * .1 < 0:
                    continue
                z = slice(int(y - h * .8), int(y - h * .55)), slice(int(x - h * .1), int(x + h * .1))
                b, g, r = f[z].reshape(-1, 3).astype(np.float32).T
                if chi[i] == 1:
                    bene, quanto = (b - r > 48) & (b > g + 14), .45 * b + .55 * g
                else:
                    bene, quanto = np.minimum(np.minimum(b, g), r) > 105, .2 * b + .55 * g + .25 * r
                if bene.sum() > 8:
                    visti[chi[i]].append(np.percentile(quanto[bene], 75))
        np.save(fatto, [np.median(visti[c]) for c in (1, 2)])
    return np.load(fatto)


def _rete():
    """Il riconoscimento della posa: RTMPose-s (OpenMMLab, licenza Apache 2.0), 17 punti del corpo. Si scarica la prima volta e resta fuori da git."""
    import io
    import zipfile
    import onnxruntime
    dove = percorso("posa", ".onnx")
    if not os.path.exists(dove):
        with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(POSA).read())) as z:
            dati = z.read(next(n for n in z.namelist() if n.endswith("end2end.onnx")))
        with open(dove, "wb") as f:
            f.write(dati)
    scelte = onnxruntime.SessionOptions()
    scelte.intra_op_num_threads = 1
    return onnxruntime.InferenceSession(dove, scelte, providers=["CPUExecutionProvider"])


def pose(partita, k0, n, serve=None):
    """[fotogramma, giocatore, punto, (x, y)]: spalle, gomiti, polsi, fianchi, ginocchia e caviglie (sinistra e destra), lisciati nel tempo.
    serve[fotogramma, giocatore]: solo quelli che si vedono. Dove la rete non è sicura (mischie) entra la posa di uno in piedi."""
    gente = giocatori(partita)[k0:k0 + n]
    fatto = percorso(partita, f".posa.{k0}-{n}.npy")
    if os.path.exists(fatto):
        k = np.load(fatto)
    else:
        rete, k = _rete(), np.full((*gente.shape[:2], 12, 3), np.nan, np.float32)
        media, scarto = np.float32([123.675, 116.28, 103.53]), np.float32([58.395, 57.12, 57.375])
        for t, f in enumerate(leggi(partita, k0 / FPS, len(gente))):
            qui = np.flatnonzero(~np.isnan(gente[t, :, 0]) & (serve[t] if serve is not None else True))
            if not len(qui):
                continue
            x, y, h = gente[t, qui].T
            scala = h * 1.25 / 256
            pezzi = [cv2.warpAffine(f, np.float32([[1 / c, 0, 96 - a / c], [0, 1 / c, 128 - (b - d / 2) / c]]), (192, 256), flags=cv2.INTER_CUBIC)
                     for a, b, c, d in zip(x, y, scala, h)]
            sx, sy = rete.run(None, {rete.get_inputs()[0].name: ((np.float32(pezzi)[..., ::-1] - media) / scarto).transpose(0, 3, 1, 2)})
            sx, sy = sx[:, 5:], sy[:, 5:]
            k[t, qui] = np.stack([(sx.argmax(2) / 2 - 96) * scala[:, None] + x[:, None], (sy.argmax(2) / 2 - 128) * scala[:, None] + (y - h / 2)[:, None],
                                  np.minimum(sx.max(2), sy.max(2))], -1)
        np.save(fatto, k)
    # in frazioni dell'altezza, dai piedi: così si possono mescolare con la posa di riserva e fra un fotogramma e l'altro
    rel = (k[..., :2] - gente[:, :, None, :2]) / gente[:, :, None, 2:]
    fede = np.clip((np.nan_to_num(k[..., 2:]) - .15) / .3, 0, 1)
    somma, conta = np.zeros_like(rel), np.zeros_like(fede)
    for d in range(-4, 5):
        q = np.exp(-.5 * (d / 1.3) ** 2)
        t = np.clip(np.arange(len(rel)) + d, 0, len(rel) - 1)
        somma += q * np.nan_to_num(rel[t]) * fede[t]
        conta += q * fede[t]
    tanta = np.clip(conta / 1.2, 0, 1)
    rel = somma / np.maximum(conta, 1e-6) * tanta + IN_PIEDI * (1 - tanta)
    return rel * gente[:, :, None, 2:] + gente[:, :, None, :2]


def _osso(u, v, a, b, ra, rb):
    """Distanza dall'osso a-b in raggi (1 = sul bordo dell'arto) e a che punto si è lungo l'osso (0-1)."""
    dx, dy = b - a
    t = np.clip(((u - a[0]) * dx + (v - a[1]) * dy) / (dx * dx + dy * dy + 1e-6), 0, 1)
    return np.hypot(u - a[0] - t * dx, v - a[1] - t * dy) / (ra + (rb - ra) * t), t


def _gradino(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def _spoglia(f, vuoto, q, posa, squadra, luce, palla_li):
    """Le divise diventano grigie, con le loro pieghe e le loro ombre: il colore ce lo mette il gioco (Maglie.shader), partita per partita. La posa
    dice dove c'è stoffa: maglia fino a metà braccio, pantaloncini dai fianchi a sopra il ginocchio, calzettoni. Pelle, capelli, numeri, campo e palla
    restano com'erano. Rende l'immagine e due mappe: di chi è la stoffa (128 di nessuno, 255 di chi era in bianco, 0 di chi era in blu) e dove sono
    i pantaloncini (255)."""
    alt, lar = f.shape[:2]
    nuovo, di_chi, sotto = f.copy(), np.full((alt, lar), 128, np.uint8), np.zeros((alt, lar), np.uint8)
    corpi, liscia_f = [], cv2.GaussianBlur(f, (0, 0), .7).astype(np.int16)
    for i in np.argsort(np.nan_to_num(q[:, 1])):       # dal più lontano al più vicino, che sta davanti
        x, y, h = q[i, :3]
        if np.isnan(x):
            continue
        x0, x1, y0, y1 = max(0, int(x - h * .55)), min(lar, int(x + h * .55)), max(0, int(y - h * 1.1)), min(alt, int(y + h * .1))
        if x1 - x0 < 4 or y1 - y0 < 8:
            continue
        v, u = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        p = posa[i]
        spalle, fianchi = p[:2].mean(0), p[6:8].mean(0)
        # il busto: dalle spalle ai fianchi, largo quanto le spalle (di profilo mai meno di un tanto)
        largo = max(np.hypot(*(p[0] - p[1])) * .5 + .035 * h, .082 * h)
        busto, _ = _osso(u, v, spalle + (fianchi - spalle) * .18, fianchi, largo, max(largo * .9, .08 * h))
        maniche = [_osso(u, v, p[s], p[s] + (p[s + 2] - p[s]) * .62, .052 * h, .05 * h)[0] for s in (0, 1)]
        braccia = [_osso(u, v, p[s + 2], p[s + 4], .04 * h, .036 * h)[0] for s in (0, 1)]
        cosce = [_osso(u, v, p[s], p[s] + (p[s + 2] - p[s]) * .74, .078 * h, .07 * h)[0] for s in (6, 7)]
        calze = [_osso(u, v, p[s] + (p[s + 2] - p[s]) * .22, p[s] + (p[s + 2] - p[s]) * .97, .06 * h, .052 * h)[0] for s in (8, 9)]
        testa = np.hypot(u - spalle[0] - (spalle - fianchi)[0] * .38, v - spalle[1] - (spalle - fianchi)[1] * .38) / (.072 * h)
        corpi.append((i, (slice(y0, y1), slice(x0, x1)), u, v, np.minimum.reduce([busto, *maniche]), np.minimum(*cosce), np.minimum(*calze), np.minimum(*braccia), testa))
    # di chi è ogni punto: di chi ce l'ha più dentro, ma chi sta davanti copre
    vicino, padrone = np.full((alt, lar), 9., np.float32), np.full((alt, lar), -1, np.int16)
    padrone_di = np.zeros((alt, lar), np.uint8)
    for i, zona, u, v, maglia, cosce, calze, braccia, testa in corpi:
        d = np.minimum.reduce([maglia, cosce, calze, braccia, testa]).astype(np.float32)
        prende = (d < vicino[zona]) | (d < .8)
        if squadra[i] == 1:
            b, g, r = cv2.split(liscia_f[zona])
            prende &= (d < np.where(vicino[zona] < 1.1, .55, .85)) | (np.minimum(np.minimum(b, g), r) < 110) | (r - b > 14) | (vicino[zona] > 2.2) | (padrone_di[zona] != 2)
        if squadra[i] == 2:     # i pezzi bianchi che spuntano da dietro un avversario in blu sono suoi; il numero sulla schiena di quello no
            b, g, r = cv2.split(liscia_f[zona])
            prende |= (d < 2.2) & (vicino[zona] > .85) & (np.minimum(np.minimum(b, g), r) > 110) & (r - b < 14)
        vicino[zona][prende] = d[prende]
        padrone[zona][prende] = i
        padrone_di[zona][prende] = squadra[i]
    piedi = [(*posa[c[0]][s], q[c[0], 2]) for c in corpi for s in (10, 11)]
    for i, zona, u, v, maglia, cosce, calze, braccia, testa in corpi:
        if not squadra[i]:
            continue
        x, y, h = q[i, :3]
        p, vero = posa[i], f[zona].astype(np.float32)
        campo = vuoto[zona].astype(np.float32)
        c = cv2.GaussianBlur(vero, (0, 0), .7)
        b, g, r = c[..., 0], c[..., 1], c[..., 2]
        mosso = np.clip((cv2.GaussianBlur(np.abs(vero - campo).max(2), (0, 0), .8) - 12) / 16, 0, 1)
        mio = cv2.GaussianBlur((padrone[zona] == i).astype(np.float32), (0, 0), .6)
        blu = np.clip((b - r - 22) / 26, 0, 1) * np.clip((b - g - 2) / 16, 0, 1)
        netto = blu * np.clip(((b - r) / np.maximum(b, 1) - .34) / .12, 0, 1)        # il bianco all'ombra è azzurrino, non blu
        stoffa = np.minimum.reduce([maglia, cosce, calze])
        chiaro = .2 * vero[..., 0] + .55 * vero[..., 1] + .25 * vero[..., 2]
        if squadra[i] == 1:
            stoffa = np.minimum(stoffa, braccia)        # le maniche lunghe sotto la maglia
            # un braccio blu davanti a un avversario in bianco è sempre suo
            mio = np.maximum(mio, netto * (padrone_di[zona] == 2) * (1 - _gradino(stoffa, 1.5, 2.2)))
            quanto = blu * np.clip((b - 38) / 26, 0, 1) * (1 - _gradino(stoffa, 1.9, 2.5))
            grigio = 222 * ((.45 * vero[..., 0] + .55 * vero[..., 1]) / luce[0]) ** .85
            base = vero.copy()      # attorno alla stoffa resta un filo di blu: via anche quello
            base[..., 0] = np.minimum(base[..., 0], np.maximum(base[..., 1], base[..., 2]) + 6)
            base = vero + (base - vero) * (mio * mosso * (1 - _gradino(stoffa, 2, 2.6)))[..., None]
        else:
            # quanto un punto è bianco: il canale più scuro, fra quello dell'erba e quello della stoffa lì attorno
            meno = c.min(2)
            # mezzo nascosto da un avversario la posa è incerta: vale anche la stoffa un po' più in là
            accanto = (squadra == 1) & (np.abs(q[:, 0] - x) < .35 * h) & (np.abs(q[:, 1] - y) < .6 * h)
            coperto = .7 * accanto.any()
            dentro = (stoffa < 1) & (padrone[zona] == i)
            pieno = max(105., np.percentile(meno[dentro], 70)) if dentro.sum() > 8 else 150.
            fondo = np.minimum(cv2.GaussianBlur(campo.min(2), (0, 0), 2), .42 * pieno)
            quanto = _gradino((meno - fondo) / (pieno * .72 - fondo), .12, .9)
            # la pelle tira al rosso; ma un bianco così chiaro è stoffa al sole
            quanto = quanto * np.clip((36 - (g - np.maximum(b, r))) / 16, 0, 1)
            manica = quanto * np.clip((16 - (r - b)) / 12, 0, 1) * (1 - _gradino(braccia, 1.3, 1.7))      # maniche lunghe: bianche davvero, non pelle
            quanto = quanto * np.maximum(np.clip((24 - (r - b)) / 16, 0, 1), np.where(calze < .95, _gradino(meno, 145, 175), _gradino(meno, 178, 205)))
            quanto = np.maximum(quanto, netto * np.clip((b - 44) / 30, 0, 1) * (1 - .85 * accanto.any())) * (1 - _gradino(stoffa, 1.25 + coperto, 1.6 + coperto))
            # sulle braccia, sul collo e sulle ginocchia la stoffa finisce dove dice la posa
            quanto = quanto * (1 - _gradino(stoffa - np.minimum(braccia, testa), 0, .35) * (np.minimum(braccia, testa) < 1.3))
            quanto = np.maximum(quanto, manica * (testa > 1.1))
            if palla_li is not None:
                quanto = quanto * ((np.hypot(u - palla_li[0], v - palla_li[1]) > palla_li[2]) | (stoffa < .9))       # attaccata al piede non si porta via il calzettone
            grigio = 240 * (chiaro / luce[1]) ** 1.25
            base = vero
        quanto = np.clip(quanto * mosso * mio, 0, 1)
        if squadra[i] == 1 and (quanto > .6).sum() > 12:
            # il blu è scuro e la sua grana, schiarita, diventava una mimetica: pieghe più dolci, e chi è in ombra un po' meno scuro
            solito = np.median(grigio[quanto > .6])
            grigio = 205 * (solito / 205) ** .6 * (np.maximum(grigio, 1) / solito) ** .55
        # il corpo è tondo: verso i bordi la stoffa prende meno luce (dove la ripresa è tutta bianca le pieghe non si vedono più)
        tondo = cv2.GaussianBlur(quanto, (0, 0), max(1., h * .032))
        giro = .26 if squadra[i] == 1 else .34
        grigio = grigio * (1 - giro + giro * np.clip(tondo * 1.15, 0, 1))
        giu = p[6:8].mean(0) - p[:2].mean(0)
        lungo = np.hypot(*giu) + 1e-6
        giu = giu / lungo
        orlo = ((u - p[6:8, 0].mean()) * giu[0] + (v - p[6:8, 1].mean()) * giu[1]) / max(lungo, .2 * h)      # 0 ai fianchi, cresce verso terra
        corti = _gradino(orlo, .07, .17) * (calze > cosce * .8)
        grigio = grigio * (1 - .2 * np.exp(-((orlo - .15) / .06) ** 2) * (cosce < 1.2))       # l'ombra della maglia sui pantaloncini
        grigio = np.clip(grigio, 0, 246)[..., None]
        if squadra[i] == 2:       # al bordo la stoffa bianca è mescolata all'erba: lì ci va più erba, se no resta un filo bianco attorno alla maglia scura
            a = quanto[..., None]
            solo = (vicino[zona] > .55)[..., None] & (padrone[zona] == i)[..., None]
            pulito = (campo * (1 - a) + grigio * a * .45) / (1 - a + a * .45)
            grigio = np.where(solo & (a < .97), pulito, grigio)
            a = np.where(solo, np.sqrt(a), a)
            nuovo[zona] = np.clip(nuovo[zona] * (1 - a) + grigio * a, 0, 255).astype(np.uint8)
        else:
            a = quanto[..., None]
            suoi = (padrone[zona] == i)[..., None]
            nuovo[zona] = np.clip(np.where(suoi, base, nuovo[zona]) * (1 - a) + grigio * a, 0, 255).astype(np.uint8)
        di_chi[zona] = (di_chi[zona] * (1 - quanto) + (0 if squadra[i] == 1 else 255) * quanto).round().astype(np.uint8)
        tutto = cv2.dilate(quanto.astype(np.float32), np.ones((5, 5))) * (padrone[zona] == i)
        sotto[zona] = (sotto[zona] * (1 - tutto) + corti * 255 * tutto).astype(np.uint8)
    # nelle mischie restano pezzi di stoffa blu che la posa non ha dato a nessuno: sono di chi è in blu lì accanto
    for i, zona, u, v, maglia, cosce, calze, braccia, testa in corpi:
        if squadra[i] != 1:
            continue
        b, g, r = (c.astype(np.float32) for c in cv2.split(nuovo[zona]))
        li = np.minimum.reduce([maglia, cosce, calze, braccia])
        resta = np.clip((b - np.maximum(r, g) - 18) / 24, 0, 1) * np.clip((b - 44) / 26, 0, 1) * (1 - _gradino(li, 2.6, 3.6))
        resta = resta * np.clip((np.abs(f[zona].astype(np.float32) - vuoto[zona]).max(2) - 20) / 20, 0, 1)
        resta = cv2.GaussianBlur(resta.astype(np.float32), (0, 0), .6)
        grigio = np.clip(206 * ((.45 * b + .55 * g) / luce[0]) ** .85, 0, 246)
        nuovo[zona] = (nuovo[zona] * (1 - resta[..., None]) + (grigio * resta)[..., None]).astype(np.uint8)
        di_chi[zona] = (di_chi[zona] * (1 - resta)).round().astype(np.uint8)
    # lo stesso per i pezzi bianchi, dove la posa sbaglia nei contrasti: scarpe, palla, righe e numeri sulle schiene no
    for i, zona, u, v, maglia, cosce, calze, braccia, testa in corpi:
        if squadra[i] != 2:
            continue
        b, g, r = (c.astype(np.float32) for c in cv2.split(cv2.GaussianBlur(f[zona], (0, 0), .7)))
        meno, h = np.minimum(np.minimum(b, g), r), q[i, 2]
        li = np.minimum.reduce([maglia, cosce, calze, braccia])
        resta = np.clip((meno - vuoto[zona].min(2) - 50) / 40, 0, 1) * np.clip((16 - (r - b)) / 12, 0, 1) * (1 - _gradino(li, 3, 4))
        resta = resta * (testa > 1.15) * np.clip(1 - np.abs(di_chi[zona].astype(np.float32) - 128) / 40, 0, 1)
        resta = resta * ((padrone[zona] == i) | (padrone_di[zona] == 2) | (vicino[zona] > .8))
        for px, py, ph in piedi:
            resta = resta * (np.hypot((u - px) / 1.25, v - py - .035 * ph) > .062 * ph)
        # un tondino bianco staccato dal resto è la palla (o una mano)
        quante, quale, misure, _ = cv2.connectedComponentsWithStats((resta > .2).astype(np.uint8))
        for m in range(1, quante):
            lati = misure[m, 2:4]
            if lati.max() < .2 * h and lati.min() > .6 * lati.max():
                resta[quale == m] = 0
        if palla_li is not None:
            resta = resta * (np.hypot(u - palla_li[0], v - palla_li[1]) > palla_li[2])
        resta = cv2.GaussianBlur(resta.astype(np.float32), (0, 0), .6)
        grigio = np.clip(225 * ((.2 * b + .55 * g + .25 * r) / luce[1]) ** 1.25, 0, 246)
        nuovo[zona] = (nuovo[zona] * (1 - resta[..., None]) + (grigio * resta)[..., None]).astype(np.uint8)
        di_chi[zona] = (di_chi[zona] * (1 - resta) + 255 * resta).round().astype(np.uint8)
    # il filo azzurro che la ripresa lascia attorno ai corpi: lì il blu non passa quello dell'erba
    for i, zona, u, v, maglia, cosce, calze, braccia, testa in corpi:
        if squadra[i]:
            campo = cv2.GaussianBlur(vuoto[zona], (0, 0), 3).astype(np.float32)
            z = nuovo[zona].astype(np.float32)
            troppo = np.maximum(z[..., 0] - np.maximum(z[..., 2], z[..., 1] * campo[..., 0] / np.maximum(campo[..., 1], 1)) - 4, 0)
            z[..., 0] -= troppo * (1 - _gradino(np.minimum.reduce([maglia, cosce, calze, braccia, testa]), 2.4, 3.4)) * ((padrone[zona] < 0) | (squadra[padrone[zona]] > 0))
            nuovo[zona] = z.astype(np.uint8)
    return nuovo, di_chi, sotto


def _tessuto(c):
    """Il colore sociale come viene su una stoffa vera ripresa da lontano: un po' meno acceso, e il nero mai del tutto nero."""
    c = np.float32(c)[::-1] / 255
    return np.maximum((c + (c @ np.float32([.114, .587, .299]) - c) * .09) * 1.08, .1)


def vesti(fotogramma, bianchi, blu):
    """Il fotogramma come lo fa vedere il gioco: stessi conti di Maglie.shader. bianchi e blu: (maglia, pantaloncini) in RGB di chi era in bianco
    e di chi era in blu."""
    alt = fotogramma.shape[0] * 2 // 3
    lar, mappe = fotogramma.shape[1], cv2.cvtColor(fotogramma[alt:], cv2.COLOR_BGR2GRAY)
    di_chi, sotto = (cv2.resize(z, (lar, alt), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255 for z in np.hsplit(mappe, 2))
    segno = (di_chi - .502) * 2
    quanto = np.clip((np.abs(segno) - .08) / .8, 0, 1)[..., None]
    tinta = np.zeros((alt, lar, 3), np.float32)
    for (maglia, corti), suo in ((bianchi, segno > 0), (blu, segno <= 0)):
        stoffa = [_tessuto(c) for c in (maglia, corti)]
        tinta[suo] = (stoffa[0] + (stoffa[1] - stoffa[0]) * sotto[..., None])[suo]
    c = fotogramma[:alt] / np.float32(255)
    lucido = np.maximum(c - .68, 0) * .4 * (1 - tinta)        # dove batte la luce il colore si schiarisce
    return ((c * (1 - quanto + quanto * tinta) + lucido * quanto) * 255).clip(0, 255).astype(np.uint8)


def gira(partita, da, a, larga, alta, mira=None, zoom=1.):
    """I fotogrammi (BGR) dell'inquadratura fra due istanti della partita. mira: [[secondo del taglio, x, y in metri], ...] al posto della palla,
    dove il programma la perde; zoom: più di 1 stringe. Sotto l'immagine, a metà misura, le due mappe per colorare le divise (vedi _spoglia)."""
    cv2.setNumThreads(1)
    vuoto, n = sfondo(partita), int(round((a - da) * FPS))
    # l'erba un po' più liscia: i fili d'erba uno per uno raddoppiano il peso del filmato e alla televisione non si vedono
    liscio = cv2.bilateralFilter(cv2.bilateralFilter(vuoto, 7, 26, 3), 7, 20, 3)
    dov_e, vista = palla(partita, da, a)
    if mira:
        q = np.array(mira, float)
        meta = np.stack([np.interp(np.arange(n) / FPS, q[:, 0], q[:, j]) for j in (1, 2)], -1)
    else:
        meta = terra(dov_e)
    meta = np.clip(meta, (-50, -34), (50, 34))
    k0 = int(round(da * FPS))
    gente = giocatori(partita)[k0:k0 + n]
    gente = np.concatenate([gente, np.repeat(gente[-1:], n - len(gente), 0)])
    dove = terra(gente[..., :2])
    peso = np.nan_to_num(np.exp(-(np.hypot(*(dove - meta[:, None]).transpose(2, 0, 1)) / 12) ** 2)) + 1e-6
    meta = .7 * meta + .3 * (np.nan_to_num(dove) * peso[..., None]).sum(1) / peso.sum(1)[:, None]
    meta = np.stack([liscia(meta[:, 0], 16), liscia(meta[:, 1], 18)], -1)
    lontano = np.hypot(*(meta - POSTO[:2]).T)
    focale = liscia(np.clip(42 * lontano, 1500, 2850), 25) * zoom * larga / 960
    zona, quanto, erba, prima = _scritta(vuoto)
    # fin dove arriva la ripresa in alto, direzione per direzione: sopra è tutto nero
    cima = np.argmax(vuoto.max(2) > 12, 0) + 4.
    d = raggi(np.stack([np.arange(PW), cima], -1))
    azimut, alzo = np.arctan2(d[:, 0], d[:, 1]), np.arctan2(d[:, 2], np.hypot(d[:, 0], d[:, 1]))
    u, v = np.meshgrid(np.arange(larga) - larga / 2 + .5, np.arange(alta) - alta / 2 + .5)
    imbarda = np.arctan2(meta[:, 0] - POSTO[0], meta[:, 1] - POSTO[1])

    def inclina(k):
        vede = np.abs(azimut - imbarda[k]) < np.arctan(larga / 2 / focale[k])
        return min(0, -np.arctan2(POSTO[2] - 1, lontano[k]), alzo[vede].min() - np.arctan(alta / 2 / focale[k]) - .004)

    def punti(k, becca, u, v):
        """Dove stanno nella panoramica i punti (u, v) dell'inquadratura del fotogramma k."""
        (cp, cy), (sp, sy) = np.cos([becca, imbarda[k]]), np.sin([becca, imbarda[k]])
        x, z = u / focale[k], -v / focale[k]
        y, z = cp - z * sp, sp + z * cp
        e = np.stack([x * cy + y * sy, -x * sy + y * cy, z], -1) @ GIRI
        lon, lat = np.arctan2(e[..., 0], e[..., 1]), np.arctan2(e[..., 2], np.hypot(e[..., 0], e[..., 1]))
        return (CAM[7] + CAM[6] * lon).astype(np.float32), (CAM[8] - CAM[6] * CAM[9] * lat).astype(np.float32)

    # sotto, verso gli angoli del campo, la ripresa finisce (nero): lì si stringe quanto basta a restare dentro
    c_e = cv2.erode(cv2.morphologyEx((vuoto.max(2) > 12).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((15, 15))), np.ones((9, 9)), borderValue=0)
    bu, bv = np.linspace(-.5, .5, 13) * larga, np.linspace(.05, .5, 7) * alta
    bu, bv = np.concatenate([bu, 0 * bv - larga / 2, 0 * bv + larga / 2]), np.concatenate([0 * bu + alta / 2, bv, bv])
    stringe = np.ones(n)
    for k in range(0, n, 5):
        prima_li = focale[k]
        while stringe[k] < 1.7 and not cv2.remap(c_e, *punti(k, inclina(k), bu, bv), cv2.INTER_NEAREST).all():
            stringe[k] *= 1.03
            focale[k] = prima_li * stringe[k]
        focale[k] = prima_li
        stringe[k:k + 5] = stringe[k]
    larghi = np.pad(stringe, 30, mode="edge")
    focale = focale * liscia(np.array([larghi[k:k + 61].max() for k in range(n)]), 12)
    becca = np.array([inclina(k) for k in range(n)])
    chi, luce = squadre(partita), luci(partita)
    d = raggi(gente[..., :2])
    vede = np.abs(np.arctan2(d[..., 0], d[..., 1]) - imbarda[:, None]) < np.arctan(larga / 2 / focale)[:, None] + .06
    posa = pose(partita, k0, n, vede)
    posa = np.concatenate([posa, np.repeat(posa[-1:], n - len(posa), 0)])
    ferma = None
    for k, f in enumerate(leggi(partita, da, n)):
        # dove non si muove niente si mette il campo vuoto: via il formicolio, e il filmato pesa molto meno
        mosso = cv2.threshold(cv2.blur(cv2.cvtColor(cv2.absdiff(f, vuoto), cv2.COLOR_BGR2GRAY), (5, 5)), 7, 255, cv2.THRESH_BINARY)[1]
        mosso = cv2.blur(cv2.dilate(cv2.morphologyEx(mosso, cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((9, 9))), (7, 7))
        mosso = cv2.merge([mosso] * 3)
        # e dove cambia poco (luci dei fari, aloni, ombre leggere) resta il cambiamento senza la grana: di sera l'erba friggeva attorno a chi corre
        scarto = f.astype(np.int16) - liscio
        senza_grana = cv2.GaussianBlur(scarto.astype(np.float32), (0, 0), 1.6)
        fine = cv2.GaussianBlur(scarto.astype(np.float32), (0, 0), .9)
        # col segno: la grana si annulla da sola, un corpo no; con la sfocatura fine si tengono anche le cose piccole, come le scarpe
        corpo = np.maximum(np.abs(senza_grana).max(2), np.abs(fine).max(2) * .75)
        # solo le macchie che da qualche parte cambiano tanto: giocatori, ombre nette, palla
        quante, quale = cv2.connectedComponents((corpo > 16).astype(np.uint8))
        forti = np.zeros(quante, bool)
        forti[quale[corpo > 34]] = True
        forti[0] = False
        netto = cv2.GaussianBlur(cv2.dilate(forti[quale].astype(np.float32), np.ones((3, 3))), (0, 0), 1)[..., None]
        # le ombre lunghe però restano nette: senza, chi sta in piedi sembra incollato sul prato
        # (si cercano nel verde: il blu dell'erba è già scuro e all'ombra non cambia)
        ombra = np.clip((-senza_grana[..., 1] - 5) / 5, 0, 1) * np.clip((9 - senza_grana.max(2)) / 6, 0, 1)
        ombra = (cv2.dilate(ombra, np.ones((3, 3))) * np.clip((20 - fine.max(2)) / 8, 0, 1))[..., None]
        netta = liscio + np.clip(senza_grana + (fine - senza_grana).mean(2, keepdims=True), -80, 12)
        morbido = cv2.GaussianBlur(np.clip(scarto, -26, 26).astype(np.float32), (0, 0), 3)
        morbido = (liscio + morbido) * (1 - ombra) + netta * ombra
        # dentro quelle macchie, dove il corpo non c'è, via la grana
        pieno = np.clip((corpo - 24) / 16, 0, 1)[..., None]
        pulita = f * pieno + (cv2.medianBlur(f, 5) * (1 - ombra) + netta * ombra) * (1 - pieno)
        if ferma is None:
            ferma = np.median(np.abs(scarto).max(2)) < 11       # se la ripresa trema il campo vuoto non combacia, e pulire sfoca: si lascia com'è
        if ferma:
            # addosso ai giocatori (lo dice la posa) e alla palla resta la ripresa vera: una gamba scura sull'erba scura sembrerebbe un'ombra
            addosso = np.zeros(f.shape[:2], np.uint8)
            for (x, y, h), p in zip(gente[k][:, :3], posa[k]):
                if np.isnan(x) or np.isnan(p).any():
                    continue
                p = p.astype(int)
                for a, b in ((0, 1), (0, 2), (2, 4), (1, 3), (3, 5), (0, 6), (1, 7), (6, 7), (6, 8), (8, 10), (7, 9), (9, 11)):
                    cv2.line(addosso, tuple(map(int, p[a])), tuple(map(int, p[b])), 255, max(2, int(.11 * h)))
                for s in (10, 11):
                    cv2.circle(addosso, (int(p[s][0]), int(p[s][1] + .03 * h)), max(2, int(.075 * h)), 255, -1)
            if vista[k]:
                cv2.circle(addosso, tuple(map(int, dov_e[k])), 9, 255, -1)
            addosso = cv2.GaussianBlur(addosso.astype(np.float32) / 255, (0, 0), 1) * np.clip((np.abs(fine).max(2) - 7) / 8, 0, 1)
            pulita = pulita * netto + morbido * (1 - netto)
            f = np.clip(f * addosso[..., None] + pulita * (1 - addosso[..., None]), 0, 255).astype(np.uint8)
        f = cv2.add(cv2.multiply(f, mosso, scale=1 / 255), cv2.multiply(liscio, 255 - mosso, scale=1 / 255))
        grande = CAM[6] * .22 / np.hypot(np.hypot(*(terra(dov_e[k]) - POSTO[:2])), POSTO[2])
        f, di_chi, sotto = _spoglia(f, vuoto, gente[k], posa[k], chi, luce, (*dov_e[k], grande * .75 + 1.5) if vista[k] else None)
        z = f[zona]
        gente_li = cv2.GaussianBlur(np.abs(z.astype(np.int16) - prima).max(2).astype(np.float32), (0, 0), 2) > 34
        copri = quanto * (1 - cv2.dilate(gente_li.astype(np.uint8), np.ones((5, 5)))[..., None])
        f[zona] = (z * (1 - copri) + erba * copri).astype(np.uint8)
        px, py = punti(k, becca[k], u, v)
        meta_px, meta_py = (cv2.resize(z, (larga // 2, alta // 2), interpolation=cv2.INTER_AREA) for z in (px, py))
        mappe = [cv2.remap(z, meta_px, meta_py, cv2.INTER_LINEAR) for z in (di_chi, sotto)]
        yield np.vstack([cv2.remap(f, px, py, cv2.INTER_LANCZOS4), cv2.merge([np.hstack(mappe)] * 3)])


if __name__ == "__main__":
    for m in sys.argv[2:]:
        if sys.argv[1] == "--scarica":
            scarica(m)
        elif sys.argv[1] == "--palla":
            l, quanto = verso_la_porta(m)
            print(f"{m}: palla trovata nel {quanto:.0%} dei fotogrammi")
            for a, b, lato, v in l:
                print(f"  {m} {lato} {a:6.1f}-{b:6.1f} s  fino a {v:.0f} m/s", flush=True)
