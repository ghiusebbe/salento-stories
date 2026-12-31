"""
Le verniciature dell'officina: due colori e strisce, stese dal "sarto" (Modelli/tuning.py) sulle linee vere di ogni auto.
Progetto: Docs/Salento/OFFICINA_PEZZI.md, "Verniciature".

Ogni disegno è una sagoma in due viste, di lato e dall'alto, proiettata sulla sola lamiera verniciata: vetri, fari e paraurti
neri restano fuori da soli. Nella sagoma non ci sono colori ma la distanza dal bordo (0,5 = bordo, +-4 cm): il bordo resta netto
anche con pochi punti, e il filetto che lo segue si ricava dalla stessa immagine.

    blender -b --python Modelli/verniciature.py -- misure 428 549
    blender -b --python Modelli/verniciature.py -- esporta [id...]     # senza id: tutte le auto; scrive i file per il gioco
    blender -b --python Modelli/verniciature.py -- render <cartella> <disegno> <id> <r,g,b> <r,g,b> [dietro|fianco|davanti] [bozza]
"""
import json
import os
import sys

import bpy
import numpy as np
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tuning  # noqa: E402
import vernici_officina  # noqa: E402
import veicoli_lontani  # noqa: E402

LUNGO, ALTO, LARGO = 512, 256, 256        # punti della sagoma: lungo l'auto, in altezza, in larghezza
CALCE = (237, 237, 233)                   # il bianco del filetto sul bordo
SFUMA = 0.04                              # metri fra il bordo e il valore estremo


