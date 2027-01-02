"""
Gli interni delle auto coi vetri trasparenti ("abitacolo": true in veicoli_esterni.json), lavorati prima che veicoli_esterni.py unisca i pezzi:

  - sedili(): riconosce i sedili (isole staccate dietro al volante) e gli dà un materiale a parte, che prende il colore della stoffa;
  - arreda(): le auto d'officina hanno sedili, plancia e volante a scatola. "arredo": "<id>" ci mette al loro posto, e della stessa
    misura, quelli di un'auto della serie; alle auto vuote (Pandora, L201) le misure dei posti le dà "arredo" stesso;
  - misure(): dove stanno volante e sedile di chi guida: finiscono in Modelli/veicoli_posti.json, che legge Tools/posto_guida.py.

Coordinate del modello finito: muso verso -Y, sinistra (chi guida) +X, terra a Z 0.
"""
import math
import re

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

STOFFA = "__stoffa"                         # coda del nome del materiale dei sedili
VOLANTE = re.compile(r"steer|_sw(_|$)", re.I)


# Le misure qui sotto sono quelle di un'auto: volante a 0,87 m da terra e 35 cm davanti alla metà. Furgoni, camion, bus e Ape si lavorano spostati lì
# (porta_a_casa) e poi si rimettono al loro posto; quello che si fa a mezzo finito legge MEZZO.
CASA = np.array([0.0, -0.35, 0.87])
AUTO = {"centro": 0.5, "cielo": 0.95, "occhi": ((0.33, -0.05, 0.6, 9), (-0.33, -0.05, 0.6, 9), (0.0, 0.55, 0.6, 9), (0.0, 1.0, 0.6, 9))}
MEZZO = dict(AUTO)


def porta_a_casa(objs, c):
    """Sposta i pezzi di un mezzo che non è un'auto perché il volante stia dove sta in un'auto. Ritorna lo spostamento, da passare a rimetti()."""
    d = CASA - np.array([0.0, c[1], c[2]])
    for o in objs:
        o.data.transform(Matrix.Translation(Vector(d)))
    return d


def rimetti(objs, d, posto):
    for o in objs:
        o.data.transform(Matrix.Translation(-Vector(d)))
    if posto:
        posto["volante"][:3] = [round(float(x), 3) for x in np.array(posto["volante"][:3]) - d]
        if posto.get("sedile"):
            posto["sedile"] = [round(float(x), 3) for x in np.array(posto["sedile"]) - np.array([*d, *d])]


def misure(volante=None, fondo=None):
    """Da chiamare per ogni mezzo: senza argomenti tornano quelle delle auto. fondo = fin dove arrivano i vetri dietro (y)."""
    MEZZO.clear()
    MEZZO.update(AUTO)
    if volante is None:
        return
    x, y, z = volante[:3]
    file = [y + 1.0] + [y + 2.2 + 1.6 * k for k in range(8) if y + 2.2 + 1.6 * k < fondo - 0.6]
    MEZZO.update(centro=z - 0.35, cielo=z + 0.15, occhi=((x, y + 0.45, z, z + 0.75), (-x, y + 0.45, z, z + 0.75), *((0.0, f, z, z + 0.75) for f in file)))


class Isola:
    def __init__(self, o, facce, punti):
        self.o, self.facce = o, facce
        self.lo, self.hi = punti.min(0), punti.max(0)
        self.c, self.d = (self.lo + self.hi) / 2, self.hi - self.lo
        self.tri = sum(len(o.data.polygons[f].vertices) - 2 for f in facce)
        self.punti = punti


