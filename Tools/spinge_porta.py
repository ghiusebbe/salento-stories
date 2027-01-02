"""
Uccio che spinge una porta con la mano, senza Unity: gli stessi conti di World/StanzeVere.cs (PortaVera), Core/SpingePorta.cs e Core/Presa.cs
(Appoggia) sopra le clip vere della camminata. Le misure della porta e le costanti si leggono dal codice.

    python3 Tools/spinge_porta.py <uscita.npz> <galatina_bar|galatina_casa_nonna|sala_slot|tabacchi|casa|masseria_li_ragni:anta_cantina...> [metri al secondo] [esce]

Stampa quanto il palmo resta staccato dall'anta mentre spinge, quanto le entra dentro e se il corpo la tocca. Nel file: vertici di Uccio
(x di lato, y su, z verso dentro), gradi delle ante, istanti. uccio.fbx e' in Git LFS.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F
import prende_lancia as L
import sale_scende as S
from prende_lancia import attorno, da_a

SCRIPTS = os.path.join(F.PERSONAGGI, "..", "..", "..", "Scripts")
CS = open(os.path.join(SCRIPTS, "World", "StanzeVere.cs"), encoding="utf-8").read()
n = lambda v: v / np.linalg.norm(v)
piano = lambda v, a: v - a * (v @ a)
fra = lambda a, b, x: float(np.clip((x - a) / (b - a), 0, 1))
num = lambda k: float(re.search(r"\b" + k + r" = (-?[\d.]+)f", CS).group(1))
BRACCIO, VEDE, LANCIA, ALTA, APRE, SPALLA, PETTO = (num(k) for k in ("Braccio", "Vede", "Lancia", "AltaMano", "DuraApre", "Spalla", "Petto"))


def forma(nome):
    """La riga della porta nelle tabelle di StanzeVere, coi valori di partenza di Forma. Un luogo con più porte: nome:anta."""
    nome, _, anta = nome.partition(":")
    t = next(m.group(0) for m in re.finditer(r'nome = "' + nome + r'".*', CS) if not anta or f'anta = "{anta}"' in m.group(0))
    dopo = CS[CS.index(t) + len(t):]
    t += dopo[:dopo.index("new Forma")] if "new Forma" in dopo[:600] else dopo[:dopo.index("};")]
    c = CS[CS.index("class Forma"):]
    def v(k):
        m = re.search(r"\b" + k + r" = (-?[\d.]+)", t) or re.search(r"public [^;]*\b" + k + r" = (-?[\d.]+)", c)
        return float(m.group(1)) if m else 0.0
    return {k: v(k) for k in ("porta0", "porta1", "ante", "filo", "soglia", "gradi", "fuori", "mano", "spessa")}


class Mano(L.Braccio):
    def appoggia(self, W, P, punto, palmo, su, avanti, gomito=None):
        """Presa.Appoggia."""
        self.W, self.P = W, P
        self.posizioni()
        lato = 1.0 if self.s == "R" else -1.0
        palmo = n(palmo)
        dita = n(piano(su, palmo))
        pollice, s = -lato * np.cross(dita, palmo), self.p(0).copy()
        l1, l2, lunga = (np.linalg.norm(self.p(a) - self.p(b)) for a, b in ((1, 0), (2, 1), (6, 2)))
        v = punto - dita * lunga * 0.6 - palmo * (L.CARNE + 0.020) - s
        manca = max(0, np.linalg.norm(v) - (l1 + l2) * 0.985)
        d = min(np.linalg.norm(v), (l1 + l2) * 0.985)
        v = n(v)
        x = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
        fuori = n(piano(np.array([lato * 0.55 * avanti, -1, -0.25 * avanti]) if gomito is None else gomito, v))
        piega, polso = s + v * x + fuori * np.sqrt(max(l1 * l1 - x * x, 0)), s + v * d
        self.gira(0, da_a(self.p(1) - s, piega - s))
        self.gira(1, da_a(self.p(2) - self.p(1), polso - self.p(1)))
        q = self.gira_mano(lato, dita, palmo)
        asse, nocche = n(polso - piega), self.p(3) - self.p(12)
        a, b = piano(nocche, asse), piano(q @ nocche, asse)
        self.gira(1, attorno(asse, np.arctan2(np.cross(a, b) @ asse, a @ b) * 0.5))
        self.gira(2, self.gira_mano(lato, dita, palmo))
        self.storto = np.degrees(np.arccos(np.clip(dita @ asse, -1, 1)))
        for f in (3, 6, 9, 12):
            tesa = n(dita + pollice * (0.10 - 0.02 * (f - 3)))
            for k in range(3):
                self.gira(f + k, da_a(self.p(f + k + 1) - self.p(f + k) if k < 2 else tesa, tesa))
        for k in range(2):
            self.punta(15 + k, dita * (0.45 + 0.25 * k) + pollice * 0.8)
        return manca


def main():
    uscita, nome = sys.argv[1:3]
    vel = float(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3] != "esce" else 1.6
    verso = -1.0 if "esce" in sys.argv else 1.0
    f = forma(nome)
    due, filo = f["ante"] == 2, f["filo"] - 0.04
    giro = f["gradi"] if verso > 0 else f["fuori"]
    passo, corsa = F.Clip("Walk_Loop"), F.Clip("Jog_Fwd_Loop")
    c = S.Corpo().sk
    mani = {0: Mano(c, "R"), 1: Mano(c, "L")}
    cx, FPS = (f["porta0"] + f["porta1"]) / 2, 30
    x = cx
    cardine, lato = [f["porta0"], f["porta1"]], [1.0, -1.0]
    avanti, aperta, fase, peso = -2.4, 0.0, 0.0, [0.0, 0.0]
    spinge, chi, r = False, {}, [0, 0]
    V, G, D = [], [], {"staccato": [], "dentro": [], "corpo": [], "polso": [], "manca": []}
    while avanti < 2.2 and len(V) < 200:
        dt = 1 / FPS
        v = min(vel, 2.8) if spinge and avanti > -0.7 and aperta * giro < LANCIA else vel
        avanti += v * dt
        era, spinge = spinge, -VEDE < avanti < max(0.35, f["mano"] * 0.82 - BRACCIO)
        if spinge and not era:
            for i in range(int(f["ante"])):
                chi[i] = 1 if ((lato[i] * verso > 0) == due) else 0
                px = x + (0.17 if chi[i] == 0 else -0.17) * verso
                r[i] = float(np.clip(px - cardine[0] if i == 0 else cardine[1] - px, min(f["mano"] * 0.6, 0.45), f["mano"]))
        if spinge:
            g = max(np.degrees(np.arcsin(np.clip((avanti + BRACCIO) / r[i], 0, 1))) for i in chi)
            if avanti > -PETTO:
                g = max([g] + [min(np.degrees(np.arctan2(avanti + PETTO, max(abs(x - cardine[i]) - SPALLA, 0.1))), giro) for i in chi])
            if g > LANCIA or aperta * giro > LANCIA:
                g = max(g, aperta * giro + 230 * dt)
            if g > aperta * giro:
                aperta = min(aperta + 800 / giro * dt, min(1, g / giro))
        elif avanti > 0:
            aperta = min(1, aperta + dt / APRE)
        g = aperta * giro
        # la camminata: da 1,6 a 3,2 m/s il gioco la mescola con la corsetta
        k = fra(1.6, 3.2, v)
        fase = (fase + dt / (passo.fine * (1 - k) + corsa.fine * k) * (v / 1.6 if k == 0 else 1)) % 1
        ra, pa = passo.a(fase * passo.fine)
        rb, pb = corsa.a(fase * corsa.fine)
        rot = {o: q if o not in rb else n(q * (1 - k) + (rb[o] if q @ rb[o] > 0 else -rb[o]) * k) for o, q in ra.items()}
        pos = {o: q * (1 - k) + pb.get(o, q) * k for o, q in pa.items()}
        M = c.c.pose(rot, pos)
        Z = np.diag([1.0, 1, -1])
        gira = np.diag([verso, 1.0, verso])
        io = np.array([x, 0, filo + avanti * verso])
        W = {o: gira @ Z @ m[:3, :3] @ Z for o, m in M.items()}
        P = {o: gira @ (m[:3, 3] * [1, 1, -1]) + io for o, m in M.items()}
        voglio = fra(-VEDE, -BRACCIO - 0.12, avanti) * (1 - fra(LANCIA - 12, LANCIA + 6, g)) if spinge else 0
        facce = []
        for i in chi:
            s_, c_ = np.sin(np.radians(g)), np.cos(np.radians(g))
            lungo, spinta = np.array([lato[i] * c_, 0, verso * s_]), np.array([-lato[i] * s_, 0, verso * c_])
            p = np.array([cardine[i], ALTA, filo]) + lungo * r[i] - spinta * f["spessa"]
            facce.append((np.array([cardine[i], 0, filo]), lungo, spinta))
            p[2] -= verso * max(0, -avanti - BRACCIO)
            h = chi[i]
            peso[h] = min(voglio, peso[h] + 7 * dt) if voglio > peso[h] else max(voglio, peso[h] - 4 * dt)
            if peso[h] <= 0:
                continue
            m = mani[h]
            prima = {o: W[c.su[o]].T @ W[o] for o in m.o}
            if voglio > 0:
                m.ultimo = (gira @ (p - io), gira @ spinta)
            q, sp = gira @ m.ultimo[0] + io, gira @ m.ultimo[1]
            dentro = gira @ np.array([-1.0 if h == 0 else 1.0, 0, 0])
            manca = m.appoggia(W, P, q, sp, np.array([0, 1.0, 0]) + dentro * 0.25, verso)
            k2 = peso[h] ** 2 * (3 - 2 * peso[h])
            for o in m.o:
                a, b = F.a_quat(prima[o]), F.a_quat(W[c.su[o]].T @ W[o])
                rot_o = n(a * (1 - k2) + (b if a @ b > 0 else -b) * k2)
                rot[o] = rot_o
            if g > 1 and voglio >= 0.99:
                D["manca"].append(manca); D["polso"].append(m.storto)
        v_ = c.c.posa(rot, pos)
        v_ = v_ @ gira + io
        for i in chi:
            if g < 1:
                continue
            a0, lu, sp = facce[i]
            q = v_ - a0
            lungo_, prof = q @ lu, q @ sp + f["spessa"]                    # > 0: oltre la faccia dell'anta che si spinge
            sopra = (lungo_ > 0.02) & (lungo_ < abs(f["porta1"] - f["porta0"]) / f["ante"])
            mano = np.zeros(len(v_), bool)
            for o, (ii, w, _) in c.c.w.items():
                if o.endswith("RL"[chi[i]]) and any(t in o for t in ("hand", "f_", "thumb", "palm")):
                    mano[ii[w > 0.5]] = True
            if voglio >= 0.99:
                D["staccato"].append(-prof[mano].max()); D["dentro"].append(prof[mano].max())
            resto = ~mano & sopra & (np.abs(prof) < 0.25)
            if resto.any() and g < LANCIA:
                D["corpo"].append((prof[resto].max(), round(avanti, 2), round(g)))
        V.append(v_.astype(np.float32)); G.append(g)
    cm = lambda l: "-" if not l else "%.1f..%.1f" % (100 * min(l), 100 * max(l))
    print(nome, "esce" if verso < 0 else "entra", vel, "m/s | mano", {k: ("destra", "sinistra")[h] for k, h in chi.items()}, "a", [round(q, 2) for q in r], "m dal cardine")
    print("  fotogrammi a contatto", len(D["manca"]), "| punta della pelle oltre la faccia dell'anta, cm:", cm(D["dentro"]), "| non ci arriva, cm:", cm(D["manca"]), "| polso, gradi:", "-" if not D["polso"] else "%.0f..%.0f" % (min(D["polso"]), max(D["polso"])))
    print("  corpo nell'anta (m, avanti, gradi):", max(D["corpo"], default="mai"))
    np.savez(uscita, v=np.array(V), g=np.array(G) * verso, verso=verso, fps=FPS)


if __name__ == "__main__":
    main()
