using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Faccia dei personaggi con le forme del viso di Rocketbox (*_facial.fbx, Tools/rig_ual.py --viso):
    /// la bocca segue le lettere della battuta (italiano e dialetto si leggono come si scrivono), le palpebre sbattono,
    /// l'umore (felice, triste, arrabbiato, sorpreso, paura, disgusto) cambia sopracciglia, occhi e bocca.
    /// Chi chiacchiera per strada (Ped.IsTalking) muove la bocca a vuoto.
    /// </summary>
    public class Faccia : MonoBehaviour
    {
        SkinnedMeshRenderer m_smr;
        readonly Dictionary<string, int> m_idx = new Dictionary<string, int>();
        SkinnedMeshRenderer m_barba;      // la barba del barbiere (Taglio.cs) ha le stesse forme del viso: prende gli stessi pesi
        int[] m_dellaBarba;
        int m_forme;            // quante sono del viso: dopo ci sono quelle del corpo (Corpo.cs), che qui non si toccano
        float[] m_w, m_target;
        Ped m_ped;

        string m_text;
        float m_t0, m_dur;
        float m_nextBlink, m_blinkUntil;
        readonly Dictionary<string, float> m_mood = new Dictionary<string, float>();
        float m_babbleNext; int m_babbleVis;

        // visemi Oculus: 0 sil, 1 PP, 2 FF, 3 TH, 4 DD, 5 kk, 6 CH, 7 SS, 8 nn, 9 RR, 10 aa, 11 E, 12 I, 13 O, 14 U
        static readonly string[] Vis = { "AA_VI_00", "AA_VI_01", "AA_VI_02", "AA_VI_03", "AA_VI_04", "AA_VI_05", "AA_VI_06",
            "AA_VI_07", "AA_VI_08", "AA_VI_09", "AA_VI_10", "AA_VI_11", "AA_VI_12", "AA_VI_13", "AA_VI_14" };

        static readonly Dictionary<string, Dictionary<string, float>> Umori = new Dictionary<string, Dictionary<string, float>>
        {
            { "felice", new Dictionary<string, float> { { "AK_44", 1f }, { "AK_45", 1f }, { "AK_19", .45f }, { "AK_20", .45f }, { "AK_04", .3f }, { "AK_05", .3f } } },
            { "triste", new Dictionary<string, float> { { "AK_03", 1f }, { "AK_30", .9f }, { "AK_31", .9f }, { "AK_11", .5f }, { "AK_12", .5f } } },
            { "arrabbiato", new Dictionary<string, float> { { "AK_01", 1f }, { "AK_02", 1f }, { "AK_50", .7f }, { "AK_51", .7f }, { "AK_30", .4f }, { "AK_31", .4f }, { "AK_19", .5f }, { "AK_20", .5f } } },
            { "sorpreso", new Dictionary<string, float> { { "AK_03", 1f }, { "AK_04", 1f }, { "AK_05", 1f }, { "AK_21", 1f }, { "AK_22", 1f }, { "AK_25", .35f } } },
            { "paura", new Dictionary<string, float> { { "AK_03", 1f }, { "AK_21", 1f }, { "AK_22", 1f }, { "AK_30", .6f }, { "AK_31", .6f }, { "AK_25", .2f } } },
            { "disperato", new Dictionary<string, float> { { "AK_03", 1f }, { "AK_30", 1f }, { "AK_31", 1f }, { "AK_19", .6f }, { "AK_20", .6f } } },
            { "disgusto", new Dictionary<string, float> { { "AK_50", 1f }, { "AK_51", 1f }, { "AK_01", .6f }, { "AK_02", .6f }, { "AK_30", .5f }, { "AK_31", .5f } } },
        };

        /// <summary>La faccia del personaggio, se il suo modello ne ha una (null per i modelli senza forme del viso).</summary>
        public static Faccia Of(Ped p)
        {
            if (p == null) return null;
            var f = p.GetComponent<Faccia>();
            if (f == null) f = p.gameObject.AddComponent<Faccia>();
            return f.Bind() ? f : null;
        }

        /// <summary>Sta nel modello appena sostituito ("Aspetto_Old", che sparisce a fine fotogramma: vedi Looks.RebuildPlayerLook).</summary>
        static bool Vecchio(Transform t)
        {
            for (; t != null; t = t.parent) if (t.name == "Aspetto_Old") return true;
            return false;
        }

        bool Bind()
        {
            if (m_smr != null && m_smr.gameObject.activeInHierarchy && !Vecchio(m_smr.transform)) return true;
            m_smr = null;
            m_idx.Clear();
            foreach (var r in GetComponentsInChildren<SkinnedMeshRenderer>())
            {
                if (Vecchio(r.transform) || r.name == "Barba") continue;
                var m = r.sharedMesh;
                if (m == null) continue;
                m_forme = m.blendShapeCount;
                while (m_forme > 0 && Corpo.Forma(m.GetBlendShapeName(m_forme - 1))) m_forme--;
                if (m_forme == 0) continue;
                m_smr = r;
                for (int i = 0; i < m_forme; i++) m_idx[Chiave(m.GetBlendShapeName(i))] = i;
                m_w = new float[m_forme];
                m_target = new float[m_forme];
                for (int i = 0; i < m_forme; i++) r.SetBlendShapeWeight(i, 0f);      // da qui in poi si scrive solo quello che cambia
                break;
            }
            m_ped = GetComponent<Ped>();
            LegaBarba();
            return m_smr != null;
        }

        static string Chiave(string n)
        {
            int dot = n.LastIndexOf('.');   // Unity può chiamarle "uccio.AA_VI_10_aa"
            if (dot >= 0) n = n.Substring(dot + 1);
            return n.Length >= 8 && n.StartsWith("AA_VI") ? n.Substring(0, 8) : n.Length >= 5 ? n.Substring(0, 5) : n;
        }

        /// <summary>Barba cambiata: da adesso è quella nuova a seguire la bocca.</summary>
        public void Rilega() { if (m_smr != null && !Vecchio(m_smr.transform)) LegaBarba(); }

        void LegaBarba()
        {
            m_barba = m_smr != null ? Taglio.BarbaDi(transform) : null;
            if (m_barba == null) return;
            m_dellaBarba = new int[m_forme];
            for (int i = 0; i < m_forme; i++) m_dellaBarba[i] = -1;
            var b = m_barba.sharedMesh;
            for (int i = 0; i < b.blendShapeCount; i++)
                if (m_idx.TryGetValue(Chiave(b.GetBlendShapeName(i)), out int k)) { m_dellaBarba[k] = i; m_barba.SetBlendShapeWeight(i, m_w[k] * 100f); }
        }

        /// <summary>Muove la bocca sulla battuta per durata secondi.</summary>
        public void Parla(string text, float durata)
        {
            if (!Bind()) return;
            m_text = (text ?? "").ToLowerInvariant();
            m_t0 = Time.time;
            m_dur = Mathf.Max(0.5f, durata * 0.88f);   // finisce un attimo prima del sottotitolo
        }

        public void Zitto() => m_text = null;

        /// <summary>Quanto tiene chiusi gli occhi quando non li sbatte: 1 = dorme, a metà chi ha bevuto.</summary>
        [System.NonSerialized] public float Chiusi;

        /// <summary>Quanto apre la bocca per mangiare (Spuntino): 0 = la muovono solo le parole.</summary>
        [System.NonSerialized] public float Bocca;

        /// <summary>Espressione: felice, triste, arrabbiato, sorpreso, paura, disgusto; vuoto o "neutro" = normale.</summary>
        public void Umore(string umore)
        {
            m_mood.Clear();
            if (!string.IsNullOrEmpty(umore) && Umori.TryGetValue(umore, out var u))
                foreach (var kv in u) m_mood[kv.Key] = kv.Value;
        }

        static int Visema(char c, char next)
        {
            switch (c)
            {
                case 'a': case 'à': return 10;
                case 'e': case 'è': case 'é': return 11;
                case 'i': case 'ì': case 'j': case 'y': return 12;
                case 'o': case 'ò': case 'ó': return 13;
                case 'u': case 'ù': return 14;
                case 'p': case 'b': case 'm': return 1;
                case 'f': case 'v': return 2;
                case 't': case 'd': return 4;
                case 'c': return next == 'i' || next == 'e' || next == 'h' ? 6 : 5;
                case 'k': case 'g': case 'q': return 5;
                case 's': case 'z': case 'x': return next == 'c' ? 6 : 7;
                case 'n': case 'l': return 8;
                case 'r': return 9;
                default: return 0;
            }
        }

        void LateUpdate()
        {
            if (m_smr == null || m_w == null) return;
            System.Array.Clear(m_target, 0, m_target.Length);

            // 1) bocca
            int vis = 0; float amp = 0f;
            if (m_text != null)
            {
                float k = (Time.time - m_t0) / m_dur;
                if (k >= 1f) m_text = null;
                else if (m_text.Length > 0)
                {
                    float pos = k * m_text.Length;
                    int i = Mathf.Min((int)pos, m_text.Length - 1);
                    char c = m_text[i], n = i + 1 < m_text.Length ? m_text[i + 1] : ' ';
                    vis = Visema(c, n);
                    amp = vis >= 10 ? 0.85f : vis == 1 ? 1f : vis == 0 ? 0f : 0.6f;
                    if (char.IsPunctuation(c)) { vis = 0; amp = 0f; }   // pausa sulle virgole
                }
            }
            else if (m_ped != null && m_ped.IsTalking)   // chiacchiere per strada: bocca a vuoto
            {
                if (Time.time > m_babbleNext)
                {
                    m_babbleNext = Time.time + Random.Range(0.07f, 0.16f);
                    m_babbleVis = Random.value < 0.25f ? 0 : Random.Range(1, 15);
                }
                vis = m_babbleVis; amp = vis == 0 ? 0f : 0.55f;
            }
            if (vis > 0) Set(Vis[vis], amp);
            if (Bocca > 0f) Set(Vis[10], Bocca);

            // 2) umore
            foreach (var kv in m_mood) Set(kv.Key, kv.Value * 1.5f);   // in gioco, con la luce piatta, servono più marcate

            // 3) palpebre
            if (Time.time > m_nextBlink)
            {
                m_blinkUntil = Time.time + 0.13f;
                m_nextBlink = Time.time + Random.Range(2f, 5.5f);
            }
            float chiusi = Time.time < m_blinkUntil ? 1f : Chiusi;
            if (chiusi > 0f) { Set("AK_09", chiusi); Set("AK_10", chiusi); }

            // morbido: la bocca segue in fretta, l'espressione con calma
            // una forma arrivata a posto non si riscrive: un viso fermo non costa niente, e a zero spaccato Unity la salta
            float dt = Time.deltaTime, bocca = 1f - Mathf.Exp(-22f * dt), calma = 1f - Mathf.Exp(-6f * dt), scatto = 1f - Mathf.Exp(-30f * dt);
            bool sbatte = Time.time < m_blinkUntil;
            for (int i = 0; i < m_w.Length; i++)
            {
                float prima = m_w[i], meta = m_target[i];
                if (prima == meta) continue;
                float w = Mathf.Lerp(prima, meta, sbatte || meta == 0f && prima > 0.9f ? scatto : i <= 14 ? bocca : calma);
                if (Mathf.Abs(w - meta) < 0.002f) w = meta;
                m_w[i] = w;
                m_smr.SetBlendShapeWeight(i, w * 100f);
                if (m_barba != null && m_dellaBarba[i] >= 0) m_barba.SetBlendShapeWeight(m_dellaBarba[i], w * 100f);
            }
        }

        void Set(string key, float v)
        {
            if (m_idx.TryGetValue(key, out int i)) m_target[i] = Mathf.Max(m_target[i], v);
        }
    }
}