def isole(o):
    """I pezzi staccati di una mesh (i vertici nello stesso punto contano come uno: nel glTF sono doppi sulle cuciture)."""
    me = o.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    _, salda = np.unique(np.round(co, 5), axis=0, return_inverse=True)
    salda = salda.ravel()
    padre = list(range(salda.max() + 1)) if len(salda) else []

    def radice(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i
    for p in me.polygons:
        a = radice(salda[p.vertices[0]])
        for v in p.vertices[1:]:
            padre[radice(salda[v])] = a
    gruppi = {}
    for p in me.polygons:
        gruppi.setdefault(radice(salda[p.vertices[0]]), []).append(p.index)
    return [Isola(o, f, co[[v for i in f for v in me.polygons[i].vertices]]) for f in gruppi.values()]


def cerchio(p):
    """Centro, raggio (a metà corona) e asse verso chi guida di una corona di punti."""
    c = (p.min(0) + p.max(0)) / 2
    n = np.linalg.svd(p - p.mean(0), full_matrices=False)[2][2]
    n = n if n[1] > 0 else -n
    q = p - c
    q = q - np.outer(q @ n, n)
    r = np.linalg.norm(q, axis=1)
    return c, float(r.max()) - 0.012, n


def trova_volante(objs, nome_pezzo):
    """(centro, raggio, asse, isole). Nella serie è un oggetto a parte, in officina una fila di tubetti dentro agli interni."""
    for o in objs:
        if "asse" in o:                                     # il manubrio dell'Ape: manubrio()
            tutte = isole(o)
            lo, hi = scatola(tutte)
            return (lo + hi) / 2, float(hi[0] - lo[0]) / 2, np.array(o["asse"]), tutte
        if VOLANTE.search(nome_pezzo(o)):
            tutte = isole(o)
            g = max(tutte, key=lambda i: i.d[0] + i.d[2])
            return (*cerchio(g.punti), tutte)
    for o in objs:
        II = isole(o)
        for i in II:                                        # una corona intera (Aurelio, Pandora)
            if i.c[0] > 0.1 and 0.2 < i.d[0] < 0.46 and 0.1 < i.d[2] < 0.46 and i.d[1] < 0.24 and i.tri >= 48 and i.c[2] > 0.6:
                return (*cerchio(i.punti), [i])
        piccoli = {}                                        # la corona a tubetti dell'officina: tanti pezzi uguali messi in cerchio
        for i in II:
            if max(i.d) < 0.17 and i.c[0] > 0.05 and i.c[2] > 0.5:
                piccoli.setdefault(i.tri, []).append(i)
        for fila in sorted(piccoli.values(), key=len, reverse=True):
            if len(fila) < 8:
                break
            meta = np.median([x.c for x in fila], axis=0)       # via la leva e il gambo dello specchietto, che hanno gli stessi triangoli
            fila = [x for x in fila if np.linalg.norm(x.c - meta) < 0.30]
            c, r, n = cerchio(np.array([x.c for x in fila]))
            r += 0.012
            if not 0.12 < r < 0.26 or np.std([np.linalg.norm(x.c - c) for x in fila]) > 0.02:
                continue
            r /= math.cos(math.pi / len(fila))
            via = []
            for x in II:
                q = x.punti - c
                asse = q @ n
                piano = np.linalg.norm(q - np.outer(asse, n), axis=1)
                if piano.max() < r + 0.05 and asse.min() > -0.40 and asse.max() < 0.10 and x.d[0] < 0.42 and x.d[0] * x.d[1] < 0.06:
                    via.append(x)
            return c, r, n, via
    return None


def e_sedile(i, c):
    """Seduta, schienale o poggiatesta: sta dietro al volante, non è pavimento, pannello, cappelliera, tunnel o paratia."""
    lx, ly, lz = i.d
    if i.c[1] < c[1] + 0.08 or not 0.12 < lx < 1.52 or lz > 1.05 or ly > 1.3 or i.lo[2] < 0.14 or i.hi[2] > 1.45:
        return False
    if lz < 0.055 and (i.hi[2] < 0.36 or i.lo[2] > 0.68):
        return False                                        # pavimento, tappetini, cappelliera
    if ly < 0.065 and lz < 0.11 or ly < 0.06 and lx > 0.8 or lz < 0.09 and lx < 0.3 and i.lo[2] > 0.9:
        return False                                        # specchietto, paratia del baule
    if lx < 0.24 and abs(i.c[0]) < 0.08 and i.hi[2] < 0.66:
        return False                                        # tunnel, bracciolo
    return not (min(abs(i.lo[0]), abs(i.hi[0])) > 0.52 and lx < 0.16)


def stacca(o, facce, nome):
    """Un oggetto nuovo con solo quelle facce."""
    n = o.copy()
    n.data = o.data.copy()
    n.name = n.data.name = nome
    bpy.context.scene.collection.objects.link(n)
    togli(n, set(range(len(o.data.polygons))) - set(facce))
    if n.data.has_custom_normals:
        bpy.context.view_layer.objects.active = n
        bpy.ops.object.select_all(action="DESELECT")
        n.select_set(True)
        bpy.ops.mesh.customdata_custom_splitnormals_clear()
    n.data.shade_smooth()
    n.data.set_sharp_from_angle(angle=math.radians(42))
    return n


def togli(o, facce):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[f] for f in facce], context="FACES")
    bm.to_mesh(o.data)
    bm.free()


def pulisci(objs, dati):
    """Via i pezzi staccati che stanno tutti dentro una scatola [x0, x1, y0, y1, z0, z1], oggetto per oggetto: le gabbie da corsa."""
    for nome, q in dati.items():
        for o in objs:
            if re.search(nome, o.name):
                via = [i for i in isole(o) if all(i.lo >= np.array(q[::2])) and all(i.hi <= np.array(q[1::2]))]
                togli(o, [f for i in via for f in i.facce])
                print(f"[abitacolo] tolti {len(via)} pezzi da {o.name}: {[(i.tri, *np.round(i.lo, 2).tolist(), *np.round(i.hi, 2).tolist()) for i in via]}")


def raddrizza(mesh):
    """Le facce con le normali che guardano dalla parte opposta prendono la luce al contrario: macchie scure sulla vernice. Tornano piatte."""
    n = 0
    for o in mesh:
        if o.name.startswith("Ruota"):
            continue
        me = o.data
        nn = [c.vector.copy() for c in me.corner_normals]
        storte = [p for p in me.polygons if p.area > 1e-5 and min(nn[k].dot(p.normal) for k in p.loop_indices) < 0.1]
        if not storte:
            continue
        for p in storte:
            for k in p.loop_indices:
                nn[k] = p.normal.copy()
        me.normals_split_custom_set(nn)
        n += len(storte)
    print(f"[abitacolo] facce con la luce al contrario: {n} raddrizzate")


def scatola(ii):
    return np.min([i.lo for i in ii], axis=0), np.max([i.hi for i in ii], axis=0)


def a_misura(o, da, a, specchia=False):
    """Sposta e allarga l'oggetto perché la scatola `da` (lo, hi) diventi la scatola `a`."""
    (l0, h0), (l1, h1) = da, a
    k = (h1 - l1) / np.maximum(h0 - l0, 1e-4)
    if specchia:
        k[0] = -k[0]
    m = Matrix.Translation(Vector((l1 + h1) / 2)) @ Matrix.Diagonal((*k, 1)) @ Matrix.Translation(-Vector((l0 + h0) / 2))
    o.data.transform(m)
    if specchia:
        o.data.flip_normals()
    o.data.update()