class Linee:
    """Le linee dell'auto su cui si appoggiano i disegni."""

    def __init__(self, auto):
        self.auto = auto
        tutti = [p for n in ("Scocca", "ParaurtiAnt", "ParaurtiPost", "Porta0", "Porta1") if n in auto.pezzi for p in auto._punti(n)]
        self.y0, self.y1 = min(p.y for p in tutti) - 0.03, max(p.y for p in tutti) + 0.03
        xs = [p.x for p in auto._punti("Scocca")]
        self.mezzo = (min(xs) + max(xs)) / 2          # qualche modello non è centrato
        self.mezza = (max(xs) - min(xs)) / 2
        self.z1 = max(p.z for p in tutti) + 0.03
        self.ys = np.linspace(self.y0, self.y1, LUNGO)
        self._cintura()
        self._spalla()
        ruote = [np.array(auto._punti(f"Ruota{k}")) for k in range(4)]
        assi = sorted(float((r[:, 1].min() + r[:, 1].max()) / 2) for r in ruote)
        self.asse_ant, self.asse_post = (assi[0] + assi[1]) / 2, (assi[2] + assi[3]) / 2
        self.raggio = float(np.mean([np.ptp(r[:, 2]) for r in ruote])) / 2
        self.sotto_porta = float(np.percentile([p.z for p in auto._punti("Porta0")], 2))

    def _cintura(self):
        """La linea sotto i finestrini (retta), l'angolo basso del parabrezza e dove il tetto finisce dietro."""
        a = self.auto
        punti = []
        for n in a.pezzi:
            if n.startswith("Vetro_Lato"):
                for k in a.isole(n):
                    if np.ptp(k[:, 1]) > 0.18:
                        basso = k[k[:, 2] < k[:, 2].min() + 0.35 * np.ptp(k[:, 2])]
                        for lato in (basso[:, 1] < basso[:, 1].mean(), basso[:, 1] >= basso[:, 1].mean()):
                            if lato.any():
                                q = basso[lato]
                                punti.append(q[q[:, 2].argmin()])
        if "Vetro_Parabrezza" in a.pezzi:
            par = np.array(a._punti("Vetro_Parabrezza"))
            largo = np.abs(par[:, 0] - self.mezzo)
            self.vetro_ant, self.base_vetro = float(par[largo > 0.85 * largo.max()][:, 1].min()), float(par[:, 1].min())
        else:                                          # parabrezza unito alla scocca: comincia dove finisce il cofano
            y = min(q[1] for q in punti)
            while a.quota(self.mezzo + 0.6 * self.mezza, y) is None or a.quota(self.mezzo + 0.6 * self.mezza, y) > min(q[2] for q in punti) + 0.04:
                y -= 0.02
            self.vetro_ant = self.base_vetro = float(y)
        if punti:
            p = np.array(punti)
            m, q = np.polyfit(p[:, 1], p[:, 2], 1) if np.ptp(p[:, 1]) > 0.5 else (0.0, p[:, 2].min())
            q = min(q, float((p[:, 2] - m * p[:, 1]).min()) + 0.03)
        else:
            m, q = 0.0, float(par[:, 2].min())           # senza finestrini: la base del parabrezza
        self.cint = m * self.ys + q - 0.012
        # il tetto dietro finisce dove la lamiera scende sotto la cintura (baule) o dove finisce l'auto (portellone)
        self.tetto_fine = self.y1
        for y in np.arange(a.fine_tetto, a.coda, 0.02):
            zz = [z for z in (a.quota(self.mezzo + s * f * self.mezza, float(y)) for s in (-1, 1) for f in (0.45, 0.60)) if z]
            if zz and max(zz) < m * y + q + 0.03:
                self.tetto_fine = float(y)
                break
        # baule o cassone più alti della cintura: ci si ferma all'angolo basso del lunotto, o dietro la cabina
        if a.forma() == "cassone":
            for y in np.arange(self.vetro_ant + 0.6, a.coda, 0.02):
                z = a.quota(self.mezzo + 0.5 * self.mezza, float(y))
                if z and z < a.tetto - 0.30:
                    self.tetto_fine = min(self.tetto_fine, float(y) + 0.02)
                    break
        elif a.baule:
            ripiano = a.baule[0]
            if "Vetro_Lunotto" in a.pezzi:
                lun = np.array(a._punti("Vetro_Lunotto"))
                largo = np.abs(lun[:, 0] - self.mezzo)
                ripiano = min(ripiano, float(lun[largo > 0.8 * largo.max()][:, 1].max()) + 0.03)
            self.tetto_fine = min(self.tetto_fine, ripiano)

    def _spalla(self):
        """La quota dove la fiancata comincia a girare verso l'alto, lungo tutta l'auto."""
        a, fuori = self.auto, []
        for y, c in zip(self.ys, self.cint):
            righe = []
            for z in np.arange(0.35, c, 0.02):
                p = a.muso_intero.ray_cast(Vector((self.mezzo + 3, float(y), float(z))), Vector((-1, 0, 0)))[0]
                if p and p.x > self.mezzo + 0.3:
                    righe.append((float(z), p.x - self.mezzo))
            if not righe:
                fuori.append(np.nan)
                continue
            piu = max(x for _, x in righe)
            fuori.append(max(z for z, x in righe if x > piu - 0.05))
        s = np.array(fuori)
        buoni = ~np.isnan(s)
        s = np.interp(self.ys, self.ys[buoni], s[buoni])
        n = 25                                         # la mediana toglie maniglie, frecce e passaruota; la media liscia
        s = np.array([np.median(s[max(0, i - n):i + n + 1]) for i in range(LUNGO)])
        t = np.linspace(-1, 1, LUNGO)                  # una curva sola dal muso alla coda: sui parafanghi tondi farebbe le onde
        s = np.polyval(np.polyfit(t, s, 2), t)
        self.spalla = np.minimum(s, self.cint - 0.045)


# ---- disegni: ognuno dà la distanza dal bordo (positiva dentro), in metri ------------------------------
def sopra_linea(l, z, linea):
    return (z - linea) / np.sqrt(1 + np.gradient(linea, l.ys) ** 2)


def tetto(l, y, z):
    """Tetto e montanti di un altro colore, fino alla linea dei finestrini."""
    return np.minimum(sopra_linea(l, z, l.cint), np.minimum(y - l.vetro_ant - 0.004, l.tetto_fine - y))


def due_toni(l, y, z):
    """Sopra la spalla un colore, sotto un altro: cofano, tetto e baule insieme."""
    return sopra_linea(l, z, l.spalla)


def fascia_bassa(l, y, z):
    """La parte bassa di un altro colore, paraurti compresi."""
    return max(l.raggio * 2 * 0.72, l.sotto_porta + 0.17) - z


def filetto(l, y, z):
    """Una riga sottile poco sotto la spalla, dal muso alla coda, con una riga più fine sotto."""
    d = sopra_linea(l, z, l.spalla - 0.035)
    return np.maximum(0.007 - np.abs(d), 0.003 - np.abs(d + 0.018))


