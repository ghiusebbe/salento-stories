using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Com'è fatta: corpo a spicchi, collo, leva e anello, alta 11 cm, meno di 600 triangoli. La stessa forma, con gli spigoli smussati, è in
    /// Tools/granata_icona.py, che ne fa la figura per la ruota delle armi.
    /// </summary>
    public partial class Granata
    {
        const int Spicchi = 8, File = 5;
        const float Largo = 0.032f, Alto = 0.043f, Solco = 0.86f;          // mezza larghezza e mezza altezza del corpo, e quanto resta in fondo ai solchi

        static Mesh s_forma;
        static Material[] s_tinte;

        /// <summary>Mette il modello dentro un oggetto, dritto e col centro del corpo nell'origine.</summary>
        public static void Modello(Transform dentro, int livello = 0)
        {
            if (s_forma == null) s_forma = Forma();
            if (s_tinte == null || s_tinte[0] == null)
                s_tinte = new[] { Looks.Material("granata_corpo", new Color(0.27f, 0.32f, 0.17f)), Looks.Material("granata_ferro", new Color(0.52f, 0.50f, 0.44f)) };
            var go = new GameObject("Modello") { layer = livello };
            go.transform.SetParent(dentro, false);
            go.AddComponent<MeshFilter>().sharedMesh = s_forma;
            go.AddComponent<MeshRenderer>().sharedMaterials = s_tinte;
        }

        static readonly List<Vector3> s_v = new List<Vector3>();

        static Mesh Forma()
        {
            s_v.Clear();
            var corpo = new List<int>();
            var ferro = new List<int>();

            // il corpo: ogni spicchio è una piastrella che sporge dal solco
            for (int f = 0; f < File; f++)
            {
                float y0 = Mathf.Lerp(-Alto, Alto, f / (float)File), y1 = Mathf.Lerp(-Alto, Alto, (f + 1f) / File), my = (y1 - y0) * 0.16f;
                for (int s = 0; s < Spicchi; s++)
                {
                    float a0 = s * 2f * Mathf.PI / Spicchi, a1 = (s + 1) * 2f * Mathf.PI / Spicchi, ma = (a1 - a0) * 0.13f;
                    Vector3 p0 = Pelle(a0, y0, Solco), p1 = Pelle(a1, y0, Solco), p2 = Pelle(a1, y1, Solco), p3 = Pelle(a0, y1, Solco);
                    Vector3 q0 = Pelle(a0 + ma, y0 + my, 1f), q1 = Pelle(a1 - ma, y0 + my, 1f), q2 = Pelle(a1 - ma, y1 - my, 1f), q3 = Pelle(a0 + ma, y1 - my, 1f);
                    Vector3 fuori = (q0 + q1 + q2 + q3) * 0.25f;
                    Faccia(corpo, q0, q1, q2, q3, fuori);
                    Faccia(corpo, p0, p1, q1, q0, fuori);
                    Faccia(corpo, p1, p2, q2, q1, fuori);
                    Faccia(corpo, p2, p3, q3, q2, fuori);
                    Faccia(corpo, p3, p0, q0, q3, fuori);
                }
            }
            for (int s = 0; s < Spicchi; s++)
            {
                float a0 = s * 2f * Mathf.PI / Spicchi, a1 = (s + 1) * 2f * Mathf.PI / Spicchi;
                Tre(corpo, new Vector3(0f, -Alto, 0f), Pelle(a0, -Alto, Solco), Pelle(a1, -Alto, Solco), Vector3.down);
                Tre(corpo, new Vector3(0f, Alto, 0f), Pelle(a0, Alto, Solco), Pelle(a1, Alto, Solco), Vector3.up);
            }

            // collo e tappo
            Tubo(ferro, 0.0115f, Alto - 0.002f, Alto + 0.014f);
            Tubo(ferro, 0.0150f, Alto + 0.014f, Alto + 0.023f);

            // la leva: esce dal tappo e scende lungo il corpo
            var leva = new[] { new Vector2(-0.010f, 0.0685f), new Vector2(0.020f, 0.0685f), new Vector2(0.037f, 0.049f), new Vector2(0.041f, 0.012f), new Vector2(0.038f, -0.016f) };
            for (int i = 0; i + 1 < leva.Length; i++)
            {
                Vector2 t = (leva[i + 1] - leva[i]).normalized, n = new Vector2(-t.y, t.x) * 0.0016f;
                Vector3 P(Vector2 q, float x) => new Vector3(x, q.y, q.x);
                const float M = 0.0075f;
                Vector2 a = leva[i], b = leva[i + 1];
                Faccia(ferro, P(a + n, -M), P(a + n, M), P(b + n, M), P(b + n, -M), P(n, 0f));
                Faccia(ferro, P(a - n, -M), P(a - n, M), P(b - n, M), P(b - n, -M), P(-n, 0f));
                Faccia(ferro, P(a + n, M), P(a - n, M), P(b - n, M), P(b + n, M), Vector3.right);
                Faccia(ferro, P(a + n, -M), P(a - n, -M), P(b - n, -M), P(b + n, -M), Vector3.left);
            }

            // l'anello della spoletta, accanto al collo dalla parte opposta
            const int Giri = 10;
            Vector3 centro = new Vector3(0f, Alto + 0.010f, -0.027f);
            for (int i = 0; i < Giri; i++)
                for (int k = 0; k < 4; k++)
                    Faccia(ferro, centro + Anello(i, k), centro + Anello(i + 1, k), centro + Anello(i + 1, k + 1), centro + Anello(i, k + 1),
                           Anello(i + 0.5f, k + 0.5f) - Anello(i + 0.5f, k + 2.5f));

            var m = new Mesh { name = "granata" };
            m.SetVertices(s_v);
            m.subMeshCount = 2;
            m.SetTriangles(corpo, 0);
            m.SetTriangles(ferro, 1);
            m.RecalculateNormals();
            m.RecalculateBounds();
            return m;

            Vector3 Anello(float i, float k)
            {
                float a = i * 2f * Mathf.PI / Giri, b = k * 0.5f * Mathf.PI, r = 0.0125f + 0.0018f * Mathf.Cos(b);
                return new Vector3(0.0018f * Mathf.Sin(b), r * Mathf.Sin(a), r * Mathf.Cos(a));
            }
        }

        static Vector3 Pelle(float angolo, float y, float quanto)
        {
            float r = Largo * quanto * Mathf.Pow(1f - Mathf.Pow(Mathf.Abs(y) / (Alto * 1.12f), 2.6f), 1f / 2.6f);
            return new Vector3(r * Mathf.Cos(angolo), y, r * Mathf.Sin(angolo));
        }

        static void Tubo(List<int> tri, float r, float y0, float y1)
        {
            for (int s = 0; s < Spicchi; s++)
            {
                float a0 = s * 2f * Mathf.PI / Spicchi, a1 = (s + 1) * 2f * Mathf.PI / Spicchi;
                Vector3 u = new Vector3(Mathf.Cos(a0) * r, 0f, Mathf.Sin(a0) * r), v = new Vector3(Mathf.Cos(a1) * r, 0f, Mathf.Sin(a1) * r);
                Vector3 giu = Vector3.up * y0, su = Vector3.up * y1;
                Faccia(tri, giu + u, giu + v, su + v, su + u, u + v);
                Tre(tri, su, su + u, su + v, Vector3.up);
            }
        }

        static void Faccia(List<int> tri, Vector3 a, Vector3 b, Vector3 c, Vector3 d, Vector3 fuori)
        {
            Tre(tri, a, b, c, fuori);
            Tre(tri, a, c, d, fuori);
        }

        /// <summary>Un triangolo che guarda verso 'fuori', coi suoi tre vertici: gli spigoli restano netti.</summary>
        static void Tre(List<int> tri, Vector3 a, Vector3 b, Vector3 c, Vector3 fuori)
        {
            int n = s_v.Count;
            s_v.Add(a);
            s_v.Add(b);
            s_v.Add(c);
            bool dritto = Vector3.Dot(Vector3.Cross(b - a, c - a), fuori) >= 0f;
            tri.Add(n);
            tri.Add(dritto ? n + 1 : n + 2);
            tri.Add(dritto ? n + 2 : n + 1);
        }
    }
}