def file_di_sedili(ii, c):
    """I sedili per posto: ([isole di un posto singolo, ...], [isole del divano])."""
    largo = [i for i in ii if i.d[0] > 0.8]
    posti = []
    for i in ii:
        if i not in largo and i.hi[2] < 0.66 and i.d[1] > 0.3:
            posti.append([i])
    divano = list(largo)
    for i in ii:
        if i in largo or any(i is p[0] for p in posti):
            continue
        vicini = [(abs(i.c[1] - p[0].c[1] - 0.38), k) for k, p in enumerate(posti) if abs(i.c[0] - p[0].c[0]) < 0.14]
        if vicini and (min(vicini)[0] < 0.36 or not largo):
            posti[min(vicini)[1]].append(i)
        elif largo:
            divano.append(i)
        else:
            posti.append([i])                               # sedile intero (seduta e schienale in un pezzo solo)
    return posti, divano


def manubrio(objs, dati):
    """{"scatola": [x0, x1, y0, y1, z0, z1], "piantone": gradi}: il manubrio dell'Ape esce dagli interni e da lì in poi vale come un volante."""
    q = np.array(dati["scatola"])
    for o in [o for o in objs if re.search(r"interior", o.name, re.I)]:
        ff = [f for i in isole(o) if all(i.lo >= q[::2]) and all(i.hi <= q[1::2]) for f in i.facce]
        if ff:
            n = stacca(o, ff, "Interior_Steering_Manubrio")
            togli(o, ff)
            g = math.radians(dati["piantone"])
            n["asse"] = [0.0, math.cos(g), math.sin(g)]
            n.data.materials.clear()                        # dall'atlante della plancia prenderebbe spie e scritte
            n.data.materials.append(bpy.data.materials.new("Interior_Manubrio"))
            return objs + [n]
    raise ValueError("manubrio non trovato")


def stanza(scatole):
    """Pavimento, paratia, plancia... per una cabina che dentro non ha niente: una scatola [x0, x1, y0, y1, z0, z1] per pezzo, in metri."""
    bm = bmesh.new()
    for x0, x1, y0, y1, z0, z1 in scatole:
        m = Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1))
        bmesh.ops.create_cube(bm, size=1, matrix=m, calc_uvs=True)
    me = bpy.data.meshes.new("Interior_Stanza")
    bm.to_mesh(me)
    bm.free()
    me.materials.append(bpy.data.materials.new("Interior_Stanza"))
    o = bpy.data.objects.new("Interior_Stanza", me)
    bpy.context.scene.collection.objects.link(o)
    return o


def sedile_guida(ii, c):
    """Il sedile davanti a sinistra: le isole più grosse dietro al volante, dalla sua parte."""
    buoni = [i for i in ii if i.c[0] > 0.1 and i.d[0] < 0.8 and i.c[1] - c[1] < 1.0]
    if abs(c[0]) < 0.05:                                    # si guida in mezzo, su una panca: l'Ape
        buoni = [i for i in ii if abs(i.c[0]) < 0.05 and i.d[1] > 0.2]
    return max(buoni, key=lambda i: i.d[0] * i.d[1] * i.d[2]) if buoni else None


def interni_di(objs, nome_pezzo):
    return [o for o in objs if re.search(r"interior", nome_pezzo(o), re.I) or VOLANTE.search(nome_pezzo(o))]


class Scatola:
    """Una misura al posto di un'isola vera: le auto che non hanno sedili se li fanno dire dal JSON."""
    def __init__(self, x0, x1, y0, y1, z0, z1):
        self.lo, self.hi = np.array([x0, y0, z0], float), np.array([x1, y1, z1], float)
        self.c, self.d = (self.lo + self.hi) / 2, self.hi - self.lo


