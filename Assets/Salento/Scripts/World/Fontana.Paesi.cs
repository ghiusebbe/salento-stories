using System;
using System.Collections.Generic;
using Salento.Geo;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Le fontane vere delle piazze e delle ville. Il paese dice dove sta ognuna (oggetto "fontana" con la sua "forma", Tools/fontane.py); il modello è un
    /// pezzo di Props con lo stesso nome, la pianta e l'acqua stanno in Resources/Salento/fontane.json (li scrive Tools/modelli/fontane.py).
    /// </summary>
    public partial class Fontana
    {
        [Serializable]
        class Vera
        {
            public string id;
            /// <summary>Raggio che la contiene tutta, lastricato compreso, e quota del fondo della vasca più bassa sopra la strada.</summary>
            public float ingombro, fondo;
            /// <summary>Il contorno di quello che sporge da terra: "x,d;x,d;...".</summary>
            public string pianta;
            /// <summary>L'acqua, una voce per vasca se sono a quote diverse.</summary>
            public List<FontanaData> acqua = new List<FontanaData>();
        }

        [Serializable] class Elenco { public List<Vera> fontane = new List<Vera>(); }

        static Dictionary<string, Vera> s_vere;

        static Vera Trova(string id)
        {
            if (s_vere == null)
            {
                s_vere = new Dictionary<string, Vera>();
                var testo = Resources.Load<TextAsset>("Salento/fontane");
                if (testo != null)
                    foreach (var f in JsonUtility.FromJson<Elenco>(testo.text).fontane) s_vere[f.id] = f;
            }
            return !string.IsNullOrEmpty(id) && s_vere.TryGetValue(id, out var v) ? v : null;
        }

        /// <summary>Il posto che una fontana prende in pianta, in coordinate di gioco: lì non ci vanno alberi, panchine e lampioni.</summary>
        public class Posto
        {
            public Vector2 centro;
            public Vector2[] giro;
            float m_raggio;

            /// <summary>Null se la forma non è fra le fontane vere.</summary>
            public static Posto Di(string forma, Vector2 centro)
            {
                var f = Trova(forma);
                if (f == null) return null;
                var p = new Posto { centro = centro, giro = Punti(f.pianta, 2).ConvertAll(q => centro + new Vector2(q[0], -q[1])).ToArray() };
                foreach (var q in p.giro) p.m_raggio = Mathf.Max(p.m_raggio, (q - centro).magnitude);
                return p;
            }

            public bool Copre(Vector2 p, float margine)
            {
                float r = m_raggio + margine;
                if ((p - centro).sqrMagnitude > r * r) return false;
                if (PolygonUtil.Contains(giro, p)) return true;
                for (int i = 0; i < giro.Length; i++)
                    if ((PolygonUtil.ClosestPointOnSegment(giro[i], giro[(i + 1) % giro.Length], p) - p).sqrMagnitude < margine * margine) return true;
                return false;
            }
        }

        /// <summary>Posa modello e acqua, in piano: p è il punto a terra (y dal suolo). False se la forma non c'è.</summary>
        internal static bool Posa(string forma, Vector3 p, PropLibrary lib, MeshBatcher solid, MeshBatcher deco, Transform padre, SalentoMaterials m)
        {
            var f = Trova(forma);
            if (f == null || !lib.Has(forma)) return false;
            p.y += OsmTownBuilder.ChiancheY;
            // una quota sola per tutta la fontana, abbastanza alta che in salita il terreno non spunti dal fondo della vasca; in discesa i muri scendono sotto terra
            float quota = Rilievo.Quota(p.x, p.z);
            foreach (var q in Posto.Di(forma, new Vector2(p.x, p.z)).giro) quota = Mathf.Max(quota, Rilievo.Quota(q.x, q.y) - f.fondo + 0.04f);
            MeshBatcher.Ancora(quota);
            lib.Add(forma, solid, deco, p, 0f, 1f);                     // i modelli sono già girati come nel vero: su = nord
            MeshBatcher.FineAncora();
            foreach (var acqua in f.acqua) Crea(padre, new Vector3(p.x, p.y + quota, p.z), Quaternion.identity, acqua, m);
            return true;
        }
    }
}
