"""
Uccio che parte, corre, curva, frena, salta e sale le scale, senza Unity: i conti sono quelli veri del gioco (Core/Movenze.Conti.cs, compilato qui),
le clip quelle di Personaggi/Clip mescolate come in "A piedi". Il controller di Unity è imitato: una palla da 30 cm che rotola sui gradini.

    bash Tools/librerie_unity.sh                         # una volta per sessione
    python3 Tools/prova_movenze.py [uscita.npz] [scena]  # scene: corsa, scale, fermo, salto, passante, urto, colpi, zoppo (senza nome: tutte, solo i numeri)

Stampa quanto i piedi entrano nel suolo o restano per aria e quanto scatta il bacino, prima e dopo. Nel file: vertici di Uccio (x a destra, y su,
z avanti), con e senza le movenze. uccio_jeans.fbx è in Git LFS.
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import compila_csharp as cc
import fbx_corpo as F

CORE = os.path.join(os.path.dirname(QUI), "Assets", "Salento", "Scripts", "Core")
OSSA = re.findall(r'"(DEF-[^"]+)"', open(os.path.join(CORE, "Movenze.Conti.cs"), encoding="utf-8").read())[:13]
FPS, RAGGIO = int(os.environ.get("FPS", 60)), 0.3       # FPS=20 per provare come va su un telefono lento
CAMMINA, CORRE = 1.6 * 1.6, 5.5
Z = np.diag([1.0, 1, -1])


def prepara(conti="Movenze.Conti.cs", prova="prova_movenze.cs"):
    tmp = tempfile.mkdtemp(prefix="salento_movenze_")
    os.environ.setdefault("DOTNET_ROLL_FORWARD", "Major")
    dati = os.path.join(cc.CASA, "Editor", "Data")
    csc = cc.trova_csc(argparse.Namespace(csc=None, dotnet=None), dati)
    sdk = sorted(glob.glob(os.path.join(os.path.dirname(shutil.which(csc[0]) or csc[0]), "shared", "Microsoft.NETCore.App", "*")))[-1]
    nucleo = os.path.join(dati, "Managed", "UnityEngine", "UnityEngine.CoreModule.dll")
    lib = [p for p in glob.glob(os.path.join(sdk, "*.dll")) if re.match(r"(System\.|mscorlib|netstandard|Microsoft\.CSharp)", os.path.basename(p)) and "Native" not in p]
    exe = os.path.join(tmp, "prova.dll")
    if cc.compila("banco", csc, [os.path.join(CORE, c) for c in conti.split("+")] + [os.path.join(QUI, prova)], lib + [nucleo], ["PROVA"], exe, ["-target:exe", "-optimize+"])[0]:
        sys.exit(1)
    shutil.copy(nucleo, tmp)
    v = os.path.basename(sdk)
    with open(os.path.join(tmp, "prova.runtimeconfig.json"), "w") as f:
        json.dump({"runtimeOptions": {"tfm": "net" + ".".join(v.split(".")[:2]), "framework": {"name": "Microsoft.NETCore.App", "version": v}}}, f)
    return csc[0], exe


class Banco:
    def __init__(self, cosa):
        self.p = subprocess.Popen(list(cosa), stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def __call__(self, che, *n):
        self.p.stdin.write(che + " " + " ".join("%.6f" % float(x) for x in np.hstack([np.ravel(k) for k in n])) + "\n")
        self.p.stdin.flush()
        r = self.p.stdout.readline().split()
        return None if r == ["ok"] else np.array(r, float)


# ---------------------------------------------------------------- il mondo: una funzione quota(x, z)
def piano(x, z):
    return 0.0


def scala(x, z):
    """Otto gradini da 17 cm in su, un pianerottolo, e giù dall'altra parte; prima, un marciapiede da 12."""
    def g(d, n):
        return 0.17 * min(max(int(np.floor(d / 0.30)) + 1, 0), n)
    if z < 1.2:
        return 0.0
    if z < 2.6:
        return 0.12
    return 0.12 + (g(z - 2.6, 8) if z < 6.4 else 0.17 * 8 - g(z - 6.4, 8))