def arreda(objs, donatore, nome_pezzo, voce, cabina=False):
    """Mette nell'auto i sedili, la plancia e il volante del donatore. Ritorna gli oggetti dell'auto, con quelli nuovi.
    `voce`: "plancia": false tiene la sua; "sedile", "poggiatesta", "divano", "plancia" [x0, x1, y0, y1, z0, z1] in metri (lato di chi
    guida, l'altro è a specchio) per le auto che non hanno niente dentro: il loro interno si butta. "pulisci": {nome: scatola} toglie i
    pezzi staccati di un oggetto che stanno tutti in quella scatola. "volante": false tiene il suo; [x, y, z, raggio, gradi] lo mette dove
    non c'è. Nelle cabine si cambiano solo i sedili entro "file" metri dal volante (gli altri dei bus sono troppi), e lo zoccolo resta."""
    miei = [o for o in interni_di(objs, nome_pezzo) if "Shell" not in o.name]
    suoi = interni_di(donatore, nome_pezzo)
    vd = trova_volante(suoi, nome_pezzo)
    if isinstance(voce.get("volante"), list):
        *cm, rm, g = voce["volante"]
        vm = np.array(cm), rm, np.array([0, math.cos(math.radians(g)), math.sin(math.radians(g))]), []
    else:
        vm = trova_volante(miei, nome_pezzo)
    cd, rd, nd = vd[:3]
    sd = [i for o in suoi for i in isole(o)]
    sedd = [i for i in sd if e_sedile(i, cd)]
    davanti = sedile_guida(sedd, cd)
    testa = [i for i in sd if i is not davanti and i.lo[2] > davanti.hi[2] - 0.12 and abs(i.c[0] - davanti.c[0]) < 0.2
             and davanti.lo[1] < i.c[1] < davanti.hi[1] + 0.12 and i.d[0] < 0.4 and i.hi[2] < davanti.hi[2] + 0.32]
    divd = max((i for i in sedd if i.d[0] > 0.9), key=lambda i: i.tri, default=None)

    pulisci(objs, voce.get("pulisci", {}))
    sm = [i for o in miei for i in isole(o)]
    cm, rm, nm, via = vm
    via = [i for i in via]
    sedm = [i for i in sm if e_sedile(i, cm)]
    if cabina:
        sedm = [i for i in sedm if i.c[1] - cm[1] < voce.get("file", 1.25) and (i.d[0] > 0.34 or i.lo[2] > 0.9)]      # non gradini e bombole
        sedm = [i for i in sedm if not any(j.c[2] > i.hi[2] and j.d[1] > 0.3 and j.d[2] < 0.3 and all(j.lo[:2] - 0.02 < i.lo[:2]) and all(j.hi[:2] + 0.02 > i.hi[:2]) for j in sedm)]
    posti, divano = file_di_sedili(sedm, cm)
    a_mano = "sedile" in voce
    if a_mano:
        posti = []
        for lato in (1, -1):
            p = [Scatola(*(voce[k] if lato > 0 else (-voce[k][1], -voce[k][0], *voce[k][2:]))) for k in ("sedile", "poggiatesta") if k in voce]
            posti.append(p)
        divano = [Scatola(*voce["divano"])] if "divano" in voce else []
        via, sedm = [], sm
    nuovi = []

    def metti(ii, da, a, nome):
        for o in {i.o for i in ii}:
            n = stacca(o, [f for i in ii if i.o is o for f in i.facce], nome)
            a_misura(n, da, a)
            nuovi.append(n)
    for p in posti:
        corpo = p[:1] if a_mano else [i for i in p if i.d[0] >= 0.34 and (i.lo[2] < 0.66 or len(p) < 3)] or p
        metti([davanti], (davanti.lo, davanti.hi), scatola(corpo), "Interior_Sedile")
        su = [i for i in p if i not in corpo]
        if su and testa:
            lo, hi = scatola(su)
            l0, h0 = scatola([i for i in testa if i.d[0] > 0.15] or testa)
            metti(testa, (l0, h0), (lo, hi), "Interior_Poggiatesta")
    if divano:
        corpo = [i for i in divano if i.d[0] > 0.8]
        if divd is not None:
            metti([divd], (divd.lo, divd.hi), scatola(corpo), "Interior_Divano")
            for i in divano:
                if i not in corpo and testa:
                    metti(testa, scatola([x for x in testa if x.d[0] > 0.15] or testa), (i.lo, i.hi), "Interior_Poggiatesta")
        else:
            sedm = [i for i in sedm if i not in divano]
    # plancia: la mia scatola larga davanti al volante (con la palpebra degli strumenti), la sua ritagliata dal guscio
    pl = [i for i in sm if i.d[0] > 0.85 and i.c[1] < cm[1] + 0.1 and 0.55 < i.hi[2] < 1.25 and 0.08 < i.d[2] < 0.62 and 0.09 < i.d[1] < 0.75]
    if isinstance(voce.get("plancia"), list):
        pl = [Scatola(*voce["plancia"])]
    if pl and voce.get("plancia") is not False:
        lo, hi = scatola(pl)
        palp = [] if a_mano else [i for i in sm if i not in pl and i not in via and 0.15 < i.d[0] < 0.6 and i.c[0] > 0.1 and i.c[1] < cm[1] + 0.05 and i.hi[2] > hi[2] - 0.05]
        lo, hi = scatola(pl + palp)
        for o in suoi:
            if VOLANTE.search(nome_pezzo(o)):
                continue
            me = o.data
            ff = []
            for q in me.polygons:
                p = np.array([me.vertices[v].co[:] for v in q.vertices])
                if p[:, 1].max() < cd[1] + 0.16 and p[:, 2].min() > cd[2] - 0.36 and p[:, 2].max() < cd[2] + 0.22 and np.abs(p[:, 0]).max() < 0.74 \
                        and not (abs(q.normal.x) > 0.75 and np.abs(p[:, 0]).min() > 0.55):
                    ff.append(q.index)
            if len(ff) < 12:
                continue
            n = stacca(o, ff, "Interior_Plancia")
            p = np.array([v.co[:] for v in n.data.vertices if v.co.z > cd[2] - 0.3])
            a_misura(n, (p.min(0), p.max(0)), (lo, hi))
            nuovi.append(n)
            via += pl + palp
    if voce.get("volante") is False:
        via, vd = [i for i in via if i in pl], (*vd[:3], [])
    # volante: stesso centro, raggio e inclinazione
    ruota = Vector(nd).rotation_difference(Vector(nm)).to_matrix().to_4x4()
    m = Matrix.Translation(Vector(cm)) @ ruota @ Matrix.Scale(rm / rd, 4) @ Matrix.Translation(-Vector(cd))
    for o in {i.o for i in vd[3]}:
        n = stacca(o, [f for i in vd[3] if i.o is o for f in i.facce], "Interior_Steering_Wheel")
        n.data.transform(m)
        nuovi.append(n)
    tolte = {id(i) for i in via} | {id(i) for i in sedm}
    for o in miei:
        togli(o, [f for i in sm if i.o is o and id(i) in tolte for f in i.facce])
    for o in [o for o in miei if not o.data.polygons]:
        objs = [x for x in objs if x is not o]
        bpy.data.objects.remove(o, do_unlink=True)
    print(f"[abitacolo] posti {[len(p) for p in posti]}, divano {len(divano)}, poggiatesta {len(testa)}, plancia {len(pl)}, volante {np.round(cm, 2)} r {rm:.3f}")
    return objs + nuovi