def banda(l, y, z):
    """Banda bassa fra le ruote, con la riga sottile sopra."""
    b = l.sotto_porta + 0.045
    d = np.maximum(0.05 - np.abs(z - b - 0.05), 0.008 - np.abs(z - b - 0.128))
    return np.minimum(d, np.minimum(y - l.asse_ant, l.asse_post - y))


def strisce(l, y, x):
    """Due strisce da corsa dal muso alla coda."""
    w = l.mezza * 0.115
    return w - np.abs(np.abs(x) - w - 0.028)


def striscia_storta(l, y, x):
    """Una striscia larga dalla parte di chi guida, con la riga sottile accanto."""
    w = l.mezza * 0.13
    c = l.mezza * 0.36
    return np.maximum(w - np.abs(x - c), 0.012 - np.abs(x - c + w + 0.040))


def cofano(l, y, x):
    """Riquadro scuro sul cofano, come sulle auto da rally: non abbaglia chi guida."""
    a, b = l.auto.muso + 0.16, l.base_vetro - 0.05
    m, r = (a + b) / 2, 0.09
    largo = l.mezza * (0.56 + 0.14 * (y - a) / max(0.2, b - a))
    dx, dy = np.abs(x) - (largo - r), np.abs(y - m) - ((b - a) / 2 - r)
    return r - (np.hypot(np.maximum(dx, 0), np.maximum(dy, 0)) + np.minimum(np.maximum(dx, dy), 0))


NO = {"541": ("tetto",), "425": ("filetto",)}          # motore dietro: il tetto finirebbe sulla coda; furgone: la riga s'inarca
ABBASTANZA = {"fascia_bassa": 0.5, "cofano": 0.4}       # metri quadri: sotto, il disegno quasi non si vede (plastica nera, cofano corto)
CORSA_D_EPOCA = {"401", "402", "474", "546", "547"}      # d'epoca, ma le strisce le hanno portate davvero
#           nome            sagoma          vista     solo fianchi  filetto chiaro lungo il bordo (metri)
DISEGNI = {"tetto": (tetto, "lato", False, 0.0),
           "due_toni": (due_toni, "lato", False, 0.010),
           "fascia_bassa": (fascia_bassa, "lato", False, 0.007),
           "filetto": (filetto, "lato", True, 0.0),
           "banda": (banda, "lato", True, 0.0),
           "strisce": (strisce, "alto", False, 0.0),
           "striscia_storta": (striscia_storta, "alto", False, 0.0),
           "cofano": (cofano, "alto", False, 0.0)}


def scelti(auto):
    """I disegni che stanno bene a quest'auto, dal più adatto."""
    if tuning.di_servizio(auto.id):
        return []
    tema, forma, g = auto.tema(), auto.forma(), auto.grinta()[0]
    if tema == "epoca":
        nomi = ["due_toni", "tetto", "fascia_bassa"] + (["strisce"] if g >= 0 or auto.id in CORSA_D_EPOCA else [])
    elif tema == "fuoristrada":
        nomi = ["tetto", "fascia_bassa", "cofano"]
    elif tema == "famiglia":
        nomi = ["fascia_bassa", "tetto", "filetto"]
    elif tema == "elegante":
        nomi = ["due_toni", "fascia_bassa", "filetto"]
    elif tuning.DATI[auto.id]["classe"] == "supercar":
        nomi = ["strisce", "striscia_storta", "banda"]
    else:
        nomi = ["strisce", "tetto", "striscia_storta", "banda", "cofano"]
    l = Linee(auto)
    return [n for n in nomi if n not in NO.get(auto.id, ()) and not (n == "tetto" and forma == "aperta") and area(l, n) > ABBASTANZA.get(n, 0)]


def sagoma(l, nome):
    """L'immagine della sagoma, valori 0-1: righe = altezza dal basso (vista di lato) o x crescente (dall'alto)."""
    f, vista, _, _ = DISEGNI[nome]
    altra = np.linspace(0, l.z1, ALTO) if vista == "lato" else np.linspace(-l.mezza - 0.05, l.mezza + 0.05, LARGO)
    y, q = np.meshgrid(l.ys, altra)
    return np.clip(0.5 + f(l, y, q) / (2 * SFUMA), 0, 1)


