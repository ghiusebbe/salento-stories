using System;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Un gregge al pascolo: ognuna bruca un po', fa due passi, rialza la testa; stanno insieme ma non addosso, dentro il loro campo. Chi ci passa in mezzo
    /// le fa spostare, chi corre, un'auto o un botto le fa scappare tutte insieme, e poi si rimettono a brucare. Il cane riporta quella che si allontana.
    /// Conti puri (li usa World/Gregge.cs, li prova Tools/prova_gregge.py). Le mosse sono quelle di Tools/modelli/gregge.py.
    /// </summary>
    public class GreggeConti
    {
        public enum Fa { Bruca, Alza, Fermo, Passo, Corsa }
        public struct Una
        {
            public Vector3 pos;
            public float verso, va, t;              // gradi, m/s, istante nella mossa
            public Fa fa;
            public bool giu;                        // Alza: la sta abbassando
            internal float poi, scappa, forte, pigra;
            internal Vector3 meta, via;
        }
        public struct Paura { public Vector3 pos, vel; }

        public const float VaPasso = 0.53f, VaCorsa = 3.5f, Alza = 0.75f;      // a che velocità sono fatte le mosse; quanto ci mette ad alzare la testa
        const float Larga = 1.15f, Addosso = 0.62f;

        public readonly Una[] Chi;
        /// <summary>Dove stanno adesso (la media), e attorno a che punto pascolano.</summary>
        public Vector3 Centro { get; private set; }
        public Vector3 Meta { get; private set; }
        public readonly float Raggio;
        /// <summary>Quante sono partite di corsa in questo passo, e se ce n'è ancora qualcuna che scappa.</summary>
        public int Partite { get; private set; }
        public bool InFuga { get; private set; }

        /// <summary>Si può stare lì? (il campo)</summary>
        public Func<Vector3, bool> Dentro = _ => true;
        public Func<Vector3, float> Quota = _ => 0f;
        /// <summary>Tronchi, pozzi, casolari: x e z, e in y il raggio.</summary>
        public Vector3[] Ostacoli = Array.Empty<Vector3>();

        // ---- il cane
        public Vector3 Cane = new Vector3(1e6f, 0f, 0f), Pastore;
        public Vector3 CaneVa { get; private set; }
        public float CaneCorre { get; private set; }

        readonly System.Random m_caso;
        float m_cane;
        int m_persa = -1;

        public GreggeConti(int quante, Vector3 dove, int seme)
        {
            m_caso = new System.Random(seme);
            Raggio = 1.5f + 0.95f * Mathf.Sqrt(quante);
            Chi = new Una[quante];
            Centro = Meta = Pastore = CaneVa = dove;
        }

        float R(float a, float b) => a + (float)m_caso.NextDouble() * (b - a);
        static Vector3 Da(float g) => new Vector3(Mathf.Sin(g * Mathf.Deg2Rad), 0f, Mathf.Cos(g * Mathf.Deg2Rad));
        static float Gradi(Vector3 v) => Mathf.Atan2(v.x, v.z) * Mathf.Rad2Deg;
        static float Scarto(float a, float b) => Mathf.Repeat(b - a + 180f, 360f) - 180f;
        static Vector3 Piano(Vector3 v) { v.y = 0f; return v; }

        /// <summary>Le sparge attorno al punto, quasi tutte girate dalla stessa parte.</summary>
        public void Sparse()
        {
            float fronte = R(0f, 360f);
            for (int i = 0; i < Chi.Length; i++)
            {
                ref var u = ref Chi[i];
                for (int k = 0; k < 40; k++)
                {
                    u.pos = Meta + Da(R(0f, 360f)) * (Raggio * Mathf.Sqrt(R(0f, 1f)));
                    bool bene = Dentro(u.pos) && Sgombro(u.pos, 0.6f);
                    for (int j = 0; j < i && bene; j++) bene = Piano(Chi[j].pos - u.pos).sqrMagnitude > 1.1f;
                    if (bene) break;
                }
                u.pos.y = Quota(u.pos);
                u.verso = fronte + R(-60f, 60f);
                u.fa = m_caso.NextDouble() < 0.8 ? Fa.Bruca : Fa.Fermo;
                u.t = R(0f, 3f);
                u.poi = R(1f, 9f);
                u.pigra = R(0f, 1f);
            }
        }

        bool Sgombro(Vector3 p, float margine)
        {
            foreach (var o in Ostacoli) { float dx = o.x - p.x, dz = o.z - p.z, r = o.y + margine; if (dx * dx + dz * dz < r * r) return false; }
            return true;
        }

        /// <summary>Il pastore le porta un po' più in là.</summary>
        public void Porta(Vector3 dove)
        {
            Meta = dove;
            for (int i = 0; i < Chi.Length; i++) if (Chi[i].fa <= Fa.Fermo) Chi[i].poi = Mathf.Min(Chi[i].poi, R(0.3f, 7f));
        }

        /// <summary>Uno sparo, uno scoppio: via tutte dall'altra parte.</summary>
        public void Spavento(Vector3 dove)
        {
            for (int i = 0; i < Chi.Length; i++) Scappa(ref Chi[i], Piano(Chi[i].pos - dove).normalized, 1f, R(3f, 4.6f));
        }

        void Scappa(ref Una u, Vector3 via, float forte, float quanto)
        {
            if (forte >= 1f && u.forte < 1f) Partite++;
            u.forte = Mathf.Max(u.forte, forte);
            u.scappa = Mathf.Max(u.scappa, quanto);
            u.via = via;
        }

        public void Avanza(float dt, Paura[] paure, int quante)
        {
            Partite = 0;
            bool fuggivano = InFuga;
            InFuga = false;
            Vector3 media = Vector3.zero;
            for (int i = 0; i < Chi.Length; i++) media += Chi[i].pos;
            Centro = media / Mathf.Max(1, Chi.Length);
            IlCane(dt);
            for (int i = 0; i < Chi.Length; i++)
            {
                ref var u = ref Chi[i];
                Impaurita(ref u, paure, quante);
                if (u.scappa > 0f) { u.scappa -= dt; InFuga |= u.forte >= 1f; Via(ref u, i, dt); }
                else { u.forte = 0f; Pascola(ref u, i, dt); }
            }
            // passata la paura pascolano dove sono arrivate: il pastore le raggiunge
            if (fuggivano && !InFuga && Piano(Centro - Meta).magnitude > Raggio * 0.5f && Dentro(Centro) && Sgombro(Centro, 1f)) Meta = Centro;
            // mai una dentro l'altra, nemmeno da ferme
            for (int i = 0; i < Chi.Length; i++)
                for (int j = i + 1; j < Chi.Length; j++)
                {
                    Vector3 d = Piano(Chi[i].pos - Chi[j].pos);
                    float l = d.magnitude;
                    if (l >= Addosso || l < 0.001f) continue;
                    d *= (Addosso - l) / l * 0.5f * Mathf.Min(1f, dt * 5f);
                    Chi[i].pos += d;
                    Chi[j].pos -= d;
                }
        }

        void Impaurita(ref Una u, Paura[] paure, int quante)
        {
            Vector3 via = Vector3.zero;
            float forte = 0f;
            for (int i = 0; i < quante; i++)
            {
                Vector3 d = Piano(u.pos - paure[i].pos);
                float va = Piano(paure[i].vel).magnitude, l = Mathf.Max(0.05f, d.magnitude);
                float r = va < 0.4f ? 1.2f : Mathf.Min(24f, 1.9f + va * (va > 7f ? 1.6f : 1.15f));
                if (l > r) continue;
                // chi viene dritto addosso conta di più di chi se ne va
                float viene = va < 0.4f ? 1f : Mathf.Clamp01(0.6f + Vector3.Dot(Piano(paure[i].vel) / va, d / l));
                if (viene < 0.25f && l > 2f) continue;
                Vector3 fianco = d / l;
                if (va > 3f)
                {
                    // un'auto o uno che corre: si tolgono di lato, non gli corrono davanti
                    Vector3 v = Piano(paure[i].vel) / va, lato = d - v * Vector3.Dot(d, v);
                    fianco = (fianco * 0.5f + (lato.sqrMagnitude > 0.04f ? lato.normalized : new Vector3(v.z, 0f, -v.x))).normalized;
                }
                via += fianco * (1.2f - l / r);
                forte = Mathf.Max(forte, va > 2.6f ? 1f : 0.4f);
            }
            Vector3 c = Piano(u.pos - Cane);
            if (m_persa >= 0 && c.sqrMagnitude < 3.2f * 3.2f) { via += c.normalized * 0.6f + Piano(Meta - u.pos).normalized * 1.2f; forte = Mathf.Max(forte, 0.4f); }
            if (forte > 0f) Scappa(ref u, via.normalized, forte, forte >= 1f ? R(1.6f, 3f) : 0.9f);
            if (u.forte >= 1f) return;
            // se ne parte una partono le vicine
            for (int j = 0; j < Chi.Length; j++)
                if (Chi[j].forte >= 1f && Chi[j].scappa > 1.2f && Chi[j].va > 1.5f && (Chi[j].pos - u.pos).sqrMagnitude < 3.5f * 3.5f) { Scappa(ref u, Chi[j].via, 1f, Chi[j].scappa - 0.25f); break; }
        }

        void Via(ref Una u, int io, float dt)
        {
            if (Bassa(ref u, dt, u.forte >= 1f ? 2.6f : 1.5f)) return;
            // insieme: verso il mezzo di quelle attorno
            Vector3 dir = u.via + Piano(Centro - u.pos) * (u.forte >= 1f ? 0.05f : 0.02f);
            float v = u.forte >= 1f ? Mathf.Lerp(3.9f, 3.1f, u.pigra) * Mathf.Clamp01(u.scappa * 0.9f + 0.25f) : 0.95f;
            Muovi(ref u, io, dt, dir, v);
            if (u.scappa <= 0f) { u.forte = 0f; u.meta = u.pos; u.poi = R(1.5f, 5f); }
        }

        /// <summary>Con la testa nell'erba non si cammina: prima la alza. Vero finché non ha finito.</summary>
        bool Bassa(ref Una u, float dt, float svelta)
        {
            if (u.fa == Fa.Bruca) { u.fa = Fa.Alza; u.giu = false; u.t = 0f; }
            if (u.fa != Fa.Alza) return false;
            if (u.giu) { u.giu = false; u.t = Mathf.Max(0f, Alza - u.t); }
            u.t += dt * svelta;
            if (u.t < Alza) return true;
            u.fa = Fa.Fermo; u.t = 0f;
            return false;
        }

        void Pascola(ref Una u, int io, float dt)
        {
            switch (u.fa)
            {
                case Fa.Bruca:
                case Fa.Fermo:
                    Ferma(ref u, dt);
                    u.t += dt;
                    u.poi -= Piano(u.pos - Meta).sqrMagnitude > Raggio * Raggio * 1.7f ? dt * 4f : dt;      // rimasta indietro: non ci sta bene da sola
                    if (u.poi > 0f) return;
                    if (u.fa == Fa.Fermo && m_caso.NextDouble() < 0.35 && Piano(u.pos - Meta).sqrMagnitude < Raggio * Raggio) { Giu(ref u); return; }
                    if (u.fa == Fa.Bruca) { u.fa = Fa.Alza; u.giu = false; u.t = 0f; return; }
                    Cerca(ref u);
                    return;
                case Fa.Alza:
                    Ferma(ref u, dt);
                    u.t += dt;
                    if (u.t < Alza) return;
                    u.t = R(0f, 2f);
                    if (u.giu) { u.fa = Fa.Bruca; u.poi = R(9f, 26f); return; }
                    u.fa = Fa.Fermo;
                    // ogni tanto resta a guardare, di solito riparte
                    if (m_caso.NextDouble() < 0.25) u.poi = R(1.5f, 4f); else { Cerca(ref u); u.fa = Fa.Fermo; }
                    return;
                default:
                    Vector3 m = Piano(u.meta - u.pos);
                    u.poi -= dt;
                    if (m.sqrMagnitude < 0.2f * 0.2f || u.poi <= 0f)
                    {
                        Ferma(ref u, dt);
                        if (u.va <= 0.01f) { u.fa = Fa.Fermo; if (m_caso.NextDouble() < 0.85) Giu(ref u); else { u.t = 0f; u.poi = R(1f, 4f); } }
                        return;
                    }
                    Muovi(ref u, io, dt, m, Mathf.Min(m.magnitude > 7f ? 1.15f : m.magnitude > 3f ? 0.85f : VaPasso, 0.2f + m.magnitude));
                    return;
            }
        }

        static void Giu(ref Una u) { u.fa = Fa.Alza; u.giu = true; u.t = 0f; }

        void Cerca(ref Una u)
        {
            Vector3 d = Piano(Meta - u.pos);
            float l = d.magnitude;
            for (int k = 0; k < 8; k++)
            {
                // se è nel posto giusto due passi davanti a sé, se no verso le altre
                Vector3 p = l > Raggio ? Meta + Da(R(0f, 360f)) * (Raggio * 0.75f * Mathf.Sqrt(R(0f, 1f))) : u.pos + Da(u.verso + R(-55f, 55f) * (1f + k * 0.4f)) * R(0.6f, 2.2f);
                if (!Dentro(p) || !Sgombro(p, 0.5f) || (l <= Raggio && Piano(p - Meta).sqrMagnitude > Raggio * Raggio)) continue;
                bool bene = true;
                for (int j = 0; j < Chi.Length && bene; j++) bene = Piano(Chi[j].pos - p).sqrMagnitude > 0.9f || Chi[j].pos == u.pos;
                if (!bene) continue;
                u.meta = p;
                u.fa = Fa.Passo;
                u.t = R(0f, 1f);
                u.poi = 3f + Piano(p - u.pos).magnitude / VaPasso * 1.4f;
                return;
            }
            u.meta = Meta;
            if (l > Raggio) { u.fa = Fa.Passo; u.t = 0f; u.poi = 6f; } else { u.fa = Fa.Fermo; u.poi = R(1f, 3f); }
        }

        void Ferma(ref Una u, float dt)
        {
            if (u.va <= 0f) return;
            u.va = Mathf.Max(0f, u.va - dt * (u.va > 1f ? 5f : 1.6f));
            Sposta(ref u, dt);
        }

        void Muovi(ref Una u, int io, float dt, Vector3 dir, float v)
        {
            dir = Piano(dir);
            if (dir.sqrMagnitude < 1e-6f) dir = Da(u.verso);
            dir.Normalize();
            bool corre = v > 1.5f;
            for (int j = 0; j < Chi.Length; j++)
            {
                if (j == io) continue;
                Vector3 d = Piano(u.pos - Chi[j].pos);
                float l = d.magnitude, r = corre ? 1.15f : Larga;
                if (l < r && l > 0.001f) dir += d / l * ((r - l) / r * 2.6f);
            }
            foreach (var o in Ostacoli)
            {
                Vector3 d = new Vector3(u.pos.x - o.x, 0f, u.pos.z - o.z);
                float l = d.magnitude - o.y, r = corre ? 2.6f : 1.0f;
                if (l < r) { d.Normalize(); dir += d * ((r - l) / r * 1.3f) + new Vector3(d.z, 0f, -d.x) * (Vector3.Dot(dir, new Vector3(d.z, 0f, -d.x)) >= 0f ? 0.5f : -0.5f) * ((r - l) / r); }
            }
            // in fondo al campo girano lungo il confine, verso dove c'è spazio
            float avanti = corre ? 3.2f : 1.1f;
            if (!Dentro(u.pos + dir.normalized * avanti))
            {
                float g = Gradi(dir), segno = Scarto(g, Gradi(Piano(Meta - u.pos))) >= 0f ? 1f : -1f;
                int k = 1;
                for (; k <= 9; k++) if (Dentro(u.pos + Da(g + segno * k * 20f) * avanti)) break;
                dir = Da(g + segno * k * 20f);
                if (k > 3) v *= 0.6f;
            }
            float s = Scarto(u.verso, Gradi(dir)), svolta = corre ? 300f : 120f;
            u.verso = Mathf.Repeat(u.verso + Mathf.Clamp(s * Mathf.Min(1f, dt * 6f), -svolta * dt, svolta * dt), 360f);
            v *= Mathf.Clamp(1.25f - Mathf.Abs(s) / 110f, 0.15f, 1f);
            u.va += Mathf.Clamp(v - u.va, -5f * dt, (corre ? 6.5f : 1.4f) * dt);
            Sposta(ref u, dt);
        }

        void Sposta(ref Una u, float dt)
        {
            Vector3 p = u.pos + Da(u.verso) * (u.va * dt);
            if (Dentro(p) || !Dentro(u.pos)) u.pos = p; else u.va *= 0.5f;
            foreach (var o in Ostacoli)
            {
                float dx = u.pos.x - o.x, dz = u.pos.z - o.z, l = Mathf.Sqrt(dx * dx + dz * dz), r = o.y + 0.25f;
                if (l < r && l > 0.001f) { u.pos.x = o.x + dx / l * r; u.pos.z = o.z + dz / l * r; }
            }
            u.pos.y = Quota(u.pos);
            if (u.fa == Fa.Alza || u.fa == Fa.Bruca) return;
            Fa prima = u.fa;
            u.fa = u.va > (prima == Fa.Corsa ? 1.25f : 1.5f) ? Fa.Corsa : Fa.Passo;
            if (u.fa != prima) u.t = 0f;
            u.t += dt * (u.fa == Fa.Corsa ? Mathf.Max(0.55f, u.va / VaCorsa) : u.va / VaPasso);
        }

        /// <summary>Il cane sta col pastore; se una si allontana le gira dietro e la riporta.</summary>
        void IlCane(float dt)
        {
            m_cane -= dt;
            float fuori = Raggio * 1.35f + 1.5f;
            if (m_persa >= 0 && (Piano(Chi[m_persa].pos - Meta).magnitude < Raggio * 0.95f || m_cane < -14f)) { m_persa = -1; m_cane = R(3f, 7f); }
            if (m_persa < 0 && m_cane <= 0f && !InFuga)
            {
                float peggio = fuori;
                for (int i = 0; i < Chi.Length; i++) { float l = Piano(Chi[i].pos - Meta).magnitude; if (l > peggio && Chi[i].forte < 1f) { peggio = l; m_persa = i; } }
                if (m_persa >= 0) m_cane = 0f; else m_cane = 1f;
            }
            if (m_persa >= 0)
            {
                Vector3 d = Piano(Chi[m_persa].pos - Meta).normalized;
                CaneVa = Chi[m_persa].pos + d * 1.9f;
                CaneCorre = 3.6f;
                return;
            }
            Vector3 q = Piano(Meta - Pastore);
            q = q.sqrMagnitude > 0.01f ? q.normalized : Vector3.forward;
            CaneVa = Pastore + new Vector3(q.z, 0f, -q.x) * 1.15f + q * 0.35f;
            CaneCorre = Piano(Cane - CaneVa).magnitude > 6f ? 3.2f : 1.25f;
        }
    }
}