def sedili(objs, nome_pezzo, mossa=None):
    """Le facce dei sedili passano a una copia del loro materiale col nome che finisce in STOFFA. mossa = (avanti, giù) in metri: i due
    sedili davanti scorrono come sul binario, quando l'originale è troppo lontano dal volante o troppo alto per una persona vera.
    Un terzo numero li riporta indietro senza che chi guida li segua: serve se la schiena buca uno schienale sottile."""
    dentro = interni_di(objs, nome_pezzo)
    v = trova_volante(dentro, nome_pezzo)
    if v is None:
        return None
    copie, n, guida, di_chi = {}, 0, [], []
    for o in dentro:
        if VOLANTE.search(nome_pezzo(o)):
            continue
        for i in isole(o):
            if not e_sedile(i, v[0]):
                continue
            guida.append(i)
            di_chi.append(o)
            n += i.tri
            for f in i.facce:
                p = o.data.polygons[f]
                src = o.data.materials[p.material_index]
                if src is None or src.name.endswith(STOFFA):
                    continue
                if src.name not in copie:
                    copie[src.name] = src.copy()
                    copie[src.name].name = src.name + STOFFA
                k = o.data.materials.find(src.name + STOFFA)
                if k < 0:
                    o.data.materials.append(copie[src.name])
                    k = len(o.data.materials) - 1
                p.material_index = k
    s = sedile_guida(guida, v[0])
    if s is not None:
        fila = [(o, i) for o, i in zip(di_chi, guida) if (i.d[0] < 0.8 or i is s) and abs(i.c[1] - s.c[1]) < 0.45]
        lo, hi = s.lo.copy(), s.hi.copy()
        if s.d[1] < 0.45 or s.d[2] < 0.45:                  # seduta e schienale staccati: il posto è tutti e due
            suoi = [i for _, i in fila if abs(i.c[0] - s.c[0]) < 0.14] or [s]
            lo, hi = np.min([i.lo for i in suoi], axis=0), np.max([i.hi for i in suoi], axis=0)
        if mossa:
            passo = Vector((0, -mossa[0], -mossa[1]))
            dietro = Vector((0, mossa[2] if len(mossa) > 2 else 0, 0))
            for o in {o for o, _ in fila}:
                inv = o.matrix_world.inverted()
                vv = {k for q, i in fila if q is o for f in i.facce for k in o.data.polygons[f].vertices}
                for k in vv:
                    o.data.vertices[k].co = inv @ (o.matrix_world @ o.data.vertices[k].co + passo + dietro)
            lo, hi = lo + np.array(passo), hi + np.array(passo)
    print(f"[abitacolo] sedili: {len(guida)} pezzi, {n} triangoli; volante {np.round(v[0], 2)} r {v[1]:.3f}")
    giu = [float(x) for x in np.round(lo, 3)] + [float(x) for x in np.round(hi, 3)] if s is not None else None
    posto = {"volante": [round(float(x), 3) for x in (*v[0], v[1], *v[2])], "sedile": giu}
    if mossa and len(mossa) > 2:
        posto["dietro"] = mossa[2]                          # Tools/posto_guida.py lo toglie: chi guida resta dov'era
    return posto


def volante_a_parte(interni, dati):
    """Corona, razze e mozzo escono dagli interni e diventano il pezzo "Volante", col perno al centro della corona: in gioco gira attorno al
    piantone ("piantone" in veicoli.json, gradi). Leve, piantone e cruscotto restano fermi. Le razze aperte di dietro hanno anche il rovescio:
    girando si vedono da ogni parte."""
    c, r, n = np.array(dati[:3]), dati[3], np.array(dati[4:]) / np.linalg.norm(dati[4:])
    suoi, aperte = [], set()
    for i in isole(interni):
        q = i.punti - c
        asse = q @ n
        if np.linalg.norm(q - np.outer(asse, n), axis=1).max() > r + 0.03 or asse.min() < -0.13 or not -0.035 < asse.max() < 0.08:
            continue
        suoi += i.facce
        lati = {}
        for f in i.facce:
            p = [tuple(np.round(interni.data.vertices[v].co, 4)) for v in interni.data.polygons[f].vertices]
            for k in range(len(p)):
                lati.setdefault(frozenset((p[k - 1], p[k])), []).append(f)
        if any(len(x) == 1 for x in lati.values()):
            aperte |= set(i.facce)
    if not suoi:
        return None
    v = interni.copy()
    v.data = interni.data.copy()
    v.name = v.data.name = "Volante"
    bpy.context.scene.collection.objects.link(v)
    bm = bmesh.new()
    bm.from_mesh(v.data)
    bm.faces.ensure_lookup_table()
    uv = bm.loops.layers.uv.active
    for f in [bm.faces[k] for k in sorted(aperte)]:
        nn = f.normal.copy()
        nuova = bm.faces.new([bm.verts.new(x.co - nn * 0.0006) for x in reversed(f.verts)])
        nuova.material_index = f.material_index
        if uv:
            for a, b in zip(nuova.loops, reversed(f.loops)):
                a[uv].uv = b[uv].uv
    tieni = set(suoi)
    bmesh.ops.delete(bm, geom=[f for k, f in enumerate(list(bm.faces)) if k not in tieni and k < len(interni.data.polygons)], context="FACES")
    bmesh.ops.delete(bm, geom=[x for x in bm.verts if not x.link_faces], context="VERTS")
    bm.to_mesh(v.data)
    bm.free()
    togli(interni, suoi)
    usati = {p.material_index for p in v.data.polygons}
    for k in range(len(v.data.materials) - 1, -1, -1):
        if k not in usati:
            v.data.materials.pop(index=k)
    v.data.transform(Matrix.Translation(-Vector(c)))
    v.location = Vector(c)
    print(f"[abitacolo] volante a parte: {sum(len(p.vertices) - 2 for p in v.data.polygons)} triangoli, {len(aperte)} facce col rovescio, piantone {math.degrees(math.asin(n[2])):.0f} gradi")
    return v