def area(l, nome):
    """Metri quadri di lamiera, vista da fuori, che il disegno colora."""
    s, (_, vista, fianchi, _), tot = sagoma(l, nome), DISEGNI[nome], 0.0
    for n in ("Scocca", "ParaurtiAnt", "ParaurtiPost", "Porta0", "Porta1"):
        if n not in l.auto.pezzi:
            continue
        o = l.auto.pezzi[n]
        for p in o.data.polygons:
            m = o.material_slots[p.material_index].material
            if not m or not m.name.startswith(tuning.VERNICE):
                continue
            c, d = o.matrix_world @ p.center, (o.matrix_world.to_3x3() @ p.normal).normalized()
            fuori = Vector((c.x - l.mezzo, 0, c.z - 0.5))
            if d.z < -0.5 or d.dot(fuori) < 0 or (fianchi and abs(d.x) < 0.6):      # il sotto e i bordi interni non contano
                continue
            a = (c.y - l.y0) / (l.y1 - l.y0)
            b = c.z / l.z1 if vista == "lato" else (c.x - l.mezzo + l.mezza + 0.05) / (2 * l.mezza + 0.1)
            if s[min(s.shape[0] - 1, max(0, int(b * s.shape[0]))), min(LUNGO - 1, max(0, int(a * LUNGO)))] > 0.5:
                tot += p.area * o.matrix_world.to_scale().x ** 2
    return tot


def vernicia(l, nome, uno, due, filo=(0.85, 0.85, 0.82)):
    """Il materiale "vernice" dell'auto col disegno, come lo farà il gioco."""
    s = sagoma(l, nome)
    _, vista, fianchi, riga = DISEGNI[nome]
    im = bpy.data.images.new("sagoma_" + nome, s.shape[1], s.shape[0], float_buffer=True, is_data=True)
    px = np.ones((*s.shape, 4), dtype=np.float32)
    px[..., :3] = s[..., None]
    im.pixels.foreach_set(px.ravel())
    for m in bpy.data.materials:
        if not (m.name.startswith(tuning.VERNICE) and m.use_nodes):
            continue
        nt = m.node_tree
        nodo = lambda tipo, **k: _nodo(nt, tipo, **k)
        b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Roughness"].default_value = 0.35
        geo, sep, com, tex = nodo("NewGeometry"), nodo("SeparateXYZ"), nodo("CombineXYZ"), nodo("TexImage")
        tex.image, tex.extension, tex.interpolation = im, "EXTEND", "Linear"
        nt.links.new(geo.outputs["Position"], sep.inputs[0])

        def scala(uscita, a, z):
            r = nodo("MapRange", clamp=False)
            r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = a, z
            nt.links.new(sep.outputs[uscita], r.inputs["Value"])
            return r.outputs[0]
        nt.links.new(scala("Y", l.y0, l.y1), com.inputs[0])
        nt.links.new(scala("Z", 0, l.z1) if vista == "lato" else scala("X", l.mezzo - l.mezza - 0.05, l.mezzo + l.mezza + 0.05), com.inputs[1])
        nt.links.new(com.outputs[0], tex.inputs[0])

        def passo(basso, alto):
            r = nodo("MapRange")
            r.inputs["From Min"].default_value, r.inputs["From Max"].default_value = basso, alto
            nt.links.new(tex.outputs[0], r.inputs["Value"])
            return r.outputs[0]
        fine = 0.0015 / (2 * SFUMA)
        dentro = passo(0.5 - fine, 0.5 + fine)
        if fianchi:
            sn, ab, gt, mu = nodo("SeparateXYZ"), nodo("Math", operation="ABSOLUTE"), nodo("Math", operation="GREATER_THAN"), nodo("Math", operation="MULTIPLY")
            nt.links.new(geo.outputs["Normal"], sn.inputs[0])
            nt.links.new(sn.outputs[0], ab.inputs[0])
            nt.links.new(ab.outputs[0], gt.inputs[0])
            gt.inputs[1].default_value = 0.6
            nt.links.new(gt.outputs[0], mu.inputs[0])
            nt.links.new(dentro, mu.inputs[1])
            dentro = mu.outputs[0]
        mix = nodo("Mix", data_type="RGBA")
        mix.inputs[6].default_value, mix.inputs[7].default_value = (*uno, 1), (*due, 1)
        nt.links.new(dentro, mix.inputs[0])
        colore = mix.outputs[2]
        if riga:                              # il filetto sta subito fuori dal bordo
            r = riga / (2 * SFUMA)
            su, mm, meno = passo(0.5 - r - fine, 0.5 - r + fine), nodo("Mix", data_type="RGBA"), nodo("Math", operation="SUBTRACT")
            nt.links.new(su, meno.inputs[0])
            nt.links.new(dentro, meno.inputs[1])
            nt.links.new(meno.outputs[0], mm.inputs[0])
            nt.links.new(colore, mm.inputs[6])
            mm.inputs[7].default_value = (*filo, 1)
            colore = mm.outputs[2]
        nt.links.new(colore, b.inputs["Base Color"])