# tempo, verso (gradi), velocità, salta, testa di lato
SCENE = {
    "corsa": (piano, [(0, 0, 0, 0, 0), (0.6, 0, CORRE, 0, 0), (1.9, 90, CORRE, 0, 0), (2.9, 180, CORRE, 0, 0), (3.9, 180, 0, 0, 0), (4.9, 0, CAMMINA, 0, 0), (6.1, 0, 0, 0, 0), (6.9, 0, 0, 0, 0)]),
    "scale": (scala, [(0, 0, 0, 0, 0), (0.4, 0, CAMMINA, 0, 0), (5.0, 0, 0, 0, 0), (5.6, 0, 0, 0, 0)]),
    "fermo": (scala, [(0, 0, CAMMINA, 0, 0), (1.55, 0, 0, 0, 0), (2.4, 0, 0, 0, 60), (3.6, 0, 0, 0, -50), (4.8, 0, 0, 0, 0), (5.4, 0, 0, 0, 0)]),
    "salto": (piano, [(0, 0, 0, 0, 0), (0.3, 0, CORRE, 0, 0), (1.0, 0, CORRE, 1, 0), (1.1, 0, CORRE, 0, 0), (2.6, 0, 0, 0, 0), (3.4, 0, 0, 0, 0)]),
    # i passanti: il loro slancio, il loro modo di camminare
    "passante": (scala, [(0, 0, 0, 0, 0), (0.4, 0, 1.12, 0, 0), (5.6, 0, 1.12, 0, 40), (6.6, 0, 0, 0, 40), (7.6, 180, 1.12, 0, 0), (9.2, 180, 0, 0, 0), (10.0, 180, 0, 0, 0)]),
    "urto": (piano, [(0, 0, 0, 0, 0), (1.2, 0, 0, 0, -55), (3.2, 0, 0, 0, -55), (3.3, 0, 1.12, 0, 0), (5.0, 0, 0, 0, 0)]),
    "colpi": (piano, [(0, 0, 0, 0, 0), (6.0, 0, 0, 0, 0)]),
    "zoppo": (piano, [(0, 0, 0, 0, 0), (0.3, 0, CAMMINA, 0, 0), (2.8, 0, CORRE, 0, 0), (4.8, 0, 0, 0, 0), (5.6, 0, 0, 0, 0)]),
}
TASCHE = {0: "Andatura_tasche_Fermo_Loop", 1: "Andatura_tasche_Passo_Loop"}
# chi è, che slancio ha (0 Uccio, 1 passante), quanto zoppica, che botte prende: istante, verso in gradi, forza, torsione, spinta m/s
TIPO = {
    "passante": dict(chi="folla_uomo_03", slancio=1, clip=TASCHE, soglia=1.12),
    "urto": dict(chi="folla_uomo_03", slancio=1, clip=TASCHE, soglia=1.12, botte=[(0.9, 70, 17, -24, 1.9)]),
    "colpi": dict(botte=[(0.5, 180, 22, 18, 0.5), (1.9, 90, 22, -14, 0.5), (3.3, 0, 24, 0, 0.7), (4.7, 225, 30, 30, 1.0)]),
    "zoppo": dict(zoppica=1.0),
}


class Uccio:
    SOGLIE = [(0.0, "Gesto_Fermo_Loop"), (1.6, "Walk_Loop"), (3.2, "Jog_Fwd_Loop"), (5.5, "Sprint_Loop")]

    def __init__(self, chi="uccio_jeans", clip={}, soglia=1.6):
        self.SOGLIE = [(soglia if i == 1 else s, clip.get(i, n)) for i, (s, n) in enumerate(self.SOGLIE)]
        self.c = F.Corpo(os.path.join(F.PERSONAGGI, chi + ".fbx"))
        self.clip = [(s, F.Clip(n)) for s, n in self.SOGLIE]
        self.aria = F.Clip("Jump_Loop") if os.path.exists(os.path.join(F.PERSONAGGI, "Clip", "Jump_Loop.anim")) else None
        self.fase, self.durata = 0.0, 1.0

    def posa(self, vel, dt, aria):
        """La mescola di "A piedi": durate e fasi insieme, come fa Unity."""
        k = max(i for i, (s, _) in enumerate(self.clip) if vel >= s)
        j = min(k + 1, len(self.clip) - 1)
        u = 0 if j == k else (vel - self.clip[k][0]) / (self.clip[j][0] - self.clip[k][0])
        a, b = self.clip[k][1], self.clip[j][1]
        self.durata = a.fine * (1 - u) + b.fine * u
        self.fase = (self.fase + dt / (a.fine * (1 - u) + b.fine * u)) % 1
        out = self.mescola(a.a(self.fase * a.fine), b.a(self.fase * b.fine), u)
        if aria > 0 and self.aria:
            out = self.mescola(out, self.aria.a((self.fase * self.aria.fine)), aria)
        return out

    @staticmethod
    def mescola(a, b, u):
        R, P = dict(a[0]), dict(a[1])
        for o, q in b[0].items():
            p = R.get(o, q)
            r = p * (1 - u) + (q if p @ q > 0 else -q) * u
            R[o] = r / np.linalg.norm(r)
        for o, q in b[1].items():
            P[o] = P.get(o, q) * (1 - u) + q * u
        return R, P

    def mondo(self, rot, pos, io, giro):
        """Posizione e rotazione (Unity) di ogni osso."""
        M = self.c.pose(rot, pos)
        s, c = np.sin(giro), np.cos(giro)
        Y = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
        return {o: (Y @ (m[:3, 3] * [1, 1, -1]) + io, Y @ Z @ m[:3, :3] @ Z) for o, m in M.items()}

    def pelle(self, W):
        h = np.c_[self.c.v, np.ones(len(self.c.v))]
        out, tot = np.zeros((len(h), 3)), np.zeros(len(h))
        for o, (i, w, tr) in self.c.w.items():
            p, R = W[o]
            M = np.eye(4); M[:3, :3] = Z @ R @ Z; M[:3, 3] = p * [1, 1, -1]
            out[i] += w[:, None] * (h[i] @ (M @ tr).T)[:, :3]
            tot[i] += w
        return out / tot[:, None] * [1, 1, -1]