# ---- quello che si vede da dietro ---------------------------------------------------------------------------------------------------
# Unity non disegna le facce viste da dietro: la lamiera senza fodera, dietro a un vetro trasparente, è un buco da cui si vede la strada.

def albero(oggetti):
    vv, ff, chi = [], [], []
    for o in oggetti:
        base = len(vv)
        vv += [o.matrix_world @ v.co for v in o.data.vertices]
        for p in o.data.polygons:
            for k in range(1, len(p.vertices) - 1):
                ff.append((base + p.vertices[0], base + p.vertices[k], base + p.vertices[k + 1]))
                chi.append((o, p.index))
    return BVHTree.FromPolygons(vv, ff), chi


def vetro_chiaro(o):
    return o.name.startswith("Vetro") and any(m and m.name.startswith("vetro_auto_chiaro") for m in o.data.materials)


def viste_da_dietro(mesh, fitti=260, seme=1):
    """Raggi dagli occhi di chi passa, dalla telecamera e da chi guida, attraverso ogni vetro. Ritorna quanti raggi, e {(oggetto, faccia): [punti]}
    delle facce che dopo il vetro si vedono da dietro."""
    chiari = [o for o in mesh if vetro_chiaro(o)]
    vetri, _ = albero(chiari)
    pieni, chi = albero([o for o in mesh if not vetro_chiaro(o)])
    caso = np.random.default_rng(seme)
    punti = []
    for o in chiari:
        for p in o.data.polygons:
            a = [o.matrix_world @ o.data.vertices[v].co for v in p.vertices]
            for k in range(1, len(a) - 1):
                n = (a[k] - a[0]).cross(a[k + 1] - a[0]).length / 2 * fitti
                for _ in range(int(n) + int(caso.random() < n % 1)):
                    u, v = caso.random(), caso.random()
                    if u + v > 1:
                        u, v = 1 - u, 1 - v
                    punti.append(a[0] + (a[k] - a[0]) * u + (a[k + 1] - a[0]) * v)
    tutti, dietro = 0, {}
    lungo, largo = (max((abs((o.matrix_world @ Vector(c))[k]) for o in mesh for c in o.bound_box), default=0) for k in (1, 0))
    for alt, dist, n in ((1.65, 3.2, 14), (2.3, 5.0, 10), (1.1, 3.0, 8)):
        for k in range(n):
            g = 2 * math.pi * (k + 0.3) / n
            occhio = Vector((math.cos(g) * max(dist * 0.85, largo + 0.9), math.sin(g) * max(dist * 1.25, lungo + 0.9), alt))    # mai dentro a un bus
            for p in punti:
                d = p - occhio
                lontano = d.length
                d.normalize()
                primo = pieni.ray_cast(occhio, d)
                if primo[0] is not None and primo[3] < lontano - 0.01:
                    continue                            # davanti al vetro c'è già qualcosa
                v = vetri.ray_cast(occhio, d)
                if v[0] is None or v[3] < lontano - 0.02:
                    continue
                tutti += 1
                q, nn, f, _ = pieni.ray_cast(p - d * 0.009, d)
                if q is not None and nn.dot(d) > 0.02:
                    dietro.setdefault(chi[f], []).append(q)
    return tutti, dietro


def viste_da_dentro(mesh, fitti=5000, seme=1):
    """Come viste_da_dietro, ma con gli occhi di chi sta seduto: davanti a sinistra e a destra, e in mezzo dietro, due punti. I raggi che arrivano prima a un
    vetro non contano. Un punto da cui i vetri quasi non si vedono non è nell'abitacolo (il motore dietro di una sportiva) e si salta."""
    pieni, chi = albero(mesh)
    caso = np.random.default_rng(seme)
    tutti, dietro = 0, {}
    for x, y, da, al_piu in MEZZO["occhi"]:
        su = pieni.ray_cast(Vector((x, y, da)), Vector((0, 0, 1)), 1.6)
        if su[0] is None:                               # aperta di sopra
            continue
        occhio = Vector((x, y, min(su[0].z - 0.17, al_piu)))
        trovate, vetri = [], 0
        for d in caso.normal(size=(fitti, 3)):
            d = Vector(d).normalized()
            q, nn, f, _ = pieni.ray_cast(occhio, d)
            if q is None:
                continue
            if chi[f][0].name.startswith("Vetro"):
                vetri += 1
            elif nn.dot(d) > 0.02:
                trovate.append((chi[f], q))
        if vetri < fitti * 0.06:
            continue
        tutti += fitti
        for k, q in trovate:
            dietro.setdefault(k, []).append(q)
    return tutti, dietro


