using System.Collections.Generic;
using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>La forma della lancia e del suo tubo.</summary>
    public partial class Lancia
    {
        // Pezzi torniti: colore (0 nero, 1 rosso, 2 ottone, 3 acciaio), poi centro (su, avanti) e raggio ai due capi. L'origine è dove il manico si
        // attacca alla canna. La tabella la legge anche Tools/anteprima_prende_lancia.py.
        static readonly float[] s_pezzi =
        {
            3, 0f, -0.050f, 0.0150f, 0f, 0.300f, 0.0150f,
            0, 0f, -0.046f, 0.0200f, 0f, -0.032f, 0.0270f,
            0, 0f, -0.032f, 0.0270f, 0f, 0.056f, 0.0270f,
            0, 0f, 0.056f, 0.0270f, 0f, 0.078f, 0.0175f,
            3, 0f, 0.000f, 0.0285f, 0f, 0.022f, 0.0285f,
            0, -0.012f, 0.004f, 0.0180f, -0.045f, -0.003f, 0.0165f,
            0, -0.045f, -0.003f, 0.0165f, -0.075f, -0.010f, 0.0190f,
            0, -0.075f, -0.010f, 0.0190f, -0.118f, -0.021f, 0.0165f,
            0, -0.118f, -0.021f, 0.0165f, -0.132f, -0.025f, 0.0220f,
            3, -0.022f, 0.060f, 0.0045f, -0.098f, 0.056f, 0.0045f,
            3, -0.098f, 0.056f, 0.0045f, -0.128f, -0.022f, 0.0045f,
            0, 0f, 0.132f, 0.0170f, 0f, 0.144f, 0.0240f,
            0, 0f, 0.144f, 0.0240f, 0f, 0.276f, 0.0240f,
            0, 0f, 0.276f, 0.0240f, 0f, 0.288f, 0.0170f,
            1, 0f, 0.296f, 0.0190f, 0f, 0.322f, 0.0330f,
            1, 0f, 0.322f, 0.0330f, 0f, 0.386f, 0.0330f,
            0, 0f, 0.384f, 0.0370f, 0f, 0.422f, 0.0390f,
            2, 0f, 0.422f, 0.0300f, 0f, 0.440f, 0.0290f,
            2, 0f, -0.050f, 0.0190f, 0f, -0.072f, 0.0230f,
            2, 0f, -0.072f, 0.0230f, 0f, -0.100f, 0.0230f,
            0, 0f, -0.100f, 0.0230f, 0f, -0.160f, 0.0185f,
        };
        static readonly Color[] s_tinte = { new Color(0.075f, 0.075f, 0.08f), new Color(0.62f, 0.07f, 0.06f), new Color(0.72f, 0.58f, 0.30f), new Color(0.60f, 0.61f, 0.62f) };
        static readonly string[] s_nomi = { "lancia_nera", "lancia_rossa", "lancia_ottone", "lancia_acciaio" };
        /// <summary>Il tubo di gomma: rosso mattone.</summary>
        internal static readonly Color Gomma = new Color(0.50f, 0.13f, 0.09f);
        const float Attacco = 0.108f;                // dal manico a dove il tubo entra nella lancia
        const int Lati = 14, LatiTubo = 8;
        static Mesh s_forma;

        void Forma()
        {
            if (s_forma == null) s_forma = Tornita();
            m_lancia.gameObject.AddComponent<MeshFilter>().sharedMesh = s_forma;
            var m = new Material[s_nomi.Length];
            for (int i = 0; i < m.Length; i++) m[i] = Looks.Material(s_nomi[i], s_tinte[i]);
            m_lancia.gameObject.AddComponent<MeshRenderer>().sharedMaterials = m;

            m_gomma = new GameObject("Tubo").transform;
            m_maglia = new Mesh { name = "tubo" };
            m_maglia.MarkDynamic();
            m_gomma.gameObject.AddComponent<MeshFilter>().sharedMesh = m_maglia;
            m_gomma.gameObject.AddComponent<MeshRenderer>().sharedMaterial = Looks.Material("tubo_naspo", Gomma);
            m_tubo.Terra = Suolo;
        }

        static Mesh Tornita()
        {
            var v = new List<Vector3>();
            var n = new List<Vector3>();
            var t = new List<int>[s_nomi.Length];
            for (int i = 0; i < t.Length; i++) t[i] = new List<int>();
            for (int k = 0; k < s_pezzi.Length; k += 7)
            {
                var tri = t[(int)s_pezzi[k]];
                Vector3 a = new Vector3(0f, s_pezzi[k + 1], s_pezzi[k + 2]), b = new Vector3(0f, s_pezzi[k + 4], s_pezzi[k + 5]);
                float ra = s_pezzi[k + 3], rb = s_pezzi[k + 6];
                Vector3 asse = b - a;
                float lungo = asse.magnitude;
                asse /= lungo;
                Vector3 x = Vector3.right, y = Vector3.Cross(asse, x);
                int v0 = v.Count;
                for (int i = 0; i <= Lati; i++)
                {
                    float g = i * 2f * Mathf.PI / Lati;
                    Vector3 r = x * Mathf.Cos(g) + y * Mathf.Sin(g), su = (r * lungo + asse * (ra - rb)).normalized;
                    v.Add(a + r * ra); n.Add(su);
                    v.Add(b + r * rb); n.Add(su);
                }
                for (int i = 0; i < Lati; i++)
                {
                    int p = v0 + i * 2;
                    tri.Add(p); tri.Add(p + 2); tri.Add(p + 1);
                    tri.Add(p + 1); tri.Add(p + 2); tri.Add(p + 3);
                }
                for (int capo = 0; capo < 2; capo++)
                {
                    int c = v.Count;
                    for (int i = 0; i < Lati; i++) { v.Add(v[v0 + i * 2 + capo]); n.Add(capo == 0 ? -asse : asse); }
                    for (int i = 1; i < Lati - 1; i++)
                    {
                        tri.Add(c);
                        tri.Add(c + (capo == 0 ? i + 1 : i));
                        tri.Add(c + (capo == 0 ? i : i + 1));
                    }
                }
            }
            var m = new Mesh { name = "lancia", subMeshCount = t.Length };
            m.SetVertices(v);
            m.SetNormals(n);
            for (int i = 0; i < t.Length; i++) m.SetTriangles(t[i], i);
            m.RecalculateBounds();
            return m;
        }

        // ------------------------------------------------------------------ il tubo

        readonly Tubo m_tubo = new Tubo();
        Transform m_gomma;
        Mesh m_maglia;
        static readonly List<Vector3> s_linea = new List<Vector3>(), s_vert = new List<Vector3>(), s_norm = new List<Vector3>();
        static readonly List<int> s_tri = new List<int>();
        static readonly RaycastHit[] s_colpi = new RaycastHit[8];
        int m_anelli = -1;

        void TogliTubo()
        {
            if (m_gomma != null) Destroy(m_gomma.gameObject);
            if (m_maglia != null) Destroy(m_maglia);
        }

        Tubo.Mezzo Mezzo => new Tubo.Mezzo { O = m_mezzo.position, X = m_mezzo.right, Y = m_mezzo.up, Z = m_mezzo.forward };

        /// <summary>La mano che tira il tubo: dov'è, e se ci sta scorrendo sopra.</summary>
        internal void Tira(bool tira, Vector3 mano, bool scorre)
        {
            if (tira) m_tubo.Afferra(mano, scorre);
            else m_tubo.Lascia();
        }

        /// <summary>Il rullo ne riprende, fino a lasciarne fuori tanti metri.</summary>
        internal void Riavvolge(float metri) => m_tubo.Riavvolge(metri);

        /// <summary>Da un punto del tubo, dove va quello che torna al rullo.</summary>
        internal Vector3 VersoIlRullo(Vector3 da)
        {
            Vector3 r = Mezzo.Fuori(Tubo.SulRullo(Mathf.Max(m_tubo.Angolo, 0.6f), Tubo.Avvolto));
            return (r - da).sqrMagnitude > 0.01f ? r : da + m_mezzo.right;
        }

        /// <summary>Manda avanti il tubo e lo ridisegna. cammina: quello posato per terra resta lì, e chi torna indietro lo raccoglie.</summary>
        internal void Segue(bool cammina)
        {
            m_tubo.Muovi(Time.deltaTime, Mezzo, m_lancia.position - m_lancia.forward * Attacco, m_lancia.forward, transform.position, cammina);
            Disegna();
        }

        /// <summary>La quota della terra sotto un punto: quello che c'è di fermo; se non c'è niente, quella di chi la porta.</summary>
        float Suolo(Vector3 p, float piedi)
        {
            int n = Physics.RaycastNonAlloc(new Vector3(p.x, Mathf.Max(p.y, piedi) + 0.5f, p.z), Vector3.down, s_colpi, 4f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore);
            float alto = float.MinValue;
            for (int i = 0; i < n; i++)
            {
                var c = s_colpi[i].collider;
                if (c.attachedRigidbody != null || c is CharacterController) continue;
                alto = Mathf.Max(alto, s_colpi[i].point.y);
            }
            return alto > float.MinValue ? alto : piedi;
        }

        /// <summary>Un tubo vero, tondo: fitto vicino ai due capi, che si vedono da vicino; il lungo tratto per terra ha un giro ogni punto.</summary>
        void Disegna()
        {
            const int capo = 34, parti = 3;
            var auto = Mezzo;
            int n = m_tubo.Punti;
            s_linea.Clear();
            for (int i = 3; i > 0; i--) s_linea.Add(auto.Fuori(Tubo.SulRullo(m_tubo.Angolo + i * 0.28f, Tubo.Avvolto - 0.007f * i)));      // ancora sul rullo
            for (int i = 0; i < n - 1; i++)
            {
                Vector3 b = m_tubo.Punto(i), c = m_tubo.Punto(i + 1);
                s_linea.Add(b);
                if (i >= capo && i < n - 1 - capo) continue;
                Vector3 a = i > 0 ? m_tubo.Punto(i - 1) : s_linea[2], d = i < n - 2 ? m_tubo.Punto(i + 2) : c + m_lancia.forward * Tubo.Passo;
                for (int j = 1; j < parti; j++)
                {
                    float u = (float)j / parti;
                    s_linea.Add(0.5f * (2f * b + (c - a) * u + (2f * a - 5f * b + 4f * c - d) * (u * u) + (3f * b - a - 3f * c + d) * (u * u * u)));
                }
            }
            s_linea.Add(m_tubo.Punto(n - 1));

            Vector3 o = m_mezzo.position;
            m_gomma.SetPositionAndRotation(o, Quaternion.identity);
            s_vert.Clear();
            s_norm.Clear();
            int q = s_linea.Count;
            Vector3 lato = Vector3.zero;
            Bounds cassa = new Bounds(s_linea[0] - o, Vector3.zero);
            for (int i = 0; i < q; i++)
            {
                Vector3 verso = (s_linea[Mathf.Min(i + 1, q - 1)] - s_linea[Mathf.Max(i - 1, 0)]).normalized;
                lato = i == 0 ? Vector3.Cross(verso, Mathf.Abs(verso.y) < 0.9f ? Vector3.up : Vector3.right) : Vector3.ProjectOnPlane(lato, verso);
                lato.Normalize();
                Vector3 su = Vector3.Cross(verso, lato), p = s_linea[i] - o;
                cassa.Encapsulate(p);
                for (int k = 0; k < LatiTubo; k++)
                {
                    float g = k * 2f * Mathf.PI / LatiTubo;
                    Vector3 r = lato * Mathf.Cos(g) + su * Mathf.Sin(g);
                    s_vert.Add(p + r * Tubo.Raggio);
                    s_norm.Add(r);
                }
            }
            if (q != m_anelli)
            {
                m_anelli = q;
                s_tri.Clear();
                for (int i = 0; i < q - 1; i++)
                    for (int k = 0; k < LatiTubo; k++)
                    {
                        int a = i * LatiTubo + k, b = i * LatiTubo + (k + 1) % LatiTubo;
                        s_tri.Add(a); s_tri.Add(b); s_tri.Add(a + LatiTubo);
                        s_tri.Add(b); s_tri.Add(b + LatiTubo); s_tri.Add(a + LatiTubo);
                    }
                m_maglia.Clear();
                m_maglia.SetVertices(s_vert);
                m_maglia.SetNormals(s_norm);
                m_maglia.SetTriangles(s_tri, 0, false);
            }
            else
            {
                m_maglia.SetVertices(s_vert);
                m_maglia.SetNormals(s_norm);
            }
            cassa.Expand(Tubo.Raggio * 4f);
            m_maglia.bounds = cassa;
        }
    }
}
