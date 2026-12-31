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
                if (isola.kind == "zebra")
                {
                    FlatColBuco(world, props.Get(mats.Faro), pts, 0.062f);
                    continue;
                }
                FlatColBuco(world, solido.Get(mats.Lastrico), pts, AltMarc);
                var cordolo = solido.Get(mats.Cordolo);
                Vector3 su = Vector3.up * AltMarc;
                Vector2 min = new Vector2(pts[0].x, pts[0].z), max = min;
                var poly = new List<Vector2>(pts.Count);
                for (int i = 0; i < pts.Count; i++)
                {
                    Vector3 a = pts[i], b = pts[(i + 1) % pts.Count];
                    var p = new Vector2(a.x, a.z);
                    poly.Add(p); min = Vector2.Min(min, p); max = Vector2.Max(max, p);
                    a.y = b.y = 0f;
                    if ((b - a).sqrMagnitude < 1e-4f) continue;
                    cordolo.AddQuad(a, b, b + su, a + su, 1f);
                    FixFacing(cordolo, new Vector3(b.z - a.z, 0f, a.x - b.x));   // giro antiorario: fuori è a destra
                }
                sagome.Add((min, max, poly));
                if (isola.erba.Count >= 6) FlatColBuco(world, props.Get(mats.PratoDi(pts[0])), ToPoints(isola.erba, center, shift), AltMarc + 0.02f);
            }
            return sagome;
        }
    }
}
