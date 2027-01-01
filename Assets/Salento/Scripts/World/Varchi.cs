using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// I buchi nei muri dei paesi: dove c'è una porta vera (StanzeVere) la facciata si apre, e dentro la stanza spariscono muri in comune e
    /// cornici che la attraverserebbero. Le case sono già unite in mesh grandi: MeshBatcher passa di qui dopo la posa sul terreno, riquadro
    /// per riquadro, quindi il buco vale anche per le collisioni e per le mesh viste da lontano.
    /// </summary>
    public static class Varchi
    {
        /// <summary>Una scatola girata attorno alla verticale: quello che ci sta dentro si toglie.</summary>
        class Scatola
        {
            public Vector3 centro, mezza;
            public Quaternion inversa;
            public Bounds attorno;
        }

        static readonly List<Scatola> s_scatole = new List<Scatola>();
        const float Filo = 1e-4f;

        public static void Azzera() => s_scatole.Clear();

        /// <param name="centro">nel mondo, alla quota vera</param>
        /// <param name="mezza">metà delle misure, nelle coordinate girate</param>
        public static void Aggiungi(Vector3 centro, Vector3 mezza, Quaternion verso)
        {
            Vector3 x = verso * new Vector3(mezza.x, 0f, 0f), z = verso * new Vector3(0f, 0f, mezza.z);
            s_scatole.Add(new Scatola
            {
                centro = centro, mezza = mezza, inversa = new Quaternion(-verso.x, -verso.y, -verso.z, verso.w),
                attorno = new Bounds(centro, 2f * new Vector3(Mathf.Abs(x.x) + Mathf.Abs(z.x), mezza.y, Mathf.Abs(x.z) + Mathf.Abs(z.z))),
            });
        }

        struct Punto { public Vector3 q, v, n; public Vector2 uv; }

        static List<Punto> s_a = new List<Punto>(12), s_dentro = new List<Punto>(12);
        static readonly List<Punto> s_fuori = new List<Punto>(12);
        static readonly List<List<Punto>> s_pezzi = new List<List<Punto>>();
        static readonly List<int> s_tri = new List<int>();

        /// <summary>Apre i varchi in un pezzo già alla sua quota. Dove non ce ne sono costa un confronto per scatola.</summary>
        public static void Taglia(MeshBuilder b)
        {
            if (s_scatole.Count == 0 || b.triangles.Count == 0) return;
            Vector3 min = b.vertices[0], max = min;
            foreach (var p in b.vertices) { min = Vector3.Min(min, p); max = Vector3.Max(max, p); }
            var tutto = new Bounds();
            tutto.SetMinMax(min, max);
            foreach (var s in s_scatole)
                if (s.attorno.Intersects(tutto)) Taglia(b, s);
        }

        static void Taglia(MeshBuilder b, Scatola s)
        {
            Vector3 lo = s.attorno.min, hi = s.attorno.max;
            s_tri.Clear();
            bool tocca = false;
            int quanti = b.triangles.Count;
            for (int i = 0; i < quanti; i += 3)
            {
                int i0 = b.triangles[i], i1 = b.triangles[i + 1], i2 = b.triangles[i + 2];
                Vector3 p0 = b.vertices[i0], p1 = b.vertices[i1], p2 = b.vertices[i2];
                Vector3 m = Vector3.Min(p0, Vector3.Min(p1, p2)), g = Vector3.Max(p0, Vector3.Max(p1, p2));
                if (m.x > hi.x || g.x < lo.x || m.y > hi.y || g.y < lo.y || m.z > hi.z || g.z < lo.z || !Spezza(b, s, i0, i1, i2))
                {
                    s_tri.Add(i0); s_tri.Add(i1); s_tri.Add(i2);
                    continue;
                }
                tocca = true;
                foreach (var pezzo in s_pezzi)
                {
                    int da = b.vertices.Count;
                    foreach (var p in pezzo) { b.vertices.Add(p.v); b.normals.Add(p.n); b.uvs.Add(p.uv); }
                    for (int k = 2; k < pezzo.Count; k++) { s_tri.Add(da); s_tri.Add(da + k - 1); s_tri.Add(da + k); }
                }
            }
            if (!tocca) return;
            b.triangles.Clear();
            b.triangles.AddRange(s_tri);
        }

        /// <summary>Divide un triangolo sulle sei facce: in s_pezzi quello che resta fuori. Falso se dentro non c'è niente.</summary>
        static bool Spezza(MeshBuilder b, Scatola s, int i0, int i1, int i2)
        {
            s_pezzi.Clear();
            s_a.Clear();
            Metti(b, s, i0); Metti(b, s, i1); Metti(b, s, i2);
            for (int faccia = 0; faccia < 6; faccia++)
            {
                int asse = faccia >> 1;
                float segno = (faccia & 1) == 0 ? 1f : -1f, limite = s.mezza[asse];
                s_dentro.Clear(); s_fuori.Clear();
                for (int i = 0; i < s_a.Count; i++)
                {
                    Punto p = s_a[i], q = s_a[(i + 1) % s_a.Count];
                    float dp = p.q[asse] * segno - limite, dq = q.q[asse] * segno - limite;
                    if (dp <= Filo) s_dentro.Add(p);
                    if (dp >= -Filo) s_fuori.Add(p);
                    if ((dp < -Filo && dq > Filo) || (dp > Filo && dq < -Filo))
                    {
                        float t = dp / (dp - dq);
                        var m = new Punto { q = Vector3.Lerp(p.q, q.q, t), v = Vector3.Lerp(p.v, q.v, t), n = Vector3.Lerp(p.n, q.n, t).normalized, uv = Vector2.Lerp(p.uv, q.uv, t) };
                        s_dentro.Add(m); s_fuori.Add(m);
                    }
                }
                if (Ampio(s_fuori)) s_pezzi.Add(new List<Punto>(s_fuori));
                if (!Ampio(s_dentro)) return false;
                (s_a, s_dentro) = (s_dentro, s_a);
            }
            return true;
        }

        static void Metti(MeshBuilder b, Scatola s, int i) =>
            s_a.Add(new Punto { q = s.inversa * (b.vertices[i] - s.centro), v = b.vertices[i], n = b.normals[i], uv = b.uvs[i] });

        /// <summary>Un poligono vero, non una linea rimasta sul bordo.</summary>
        static bool Ampio(List<Punto> p)
        {
            if (p.Count < 3) return false;
            Vector3 a = Vector3.zero;
            for (int k = 2; k < p.Count; k++) a += Vector3.Cross(p[k - 1].q - p[0].q, p[k].q - p[0].q);
            return a.sqrMagnitude > 1e-9f;
        }
    }
}
