"""
Che cosa si vede della maglia sotto ogni giacca, e la prova che niente buchi mentre Uccio si muove. Da lanciare con Blender:

    blender -b --python Tools/vestiti_strati.py -- <cartella dei capi> [--giacche jeans,gilet] [--maglie polo] [--prova]

  Scrive uccio_strati_<giacca>.json. Per ogni maglia, un byte per vertice: il bit alto = coperto (un triangolo sparisce se lo sono tutti e tre
  i suoi vertici), gli altri sette = di quanto il vertice rientra verso il corpo, in passi di 0,4 mm, per stare sotto la giacca.
  Il gioco e anteprima_vestiti.py usano gli stessi numeri (spinta()). Rifatta una giacca o una maglia, si rilancia.
  --prova: nelle pose vere del gioco conta i punti della maglia che escono dalla giacca.
"""
import base64
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fbx_corpo as F

NIENTE = ("giacca", "giubbotto", "tuta")                        # sono gia' giacche: sopra non ci va altro
COL_CAPPUCCIO = ("cappuccio", "felpa", "imbottita")
POSE = (("Gesto_Fermo_Loop", 0), ("Walk_Loop", .1), ("Walk_Loop", .55), ("Jog_Fwd_Loop", .15), ("Jog_Fwd_Loop", .5), ("Sprint_Loop", .2), ("Driving_Loop", 0), ("Pistol_Aim_Neutral", 0), ("Punch_Cross", .3),
        ("Sitting_Enter", .8), ("Crouch_Fwd_Loop", .1), ("Melee_Hook", .15), ("Pistol_Aim_Down", 0))
PROVE = ("Walk_Loop", .3), ("Jog_Fwd_Loop", .33), ("Andatura_spavaldo_Passo_Loop", .4), ("Sprint_Loop", .4), ("Sitting_Idle_Loop", 0), ("Pistol_Aim_Up", 0), ("Melee_Hook", .3), ("Gesto_Discorre2_Loop", 1.), ("Crouch_Fwd_Loop", .3)      # altre pose, mai usate nel calcolo
UNITA, SOTTO_DI, BORDO = .0004, .007, .012                      # passo della spinta; quanto sotto la giacca; quanto resta disegnato oltre il bordo
BARI = np.array([(i, j, 4 - i - j) for i in range(5) for j in range(5 - i)], float) / 4


def verso(T, c):
    """Da che parte e' "fuori", punto per punto: via dall'osso del braccio, dal busto o dal collo. Solo dal posto: niente gradini sulle cuciture."""
    li = lambda x: np.clip(x, 0, 1) ** 2 * (3 - 2 * np.clip(x, 0, 1)); x, y, z = T.T; ax = np.abs(x); o = [c.osso(n) for n in ("DEF-upper_arm.L", "DEF-forearm.L", "DEF-hand.L")]
    X = [abs(q[0]) for q in o]; braccio = np.c_[x * 0, y - np.interp(ax, X, [q[1] for q in o]), z - np.interp(ax, X, [q[2] for q in o])]
    busto = np.c_[x - np.clip(x, -.11, .11), y - np.minimum(y, 1.36), z - .005]; collo = np.c_[x, y * 0, z + .015]
    u = lambda a: a / np.maximum(np.linalg.norm(a, axis=1), 1e-9)[:, None]; kc = (li((y - 1.45) / .05) * li((.13 - ax) / .04))[:, None]; kb = li((ax - .15) / .08)[:, None]
    fondo = np.linalg.norm(busto, axis=1)[:, None] * (1 - kb) + np.linalg.norm(braccio, axis=1)[:, None] * kb
    return fondo[:, 0], u((u(busto) * (1 - kc) + u(collo) * kc) * (1 - kb) + u(braccio) * kb)