def al_cielo(tutto, di, centro, fuori):
    """Quanta parte del mondo davanti a una faccia è aria aperta (0-1). Dentro l'abitacolo è quasi zero: in ogni direzione c'è lamiera o vetro."""
    q = tutto.ray_cast(centro + fuori * 0.001, fuori, 0.01)
    da = centro + fuori * (0.001 if q[0] is not None and vetro_chiaro(di[q[2]][0]) else 0.01)      # la doppia pelle della lamiera non conta
    a = fuori.orthogonal().normalized()
    b = fuori.cross(a)
    n = 32
    libere = 0
    for k in range(n):                                  # sparse a girasole, più fitte di fronte
        r, g = math.sqrt((k + 0.5) / n) * 0.96, k * 2.39996
        d = a * (r * math.cos(g)) + b * (r * math.sin(g)) + fuori * math.sqrt(1 - r * r)
        libere += tutto.ray_cast(da, d)[0] is None
    return libere / n


def rientra(mesh):
    """I fogli piatti di dentro (rovescio del cofano, cielo, cappelliera, paratie) che bucano la lamiera curva e si vedono da fuori come
    triangoli scuri: i loro punti vanno in dentro quanto basta, al massimo 5 cm."""
    def nome(o, p):
        m = o.data.materials[p.material_index] if o.data.materials else None
        return m.name if m else ""
    def tetto(o, p):                                        # il tetto delle fuoristrada è un foglio solo, di plastica
        return p.area > 0.25 and (o.matrix_world.to_3x3() @ p.normal).z > 0.7 and (o.matrix_world @ p.center).z > 1.0 and nome(o, p).startswith("plastica")
    vv, ff = [], []
    for o in mesh:
        if o.name.startswith(("Scocca", "Porta", "DettagliScocca")):
            base = len(vv)
            vv += [o.matrix_world @ v.co for v in o.data.vertices]
            ff += [[base + v for v in p.vertices] for p in o.data.polygons if nome(o, p).startswith("vernice") or tetto(o, p)]
    if not ff:
        return
    lamiera = BVHTree.FromPolygons(vv, ff)
    tutto, _ = albero(mesh)
    mossi = set()
    for o in mesh:
        if not o.name.startswith(("Interni", "DettagliScocca", "Scocca")):
            continue
        M, R = o.matrix_world, o.matrix_world.to_3x3()
        Mi = M.inverted()
        for _ in range(3):
            spinta = {}
            for p in o.data.polygons:
                if not nome(o, p).startswith(("plastica_sotto", "fodera", "cielo", "interni")) or p.area < 0.004 or tetto(o, p):
                    continue
                n = (R @ p.normal).normalized()
                a = [M @ o.data.vertices[v].co for v in p.vertices]
                c = sum(a, Vector()) / len(a)
                passi = min(6, 1 + int(p.area ** 0.5 / 0.06))
                prove = [c] + [c.lerp(a[k].lerp(a[(k + 1) % len(a)], t / 3), min(s / passi, 0.995)) for k in range(len(a)) for t in range(3) for s in range(1, passi + 1)]
                for q in prove:
                    if q.z < 0.55:
                        continue
                    # Il foglio guarda in dentro e la lamiera non deve stargli davanti. Conta solo se dall'altra parte c'è il cielo: tanti
                    # cofani hanno anche la faccia di sotto, e i pezzi del motore che la guardano finirebbero spinti fuori.
                    dentro = n.dot(Vector((0, q.y * 0.6, MEZZO["centro"])) - q) > 0
                    fuori = -n if dentro else n
                    if tutto.ray_cast(q + fuori * 0.0015, fuori)[0] is not None:
                        continue
                    if not dentro and p.area < 0.25:                    # in fuori guardano anche guarnizioni e griglie: solo i fogli grandi
                        continue
                    verso = -fuori
                    x, nn, _, d = lamiera.ray_cast(q, verso, 0.05)
                    if x is None or nn.dot(verso) > -0.5:
                        continue
                    for v in p.vertices:
                        if d + 0.006 > spinta.get(v, (0, None))[0]:
                            spinta[v] = (d + 0.006, verso)
            if not spinta:
                break
            for v, (d, verso) in spinta.items():
                o.data.vertices[v].co = Mi @ (M @ o.data.vertices[v].co + verso * min(d, 0.05))
                mossi.add((o.name, v))
    print(f"[abitacolo] fogli che bucavano la lamiera: {len(mossi)} punti rientrati")