def quat(R):
    q = F.a_quat(R)
    return q / np.linalg.norm(q)


def gira(nome, cosa, uccio, movenze, vertici):
    suolo, guida = SCENE[nome]
    tipo = TIPO.get(nome, {})
    passante, botte = tipo.get("slancio", 0), list(tipo.get("botte", []))
    b = Banco(cosa)
    dt, T = 1 / FPS, guida[-1][0]
    io, giro, vel, prima = np.array([0.0, 0, 0]), 0.0, np.zeros(3), np.zeros(3)
    vy, sp, aria, cade, inaria, salta = -1.0, 0.0, 0.0, 0.0, 0.0, False
    uccio.fase = 0.0
    corto, sposta = 1.0, (0, 0)
    if movenze:
        b("S", -2.0, [suolo(0, -2.0 + k * 0.01 + 0.005) for k in range(1500)])
    V, D = [], {"bacino": [], "dentro": [], "fuori": [], "vel": [], "testa": [], "ferma": []}
    lati = np.linspace(-RAGGIO, RAGGIO, 13)
    for n in range(int(T * FPS)):
        t = n * dt
        _, verso, v, salto, testa = [g for g in guida if g[0] <= t][-1]
        verso = np.radians(verso)
        vuole = np.array([np.sin(verso), 0, np.cos(verso)]) * v
        terra = inaria == 0
        if passante and movenze and v:                        # prima si volta, poi va (MovenzeConti.MentreSiGira)
            e = np.degrees(abs((verso - giro + np.pi) % (2 * np.pi) - np.pi))
            vuole = vuole * np.clip((115 - e) / 65, 0, 1)
        if movenze:
            botta = botte.pop(0) if botte and t >= botte[0][0] else None
            d = [0, 0, 0] if not botta else np.array([np.sin(np.radians(botta[1])), 0, np.cos(np.radians(botta[1]))])
            b("B", tipo.get("zoppica", 0), d, *(botta[2:4] if botta else (0, 0)), np.array(d) * (botta[4] if botta else 0))
        va = np.linalg.norm(vel)
        if movenze:
            d = vel / va if va > 0.2 else np.zeros(3)
            corto, *sposta = b("K", dt, suolo(io[0] - d[0] * 0.3, io[2] - d[2] * 0.3), suolo(io[0] + d[0] * 0.6, io[2] + d[2] * 0.6), va / corto, va / corto * uccio.durata / 2)
            vuole = vuole * corto
        vel = b("V", dt, vuole, terra, passante) if movenze else vuole
        spinta, prima = (vel - prima) / dt, vel
        if terra:
            vy = 5.2 if salto and not salta else -1.0
            salta = bool(salto)
        else:
            vy -= 9.81 * dt
        cade_ora = vy
        io = io + vel * dt
        # la palla in fondo al corpo si appoggia sullo spigolo più alto
        d = vel / max(np.linalg.norm(vel), 1e-6) if v else np.array([np.sin(giro), 0, np.cos(giro)])
        base = max(suolo(io[0] + d[0] * x, io[2] + d[2] * x) - (RAGGIO - np.sqrt(RAGGIO ** 2 - x * x)) for x in lati)
        y = io[1] + vy * dt
        if y <= base + 1e-4:
            io[1], inaria = base, 0.0
        else:
            io[1], inaria = y, inaria + dt
        if v:
            e = (verso - giro + np.pi) % (2 * np.pi) - np.pi
            g = np.radians(210 if passante and movenze else 540) * dt
            giro += np.clip(e, -g, g)
        # Animator.SetFloat con smorzamento
        voluta = np.linalg.norm(vel)
        sp += (voluta / corto - sp) * (1 - np.exp(-dt / (0.05 if movenze else 0.1) * 2))
        sta_in_aria = vy > 0.5 or inaria > 0.25
        aria = np.clip(aria + (dt / 0.12 if sta_in_aria else -dt / 0.15), 0, 1)
        rot, pos = uccio.posa(max(sp, 0), dt, aria)
        W = uccio.mondo(rot, pos, io, giro)
        if movenze:
            def sotto(o):
                def q(k):
                    s = suolo(k[0], k[2])
                    return s if abs(s - io[1]) < 0.45 else io[1]
                a, c = W[OSSA[o + 2]][0], W[OSSA[o + 3]][0]
                f = np.array([np.sin(giro), 0, np.cos(giro)])
                f = f * ((a - io) @ f) * (1 - corto) - f * sposta[0 if o == 5 else 1]      # MovenzeConti.Accorcia
                a, c = a - f, c - f
                v = (c - a) * [1, 0, 1]
                return max(q(a), q(c)), q(c + v / np.linalg.norm(v) * 0.085 + vel * 0.05)
            fr = max(0.0, -(spinta @ vel) / np.linalg.norm(vel)) if np.linalg.norm(vel) > 0.1 else 0
            a_terra = inaria == 0 or (inaria < 0.14 and vy < 0.5)
            b("A", dt, io[1], spinta, fr, cade, a_terra, *np.array([sotto(5), sotto(9)]).T.ravel(), testa, 0)
            avanti = np.array([np.sin(giro), 0, np.cos(giro)])
            r = b("P", io, avanti, [0, 1, 0], [0, 1, 0], 1, 1, *[np.hstack([W[o][0], quat(W[o][1])]) for o in OSSA]).reshape(13, 7)
            nuove = {o: (k[:3], F.da_quat(k[3:])[:3, :3]) for o, k in zip(OSSA, r)}
            N = {}
            for o in uccio.c.ordine:
                su = uccio.c.ossa[o][0]
                if o in nuove:
                    N[o] = nuove[o]
                elif su is None or su not in N:
                    N[o] = W[o]
                else:
                    p0, R0 = W[su]
                    N[o] = (N[su][0] + N[su][1] @ R0.T @ (W[o][0] - p0), N[su][1] @ R0.T @ W[o][1])
            W = N
        cade = cade_ora
        D["bacino"].append(W["DEF-hips"][0].copy()); D["vel"].append(voluta)
        D["testa"].append(W["DEF-head"][0].copy())
        if vertici or n % 3 == 0:
            p = uccio.pelle(W)
            if inaria == 0:
                for s in "RL":
                    i, w, _ = uccio.c.w["DEF-toe." + s]; j, w2, _ = uccio.c.w["DEF-foot." + s]
                    q = p[np.r_[i[w > 0.5], j[w2 > 0.5]]]
                    alto = np.array([a[1] - suolo(a[0], a[2]) for a in q])
                    D["dentro"].append(max(0, -np.sort(alto)[len(alto) // 50]))
                    if voluta < 0.05 and sp < 0.05:
                        D["fuori"].append(alto.min())
            if vertici and n % 2 == 0:
                V.append(p.astype(np.float32))
    b.p.stdin.close()
    B = np.array(D["bacino"])
    scatto = np.abs(np.diff(B[:, 1], 2)).max() * 100
    cm = lambda l: "-" if not len(l) else "%4.1f di solito, %4.1f al peggio" % (100 * np.median(l), 100 * np.max(l))
    print(f"{nome:6s} {'DOPO ' if movenze else 'prima'} | piedi dentro il suolo cm (95%): {100 * np.percentile(D['dentro'], 95):4.1f}, al peggio {100 * np.max(D['dentro']):4.1f}"
          f" | da fermo, piede staccato cm: {cm(D['fuori'])} | scatto del bacino cm: {scatto:4.1f}")
    return np.array(V), B


def main():
    uscita = sys.argv[1] if len(sys.argv) > 1 else None
    scene = [sys.argv[2]] if len(sys.argv) > 2 else list(SCENE)
    cosa, tutto = prepara(), {}
    for s in scene:
        u = Uccio(**{k: v for k, v in TIPO.get(s, {}).items() if k in ("chi", "clip", "soglia")})
        for m in (False, True):
            tutto[("dopo" if m else "prima")] = gira(s, cosa, u, m, bool(uscita))[0]
    if uscita:
        np.savez(uscita, fps=FPS // 2, **tutto)


if __name__ == "__main__":
    main()
