using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Isole delle rotatorie, spartitraffico fra le corsie e isolette che dividono chi entra da chi esce: un cordolo alto come i marciapiedi,
    /// dentro erba o lastricato. Le zebrature sono solo vernice. Dove stanno lo dice "isole" nel file del paese (Tools/isole.py).
    /// </summary>
    public static partial class OsmTownBuilder
    {
        /// <summary>Costruisce le isole e ne ritorna le sagome in pianta: lì sopra non va il marciapiede rialzato delle vie attorno.</summary>
        static List<(Vector2 min, Vector2 max, List<Vector2> poly)> Isole(SalentoWorld world, OsmTownData data, Vector3 center, Vector2 shift,
            MeshBatcher solido, MeshBatcher props, SalentoMaterials mats)
        {
            var sagome = new List<(Vector2 min, Vector2 max, List<Vector2> poly)>();
            foreach (var isola in data.isole)
            {
                var pts = ToPoints(isola.points, center, shift);
                if (pts.Count < 3) continue;
                Isola(world, isola, pts, ToPoints(isola.erba, center, shift), solido, props, mats);
                if (isola.kind == "zebra") continue;
                Vector2 min = new Vector2(pts[0].x, pts[0].z), max = min;
                var poly = new List<Vector2>(pts.Count);
                foreach (var v in pts)
                {
                    var p = new Vector2(v.x, v.z);
                    poly.Add(p); min = Vector2.Min(min, p); max = Vector2.Max(max, p);
                }
                sagome.Add((min, max, poly));
            }
            return sagome;
        }

        /// <summary>Quanto è rialzato il suolo dell'isola in quel punto del paese (coordinate del file), 0 fuori dalle isole.</summary>
        static float AltezzaIsola(OsmTownData data, float x, float y)
        {
            foreach (var isola in data.isole)
            {
                if (isola.kind == "zebra" || isola.kind == "asfalto") continue;
                bool dentro = false;
                var q = isola.points;
                for (int i = 0, j = q.Count - 2; i + 1 < q.Count; j = i, i += 2)
                    if (q[i + 1] > y != q[j + 1] > y && x < (q[j] - q[i]) * (y - q[i + 1]) / (q[j + 1] - q[i + 1]) + q[i]) dentro = !dentro;
                if (dentro) return AltMarc;
            }
            return 0f;
        }

        /// <summary>Un'isola sola, coi punti già in coordinate di gioco (serve anche alle rotatorie fra i paesi).</summary>
        internal static void Isola(SalentoWorld world, OsmIsola isola, List<Vector3> pts, List<Vector3> erba, MeshBatcher solido, MeshBatcher props, SalentoMaterials mats)
        {
            if (isola.kind == "zebra")
            {
                FlatColBuco(world, props.Get(mats.Faro), pts, 0.062f);
                return;
            }
            if (isola.kind == "asfalto")
            {
                // un filo sotto le vie dell'anello, che ci passano sopra coi loro bordi
                float sotto = 0f;
                var m = isola.via == "basolato" ? mats.Basolato : mats.AsfaltoDi(isola.via, isola.nome, out sotto);
                FlatColBuco(world, props.Get(m), pts, 0.055f - sotto);
                return;
            }
            FlatColBuco(world, solido.Get(mats.Lastrico), pts, AltMarc);
            var cordolo = solido.Get(mats.Cordolo);
            Vector3 su = Vector3.up * AltMarc;
            for (int i = 0; i < pts.Count; i++)
            {
                Vector3 a = pts[i], b = pts[(i + 1) % pts.Count];
                a.y = b.y = 0f;
                if ((b - a).sqrMagnitude < 1e-4f) continue;
                cordolo.AddQuad(a, b, b + su, a + su, 1f);
                FixFacing(cordolo, new Vector3(b.z - a.z, 0f, a.x - b.x));   // giro antiorario: fuori è a destra
            }
            if (erba.Count >= 3) FlatColBuco(world, props.Get(mats.PratoDi(pts[0])), erba, AltMarc + 0.02f);
        }
    }
}
