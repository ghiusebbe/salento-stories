"""
Aggiunge a Personaggio.controller gli stati "Siede" e "SiedeParla" (chi sta su una panchina o su una sedia in paese) e "Raccoglie" (in ginocchio a cogliere
le olive: World/Scenetta.cs), con le clip Sitting_Idle_Loop, Sitting_Talking_Loop e Fixing_Kneeling che ci sono gia'. Gli stessi stati li fa Editor/PersonaAnimator.cs. Si puo' rilanciare: non raddoppia.

    python3 Tools/stati_seduto.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gesti_rocketbox as G
import sale_scende as S

STATI = {"Siede": "Sitting_Idle_Loop", "SiedeParla": "Sitting_Talking_Loop", "Raccoglie": "Fixing_Kneeling"}


def main():
    t = open(G.CONTROLLER, encoding="utf-8", newline="").read()
    testa, *pezzi = re.split(r"(?m)^(?=--- !u!)", t)
    n_di = lambda p: int(re.match(r"--- !u!\d+ &(-?\d+)", p).group(1))
    numeri = {s: G.numero("Scenetta/" + s) for s in STATI}
    pezzi = [p for p in pezzi if n_di(p) not in numeri.values()]
    base = next(i for i, p in enumerate(pezzi) if "AnimatorStateMachine:" in p and "m_Name: Base Layer" in p)
    come = next(p for p in pezzi if "\nAnimatorState:" in p and "\n  m_Name: Telefono\n" in p)
    b = pezzi[base]
    for nome, n in numeri.items():
        b = re.sub(r"  - serializedVersion: 1\n    m_State: \{fileID: " + str(n) + r"\}\n    m_Position: \{[^}]*\}\n", "", b)
        x = come.replace(f"&{n_di(come)}\n", f"&{n}\n", 1).replace("  m_Name: Telefono\n", f"  m_Name: {nome}\n", 1)
        x = re.sub(r"  m_Transitions:\n(  - \{fileID: -?\d+\}\n)+", "  m_Transitions: []\n", x)      # ne esce chi lo fa alzare, non il controller
        x, q = re.subn(r"guid: \w+", "guid: " + S.guid(STATI[nome]), x, count=1)
        assert q == 1
        pezzi.append(x)
        i = re.search(r"  m_ChildStateMachines:", b).start()
        b = b[:i] + f"  - serializedVersion: 1\n    m_State: {{fileID: {n}}}\n    m_Position: {{x: 50, y: 50, z: 0}}\n" + b[i:]
    pezzi[base] = b
    open(G.CONTROLLER, "w", encoding="utf-8", newline="").write(testa + "".join(p if p.endswith("\n") else p + "\n" for p in pezzi))
    print("stati", ", ".join(STATI), "in Personaggio.controller")


if __name__ == "__main__":
    main()