def fodera_mancante(mesh, materiale):
    """Alle facce viste da dietro si dà il rovescio: la stessa faccia girata, del colore della fodera. Sta a mezzo
    millimetro: più in dentro, fra un pezzo e l'altro restano fessure; così vicine non sfarfallano, perché di ogni coppia se ne disegna una."""
    scura, chiara = materiale("fodera_retro", (0.075, 0.075, 0.08)), materiale("fodera_cielo_retro", (0.52, 0.51, 0.48))
    tutto, di = albero(mesh)
    n = 0
    for giro in range(3):                               # chiuso un buco se ne vede un altro più in là
        _, dietro = viste_da_dietro(mesh, 420, giro + 1)
        per = {}
        for (o, f) in {**dietro, **viste_da_dentro(mesh, 8000, giro + 1)[1]}:
            if o.name != "Volante":                        # il suo ce l'ha già: volante_a_parte
                per.setdefault(o, set()).add(f)
        if not per:
            break
        for o, ff in per.items():
            me = o.data
            base = len(me.materials)
            me.materials.append(scura)
            me.materials.append(chiara)
            bm = bmesh.new()
            bm.from_mesh(me)
            bm.faces.ensure_lookup_table()
            for v in [bm.faces[f] for f in sorted(ff)]:
                nn = v.normal.copy()
                fuori = (o.matrix_world.to_3x3() @ -nn).normalized()
                centro = o.matrix_world @ v.calc_center_median()
                if al_cielo(tutto, di, centro, fuori) > 0.3:
                    continue                            # il rovescio guarderebbe il cielo: sarebbe una macchia nera sulla carrozzeria
                x = tutto.ray_cast(centro + fuori * 0.02, -fuori, 0.035)
                in_fuori = fuori.dot(centro - Vector((0, centro.y * 0.6, MEZZO["centro"]))) > 0
                if in_fuori and x[0] is not None and x[1].dot(fuori) > 0.5 and not vetro_chiaro(di[x[2]][0]):
                    continue                            # da quella parte la lamiera c'è già, un dito più in là: è il sotto di una fascia
                nuova = bm.faces.new([bm.verts.new(x.co - nn * 0.0006) for x in reversed(v.verts)])
                nuova.material_index = base + (1 if (o.matrix_world.to_3x3() @ nn).z > 0.5 and (o.matrix_world @ v.calc_center_median()).z > MEZZO["cielo"] else 0)
                n += len(v.verts) - 2
            bm.to_mesh(me)
            bm.free()
    print(f"[abitacolo] rovesci aggiunti: {n} triangoli")


def schegge(mesh, materiale, posto):
    """Solo per i mezzi con la "cabina", dopo fodera_mancante: le facce piccole che quella salta (coi raggi sparsi non le trova, o crede che guardino fuori
    perché hanno il parabrezza a un dito) da seduti sono schegge di cielo alla base del parabrezza e attorno ai finestrini. Qui lo sguardo passa al
    setaccio tutto quello che c'è attorno, e dove esce di fuori attraverso una faccia girata le si dà il rovescio."""
    scura = materiale("fodera_retro", (0.075, 0.075, 0.08))
    x, y, z = posto["volante"][:3]
    dietro = min(y + 0.72, posto["sedile"][4] - 0.15 if posto.get("sedile") else 9)      # più indietro la testa sarebbe nello schienale
    posti = [(cx, cy, alta) for cx in (x, 0.0, -x) for cy in (dietro - 0.3, dietro - 0.15, dietro) for alta in (0.0, 0.25, 0.5, 0.75, 1.0)]
    caso = np.random.default_rng(3)
    direzioni = [Vector((math.sin(a) * math.cos(b), math.cos(a) * math.cos(b), math.sin(b)))
                 for b in np.radians(np.arange(-50, 50, 1.1)) for a in np.radians(np.arange(0, 360, 1.1))]
    n, lasciate = 0, set()
    for _ in range(4):
        tutto, di = albero(mesh)
        per = {}
        for cx, cy, alta in posti:
            su = tutto.ray_cast(Vector((cx, cy, z)), Vector((0, 0, 1)), 1.6)
            if su[0] is None:
                continue
            sotto_il_tetto = min(su[0].z - 0.17, z + 0.75)
            occhio = Vector((cx, cy, sotto_il_tetto + (min(z + 0.18, sotto_il_tetto - 0.3) - sotto_il_tetto) * alta))
            giro = Matrix.Rotation(caso.uniform(-0.02, 0.02), 3, "X") @ Matrix.Rotation(caso.uniform(-0.02, 0.02), 3, "Z")      # ogni occhio i suoi raggi
            for d in (giro @ d for d in direzioni):
                q, prima = occhio, None
                for _ in range(30):
                    p, nn, f, _ = tutto.ray_cast(q, d)
                    if p is None:
                        if prima:
                            per.setdefault(prima[0], set()).add(prima[1])
                        break
                    if not di[f][0].name.startswith("Vetro"):       # il vetro continua sotto il bordo della lamiera: si guarda anche di là
                        if nn.dot(d) < 0:
                            break
                        prima = prima or di[f]
                    q = p + d * 1e-4
        fatte = 0
        for o, ff in per.items():
            R = o.matrix_world.to_3x3()
            buone = []
            for f in sorted(ff):
                p = o.data.polygons[f]
                centro, verso = o.matrix_world @ p.center, (R @ -p.normal).normalized()
                aperta = sum(tutto.ray_cast(centro + verso * 0.001, d)[0] is None for d in direzioni[::31] if d.dot(verso) > 0.1)
                if o.name == "Volante" or aperta > 0.15 * len(direzioni[::31]) / 2:
                    lasciate.add((o.name, f))                   # dall'altra parte c'è l'aria aperta: il rovescio sarebbe una macchia sulla carrozzeria
                else:
                    buone.append(f)
            if not buone:
                continue
            me = o.data
            me.materials.append(scura)
            bm = bmesh.new()
            bm.from_mesh(me)
            bm.faces.ensure_lookup_table()
            for v in [bm.faces[f] for f in buone]:
                nn = v.normal.copy()
                nuova = bm.faces.new([bm.verts.new(x.co - nn * 0.0006) for x in reversed(v.verts)])
                nuova.material_index = len(me.materials) - 1
                fatte += len(v.verts) - 2
            bm.to_mesh(me)
            bm.free()
        n += fatte
        if not fatte:
            break
    print(f"[abitacolo] schegge chiuse: {n} triangoli, lasciate {len(lasciate)}")