def per_il_gioco(l, nome):
    """Un disegno nel formato di Tools/vernici_officina.py."""
    _, vista, fianchi, riga = DISEGNI[nome]
    foglio = np.round(sagoma(l, nome) * 255).astype(np.uint8).tobytes()
    return {"nome": nome, "segni": (vernici_officina.LATO if vista == "lato" else vernici_officina.ALTO) | (vernici_officina.SOLO_FIANCHI if fianchi else 0),
            "riga": riga / (2 * SFUMA), "terzo": CALCE, "lato": [foglio] if vista == "lato" else [], "alto": [foglio] if vista == "alto" else []}


def posto(l):
    """Dal centro delle ruote, nelle coordinate del gioco, ai fogli (il primo e l'ultimo punto cadono a metà del loro quadretto)."""
    c = sum((l.auto.pezzi[f"Ruota{k}"].matrix_world.translation for k in range(4)), Vector()) / 4

    def retta(q, m, punti):
        return ((q * (punti - 1) + 0.5) / punti, m * (punti - 1) / punti)
    lungo, largo = l.y1 - l.y0, 2 * l.mezza + 0.1
    return (*retta((c.y - l.y0) / lungo, -1 / lungo, LUNGO), *retta(c.z / l.z1, 1 / l.z1, ALTO), *retta((c.x - l.mezzo + largo / 2) / largo, -1 / largo, LARGO))


def esporta(ids):
    for i in ids:
        auto = tuning.Auto(i)
        nomi = scelti(auto)
        if not nomi:
            continue
        l = Linee(auto)
        path = os.path.join(vernici_officina.USCITA, i + ".bytes")
        os.makedirs(vernici_officina.USCITA, exist_ok=True)
        vernici_officina.scrivi(path, veicoli_lontani.impronta(os.path.join(tuning.VEICOLI, i + ".fbx")), posto(l), LUNGO, ALTO, [per_il_gioco(l, n) for n in nomi])
        veicoli_lontani.scrivi_meta(path)
        print("ESPORTA", i, *nomi, os.path.getsize(path) // 1024, "KB", flush=True)
    veicoli_lontani.scrivi_meta(vernici_officina.USCITA)


def _nodo(nt, tipo, **k):
    n = nt.nodes.new("ShaderNode" + tipo)
    for a, v in k.items():
        setattr(n, a, v)
    return n


def main():
    arg = sys.argv[sys.argv.index("--") + 1:]
    if arg[0] == "misure":
        for i in arg[1:]:
            l = Linee(tuning.Auto(i))
            print("MISURE", i, f"mezzo {l.mezzo:.2f} vetro {l.vetro_ant:.2f} (base {l.base_vetro:.2f}) tetto fino a {l.tetto_fine:.2f} di {l.y1:.2f} | cintura {l.cint[0]:.2f}..{l.cint[-1]:.2f}"
                  f" spalla {l.spalla[20]:.2f} {l.spalla[LUNGO // 2]:.2f} {l.spalla[-20]:.2f} | assi {l.asse_ant:.2f} {l.asse_post:.2f} raggio {l.raggio:.2f} porta {l.sotto_porta:.2f}")
    elif arg[0] == "esporta":
        esporta(arg[1:] or [r["id"] for r in json.load(open(tuning.SCELTE, encoding="utf-8")) if not tuning.di_servizio(r["id"])])
    elif arg[0] == "render":
        cartella, nome, ident = arg[1:4]
        uno, due = (tuple(float(c) for c in a.split(",")) for a in arg[4:6])
        auto = tuning.Auto(ident)
        vernicia(Linee(auto), nome, uno, due)
        viste = [v for v in ("dietro", "fianco", "davanti") if v in arg] or ("davanti",)
        tuning.render(auto, os.path.join(cartella, f"{nome}_{ident}"), None, None, viste)


if __name__ == "__main__":
    main()