class Capo:
    def __init__(self, f):
        self.nome = os.path.basename(f)[:-4].split("_", 2)[2]; self.c = c = F.Corpo(f); self.T = c.posa(); self.corpo = np.array(["head" not in c.mat[m] for m in c.m]); self.t = c.t[self.corpo]; self.fondo, self.d = verso(self.T, c)
        _, k = np.unique(np.round(self.T, 5), axis=0, return_inverse=True); self.posto = k = k.ravel(); cap = np.arange(k.max() + 1)      # pezzi staccati: lacci, bottoni, toppe
        for _ in range(200):
            m = cap[k[self.t]].min(1); n = cap.copy()
            for q in range(3): np.minimum.at(n, k[self.t[:, q]], m)
            n = n[n]
            if (n == cap).all(): break
            cap = n
        self.isola = cap[k]


def albero(v, t):
    from mathutils.bvhtree import BVHTree
    return BVHTree.FromPolygons(v.tolist(), t.tolist())


def raggi(bvh, P, D, dentro, fuori=.11):
    """Lungo il verso di ogni punto, la stoffa della giacca piu' interna (nan se non c'e')."""
    from mathutils import Vector
    a = np.full(len(P), np.nan); dentro = np.broadcast_to(dentro, len(P))
    for i in range(len(P)):
        d = Vector(D[i]); l = bvh.ray_cast(Vector(P[i]) - d * dentro[i], d, dentro[i] + fuori)[3]
        if l is not None: a[i] = l - dentro[i]
    return a


def su_facce(v, t, B=BARI): return np.einsum("bk,tkx->tbx", B, v[t]).reshape(-1, v.shape[1])


def in_posa(M, V, cl):
    """Vertici e versi della maglia in una posa."""
    a, b = (M.c.posa(*cl, v=M.c.a_riposo(q)) for q in (V, V + M.d * .01)); return a, (b - a) / np.maximum(np.linalg.norm(b - a, axis=1), 1e-9)[:, None]


def spazio(M, giu):
    """Di quanto ogni vertice puo' rientrare prima di finire dentro i pantaloni (il piu' largo di tutti)."""
    from mathutils import Vector
    r = np.full(len(M.T), .05); q = np.unique(M.t); q = q[(M.T[q, 1] < 1.12) & (np.abs(M.T[q, 0]) < .30)]
    for b in giu:
        for v in q:
            l = b.ray_cast(Vector(M.T[v] + M.d[v] * .002), Vector(-M.d[v]), .055)[3]
            if l is not None: r[v] = min(r[v], max(0, l - .004))
    return r


