using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// I conti del muretto che crolla, senza oggetti di Unity (si provano anche fuori dal gioco): un pezzo diviso nelle sue
    /// pietre, quali cadono con una breccia, e come partono. Chi li usa è <see cref="CrolloMuretti"/>.
    /// </summary>
    public static class PietreMuretto
    {
        // ---- le pietre di un pezzo

        /// <summary>Una pietra vera: quella che si vede nel muro, chiusa anche dietro (nel muro si vede solo la faccia).</summary>
        public class Pietra
        {
            public int da, quanti;           // i suoi indici nella lista dei triangoli del pezzo
            public Vector3[] v, n;           // la forma chiusa, nelle coordinate del pezzo
            public Vector2[] uv;
            public int[] t;
            public Vector3 centro, mezzi;    // la scatola che la contiene
            public float volume;
            public bool sciolta;             // lastra della cima o sasso del riempimento: non è murata in una faccia
        }

        /// <summary>Le pietre di un pezzo. gruppi = quanti triangoli ha ognuna, in fila; i negativi (il riempimento) si saltano.</summary>
        public static Pietra[] Dividi(Vector3[] v, Vector3[] n, Vector2[] uv, int[] t, int[] gruppi)
        {
            var tutte = new List<Pietra>();
            int da = 0;
            foreach (int g in gruppi)
            {
                int quanti = Mathf.Abs(g) * 3;
                if (g > 0) tutte.Add(Chiudi(v, n, uv, t, da, quanti));
                da += quanti;
            }
            return tutte.ToArray();
        }

        static Pietra Chiudi(Vector3[] v, Vector3[] n, Vector2[] uv, int[] t, int da, int quanti)
        {
            var nv = new List<Vector3>(); var nn = new List<Vector3>(); var nuv = new List<Vector2>(); var nt = new List<int>();
            var copia = new Dictionary<int, int>();       // vertice del pezzo -> vertice della pietra
            var punto = new Dictionary<Vector3, int>();   // i vertici nello stesso punto (facce diverse) sono uno solo
            var suoPunto = new List<int>();
            var lati = new HashSet<(int, int)>();
            Vector3 area = Vector3.zero;
            for (int i = da; i < da + quanti; i += 3)
            {
                for (int k = 0; k < 3; k++)
                {
                    int w = t[i + k];
                    if (!copia.TryGetValue(w, out int j))
                    {
                        copia[w] = j = nv.Count;
                        nv.Add(v[w]); nn.Add(n[w]); nuv.Add(uv[w]);
                        if (!punto.TryGetValue(v[w], out int p)) punto[v[w]] = p = j;
                        suoPunto.Add(p);
                    }
                    nt.Add(j);
                }
                int a = nt[nt.Count - 3], b = nt[nt.Count - 2], c = nt[nt.Count - 1];
                area += Vector3.Cross(nv[b] - nv[a], nv[c] - nv[a]) * 0.5f;
                a = suoPunto[a]; b = suoPunto[b]; c = suoPunto[c];
                if (a != b) lati.Add((a, b));
                if (b != c) lati.Add((b, c));
                if (c != a) lati.Add((c, a));
            }
            // il bordo aperto: i lati che nessun altro triangolo percorre al contrario
            var dopo = new Dictionary<int, int>();
            foreach (var (a, b) in lati) if (!lati.Contains((b, a))) dopo[a] = b;
            bool chiusa = dopo.Count < 3;
            Vector3 fuori = area.magnitude > 1e-6f ? area.normalized : Vector3.up;
            Vector2 mediaUv = Vector2.zero;
            foreach (var q in nuv) mediaUv += q;
            mediaUv /= Mathf.Max(1, nuv.Count);
            int lisci = nv.Count;
            while (dopo.Count >= 3)
            {
                var giro = new List<int>();
                foreach (int k in dopo.Keys) { giro.Add(k); break; }
                while (dopo.TryGetValue(giro[giro.Count - 1], out int q))
                {
                    dopo.Remove(giro[giro.Count - 1]);
                    if (q == giro[0]) break;
                    giro.Add(q);
                }
                if (giro.Count < 3) continue;
                Vector3 c = Vector3.zero, buco = Vector3.zero;
                foreach (int g in giro) c += nv[g];
                c /= giro.Count;
                for (int i = 0; i < giro.Count; i++) buco += Vector3.Cross(nv[giro[i]] - c, nv[giro[(i + 1) % giro.Count]] - c) * 0.5f;
                float sporge = 0f;
                for (int i = 0; i < lisci; i++) sporge = Mathf.Max(sporge, Vector3.Dot(nv[i] - c, fuori));
                // una pietra di muretto è profonda poco meno di quanto è larga
                float fondo = Mathf.Clamp(0.95f * Mathf.Sqrt(buco.magnitude) - sporge, 0.02f, 0.2f);
                for (int i = 0; i < giro.Count; i++)
                {
                    int a = giro[i], b = giro[(i + 1) % giro.Count];
                    Vector3 pa = nv[a], pb = nv[b], da1 = Dietro(pa), db1 = Dietro(pb);
                    Vector3 norma = Vector3.Cross(pa - pb, da1 - pb);
                    if (norma.sqrMagnitude < 1e-12f) continue;
                    norma = norma.normalized;
                    int o = nv.Count;
                    nv.Add(pb); nv.Add(pa); nv.Add(da1); nv.Add(db1);
                    nuv.Add(nuv[b]); nuv.Add(nuv[a]); nuv.Add(Vector2.Lerp(nuv[a], mediaUv, 0.7f)); nuv.Add(Vector2.Lerp(nuv[b], mediaUv, 0.7f));
                    for (int k = 0; k < 4; k++) nn.Add(norma);
                    nt.Add(o); nt.Add(o + 1); nt.Add(o + 2); nt.Add(o); nt.Add(o + 2); nt.Add(o + 3);
                }
                int primo = nv.Count;
                foreach (int g in giro) { nv.Add(Dietro(nv[g])); nn.Add(-fuori); nuv.Add(Vector2.Lerp(nuv[g], mediaUv, 0.35f)); }
                for (int i = 1; i + 1 < giro.Count; i++) { nt.Add(primo); nt.Add(primo + i + 1); nt.Add(primo + i); }

                Vector3 Dietro(Vector3 p) => c + (p - c) * 0.82f - fuori * fondo;
            }

            var pietra = new Pietra { da = da, quanti = quanti, v = nv.ToArray(), n = nn.ToArray(), uv = nuv.ToArray(), t = nt.ToArray(), sciolta = chiusa || fuori.y > 0.7f };
            Vector3 lo = nv[0], hi = nv[0];
            foreach (var p in nv) { lo = Vector3.Min(lo, p); hi = Vector3.Max(hi, p); }
            pietra.centro = (lo + hi) * 0.5f;
            pietra.mezzi = (hi - lo) * 0.5f;
            float vol = 0f;
            for (int i = 0; i < nt.Count; i += 3)
                vol += Vector3.Dot(nv[nt[i]] - pietra.centro, Vector3.Cross(nv[nt[i + 1]] - pietra.centro, nv[nt[i + 2]] - pietra.centro)) / 6f;
            pietra.volume = Mathf.Clamp(Mathf.Abs(vol), 0.0002f, 0.08f);
            return pietra;
        }

        // ---- la breccia

        /// <summary>Quanti tratti ha il profilo di un modulo (due metri): i nodi sono uno in più.</summary>
        public const int Tratti = 16;
        /// <summary>Altezza di un nodo che nessuno ha toccato: più alta di ogni muretto.</summary>
        public const float Intero = 3f;
        const float Svaso = 0.55f;          // la breccia si apre verso l'alto: chi perde l'appoggio viene giù

        /// <summary>Un colpo nel muretto. a e b (in pianta) = la parte presa; dentro resta alto "resto", ai lati risale.</summary>
        public struct Breccia
        {
            public Vector2 a, b;
            public float mezza;        // quanto si allarga oltre a e b, a filo di terra
            public float resto;        // altezza che rimane in piedi
            public float alto;         // altezza del muro com'era
            public int seme;

            public float Arriva => mezza + Svaso * 1.2f;

            /// <summary>A che altezza taglia il muro nel punto p.</summary>
            public float Altezza(Vector2 p)
            {
                float d = Distanza(p);
                if (d >= Arriva) return Intero;
                float storto = (Caso(seme, Mathf.RoundToInt(p.x * 8f), Mathf.RoundToInt(p.y * 8f)) - 0.5f) * 0.14f;
                if (d <= mezza) return Mathf.Max(0.05f, resto + storto * 0.5f);
                return Mathf.Max(0.05f, resto + (d - mezza) / Svaso * (alto + 0.1f - resto) + storto);
            }

            public float Distanza(Vector2 p)
            {
                Vector2 ab = b - a;
                float q = ab.sqrMagnitude > 1e-6f ? Mathf.Clamp01(Vector2.Dot(p - a, ab) / ab.sqrMagnitude) : 0f;
                return (p - a - ab * q).magnitude;
            }
        }

        /// <summary>Un numero fra 0 e 1, sempre lo stesso per gli stessi tre.</summary>
        public static float Caso(int a, int b, int c)
        {
            unchecked
            {
                uint h = (uint)a * 73856093u ^ (uint)b * 19349663u ^ (uint)c * 83492791u;
                h ^= h >> 13; h *= 1274126177u; h ^= h >> 16;
                return (h & 0xffffff) / 16777216f;
            }
        }

        /// <summary>Altezza del profilo lungo il muro, s metri dal centro del modulo.</summary>
        public static float Profilo(float[] h, float s, float lungo)
        {
            if (h == null) return Intero;
            float k = Mathf.Clamp((s / lungo + 0.5f) * Tratti, 0f, Tratti);
            int i = Mathf.Min((int)k, Tratti - 1);
            return h[i] + (h[i + 1] - h[i]) * (k - i);
        }

        /// <summary>La pietra (centro a s metri dal centro del modulo, alta y da terra, larga mezza "m") non ha più appoggio?</summary>
        public static bool Cade(float[] h, float lungo, float s, float y, float m, int quale)
        {
            if (h == null) return false;
            float sotto = Mathf.Min(Profilo(h, s, lungo), Mathf.Min(Profilo(h, s - m * 0.4f, lungo), Profilo(h, s + m * 0.4f, lungo)));
            return sotto < Intero - 0.5f && y > sotto + (Caso(quale, 7, 3) - 0.5f) * 0.09f;
        }

        // ---- l'urto

        const float Regge = 3000f;           // J per metro: sotto, il muretto ferma l'auto e non si muove
        const float Sfonda = 13000f;         // J per metro, a muro intero: sopra, ci si passa attraverso
        const float Densita = 1550f;         // kg per metro cubo di muro, vuoti compresi
        const float Largo = 0.6f;            // spessore medio

        public enum Esito { Regge, Sbreccia, Sfonda }

        /// <summary>Che cosa succede al muretto. Conta l'energia per metro di muro: a 1200 kg i primi sassi vengono giù da una
        /// quindicina di km/h, la breccia si apre da una trentina; a una moto ne servono il doppio.</summary>
        /// <param name="forza">velocità contro il muro (m/s)</param>
        /// <param name="presa">quanto muro prende (m)</param>
        /// <param name="alto">quanto è alto lì il muro</param>
        /// <param name="sotto">altezza da terra della carrozzeria: quello che resta in piedi deve ancora fermarla</param>
        /// <param name="aperto">la breccia è già aperta e ci sta passando: i bordi non fanno quasi più resistenza</param>
        public static Esito Urto(float massa, float forza, float presa, float alto, float sotto, bool aperto, out float resto)
        {
            float e = 0.5f * massa * forza * forza / (Mathf.Max(presa, 1f) + 1.2f);
            float soglia = Sfonda * Mathf.Clamp(alto / 0.9f, 0.5f, 1.3f);
            resto = 0.1f;
            if (e >= (aperto ? soglia * 0.08f : soglia)) return Esito.Sfonda;
            if (e < Regge) return Esito.Regge;
            resto = Mathf.Max(sotto + 0.14f, alto * (1f - 0.5f * Mathf.InverseLerp(Regge, soglia, e)));
            return resto > alto - 0.1f ? Esito.Regge : Esito.Sbreccia;
        }

        /// <summary>Parte della velocità contro il muro che resta all'auto dopo aver portato via quel pezzo.</summary>
        /// <param name="volume">quanto muro aveva davanti (metri di muro per altezza tolta)</param>
        public static float Resta(float massa, float volume) => massa / (massa + 0.75f * volume * Largo * Densita);

        // ---- come partono le pietre

        /// <summary>Una pietra che si stacca, nel mondo.</summary>
        public struct Sasso
        {
            public Pietra forma;
            public Matrix4x4 m;          // dalle coordinate del pezzo al mondo, com'era murata
            public Vector3 p, mezzi;     // centro e mezzi lati, lungo gli assi del pezzo
            public float gradi;          // giro del pezzo attorno alla verticale
            public float massa;
            public float alta;           // da terra
            public Vector3 v, w;         // velocità e giro alla partenza
            public bool sotto;           // finisce sotto l'auto, che le passa sopra: resta nella breccia
        }

        /// <summary>L'auto vista dal muretto nel momento dell'urto.</summary>
        public struct Botta
        {
            public Breccia breccia;
            public Vector3 verso;        // attraverso il muro, dalla parte dell'auto all'altra
            public Vector3 dopo;         // velocità dell'auto dopo l'urto
            public float forza;          // velocità contro il muro prima dell'urto
            public bool passa;           // l'ha sfondato (se no è rimasta di qua)
            public bool frana;           // nessun colpo: sassi rimasti in bilico che vengono giù da soli
        }

        /// <summary>Velocità con cui parte la pietra. Quelle davanti al muso le porta via l'auto, più svelte all'altezza del
        /// paraurti; quelle in cima restano indietro e rotolano; quelle ai lati perdono l'appoggio e scivolano nella breccia.</summary>
        public static void Lancia(ref Sasso s, in Botta c, System.Random rng)
        {
            float R(float a, float b) => a + (b - a) * (float)rng.NextDouble();
            var p = new Vector2(s.p.x, s.p.z);
            Vector2 ab = c.breccia.b - c.breccia.a, mezzo = (c.breccia.a + c.breccia.b) * 0.5f;
            var lungo = ab.sqrMagnitude > 1e-4f ? new Vector3(ab.x, 0f, ab.y).normalized : new Vector3(c.verso.z, 0f, -c.verso.x);
            float fuori = (p.x - mezzo.x) * lungo.x + (p.y - mezzo.y) * lungo.z;           // lungo il muro, dal centro della botta
            float mezza = ab.magnitude * 0.5f + c.breccia.mezza;
            float d = c.breccia.Distanza(p);
            float oltre = (p.x - mezzo.x) * c.verso.x + (p.y - mezzo.y) * c.verso.z;       // > 0: faccia dall'altra parte
            var storto = new Vector3(R(-1f, 1f), R(-0.3f, 1f), R(-1f, 1f));

            s.sotto = c.passa && s.alta < 0.65f && rng.NextDouble() < 0.7;
            if (c.frana || d > c.breccia.mezza + 0.12f)
            {
                // il bordo della breccia: cade verso il vuoto, con un'eco del colpo
                float eco = c.frana ? 0f : c.forza * 0.07f * Mathf.Exp(-(d - c.breccia.mezza) * 2f);
                s.v = lungo * (-Mathf.Sign(fuori) * R(0.2f, 0.7f)) + c.verso * (eco + (c.frana ? Mathf.Sign(oltre) * R(0.1f, 0.4f) : 0f)) + storto * 0.15f;
                s.w = new Vector3(R(-1.2f, 1.2f), R(-0.8f, 0.8f), R(-1.2f, 1.2f));
                return;
            }
            Vector3 via = c.passa ? c.dopo : c.verso * (c.forza * 0.42f);
            float quota = !c.passa ? R(0.7f, 1.1f)
                : s.alta < 0.72f ? R(0.6f, 1.2f) : R(0.35f, 0.9f);
            if (s.sotto) quota = R(0.04f, 0.45f);
            if (oltre > 0.05f) quota *= 1.15f;          // la faccia di là la spinge tutto quello che ha dietro
            quota *= 1f - 0.35f * Mathf.Clamp01(Mathf.Abs(fuori) / Mathf.Max(0.5f, mezza));       // al centro della botta più che ai lati
            float vel = via.magnitude * quota;
            Vector3 dir = via.sqrMagnitude > 0.01f ? via.normalized : c.verso;
            s.v = dir * vel + lungo * (fuori / Mathf.Max(0.5f, mezza) * vel * 0.28f) + storto * (0.25f + vel * 0.05f)
                + Vector3.up * (s.sotto ? -0.6f : vel * R(0.02f, 0.16f) * Mathf.Clamp01(s.alta + 0.2f));
            // rotola in avanti; un sasso piccolo gira più svelto di uno grosso
            var asse = new Vector3(dir.z, 0f, -dir.x);
            float grande = Mathf.Max(0.05f, (s.mezzi.x + s.mezzi.y + s.mezzi.z) / 3f);
            s.w = asse * Mathf.Min(vel / grande * R(0.1f, 0.35f), 12f) + storto * Mathf.Min(1f + vel * 0.25f, 4f);
        }

        // ---- la caduta senza fisica

        /// <summary>Una pietra che finisce di cadere per conto suo: i corpi veri servono a un crollo più nuovo.</summary>
        public struct Caduta
        {
            public Vector3 p, v, w, mezzi;
            public Quaternion q;
            public bool toccata, ferma;
        }

        /// <summary>Un passo di caduta: in volo va per la sua strada, a terra striscia e si corica sulla faccia più vicina.
        /// Tocca solo il terreno: se finisce dentro un muro ancora in piedi non si vede, e quando crolla anche quello non resta per aria.</summary>
        /// <param name="terra">quota del terreno sotto la pietra</param>
        public static void Cadi(ref Caduta c, float terra, float dt)
        {
            if (c.ferma) return;
            c.v.y -= 9.81f * dt;
            c.p += c.v * dt;
            float mezza = MezzaAltezza(c.q, c.mezzi, out Vector3 su);
            if (c.p.y > terra + mezza) { c.q = Gira(c.q, c.w, c.w.magnitude * dt); return; }

            float vel = Mathf.Sqrt(c.v.x * c.v.x + c.v.z * c.v.z), resta = Mathf.Max(0f, (c.toccata ? vel : vel * 0.6f) - 9f * dt);
            c.v = vel > 1e-4f ? new Vector3(c.v.x, 0f, c.v.z) * (resta / vel) : Vector3.zero;
            c.toccata = true;
            // la faccia che guarda già quasi in su finisce in su
            float ax = Mathf.Abs(su.x), ay = Mathf.Abs(su.y), az = Mathf.Abs(su.z);
            Vector3 faccia = ax > ay && ax > az ? new Vector3(Mathf.Sign(su.x), 0f, 0f) : ay >= az ? new Vector3(0f, Mathf.Sign(su.y), 0f) : new Vector3(0f, 0f, Mathf.Sign(su.z));
            faccia = c.q * faccia;
            float manca = Mathf.Acos(Mathf.Clamp(faccia.y, -1f, 1f)), giro = Mathf.Min(manca, 7f * dt);
            if (manca > 0.001f) c.q = Gira(c.q, Vector3.Cross(faccia, Vector3.up), giro);
            c.p.y = terra + MezzaAltezza(c.q, c.mezzi, out _);
            c.ferma = resta < 0.05f && manca - giro < 0.01f;
        }

        /// <summary>Quanto sta alto il centro di una pietra girata così, appoggiata a terra. su = la verticale vista dalla pietra.</summary>
        static float MezzaAltezza(Quaternion q, Vector3 mezzi, out Vector3 su)
        {
            su = new Quaternion(-q.x, -q.y, -q.z, q.w) * Vector3.up;
            return Mathf.Abs(su.x) * mezzi.x + Mathf.Abs(su.y) * mezzi.y + Mathf.Abs(su.z) * mezzi.z;
        }

        static Quaternion Gira(Quaternion q, Vector3 asse, float angolo)
        {
            float lungo = asse.magnitude;
            if (lungo < 1e-5f || angolo < 1e-6f) return q;
            asse *= Mathf.Sin(angolo * 0.5f) / lungo;
            q = new Quaternion(asse.x, asse.y, asse.z, Mathf.Cos(angolo * 0.5f)) * q;
            float n = 1f / Mathf.Sqrt(q.x * q.x + q.y * q.y + q.z * q.z + q.w * q.w);
            return new Quaternion(q.x * n, q.y * n, q.z * n, q.w * n);
        }
    }
}
