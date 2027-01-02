"""
Chi viene colpito alle spalle cade in avanti: la schiena si inarca, le ginocchia cedono, si butta sulle mani e resta a faccia in giu'.
Le cadute della libreria (Death01, Hit_Knockback) vanno tutte e due all'indietro. Stesso corpo e stessi conti di Tools/sale_scende.py.

    python3 Tools/cade_avanti.py                   scrive Personaggi/Clip/Cade_Avanti.anim e lo stato "MortoAvanti" in Personaggio.controller
    python3 Tools/cade_avanti.py --prova <f.npz>   niente clip: i vertici di Uccio fotogramma per fotogramma, e quanto entra nel pavimento

Lo stato lo fa uguale Editor/PersonaAnimator.cs; quando usarlo lo decide Ped.Damage (Morte = 2).
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import andature_100style as A
import fbx_corpo as F
import gesti_rocketbox as G
import sale_scende as S

FPS, FINE, CLIP, STATO = 30, 1.6, "Cade_Avanti", "MortoAvanti"


def mossa(c):
    alto, zb = c.anca_fermo[1], c.anca_fermo[2]
    cav, zp, x = c.P["DEF-foot.L"][1], c.P["DEF-foot.L"][2], abs(c.P["DEF-foot.L"][0])
    piede = lambda s, tardi: [(0, (s * x, cav, zp, s * 5, 0)), (0.16 + tardi, (s * x, cav + 0.01, zp, s * 5, 4)), (0.42 + tardi, (s * x, cav + 0.07, zp + 0.03, s * 4, 36)),
                              (0.66 + tardi, (s * x, cav + 0.08, zp + 0.01, s * 4, 62)), (0.95, (s * (x + 0.01), 0.16, zp - 0.02, s * 6, 96)),
                              (1.2, (s * (x + 0.03), 0.11, zp - 0.02, s * 10, 142)), (FINE, (s * (x + 0.04), 0.10, zp - 0.02, s * 12, 150))]
    return dict(
        bacino=[(0, (0, alto, zb)), (0.14, (0, alto - 0.03, zb + 0.10)), (0.40, (0.01, 0.67, zb + 0.20)), (0.62, (0.02, 0.535, zb + 0.32)),
                (0.86, (0.02, 0.41, zb + 0.54)), (1.08, (0.02, 0.145, zb + 0.74)), (1.18, (0.02, 0.15, zb + 0.75)), (FINE, (0.02, 0.135, zb + 0.75))],
        giro=[(0, 0), (0.3, 6), (0.8, 8), (FINE, 9)],
        bacino_giu=[(0, 0), (0.14, -8), (0.40, -4), (0.62, 12), (0.86, 50), (1.08, 84), (FINE, 86)],
        piega_bacino=[(0, 0), (0.5, 3), (1.1, 0), (FINE, 0)],
        china=[(0, 0), (0.12, -20), (0.36, -12), (0.62, 20), (0.86, 24), (1.06, 2), (1.2, 4), (FINE, 3)],
        fianco=[(0, 0), (0.4, 5), (1.1, 0), (FINE, 0)],
        torce=[(0, 0), (0.14, 12), (0.5, 4), (1.1, 0), (FINE, 0)],
        sguardo=[(0, 0), (FINE, 0)],
        mento=[(0, 0), (0.13, -32), (0.36, -8), (0.62, 30), (0.86, 48), (1.08, 76), (1.16, 88), (FINE, 88)],
        voltata=[(0, 0), (0.7, 0), (1.06, 48), (1.3, 66), (FINE, 68)],
        piedeL=piede(-1, 0.0), piedeR=piede(1, 0.05),
        manoL=[(0, (-0.3, 0.9, 0.1, 0)), (0.16, (-0.50, 1.12, 0.02, 0.8)), (0.45, (-0.36, 0.80, 0.42, 0.8)), (0.74, (-0.27, 0.36, 0.92, 1)), (0.90, (-0.29, 0.06, 1.14, 1)),
               (1.1, (-0.40, 0.05, 1.22, 1)), (FINE, (-0.43, 0.045, 1.23, 1))],
        manoR=[(0, (0.3, 0.9, 0.1, 0)), (0.16, (0.52, 1.05, -0.06, 0.8)), (0.45, (0.40, 0.72, 0.34, 0.7)), (0.78, (0.34, 0.30, 0.84, 1)), (0.96, (0.38, 0.055, 1.00, 1)),
               (1.15, (0.46, 0.05, 0.92, 1)), (FINE, (0.48, 0.045, 0.90, 1))])


def corpo(c, t):
    m = mossa(c)
    W, anca, P, manca = c.fai(m, t)
    # a terra il viso si volta di lato attorno al collo, non attorno alla verticale; le mani si appoggiano di palmo
    k = lambda q: np.radians(S.morbida(m[q], t)[:, 0])
    W["DEF-head"] = A.asse("X", k("mento")) @ A.asse("Y", k("voltata")) @ c.fermo["DEF-head"]
    u = np.clip((t - 0.66) / 0.26, 0, 1)
    u = (u * u * (3 - 2 * u))[:, None]
    for s, verso in (("L", 70), ("R", -48)):
        o = f"DEF-hand.{s}"
        piatta = A.asse("Y", np.full(len(t), np.radians(verso))) @ c.sk.riposo[o]      # nella posa a T il palmo guarda gia' in giu'
        W[o] = A.matrice(A.vettore(piatta @ np.swapaxes(W[o], 1, 2)) * u) @ W[o]
    return W, anca, P, manca


def stato():
    """MortoAvanti: copia di MortoIndietro, con la sua transizione da qualunque stato (Dead, Morte = 2)."""
    t = open(G.CONTROLLER, encoding="utf-8", newline="").read()
    testa, *pezzi = re.split(r"(?m)^(?=--- !u!)", t)
    n_di = lambda p: int(re.match(r"--- !u!\d+ &(-?\d+)", p).group(1))
    n, na, nt = (G.numero(STATO + s) for s in ("", "/entra", "/esce"))
    pezzi = [p for p in pezzi if n_di(p) not in (n, na, nt)]
    base = next(i for i, p in enumerate(pezzi) if "AnimatorStateMachine:" in p and "m_Name: Base Layer" in p)
    b = re.sub(r"  - serializedVersion: 1\n    m_State: \{fileID: " + str(n) + r"\}\n    m_Position: \{[^}]*\}\n", "", pezzi[base])
    b = b.replace(f"  - {{fileID: {na}}}\n", "")
    come = next(p for p in pezzi if "\nAnimatorState:" in p and "\n  m_Name: MortoIndietro\n" in p)
    vn = n_di(come)
    entra = next(p for p in pezzi if "AnimatorStateTransition:" in p and f"m_DstState: {{fileID: {vn}}}" in p and "m_ConditionEvent: Morte" in p)
    esce = re.findall(r"  - \{fileID: (-?\d+)\}", come.split("m_Transitions:")[1].split("m_StateMachineBehaviours")[0])
    assert len(esce) == 1, esce
    e = next(p for p in pezzi if n_di(p) == int(esce[0]))
    pezzi.append(e.replace(f"&{esce[0]}\n", f"&{nt}\n", 1))
    pezzi.append(re.sub(r"guid: \w+", "guid: " + S.guid(CLIP), come.replace(f"{{fileID: {esce[0]}}}", f"{{fileID: {nt}}}").replace(f"&{vn}\n", f"&{n}\n", 1)
                        .replace("  m_Name: MortoIndietro\n", f"  m_Name: {STATO}\n", 1), count=1))
    x = entra.replace(f"&{n_di(entra)}\n", f"&{na}\n", 1).replace(f"m_DstState: {{fileID: {vn}}}", f"m_DstState: {{fileID: {n}}}")
    x, quante = re.subn(r"(m_ConditionEvent: Morte\n    m_EventTreshold: )\d+", r"\g<1>2", x)
    assert quante == 1
    pezzi.append(x)
    i = re.search(r"  m_ChildStateMachines:", b).start()
    b = b[:i] + f"  - serializedVersion: 1\n    m_State: {{fileID: {n}}}\n    m_Position: {{x: 50, y: 50, z: 0}}\n" + b[i:]
    vecchia = f"  - {{fileID: {n_di(entra)}}}\n"
    assert b.count(vecchia) == 1
    pezzi[base] = b.replace(vecchia, vecchia + f"  - {{fileID: {na}}}\n")
    open(G.CONTROLLER, "w", encoding="utf-8", newline="").write(testa + "".join(p if p.endswith("\n") else p + "\n" for p in pezzi))
    print("stato", STATO, "in Personaggio.controller")


def main():
    c = S.Corpo()
    n = round(FINE * FPS)
    t = np.linspace(0, FINE, n + 1)
    W, anca, P, manca = corpo(c, t)
    print("non arrivano, m:", {k: round(float(v), 2) for k, v in manca.items() if v > 0.02})
    if "--prova" not in sys.argv:
        S.scrivi(A.Stampo(), c, CLIP, W, anca, FINE)
        return stato()
    u = F.Corpo(os.path.join(F.PERSONAGGI, "uccio_jeans.fbx"))
    Q, al, v = c.sk.locali(W), A.anca_locale(anca), []
    for i in range(n + 1):
        r = dict(c.sk.fisse)
        r.update({o: q[i] for o, q in Q.items()})
        v.append(u.posa(r, {"DEF-hips": al[i]}))
    v = np.array(v, np.float32)
    print("sotto il pavimento, cm:", [round(100 * float(-min(0, q[:, 1].min())), 1) for q in v[::3]])
    print("   il punto piu' basso, z:", [round(float(q[q[:, 1].argmin(), 2]), 2) for q in v[::3]])
    print("il punto piu' alto, cm:", [int(100 * q[:, 1].max()) for q in v[::3]])
    np.savez(sys.argv[sys.argv.index("--prova") + 1], dopo=np.concatenate([v, np.repeat(v[-1:], 15, 0)]))


if __name__ == "__main__":
    main()