def strato(G, M, pose=POSE):
    """Un byte per vertice: il bit alto = coperto, gli altri = quanto rientra."""
    bvh = albero(G.T, G.t); t, T, D = M.t, M.T, M.d; sp = np.zeros(len(T)); nb = len(BARI); cappuccio = (T[:, 1] > 1.40) & (T[:, 2] < .03) & (np.abs(T[:, 0]) < .16) & (M.nome in COL_CAPPUCCIO and G.nome not in COL_CAPPUCCIO); k = M.posto; n = k.max() + 1
    lim = np.where(T[:, 1] > 1.47, np.where(np.abs(T[:, 0]) < .10, .012, .030), .050); L = su_facce(lim[:, None], t)[:, 0]; F_ = su_facce(M.fondo[:, None], t)[:, 0]
    def spingi(agg):
        m = np.zeros(n); np.maximum.at(m, k, agg); return np.minimum(sp + m[k], lim)
    def sui_vertici(q):
        agg = np.zeros(len(T)); [np.maximum.at(agg, t[:, c], (q * (BARI[:, c] > .2)).max(1)) for c in range(3)]; return agg
    for giro in range(4):
        P, d = su_facce(T - D * sp[:, None], t), su_facce(D, t); d /= np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; gia = su_facce(sp[:, None], t)[:, 0]
        a = raggi(bvh, P, d, np.maximum(.002, np.where(L < .045, .03, F_ * .8) - gia)); cop = ~np.isnan(a).reshape(len(t), nb)
        if giro == 0:
            sopra = (a < -.002).reshape(len(t), nb) & (cappuccio[t].all(1) & (T[t][..., 1].mean(1) > 1.45))[:, None]; libero = sopra.any(1)
            for _ in range(2): libero = np.isin(k[t], k[t[libero]]).any(1) & cappuccio[t].all(1)
            sopra = libero[:, None]; coperti = cop & ~sopra      # il cappuccio cade fuori, sul collo della giacca
        sp = spingi(sui_vertici(np.nan_to_num(SOTTO_DI - a, nan=0).clip(0, .05).reshape(len(t), nb) * ~libero[:, None]))
    tutto, visto = coperti.all(1), ~coperti.all(1); s = np.unique(t[visto]); s = np.isin(k, k[s]); lim = np.where(s, np.minimum(lim, M.spazio), lim); m = np.full(n, 9.); np.minimum.at(m, k, lim); lim = m[k]; sp = np.minimum(sp, lim)
    dist = np.full(n, np.inf); dist[np.unique(k[t[visto]])] = 0
    E = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); l = np.linalg.norm(T[E[:, 0]] - T[E[:, 1]], axis=1); E = k[E]
    for _ in range(40): np.minimum.at(dist, E[:, 1], dist[E[:, 0]] + l); np.minimum.at(dist, E[:, 0], dist[E[:, 1]] + l)
    davanti = np.zeros(n, bool); davanti[k] = (np.abs(T[:, 0]) < .16) & (T[:, 2] > .03); via = dist > np.where(davanti, .035, BORDO)      # dai lembi aperti si vede piu' dentro
    for i in np.unique(M.isola[t]):                            # i lacci del cappuccio e i bottoni dei polsini: o si vedono interi o niente
        q = (M.isola[t] == i).all(1)
        g_ = T[t[q]].reshape(-1, 3); lx, ly, _ = np.ptp(g_, axis=0)
        if q.sum() < 60 and (ly > .04 > lx or lx < .2 and np.abs(g_[:, 0]).min() > .5) and coperti[q].any() and T[t[q]][..., 1].mean() < 1.5: via[k[t[q]]] = True; visto[q] = False
    cala = np.zeros(n); cala[k] = np.where((T[:, 1] > 1.38) & (T[:, 2] > .0) & (np.abs(T[:, 0]) < .12), 2., .5); cala = cala[E].max(1)      # il colletto che si vede resta com'e'
    from mathutils import Vector
    mio = albero(T, t); iv, it = [], []
    for v in np.unique(t):
        h = mio.ray_cast(Vector(T[v] + D[v] * .0012), Vector(D[v]), .03)
        if h[0] is not None and v not in t[h[2]]: iv.append(v); it.append(t[h[2]])
    dentro = [(np.array(iv), np.array(it))] if iv else []
    def sfuma():
        s = np.zeros(n); s[k] = sp
        for _ in range(4):                                      # la rientranza sfuma verso la parte scoperta, senza gradini
            m = np.zeros(n); np.maximum.at(m, E[:, 1], s[E[:, 0]] - l * cala); np.maximum.at(m, E[:, 0], s[E[:, 1]] - l * cala); s = np.maximum(s, m)
        r = np.minimum(s[k], lim)
        for v, tr in dentro: r[v] = np.maximum(r[v], np.minimum(r[tr].max(1) + .002, lim[v]))      # la maglietta cucita sotto la camicia rientra con lei
        m = np.zeros(n); np.maximum.at(m, k, r); return m[k]
    sp = sfuma(); g = [(F.Clip(c).a(x)) for c, x in pose]; g = [(cl, albero(G.c.posa(*cl), G.t)) for cl in g]
    FQ = F_.reshape(len(t), nb)
    for giro in range(3):                                       # quello che esce quando si muove: coperto del tutto -> sparisce, se no rientra di piu'
        peggio = np.zeros((len(t), nb)); resta = ~via[k[t]].all(1) & ~libero; q = np.where(resta)[0]
        for cl, bv in g:
            v, d = in_posa(M, T - D * sp[:, None], cl); P, d = su_facce(v, t[q]), su_facce(d, t[q]); c = coperti[q].ravel(); x = np.zeros(len(P))
            a = raggi(bv, P[c], d[c], np.minimum(.035, FQ[q].ravel()[c] * .6), .004); x[c] = np.nan_to_num(.004 - a, nan=0).clip(0, .03); peggio[q] = np.maximum(peggio[q], x.reshape(-1, nb))
        for i in np.argsort(-peggio.max(1)):
            if peggio[i].max() < .004: break
            if not tutto[i]: continue
            kv = k[t[i]]; prima = via[kv].copy(); via[kv] = True; vic = np.isin(k[t], kv).any(1) & visto
            if via[k[t[vic]]].all(1).any(): via[kv] = prima      # si porterebbe via un pezzo che si vede
        sp = spingi(sui_vertici(peggio)); sp = sfuma()
    return np.minimum(np.round(sp / UNITA), 127).astype(np.uint8) | (via[k].astype(np.uint8) << 7)


