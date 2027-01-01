"""Il cameraman dei filmati di calcio: da una ripresa fissa di tutto il campo (SoccerTrack v2, panoramiche 4K) ricava un'inquadratura
da diretta TV, che segue la palla e stringe sull'azione. Lo usa Tools/video_calcio.py per le sorgenti con "panoramica".

Gli originali pesano 300 MB l'uno e restano fuori da git: si riscaricano. Uso (servono ffmpeg, numpy, opencv-python-headless, pyarrow):
    python3 Tools/cameraman.py --scarica 118578 [...]   video e posizioni dei giocatori in Tools/sorgenti/video_calcio/
    python3 Tools/cameraman.py --palla 118578 [...]     cerca la palla in tutta la partita (circa 5 minuti l'una) e stampa quando va verso una porta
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


def _spoglia(f, vuoto, q, squadra, palla_li):
    """Le divise diventano grigie, con le loro pieghe: il colore ce lo mette il gioco (Maglie.shader), partita per partita. Pelle, capelli, numeri,
    campo e palla restano com'erano. Rende l'immagine e due mappe: di chi è la stoffa (128 di nessuno, 255 di chi era in bianco, 0 di chi era
    in blu) e dove sono i pantaloncini (255)."""
    alt, lar = f.shape[:2]
    nuovo, di_chi, sotto = f.copy(), np.full((alt, lar), 128, np.uint8), np.zeros((alt, lar), np.uint8)
    for i in np.argsort(np.nan_to_num(q[:, 1])):       # dal più lontano al più vicino, che sta davanti
        x, y, h = q[i, :3]
        if np.isnan(x) or not squadra[i]:
            continue
        x0, x1, y0, y1 = max(0, int(x - h * .42)), min(lar, int(x + h * .42)), max(0, int(y - h * 1.08)), min(alt, int(y + h * .1))
        if x1 - x0 < 4 or y1 - y0 < 8:
            continue
        zona = slice(y0, y1), slice(x0, x1)
        v, u = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        c = cv2.GaussianBlur(f[zona], (0, 0), max(.8, h / 60)).astype(np.float32)
        b, g, r = c[..., 0], c[..., 1], c[..., 2]
        luce = f[zona].astype(np.float32).max(2)
        m = np.clip((cv2.GaussianBlur(cv2.absdiff(f[zona], vuoto[zona]).max(2).astype(np.float32), (0, 0), 1) - 14) / 16, 0, 1)
        blu = np.clip((b - r - 26) / 26, 0, 1) * np.clip((b - g - 2) / 16, 0, 1)
        netto = blu * np.clip(((b - r) / np.maximum(b, 1) - .34) / .12, 0, 1)        # il bianco all'ombra è azzurrino, non blu
        # i punti più vicini a un avversario che gli sta accanto; "copre": se quello gli sta anche davanti, o lui è lontano (il numero
        # bianco sulla schiena di uno in blu non è la maglia di chi gli passa accanto)
        suo, copre, mio = np.zeros_like(b), np.zeros_like(b), np.hypot((u - x) / .25, (v - y + h * .5) / .6) / h
        for j in np.flatnonzero((squadra == 3 - squadra[i]) & (np.abs(q[:, 0] - x) < h) & (np.abs(q[:, 1] - y) < h)):
            xj, yj, hj = q[j, :3]
            li = mio > np.hypot((u - xj) / .25, (v - yj + hj * .5) / .6) / hj
            suo[li] = 1
            copre[li & ((yj > y) | (mio > 1.1))] = 1
        if squadra[i] == 1:
            peso = (blu + (netto - blu) * suo) * np.clip((b - 40) / 30, 0, 1)
            grigio = luce * .86 + 52
        else:
            bianco = (1 - netto) * (1 - copre) * np.clip((np.minimum(np.minimum(b, g), r) - 62) / 34, 0, 1)
            bianco *= np.clip((30 - (r - b)) / 16, 0, 1) * np.clip((34 - (g - np.maximum(b, r))) / 16, 0, 1)
            if palla_li is not None:
                bianco *= np.hypot(u - palla_li[0], v - palla_li[1]) > palla_li[2]
            # le strisce blu della divisa bianca: stoffa anche quelle, un po' più scura. Ma non la maglia di un avversario che gli sta accanto
            netto = netto * (1 - suo) * np.clip((b - 48) / 30, 0, 1)
            peso = np.maximum(bianco, netto)
            grigio = luce * (1 - .28 * netto)
        peso = peso * m * np.clip((.42 - np.abs(u - x) / h) / .08, 0, 1)
        peso = cv2.GaussianBlur(peso.astype(np.float32), (0, 0), .7)
        nuovo[zona] = (nuovo[zona] * (1 - peso[..., None]) + np.clip(grigio, 0, 244)[..., None] * peso[..., None]).astype(np.uint8)
        di_chi[zona] = (di_chi[zona] * (1 - peso) + (0 if squadra[i] == 1 else 255) * peso).round().astype(np.uint8)
        su = (y - v) / h        # da terra: 0 i piedi, 1 la testa
        corti = np.clip((su - .25) / .03, 0, 1) * np.clip((.50 - su) / .03, 0, 1) * 255
        largo = cv2.dilate(peso, np.ones((5, 5)))
        sotto[zona] = (sotto[zona] * (1 - largo) + corti * largo).astype(np.uint8)
    return nuovo, di_chi, sotto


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
        stoffa = [np.maximum(np.float32(c)[::-1] / 255 * 1.12, .13) for c in (maglia, corti)]
        tinta[suo] = (stoffa[0] + (stoffa[1] - stoffa[0]) * sotto[..., None])[suo]
    return (fotogramma[:alt] * (1 - quanto + quanto * tinta)).clip(0, 255).astype(np.uint8)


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
    chi = squadre(partita)
    for k, f in enumerate(leggi(partita, da, n)):
        # dove non si muove niente si mette il campo vuoto: via il formicolio, e il filmato pesa molto meno
        mosso = cv2.threshold(cv2.blur(cv2.cvtColor(cv2.absdiff(f, vuoto), cv2.COLOR_BGR2GRAY), (5, 5)), 7, 255, cv2.THRESH_BINARY)[1]
        mosso = cv2.blur(cv2.dilate(cv2.morphologyEx(mosso, cv2.MORPH_OPEN, np.ones((3, 3))), np.ones((9, 9))), (7, 7))
        mosso = cv2.merge([mosso] * 3)
        f = cv2.add(cv2.multiply(f, mosso, scale=1 / 255), cv2.multiply(liscio, 255 - mosso, scale=1 / 255))
        grande = CAM[6] * .22 / np.hypot(np.hypot(*(terra(dov_e[k]) - POSTO[:2])), POSTO[2])
        f, di_chi, sotto = _spoglia(f, vuoto, gente[k], chi, (*dov_e[k], grande * .75 + 1.5) if vista[k] else None)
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
