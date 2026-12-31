using System.Collections.Generic;
using Salento.Geo;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Le rotatorie delle strade fra un paese e l'altro (rotatorie.json, da Tools/rotatorie.py). Le strade di strade.json passano ancora
    /// per il centro: qui si interrompono a "taglio" metri, e in mezzo ci sono asfalto, isole e corsie a senso unico.
    /// Quelle dentro i paesi sono in OsmTownBuilder.Isole.cs.
    /// </summary>
    public static class Rotatorie
    {
        [System.Serializable]
        public class Braccio
        {
            public string strada, tipo;
            /// <summary>Dove la strada si ferma, e quanto è larga lì.</summary>
            public float x, z, larga;
            /// <summary>Le corsie (x, z) dalla strada all'anello e dall'anello alla strada; nelle rampe ce n'è una sola.</summary>
            /// <summary>tipo "cieca": la terra battuta della stradina che finisce nei campi.</summary>
            public List<float> sterrata = new List<float>();
            public List<float> entra = new List<float>(), esce = new List<float>();
        }

        [System.Serializable]
        public class Rotatoria
        {
            public float x, z, raggio, taglio;
            public List<float> asfalto = new List<float>(), banchina = new List<float>(), anello = new List<float>();
            public List<OsmIsola> isole = new List<OsmIsola>();
            public List<Braccio> bracci = new List<Braccio>();
            public Vector3 Centro => new Vector3(x, 0f, z);
        }

        [System.Serializable] class Elenco { public List<Rotatoria> rotatorie = new List<Rotatoria>(); }

        const float Larga = 8f;                    // la carreggiata che gira (ANELLO in Tools/rotatorie.py)
        const float SvasoLargo = 13f;              // un imbocco con le due corsie e lo spartitraffico
        const float VelocitaAnello = 8f, VelocitaImbocco = 10f;

        static List<Rotatoria> s_tutte;

        public static List<Rotatoria> Tutte
        {
            get
            {
                if (Gym.Attiva) return s_nessuna;
                if (s_tutte != null) return s_tutte;
                var ta = Resources.Load<TextAsset>("Salento/rotatorie");
                return s_tutte = ta != null ? JsonUtility.FromJson<Elenco>(ta.text).rotatorie : new List<Rotatoria>();
            }
        }
        static readonly List<Rotatoria> s_nessuna = new List<Rotatoria>();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() => s_tutte = null;

        static List<Vector3> Punti(List<float> v)
        {
            var o = new List<Vector3>(v.Count / 2);
            for (int i = 0; i + 1 < v.Count; i += 2) o.Add(new Vector3(v[i], 0f, v[i + 1]));
            return o;
        }

        static float Distanza(Rotatoria r, Vector3 p) => new Vector2(p.x - r.x, p.z - r.z).magnitude;

        /// <summary>Lì la segnaletica della strada si interrompe: c'è quella della rotatoria.</summary>
        public static bool Dentro(Vector3 p)
        {
            foreach (var r in Tutte) if (Distanza(r, p) < r.taglio) return true;
            return false;
        }

        // ---- la geometria

        public static void Costruisci(SalentoWorld world, MeshBatcher piano, MeshBatcher solido, SalentoMaterials mats)
        {
            var lib = OsmTownBuilder.Lib(mats);
            var ulivi = lib.Variants("ulivo_").FindAll(n => !n.Contains("secco"));
            foreach (var r in Tutte)
            {
                OsmTownBuilder.Flat(piano.Get(mats.Pietrisco), Punti(r.banchina), 0.027f);
                // un paio di millimetri sopra le strade che ci arrivano: alla stessa quota sfarfallano
                OsmTownBuilder.Flat(piano.Get(mats.AsfaltoNuovo), Punti(r.asfalto), 0.042f);
                foreach (var b in r.bracci)
                    if (b.sterrata.Count > 3) piano.Get(mats.Sterrato).AddRibbon(Punti(b.sterrata), b.larga - 1f, 0.033f);
                foreach (var isola in r.isole)
                {
                    OsmTownBuilder.Isola(world, isola, Punti(isola.points), Punti(isola.erba), solido, piano, mats);
                    foreach (var p in Punti(isola.alberi))
                    {
                        if (ulivi.Count == 0) break;
                        int k = Mathf.Abs(Mathf.RoundToInt(p.x * 7.3f + p.z * 3.1f));
                        lib.Add(ulivi[k % ulivi.Count], solido, piano, p + Vector3.up * OsmTownBuilder.AltMarc, k % 360, 0.8f + k % 5 * 0.06f);
                    }
                }
            }
        }

        /// <summary>Anelli e imbocchi come strade, per chi chiede quanto è lontano l'asfalto (alberi, muretti dei campi, pali).</summary>
        internal static IEnumerable<(RoadData road, List<Vector2> line)> Ingombri()
        {
            var anello = new RoadData { id = "rotatoria", width = Larga + 2f };
            var imbocco = new RoadData { id = "rotatoria", width = SvasoLargo };
            foreach (var r in Tutte)
            {
                yield return (anello, Giro(r).ConvertAll(p => new Vector2(p.x, p.z)));
                foreach (var b in r.bracci)
                {
                    var da = new Vector2(b.x, b.z);
                    var c = new Vector2(r.x, r.z);
                    if (b.sterrata.Count > 3) yield return (new RoadData { id = "rotatoria", width = b.larga }, new List<Vector2> { new Vector2(b.sterrata[2], b.sterrata[3]), da });
                    yield return (imbocco, new List<Vector2> { da, c + (da - c).normalized * (r.raggio - Larga * 0.5f) });
                }
            }
        }

        static List<Vector3> Giro(Rotatoria r)
        {
            var o = Punti(r.anello);
            if (o.Count > 0) o.Add(o[0]);
            return o;
        }

        // ---- le linee: le strade si fermano agli imbocchi

        /// <summary>I pezzi della linea fuori dalle rotatorie. tagliato: quel capo sta su un imbocco (nel punto esatto dove comincia la corsia).</summary>
        public static List<(List<Vector3> linea, bool daTagliato, bool aTagliato)> Spezza(List<Vector3> linea) => Spezza(linea, false);

        static List<(List<Vector3> linea, bool daTagliato, bool aTagliato)> Spezza(List<Vector3> linea, bool finoAllAnello)
        {
            var pezzi = new List<(List<Vector3> linea, bool da, bool a)> { (linea, false, false) };
            foreach (var r in Tutte)
            {
                float m = finoAllAnello ? r.raggio - Larga * 0.5f : r.taglio;
                var dopo = new List<(List<Vector3>, bool, bool)>();
                foreach (var pezzo in pezzi) Taglia(pezzo, r, m, finoAllAnello, dopo);
                pezzi = dopo;
            }
            return pezzi;
        }

        static void Taglia((List<Vector3> linea, bool da, bool a) pezzo, Rotatoria r, float m, bool finoAllAnello, List<(List<Vector3>, bool, bool)> esito)
        {
            var c = r.Centro;
            var l = pezzo.linea;
            bool tocca = false;
            for (int i = 0; i + 1 < l.Count && !tocca; i++)
                tocca = (PolygonUtil.ClosestPointOnSegment(new Vector2(l[i].x, l[i].z), new Vector2(l[i + 1].x, l[i + 1].z), new Vector2(c.x, c.z))
                         - new Vector2(c.x, c.z)).sqrMagnitude < 1f;       // un ponte che ci passa accanto non c'entra
            if (!tocca) { esito.Add(pezzo); return; }

            Vector3 Bordo(Vector3 dentro, Vector3 fuori)
            {
                float lo = 0f, hi = 1f;
                for (int k = 0; k < 30; k++) { float t = (lo + hi) * 0.5f; if (Distanza(r, Vector3.Lerp(dentro, fuori, t)) < m) lo = t; else hi = t; }
                Vector3 p = Vector3.Lerp(dentro, fuori, hi);
                if (!finoAllAnello)
                    foreach (var b in r.bracci)
                        if (Mathf.Abs(b.x - p.x) + Mathf.Abs(b.z - p.z) < 2f && b.tipo != "cieca") return new Vector3(b.x, p.y, b.z);
                return p;
            }

            List<Vector3> ora = null;
            bool inizio = false;
            for (int i = 0; i < l.Count; i++)
            {
                bool dentro = Distanza(r, l[i]) < m;
                if (!dentro)
                {
                    if (ora == null) { ora = new List<Vector3>(); inizio = i > 0 || pezzo.da; if (i > 0) ora.Add(Bordo(l[i - 1], l[i])); }
                    ora.Add(l[i]);
                }
                else if (ora != null)
                {
                    ora.Add(Bordo(l[i], l[i - 1]));
                    esito.Add((ora, inizio, true));
                    ora = null;
                }
            }
            if (ora != null && ora.Count > 1) esito.Add((ora, inizio, pezzo.a));
        }

        /// <summary>Le corsie a senso unico di anelli e imbocchi: punti, velocità, larghezza, e se il traffico va in mezzo (nell'anello)
        /// invece che a destra.</summary>
        internal static IEnumerable<(List<Vector3> punti, float velocita, float larga, bool inMezzo)> Corsie()
        {
            foreach (var r in Tutte)
            {
                yield return (Giro(r), VelocitaAnello, Larga, true);
                foreach (var b in r.bracci)
                {
                    if (b.entra.Count > 3) yield return (Punti(b.entra), VelocitaImbocco, b.larga, false);
                    if (b.esce.Count > 3) yield return (Punti(b.esce), VelocitaImbocco, b.larga, false);
                }
            }
        }

        /// <summary>Le strade come si disegnano sulla mappa grande: fino all'anello, e l'anello.</summary>
        public static List<(RoadData road, List<Vector2> line)> PerLaCarta(List<(RoadData road, List<Vector2> line)> strade)
        {
            if (Tutte.Count == 0) return strade;
            var o = new List<(RoadData, List<Vector2>)>(strade.Count + Tutte.Count);
            foreach (var (road, line) in strade)
            {
                if (road.kind == "ferrovia" || road.kind == "superstrada") { o.Add((road, line)); continue; }
                foreach (var pezzo in Spezza(line.ConvertAll(p => new Vector3(p.x, 0f, p.y)), true))
                    o.Add((road, pezzo.linea.ConvertAll(p => new Vector2(p.x, p.z))));
            }
            var anello = new RoadData { id = "rotatoria", name = "", kind = "provinciale", width = Larga };
            foreach (var r in Tutte) o.Add((anello, Giro(r).ConvertAll(p => new Vector2(p.x, p.z))));
            return o;
        }
    }
}
