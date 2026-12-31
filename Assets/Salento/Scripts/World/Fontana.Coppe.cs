using System.Collections.Generic;
using Salento.Core;
using Salento.Geo;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// L'acqua delle fontane monumentali, a più vasche: il pelo dell'acqua nelle coppe, i veli che cadono tutto attorno dall'orlo, gli archi che
    /// escono dalle bocche e i getti alti. Tutto quello che sta fermo al suo posto è una mesh sola: un disegno solo, per quante bocche ci siano.
    /// </summary>
    public partial class Fontana
    {
        const float G = 9.81f, GettoAlto = 1.2f;                       // da qui in su il getto è una colonna che respira da sola, sotto è un ciuffo di fili

        readonly List<Transform> m_colonne = new List<Transform>();
        List<float[]> m_veli = new List<float[]>(), m_coppe = new List<float[]>();
        Mesh m_specchi;
        float m_giroVeli, m_gocceVeli, m_cerchiVeli;

        /// <summary>Vertici con la loro opacità. Queste forme non sentono le luci della scena: il colore glielo dà Colora.</summary>
        class Forma
        {
            public Mesh mesh;
            readonly List<Vector3> m_v = new List<Vector3>();
            readonly List<Vector2> m_uv = new List<Vector2>();
            readonly List<float> m_alfa = new List<float>();
            readonly List<int> m_t = new List<int>();
            Color32[] m_colori;

            public bool Vuota => m_t.Count == 0;

            public void Punto(Vector3 p, Vector2 uv, float alfa)
            {
                m_v.Add(p);
                m_uv.Add(uv);
                m_alfa.Add(Mathf.Clamp01(alfa));
            }

            public void Faccia(int a, int b, int c)
            {
                m_t.Add(a); m_t.Add(b); m_t.Add(c);
            }

            /// <summary>Unisce gli ultimi punti messi, che sono (righe + 1) file da (colonne + 1).</summary>
            public void Rete(int colonne, int righe)
            {
                int fila = colonne + 1, da = m_v.Count - fila * (righe + 1);
                for (int j = 0; j < righe; j++)
                    for (int i = 0; i < colonne; i++)
                    {
                        int k = da + j * fila + i;
                        Faccia(k, k + fila, k + 1);
                        Faccia(k + 1, k + fila, k + fila + 1);
                    }
            }

            public Mesh Chiudi(string nome)
            {
                mesh = new Mesh { name = nome };
                if (m_v.Count > 65000) mesh.indexFormat = UnityEngine.Rendering.IndexFormat.UInt32;
                mesh.SetVertices(m_v);
                mesh.SetUVs(0, m_uv);
                mesh.SetTriangles(m_t, 0);
                mesh.RecalculateBounds();
                m_colori = new Color32[m_v.Count];
                return mesh;
            }

            public void Colora(Color luce, float forza)
            {
                Color32 c = luce;
                for (int i = 0; i < m_colori.Length; i++)
                {
                    c.a = (byte)(m_alfa[i] * forza * 255f);
                    m_colori[i] = c;
                }
                mesh.colors32 = m_colori;
            }
        }

        Mesh Scorre(Forma f, string nome)
        {
            m_acque.Add(f);
            return f.Chiudi(nome);
        }

        GameObject Acqua(string nome, Mesh mesh, Vector3 dove)
        {
            var go = Pezzo(nome, mesh, s_velo, dove);
            m_scorre.Add(go);
            return go;
        }

        void Coppe(SalentoMaterials m)
        {
            m_coppe = Punti(m_dati.specchi, 4);
            m_veli = Punti(m_dati.veli, 5);
            if (m_coppe.Count > 0) Pezzo("coppe", m_specchi = Specchi(), m.AcquaVasca, Vector3.zero);

            var fermi = new Forma();
            foreach (var z in Punti(m_dati.zampilli, 5))
            {
                float pelo = Pelo(z[0], z[1], z[2]);
                if (z[3] < GettoAlto)
                {
                    Ciuffo(fermi, new Vector3(z[0], z[2], -z[1]), pelo, z[3], z[4]);
                    continue;
                }
                var f = new Forma();
                Colonna(f, z[3], z[4], z[2] - pelo);
                m_colonne.Add(Acqua("colonna", Scorre(f, "fontana_colonna"), new Vector3(z[0], z[2], -z[1])).transform);
            }
            foreach (var a in Punti(m_dati.archi, 7)) Arco(fermi, new Vector3(a[0], a[2], -a[1]), new Vector3(a[3], a[5], -a[4]), a[6]);
            foreach (var v in m_veli)
            {
                Velo(fermi, new Vector3(v[0], v[2], -v[1]), v[3], v[4]);
                m_giroVeli += v[3];
            }
            if (!fermi.Vuota) Acqua("veli", Scorre(fermi, "fontana_veli"), Vector3.zero);
        }

        /// <summary>Altezza dell'acqua sotto un punto: la coppa più alta che lo contiene, o la vasca.</summary>
        float Pelo(float x, float d, float z)
        {
            float pelo = m_dati.acqua;
            foreach (var c in m_coppe)
                if (c[2] <= z && c[2] > pelo && (x - c[0]) * (x - c[0]) + (d - c[1]) * (d - c[1]) < c[3] * c[3]) pelo = c[2];
            return pelo;
        }

        Mesh Specchi()
        {
            const int n = 32;
            var v = new List<Vector3>();
            var su = new List<Vector3>();
            var t = new List<int>();
            foreach (var c in m_coppe)
            {
                int o = v.Count;
                for (int i = 0; i <= n; i++)                            // l'ultimo è il centro
                {
                    float a = i * 6.2832f / n, r = i == n ? 0f : c[3];
                    v.Add(new Vector3(c[0] + Mathf.Cos(a) * r, c[2], -c[1] + Mathf.Sin(a) * r));
                    su.Add(Vector3.up);
                    if (i == n) continue;
                    t.Add(o + n); t.Add(o + (i + 1) % n); t.Add(o + i);
                }
            }
            var mesh = new Mesh { name = "fontana_coppe" };
            mesh.SetVertices(v);
            mesh.SetNormals(su);
            mesh.SetTriangles(t, 0);
            mesh.RecalculateBounds();
            return mesh;
        }

        /// <summary>Getto alto, con l'origine alla bocca: una colonna sottile che in cima si stringe a punta, e la pioggia che le ricade attorno.</summary>
        static void Colonna(Forma f, float alto, float largo, float bocca)
        {
            const int lati = 8, fette = 12;
            float salita = Mathf.Sqrt(2f * alto / G), caduta = Mathf.Sqrt(2f * (alto + bocca) / G), grosso = 0.022f + 0.010f * alto;
            for (int j = 0; j <= fette; j++)
            {
                float u = (float)j / fette, s = u * salita, y = G * salita * s - 0.5f * G * s * s;
                float r = Mathf.Lerp(0.020f, grosso, u) * Mathf.Sqrt(Mathf.Clamp01((1.03f - u) * 5f));
                for (int i = 0; i <= lati; i++)
                {
                    float a = i * 6.2832f / lati;
                    f.Punto(new Vector3(Mathf.Cos(a) * r, y, Mathf.Sin(a) * r), new Vector2((float)i / lati, s / Giro), Mathf.Lerp(0.95f, 0.75f, u));
                }
            }
            f.Rete(lati, fette);
            for (int velo = 0; velo < 2; velo++)
            {
                for (int j = 0; j <= fette; j++)
                {
                    float u = (float)j / fette, s = u * caduta;
                    float r = Mathf.Lerp(grosso * 0.6f, largo * (velo == 0 ? 1f : 0.55f), Mathf.Pow(u, 1.2f));
                    for (int i = 0; i <= lati; i++)
                    {
                        float a = (i + velo * 0.5f) * 6.2832f / lati;
                        f.Punto(new Vector3(Mathf.Cos(a) * r, alto * (velo == 0 ? 0.985f : 0.94f) - 0.5f * G * s * s * (velo == 0 ? 1f : 0.95f), Mathf.Sin(a) * r),
                            new Vector2((float)i / lati * 2f + velo * 0.4f, (salita + s) / Giro + velo * 0.5f), Mathf.Lerp(0.36f, 0.10f, u));
                    }
                }
                f.Rete(lati, fette);
            }
        }

        /// <summary>Filo d'acqua da una bocca a dove cade, salendo prima di "alto": due nastri in croce, e la schiuma se cade da più di mezzo metro.</summary>
        static void Arco(Forma f, Vector3 da, Vector3 a, float alto, float grosso = 1f, int fette = 12)
        {
            float salita = Mathf.Sqrt(2f * Mathf.Max(0f, alto) / G), volo = salita + Mathf.Sqrt(2f * Mathf.Max(0.02f, alto + da.y - a.y) / G);
            var piano = new Vector3(a.x - da.x, 0f, a.z - da.z) / volo;
            var lato = piano.sqrMagnitude > 1e-6f ? Vector3.Cross(Vector3.up, piano).normalized : Vector3.right;
            for (int nastro = 0; nastro < 2; nastro++)
            {
                for (int j = 0; j <= fette; j++)
                {
                    float u = (float)j / fette, s = u * volo;
                    var v = piano + Vector3.up * (G * (salita - s));
                    var p = da + piano * s + Vector3.up * (G * salita * s - 0.5f * G * s * s);
                    var fuori = (nastro == 0 ? lato : Vector3.Cross(v, lato).normalized) * Mathf.Lerp(0.018f, 0.030f + 0.022f * volo, u) * grosso;
                    float alfa = Mathf.Lerp(0.95f, 0.55f, u);
                    f.Punto(p - fuori, new Vector2(nastro * 0.43f, s / Giro), alfa);
                    f.Punto(p + fuori, new Vector2(nastro * 0.43f + 0.35f, s / Giro), alfa);
                }
                f.Rete(1, fette);
            }
            if (alto + da.y - a.y > 0.5f) Schiuma(f, a, 0.02f, 0.10f, 0.42f, 12, 0.6f);
        }

        /// <summary>Zampillo basso: sette fili dalla stessa bocca, uno dritto e gli altri che si aprono in giro, ognuno con la sua altezza.</summary>
        static void Ciuffo(Forma f, Vector3 bocca, float pelo, float alto, float largo)
        {
            const int fili = 7;
            for (int k = 0; k < fili; k++)
            {
                float caso = Mathf.Repeat(Mathf.Sin(k * 12.9898f + bocca.x * 7.823f + bocca.z * 3.772f) * 4375.85f, 1f);
                float a = (k + caso * 0.6f) * 6.2832f / (fili - 1), r = k == 0 ? largo * 0.12f : largo * Mathf.Lerp(0.55f, 1f, caso);
                Arco(f, bocca, new Vector3(bocca.x + Mathf.Cos(a) * r, pelo, bocca.z + Mathf.Sin(a) * r), k == 0 ? alto : alto * Mathf.Lerp(0.92f, 0.62f, caso), 0.75f, 8);
            }
        }

        /// <summary>L'acqua che trabocca dall'orlo di una coppa e cade in giro: a tratti fitta, a tratti quasi niente, come succede davvero.</summary>
        static void Velo(Forma f, Vector3 orlo, float raggio, float fondo)
        {
            const int fette = 6;
            int n = Mathf.Clamp(Mathf.RoundToInt(raggio * 6.2832f / 0.17f), 16, 110), giri = Mathf.Max(1, Mathf.RoundToInt(raggio * 6.2832f / 0.75f));
            float caduta = Mathf.Sqrt(2f * Mathf.Max(0.02f, orlo.y - fondo) / G);
            for (int j = 0; j <= fette; j++)
            {
                float u = (float)j / fette, s = u * caduta, r = raggio + 0.012f + 0.16f * s;
                for (int i = 0; i <= n; i++)
                {
                    float a = i * 6.2832f / n, cx = Mathf.Cos(a), cz = Mathf.Sin(a);
                    float fitto = Mathf.PerlinNoise(20f + orlo.x + cx * raggio * 1.6f, 20f + orlo.z + cz * raggio * 1.6f);
                    float filo = Mathf.PerlinNoise(60f + cx * raggio * 5.5f, 60f + orlo.x + cz * raggio * 5.5f);
                    float alfa = Mathf.Lerp(0.12f, 0.58f, Mathf.InverseLerp(0.28f, 0.66f, fitto)) * Mathf.Lerp(0.12f, 1.2f, Mathf.InverseLerp(0.36f, 0.68f, filo)) * Mathf.Lerp(1f, 0.6f, u);
                    f.Punto(new Vector3(orlo.x + cx * r, orlo.y - 0.5f * G * s * s, orlo.z + cz * r), new Vector2((float)i / n * giri, s / Giro), alfa);
                }
            }
            f.Rete(n, fette);
            Schiuma(f, new Vector3(orlo.x, fondo, orlo.z), raggio - 0.16f, raggio + 0.16f * caduta, raggio + 0.46f, n / 2, 0.42f);
        }

        /// <summary>Anello di schiuma sul pelo dell'acqua, più bianco sul raggio "pieno".</summary>
        static void Schiuma(Forma f, Vector3 o, float dentro, float pieno, float fuori, int n, float alfa)
        {
            for (int j = 0; j <= 2; j++)
            {
                float r = j == 0 ? dentro : j == 1 ? pieno : fuori;
                for (int i = 0; i <= n; i++)
                {
                    float a = i * 6.2832f / n;
                    f.Punto(o + new Vector3(Mathf.Cos(a) * r, 0.010f, Mathf.Sin(a) * r), new Vector2(Mathf.Round(Mathf.Max(1f, pieno * 8f)) * i / n, j * 0.35f), j == 1 ? alfa : 0f);
                }
            }
            f.Rete(n, 2);
        }

        /// <summary>Dove i veli toccano l'acqua rimbalzano gocce e si allargano cerchi; le coppe più larghe ne fanno di più.</summary>
        void SchizzaVeli()
        {
            m_gocceVeli += Time.deltaTime * 14f * m_giroVeli;
            m_cerchiVeli += Time.deltaTime * 4f * m_giroVeli;
            for (int n = 0; m_gocceVeli >= 1f; m_gocceVeli -= 1f)
            {
                if (++n > 6) { m_gocceVeli = 0f; break; }
                var p = SottoUnVelo(out var fuori);
                Effetti.Schizzo(p, fuori * Random.Range(-0.5f, 0.7f) + Vector3.up * Random.Range(0.7f, 2.1f), 0f, new Color(m_colore.r, m_colore.g, m_colore.b, 0.8f));
            }
            for (int n = 0; m_cerchiVeli >= 1f; m_cerchiVeli -= 1f)
            {
                if (++n > 3) { m_cerchiVeli = 0f; break; }
                Effetti.CerchioAcqua(SottoUnVelo(out _), Random.Range(0.3f, 0.8f), new Color(m_colore.r, m_colore.g, m_colore.b, 0.4f));
            }
        }

        Vector3 SottoUnVelo(out Vector3 fuori)
        {
            float scelta = Random.value * m_giroVeli, a = Random.value * 6.2832f;
            int k = 0;
            while (k < m_veli.Count - 1 && scelta > m_veli[k][3]) scelta -= m_veli[k++][3];
            var v = m_veli[k];
            fuori = transform.TransformDirection(new Vector3(Mathf.Cos(a), 0f, Mathf.Sin(a)));
            return transform.TransformPoint(new Vector3(v[0], v[4] + 0.012f, -v[1])) + fuori * (v[3] + Random.Range(0f, 0.25f));
        }

        static bool Terna(string testo, out float[] n)
        {
            var voci = Punti(testo, 3);
            n = voci.Count > 0 ? voci[0] : null;
            return n != null;
        }
    }
}
