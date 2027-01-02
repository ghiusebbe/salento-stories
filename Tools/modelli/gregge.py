"""Le pecore del gregge e il pastore tedesco che le guarda, da due modelli di Sketchfab (Modelli/animali_esterni/LEGGIMI.md: autori e licenze).

    python3 Tools/modelli/gregge.py     # scrive in Resources/Salento/animali/: pecora.bytes, pecora_*.png, pastore_tedesco.bytes e .png

La pecora ha le sue ossa ma quasi nessuna mossa; il cane e' una statua e le ossa gliele mettiamo noi. Brucare, camminare, trottare, correre, sedersi,
annusare: le mosse le fa questo script. La pecora esce come il piccione (forme gia' pronte, da disegnare tante insieme), il cane come quelli al guinzaglio.
"""
import io, json, math, os, struct, sys, zipfile
import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import animali as N
from animali import A, Animale, Corpo, Gltf, corsa, liscio, normali, rot, sfoltisci

AVANTI, INDIETRO = np.array([0, 0, 1.0]), np.array([0, 0, -1.0])
X = (1, 0, 0); Y = (0, 1, 0); Z = (0, 0, 1)


def onda(x): return math.sin(math.tau * x)


def volo(u, sta, passo, alza):
    """Un piede in un passo: u da 0 (appena appoggiato davanti) a 1. Da': quanto avanti, quanto alto, quanto e' piegato (0-1)."""
    if u < sta: return passo * (1 - 2 * u / sta), 0.0, 0.0
    h = (u - sta) / (1 - sta)
    return -passo * math.cos(math.pi * h), alza * math.sin(math.pi * h) ** .9, math.sin(math.pi * min(1, h * 1.1)) * (1 - .8 * h)