def spinta(M, r):
    """I vertici (posa a T) della maglia rientrati, e quali triangoli (indici in c.t) spariscono."""
    return M.T - M.d * ((r & 127) * UNITA)[:, None], (r[M.c.t] > 127).all(1) & M.corpo


def prova(G, M, r, quali):
    """Punti della maglia che escono dalla giacca, per posa: (quanti, quanto al massimo in mm, dove)."""
    V, via = spinta(M, r); t = M.c.t[~via & M.corpo]; out = []; B = BARI[(BARI > 0).sum(1) > 1]
    P, d = su_facce(V, t, B), su_facce(M.d, t, B); sotto = np.nan_to_num(raggi(albero(G.T, G.t), P, d, .03), nan=-1) > 0; dove = P[sotto]
    for clip, s in quali:
        cl = F.Clip(clip).a(s); v, d = in_posa(M, V, cl); P, d = su_facce(v, t, B)[sotto], su_facce(d, t, B)[sotto]; d /= np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; bvh = albero(G.c.posa(*cl), G.t)
        a = raggi(bvh, P, d, 0., .12); b = raggi(bvh, P, d, np.minimum(.03, su_facce(M.fondo[:, None], t, B)[sotto, 0] * .6), 0.); fuori = np.where(np.isnan(a) & ~np.isnan(b), -b, 0)      # niente sopra, e la giacca subito sotto
        x = fuori > .0005; out.append((int(x.sum()), fuori.max() * 1000 if len(fuori) else 0, dove[fuori.argmax()].round(2).tolist() if x.any() else None))
    return out


def main():
    a = sys.argv[sys.argv.index("--") + 1:]; val = lambda k: a[a.index(k) + 1].split(",") if k in a else None
    da = a[0]; nomi = lambda c: sorted(os.path.basename(f)[len("uccio_" + c) + 1:-4] for f in glob.glob(os.path.join(da, "uccio_%s_*.fbx" % c)))
    giacche = val("--giacche") or nomi("giacca"); maglie = val("--maglie") or [m for m in nomi("su") if m not in NIENTE and m != "maglietta_canotta"]; somma = [0, 0]
    M = {m: Capo(os.path.join(da, "uccio_su_%s.fbx" % m)) for m in maglie}
    giu = [albero(c.posa(), c.t) for c in (F.Corpo(f) for f in glob.glob(os.path.join(da, "uccio_giu_*.fbx")))]
    for m in M.values(): m.spazio = spazio(m, giu)
    for g in giacche:
        G = Capo(os.path.join(da, "uccio_giacca_%s.fbx" % g)); f = os.path.join(da, "uccio_strati_%s.json" % g); D = json.load(open(f)) if val("--maglie") and os.path.exists(f) else {}
        for m in maglie:
            r = strato(G, M[m]); D[m] = base64.b64encode(r.tobytes()).decode(); riga = "%-10s %-19s nascosti %3d%%, rientra %4.1f mm" % (g, m, (r > 127).mean() * 100, (r & 127).max() * UNITA * 1000)
            if "--prova" in a:
                for j, q in enumerate((POSE, PROVE)):
                    p = prova(G, M[m], r, q); somma[j] += sum(x[0] for x in p); w = max(p, key=lambda x: x[1]); riga += " | " + " ".join("%d" % x[0] for x in p) + (" peggio %.0f mm %s %s" % (w[1], q[p.index(w)][0], w[2]) if w[0] else "")
            print("STRATI", riga)
        json.dump(D, open(f, "w"))
    print("STRATI totale fuori: pose usate %d, pose nuove %d" % tuple(somma))


if __name__ == "__main__": main()
