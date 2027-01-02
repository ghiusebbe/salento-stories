using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>Quello che Colture sa dei campi attorno a un punto, per chi ci mette la gente (Scenetta.Campagna).</summary>
    public partial class Colture
    {
        /// <summary>Un campo, e dove ci si può stare.</summary>
        internal readonly struct Campo
        {
            readonly Podere m_o;
            public readonly Campi.Campo c;
            public readonly Uso uso;
            internal Campo(object o) { m_o = (Podere)o; c = m_o.c; uso = UsoDi(c); }

            /// <summary>Terra coltivata, a 'orlo' metri dai muretti, lontano da casolari, strade e luoghi. Prima di una serie di domande: <see cref="Prepara"/>.</summary>
            public bool Buono(Vector3 p, float orlo) { p.y = 0f; return s_inst != null && s_inst.Coltivato(m_o, p, orlo, true); }
            public void Prepara() { if (s_inst != null) s_inst.Vicinanze(c.centro, Giro(c)); }
        }

        /// <summary>I campi col centro entro raggio da p.</summary>
        internal static void CampiVicini(Vector3 p, float raggio, List<Campo> dentro)
        {
            dentro.Clear();
            if (s_inst == null) return;
            Vector2Int a = CellaDi(p - new Vector3(raggio, 0f, raggio)), b = CellaDi(p + new Vector3(raggio, 0f, raggio));
            var q = new Vector2(p.x, p.z);
            for (int x = a.x; x <= b.x; x++)
                for (int z = a.y; z <= b.y; z++)
                    foreach (var o in s_inst.Poderi(new Vector2Int(x, z))) if ((o.c.centro - q).sqrMagnitude < raggio * raggio) dentro.Add(new Campo(o));
        }

        /// <summary>A quel muretto stanno addosso i fichi d'India? (le macchie di LungoIlMuro)</summary>
        internal static bool Fichi(Vector3 p) => Mathf.PerlinNoise(p.x * 0.02f + 31f, p.z * 0.02f + 77f) > 0.55f;

        /// <summary>Il passo fra le file di un orto o di una vigna ad alberello, e fra che metri (lungo il campo) ci sono; 0 se in quel campo non si zappa fra le file.</summary>
        internal static float File(in Campo f, out float da, out float a, out float largo)
        {
            da = -f.c.mezzoU; a = f.c.mezzoU; largo = f.c.mezzoV;
            if (f.uso == Uso.Vigna) return f.c.Caso(9) < 0.5f ? 2.4f : 0f;
            if (f.uso != Uso.Orto) return 0f;
            da = -43f; a = -3f; largo = 20f;      // i carciofi: fra i pomodori, alti sulle canne, non si vedrebbe
            return 1.6f;
        }
    }
}