# ---------------------------------------------------------------- la pecora
class Pecora(Animale):
    ALTA = 0.74                                            # al garrese
    def __init__(s):
        g = Gltf("pecora"); k = s.ALTA / 4.2; L = lambda b: [(f"{x}.{l}_{ns[r]}", y + q, p if p in ("dietro", "torso") else p + q) for l, q, r in (("L", "s", 0), ("R", "d", 1)) for x, ns, y, p in b]
        uso = [("Body_28", "corpo", None), ("Back_23", "dietro", "corpo"), ("Torso_22", "schiena", "dietro"), ("Torso2_21", "torso", "schiena"), ("Torso3_20", "spalle", "torso"), ("Neck1_19", "collo1", "spalle"), ("Neck2_18", "collo2", "collo1"), ("Neck3_17", "collo3", "collo2"), ("Head_16", "testa", "collo3"), ("Tail1_9", "coda1", "dietro"), ("Tail2_8", "coda2", "coda1")]
        uso += L([("FrontShoulder", (12, 15), "spalla_a", "torso"), ("FrontUpperLeg", (11, 14), "coscia_a", "spalla_a"), ("FrontLowerLeg", (10, 13), "stinco_a", "coscia_a"), ("IKFrontLeg", (32, 36), "piede_a", "stinco_a"), ("FF", (31, 35), "zoccolo_a", "piede_a"),
                     ("BackShoulder", (3, 7), "spalla_d", "dietro"), ("BackLeg", (2, 6), "coscia_d", "spalla_d"), ("BackUpperLeg", (1, 5), "stinco_d", "coscia_d"), ("BackLowerLeg", (0, 4), "garretto_d", "stinco_d"), ("IKBackLeg", (30, 34), "piede_d", "garretto_d"), ("FFB", (29, 33), "zoccolo_d", "piede_d")])
        super().__init__(g, uso, k, False, (list(g.A)[0], 0.0)); s.monta([(next(iter(g.P)), 1700, 0)]); s.c = s.rif

    def zampa(s, c, k, q, dz=0.0, dy=0.0, piega=0.0):
        """Lo zoccolo li' (rispetto a dove sta in piedi), piegato all'indietro di piega (0-1)."""
        P = lambda x: s.c.p[s.c.di[f"{x}_{k}{q}"]]; R0 = lambda x: s.c.R[s.c.di[f"{x}_{k}{q}"]]; pd = f"piede_{k}{q}"; terra = P("zoccolo") * [1, 0, 1] + [0, dy, dz]; Rz = rot(X, 75 * piega)
        m = terra + Rz @ (P("piede") - P("zoccolo") * [1, 0, 1])
        if k == "a": c.sposta(f"spalla_a{q}", np.array([0, .006, dz * .12])); c.gamba(f"coscia_a{q}", f"stinco_a{q}", pd, m, AVANTI)
        else:
            G = rot(X, 28 * piega - dz * 55); h = m + G @ (P("garretto") - P("piede")); c.gamba(f"coscia_d{q}", f"stinco_d{q}", f"garretto_d{q}", h, AVANTI); c.dritto(f"garretto_d{q}", G @ R0("garretto"))
        c.dritto(pd, Rz @ R0("piede"))

    def muso(s, c, giu, lato=0.0, mastica=0.0):
        """giu: 0 alta, 1 che bruca con la bocca nell'erba."""
        for x, g in (("spalle", 20), ("collo1", 46), ("collo2", 34), ("collo3", 26), ("testa", -28)): c.gira(x, rot(X, g * giu))
        c.gira("testa", rot(X, mastica))
        for x in ("collo1", "collo2", "collo3", "testa"): c.gira(x, rot(Y, lato / 4))

    def coda(s, c, lato=0.0, su=0.0): c.gira("coda1", rot(Z, lato) @ rot(X, -62 + su)); c.gira("coda2", rot(Z, lato * .6) @ rot(X, -14 + su * .5))

    def ferma(s, giu=0.0, lato=0.0, mastica=0.0, coda=0.0, respiro=0.0):
        c = s.c.copia(); c.sposta("corpo", np.array([0, -.006 * giu + .001 + .002 * respiro, .01 * giu])); c.gira("dietro", rot(X, 2 * giu)); s.muso(c, giu, lato, mastica); s.coda(c, coda)
        for k, q, d in (("a", "s", .07), ("a", "d", -.04), ("d", "s", -.03), ("d", "d", .04)): s.zampa(c, k, q, d)
        return c

    def muovi(s):
        M = s.mosse; n = 20; M.append(("bruca", [s.ferma(1 - .05 * max(0, onda(2 * i / n)), 8 * onda(i / n), 4 * onda(4 * i / n), 12 * max(0, onda(3 * i / n)) * (i > 12)) for i in range(n)], 9, 1, 0))
        n = 9; M.append(("alza", [s.ferma(1 - liscio(i / (n - 1))) for i in range(n)], 12, 0, 0))
        n = 10; M.append(("fermo", [s.ferma(0, 6 * onda(i / n), 1.8 * onda(3 * i / n), 8 * onda(2 * i / n), onda(i / n)) for i in range(n)], 6, 1, 0))
        n = 16; per, sta, passo = 1.0, .64, .17; P = []
        for i in range(n):
            f = i / n; c = s.c.copia(); c.sposta("corpo", np.array([0, .006 * math.cos(math.tau * 2 * f) - .006, 0])); c.gira("dietro", rot(Y, 2 * onda(f))); s.muso(c, .22 + .03 * onda(2 * f)); s.coda(c, 7 * onda(f))
            for k, q, a in (("d", "s", 0), ("a", "s", .25), ("d", "d", .5), ("a", "d", .75)): s.zampa(c, k, q, *volo((f + a) % 1, sta, passo, .06))
            P.append(c)
        M.append(("passo", P, n / per, 1, 2 * passo / (sta * per)))
        n = 12; per, sta, passo = .42, .34, .25; P = []
        for i in range(n):
            f = i / n; c = s.c.copia(); c.sposta("corpo", np.array([0, .032 * onda(f + .1) + .004, 0])); c.gira("dietro", rot(X, 6 * onda(f - .08)), s.c.p[s.c.di["torso"]]); s.muso(c, .20 - .08 * onda(f - .08)); s.coda(c, 0, 34 + 16 * onda(f))
            for k, q, a in (("d", "s", 0), ("d", "d", .08), ("a", "s", .48), ("a", "d", .58)): s.zampa(c, k, q, *volo((f + a) % 1, sta, passo, .13))
            P.append(c)
        M.append(("corsa", P, n / per, 1, 2 * passo / (sta * per)))

    def esce(s):
        T = np.vstack(s.T); f = io.BytesIO(); w = f.write; S = np.array([-1, 1, 1.0]); forme = []
        w(b"PICC"); w(struct.pack("<B", 1)); w(struct.pack("<HH", len(s.V), len(T))); w(np.c_[s.UV[:, 0], 1 - s.UV[:, 1]].astype("<f4").tobytes()); w(T[:, ::-1].astype("<u2").tobytes()); w(struct.pack("<B", len(s.mosse)))
        for n, pose, fps, gira, vel in s.mosse:
            F = [s.pelle(c) for c in pose]; forme += F; w(bytes([len(n)]) + n.encode()); w(struct.pack("<BffH", gira, fps, vel, len(pose)))
            for V in F: w(np.round(V * S * 10000).astype("<i2").tobytes()); w(np.round(normali(V, T) * S * 127).astype("i1").tobytes())
        open(os.path.join(A, "pecora.bytes"), "wb").write(f.getvalue())
        print(f"pecora: {len(s.V)} vertici, {len(T)} triangoli, {len(forme)} forme, {f.tell() // 1024} KB; " + ", ".join(f"{n} {len(p) / fps:.2f}s {v:.2f} m/s suolo {min(s.pelle(c)[:, 1].min() for c in p):.3f}" for n, p, fps, _, v in s.mosse))

    def mantelli(s):
        """Il vello del modello, meno scuro fra i fiocchi; e due colori nostri: la moscia leccese, col muso e le zampe neri, e una tutta scura."""
        L = 512; im = np.asarray(s.g.immagine(0).convert("RGB").resize((L, L), Image.LANCZOS), float); T = np.vstack(s.T); P, C = N.sfondo(s.V, s.UV, T, L); testa = s.c.p[s.c.di["testa"]]; luce = im @ [.3, .59, .11]; n = N.rumore(P, .05, 3)
        # dove finisce la lana: davanti agli occhi, e sotto il garretto
        faccia = liscio((P[..., 2] - testa[2] - .035 + .012 * n) / .02) * (P[..., 1] < testa[1] + .060) * np.maximum(liscio((P[..., 1] - testa[1] + .135 + .012 * n) / .025), liscio((P[..., 2] - testa[2] - .085) / .02)); orecchie = liscio((np.abs(P[..., 0]) - .088) / .008) * (P[..., 1] > testa[1] - .05) * (P[..., 2] > testa[2] - .06)
        nudo = np.maximum(np.maximum(faccia, orecchie), liscio((.235 + .012 * n - P[..., 1]) / .03)); lana = 1 - nudo; chiaro = im + lana[..., None] * (150 - luce)[..., None].clip(0, 90) * .42
        for nome, tinta, pelle in (("bianca", (1.06, 1.03, .96), None), ("leccese", (1.10, 1.07, 1.00), (62, 54, 51)), ("scura", (.50, .39, .33), (44, 37, 35))):
            o = chiaro * np.array(tinta)
            if pelle: o = o * (1 - nudo[..., None]) + np.array(pelle) * (.30 + .95 * luce / 150)[..., None] * nudo[..., None]
            N.png(N.allarga(o, C, 8), "pecora_" + nome, 512)


# ---------------------------------------------------------------- il pastore tedesco
class Statua:
    """Un modello senza ossa: punti, facce e coordinate, gia' girati (muso verso +z), in metri, coi piedi a terra."""
    def __init__(s, nome, scala):
        g = Gltf.__new__(Gltf); s.g = g; g.z = zipfile.ZipFile(os.path.join(N.DA, nome + ".zip")); g.g = json.loads(g.z.read("scene.gltf")); g.b = [g.z.read(b["uri"]) for b in g.g["buffers"]]; g.N = g.g["nodes"]; g.padre = [-1] * len(g.N); g.letti = {}
        for i, n in enumerate(g.N):
            for c in n.get("children", []): g.padre[c] = i
        g.ordine = []; da = [i for i in range(len(g.N)) if g.padre[i] < 0]
        while da: i = da.pop(); g.ordine.append(i); da += g.N[i].get("children", [])
        W = g.mondo(); V, T, U, o = [], [], [], 0
        for i, n in enumerate(g.N):
            for p in g.g["meshes"][n["mesh"]]["primitives"] if "mesh" in n else []:
                a = p["attributes"]; v = g.leggi(a["POSITION"]).astype(float) @ W[i][:3, :3].T + W[i][:3, 3]; V.append(v); U.append(g.leggi(a["TEXCOORD_0"]).astype(float)); T.append(g.leggi(p["indices"]).reshape(-1, 3).astype(int) + o); o += len(v)
        V = np.vstack(V); V = np.c_[V[:, 2], V[:, 1], -V[:, 0]]; V -= [(V[:, 0].max() + V[:, 0].min()) / 2, V[:, 1].min(), 0]; V *= scala; V[:, 2] += .70 - V[:, 2].max(); s.V, s.T, s.UV = V, np.vstack(T), np.vstack(U)


class Pastore(Animale):
    OSSA = [("corpo", None, (0, .48, .05)), ("bacino", "corpo", (0, .48, -.07)), ("petto", "corpo", (0, .48, .15)), ("collo", "petto", (0, .565, .345)), ("testa", "collo", (0, .705, .490)), ("bocca", "testa", (0, .660, .560)),
            ("coda1", "bacino", (0, .445, -.235)), ("coda2", "coda1", (0, .410, -.385)), ("coda3", "coda2", (0, .385, -.530))]
    ZAMPE = {"a": ("petto", (.075, .470, .365), (.078, .325, .285), (.070, .110, .322), (.068, 0, .375)), "d": ("bacino", (.062, .430, -.110), (.085, .285, -.110), (.074, .180, -.335), (.070, 0, -.305))}

    def __init__(s):
        m = Statua("pastore_tedesco", .262); s.g = m.g; s.mosse = []; nomi, padri, dove = [], [], []
        for n, p, d in s.OSSA: nomi.append(n); padri.append(-1 if p is None else nomi.index(p)); dove.append(d)
        for k, (su, *D) in s.ZAMPE.items():
            for q, v in (("s", 1), ("d", -1)):
                for x, d in zip(("coscia", "stinco", "piede"), D): nomi.append(f"{x}_{k}{q}"); padri.append(nomi.index(su) if x == "coscia" else len(nomi) - 2); dove.append((d[0] * v, d[1], d[2]))
        s.corpo = Corpo(nomi, padri); c = Corpo(nomi, padri); c.p = np.array(dove, float); c.R = np.stack([np.eye(3)] * len(nomi)); s.rif = s.c = c
        s.V, s.UV = m.V, m.UV; s.T = [m.T]; s.pezzi = [("pastore", 0, 0, len(m.V))]; W = s.pesi(m.V); s.B = np.argsort(-W, axis=1)[:, :4]; s.P = np.take_along_axis(W, s.B, 1); s.P[s.P < .01] = 0; s.P /= s.P.sum(1, keepdims=True)

    def pesi(s, V):
        """Quale osso porta ogni punto: sfumato attorno alle giunture."""
        l = lambda x: liscio(np.asarray(x)); x, y, z = np.abs(V[:, 0]), V[:, 1], V[:, 2]; W = np.zeros((len(V), len(s.c.nomi))); di = s.c.di
        b, p = l((-.01 - z) / .15), l((z - .07) / .15); co = l(((z - .345) * .72 + (y - .565) * .69 + .055) / .12); te = l(((z - .490) * .86 + (y - .700) * .50 + .060) / .085)
        W[:, di["corpo"]] = (1 - b) * (1 - p); W[:, di["bacino"]] = b; W[:, di["petto"]] = p * (1 - co); W[:, di["collo"]] = p * co * (1 - te); W[:, di["testa"]] = p * co * te
        # la mandibola e la lingua: sotto la linea della bocca
        g = (z > .552) * (y < .6585 - .36 * (z - .552)) * (y < .645 - .30 * (z - .60) + .4 * np.clip(.60 - z, 0, 1)) * l((z - .552) / .025); W *= (1 - g)[:, None]; W[:, di["bocca"]] += g
        t = l((-.185 - z) / .085) * (y > .335); t2, t3 = l((-.335 - z) / .10), l((-.48 - z) / .10)
        W *= (1 - t)[:, None]; W[:, di["coda1"]] += t * (1 - t2); W[:, di["coda2"]] += t * t2 * (1 - t3); W[:, di["coda3"]] += t * t2 * t3
        for k, (su, a, o, w, d) in s.ZAMPE.items():
            if k == "a": m = np.maximum(l((.345 - y) / .05) * (z > .245) * (z < .46) * (x > .028), .85 * l((.56 - y) / .20) * l((x - .035) / .05) * l((z - .235) / .06) * l((.47 - z) / .06))
            else: m = l((np.where(z < -.15, .50 - (-.15 - z) * 1.1, .50) - y) / .19) * l((.035 - z) / .10) * l((x - .012) / .035) * (1 - t); m = np.maximum(m, (y < .30) * (z < -.03) * 1.0)
            a, o, w, d = (np.array(q) for q in (a, o, w, d)); P = np.c_[x, y, z]
            def oltre(P, a, o, w, r):                       # da che parte sta della giuntura o
                n = (w - o) / np.linalg.norm(w - o) + (o - a) / np.linalg.norm(o - a); n /= np.linalg.norm(n); return l(((P - o) @ n + r) / (2 * r))
            u1, u2 = oltre(P, a, o, w, .045), oltre(P, o, w, d, .030)
            for q, v in (("s", 1), ("d", -1)):
                h = m * (V[:, 0] * v > 0); W *= (1 - h)[:, None]; W[:, di[f"coscia_{k}{q}"]] += h * (1 - u1); W[:, di[f"stinco_{k}{q}"]] += h * u1 * (1 - u2); W[:, di[f"piede_{k}{q}"]] += h * u1 * u2
        return W / W.sum(1, keepdims=True)

    def zampa(s, c, k, q, dz=0.0, dy=0.0, alfa=0.0, largo=1.0):
        """Le dita in quel punto, e il pezzo dal polso (o dal garretto) in giu' girato di alfa."""
        v = 1 if q == "s" else -1; d, w = (np.array(s.ZAMPE[k][i]) * [v * largo, 1, 1] for i in (4, 3)); R = rot(X, alfa)
        c.gamba(f"coscia_{k}{q}", f"stinco_{k}{q}", f"piede_{k}{q}", d + [0, dy, dz] + R @ (w - d), INDIETRO if k == "a" else AVANTI); c.dritto(f"piede_{k}{q}", R)

    def coda(s, c, lato=0.0, su=0.0):
        """Pende a sciabola: giu', e la punta che torna un po' in su."""
        for x, g, h, l in (("coda1", -46, 1, 1), ("coda2", -20, .5, .7), ("coda3", 16, .4, .5)): c.gira(x, rot(Y, lato * l) @ rot(X, g + su * h))

    def capo(s, c, collo, testa, lato=0.0, bocca=0.0): c.gira("collo", rot(Y, lato * .5) @ rot(X, collo)); c.gira("testa", rot(Y, lato * .5) @ rot(X, testa)); c.gira("bocca", rot(X, bocca))

    def ferma(s, respiro=0.0, lato=0.0, bocca=0.0, coda=0.0):
        c = s.c.copia(); c.sposta("corpo", np.array([0, -.006 + .002 * respiro, 0])); s.capo(c, 1 + respiro, 1, lato, bocca); s.coda(c, coda)
        for k, q, d in (("a", "s", .02), ("a", "d", -.02), ("d", "s", -.03), ("d", "d", .05)): s.zampa(c, k, q, d)
        return c

    def andatura(s, nome, n, per, sta, passo, fasi, alza, collo, testa, molla, piega):
        P = []
        for i in range(n):
            f = i / n; c = s.c.copia(); c.sposta("corpo", np.array([0, molla * math.cos(math.tau * 2 * f) - .016, 0])); c.gira("bacino", rot(Y, 3 * onda(f))); c.gira("petto", rot(Y, -2 * onda(f))); s.capo(c, collo + 2 * onda(2 * f + .1), testa, 0, 2 * onda(2 * f)); s.coda(c, 6 * onda(f), 12)
            for k, q, x in fasi:
                u = (f + x) % 1; dz, dy, g = volo(u, sta, passo, alza); stacca = 20 * max(0, u / sta - .7) / .3 if u < sta else 0; s.zampa(c, k, q, dz, dy + (.012 * stacca / 20), stacca + piega * g, .88)
            P.append(c)
        s.mosse.append((nome, P, n / per, True, 2 * passo / (sta * per)))

    def muovi(s):
        n = 24; s.mossa("fermo", [s.ferma(onda(4 * i / n), 10 * onda(i / n), 3 * onda(8 * i / n), 7 * onda(2 * i / n)) for i in range(n)], n / 3.2)
        s.andatura("passo", 16, .74, .62, .175, (("d", "s", 0), ("a", "s", .25), ("d", "d", .5), ("a", "d", .75)), .06, 13, -8, .005, 50)
        s.andatura("trotto", 14, .46, .46, .215, (("d", "s", 0), ("a", "d", .02), ("d", "d", .5), ("a", "s", .52)), .09, 15, -10, .012, 62)
        P = []
        for i in range(n):                                  # seduto: il sedere a terra, le zampe davanti dritte
            t = i / n; c = s.c.copia(); r = .8 * onda(4 * t); anca = s.c.p[s.c.di["coscia_ds"]] * [0, 1, 1]; c.gira("corpo", rot(X, -40 + r * .5), anca); c.sposta("corpo", np.array([0, .178 - anca[1], .115])); c.gira("bacino", rot(X, -8)); c.gira("petto", rot(X, 6)); s.capo(c, 18 + r, 17, 14 * onda(t), 3 * onda(8 * t))
            for q in "sd": s.zampa(c, "a", q, -.005, 0, 2); s.zampa(c, "d", q, .340, .012, -74, 1.5)
            for x, g in (("coda1", 2), ("coda2", 3), ("coda3", 5)): c.dritto(x, rot(Y, 9 * onda(2 * t)) @ rot(X, g))
            P.append(c)
        s.mossa("seduto", P, n / 3.2)
        P = []; n = 18
        for i in range(n):
            t = i / n; c = s.c.copia(); c.sposta("corpo", np.array([0, -.035, 0])); c.gira("corpo", rot(X, 11)); s.capo(c, 88 + 3 * onda(2 * t), -22 + 4 * onda(3 * t), 12 * onda(t)); s.coda(c, 12 * onda(3 * t), 12)
            for k, q, d in (("a", "s", .05), ("a", "d", -.03), ("d", "s", -.05), ("d", "d", .05)): s.zampa(c, k, q, d)
            P.append(c)
        s.mossa("annusa", P, n / 2.4)
        D1, D2 = ([(f"coscia_{k}{q}", f"stinco_{k}{q}", f"piede_{k}{q}", v) for q in "sd"] for k, v in (("a", -1), ("d", 1))); b = s.ferma()
        for x, g in (("coda1", 38), ("coda2", 14)): b.gira(x, rot(X, g))
        s.mossa("corsa", corsa(s, b, 14, 1, D1, D2, ("bacino", "petto"), ("collo", "testa"), ("coda1", "coda2", "coda3"), .24, .13, .055, 10, .60, 7), 14 / .40, piedi=[x[2] for x in D1 + D2])

    def mantello(s):
        im = np.asarray(s.g.immagine(0).convert("RGB"), float); N.png(im * 1.22 + 3, "pastore_tedesco")


def main():
    os.makedirs(A, exist_ok=True); p = Pecora(); p.muovi(); p.esce(); p.mantelli(); c = Pastore(); c.muovi(); c.mantello(); c.scrivi("pastore_tedesco", ("collo", np.array([0, .665, .41]))); print("  suolo", ", ".join(f"{n} {min(c.pelle(q)[:, 1].min() for q in P):.3f}" for n, P, *_ in c.mosse)); return p, c


if __name__ == "__main__":
    main()
