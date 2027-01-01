using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Quello che c'è in un bicchiere che si inclina: il pelo resta in piano nel mondo, la quantità è quella di <see cref="Livello"/>, e i cubetti di
    /// ghiaccio ci galleggiano. Il bicchiere è tondo, con l'asse lungo y; le misure sono quelle di Tools/modelli/spuntini_bar.py (caffe_ghiaccio).
    /// </summary>
    [DefaultExecutionOrder(60)]      // dopo chi muove il bicchiere (Spuntino)
    public class Liquido : MonoBehaviour
    {
        const float Fondo = -0.034f, Orlo = 0.048f, RaggioFondo = 0.0255f, RaggioOrlo = 0.0315f;
        const float Pieno = 0.68f, Resto = 0.03f;       // quanto del bicchiere è pieno all'inizio e alla fine
        const int Spicchi = 16, Giri = 3;
        const float MezzoCubetto = 0.011f, Gruppo = 0.017f;      // mezzo cubetto, e quanto si allarga il gruppo

        /// <summary>1 = appena servito, 0 = finito.</summary>
        public float Livello = 1f;

        Transform m_ghiaccio;
        Mesh m_mesh;
        Vector3[] m_v;
        float m_ultimo = -1f;
        Vector3 m_ultimoSu;

        public void Prepara(Material mat, Transform ghiaccio)
        {
            m_ghiaccio = ghiaccio;
            var go = new GameObject("caffè");
            go.transform.SetParent(transform, false);
            m_mesh = new Mesh { name = "caffè" };
            m_mesh.MarkDynamic();
            go.AddComponent<MeshFilter>().sharedMesh = m_mesh;
            go.AddComponent<MeshRenderer>().sharedMaterial = mat;
            // il pelo: il centro e Giri cerchi; il fianco: l'ultimo cerchio e il fondo, doppi perché lo spigolo sia vivo
            m_v = new Vector3[1 + Spicchi * (Giri + 2)];
            var t = new int[Spicchi * 3 + Spicchi * 6 * Giri];
            int n = 0;
            int V(int giro, int s) => 1 + giro * Spicchi + s % Spicchi;
            for (int s = 0; s < Spicchi; s++)
            {
                t[n++] = 0; t[n++] = V(0, s + 1); t[n++] = V(0, s);
                for (int g = 0; g <= Giri; g++)
                {
                    if (g == Giri - 1) continue;        // fra il pelo e la cima del fianco non c'è niente
                    t[n++] = V(g, s); t[n++] = V(g, s + 1); t[n++] = V(g + 1, s);
                    t[n++] = V(g + 1, s); t[n++] = V(g, s + 1); t[n++] = V(g + 1, s + 1);
                }
            }
            Muovi();
            m_mesh.triangles = t;
            m_mesh.RecalculateNormals();
        }

        void LateUpdate() => Muovi();

        void OnDestroy() { if (m_mesh != null) Destroy(m_mesh); }

        static float Raggio(float y) => Mathf.Lerp(RaggioFondo, RaggioOrlo, (y - Fondo) / (Orlo - Fondo));

        void Muovi()
        {
            Vector3 su = transform.InverseTransformDirection(Vector3.up);
            if (Mathf.Abs(Livello - m_ultimo) < 0.002f && (su - m_ultimoSu).sqrMagnitude < 1e-5f) return;
            m_ultimo = Livello;
            m_ultimoSu = su;
            float alto = Fondo + (Orlo - Fondo) * 0.97f, pende = Mathf.Max(su.y, 0.12f);
            Vector2 giu = new Vector2(-su.x, -su.z) / pende;        // di quanto sale il pelo spostandosi di un metro nel bicchiere
            // a che altezza passa il pelo sull'asse perché la quantità sia quella: si cerca a metà a metà
            float quanto = Mathf.Lerp(Resto, Pieno, Livello) * (Orlo - Fondo), a = Fondo - 0.25f, b = Orlo + 0.25f;
            for (int k = 0; k < 14; k++)
            {
                float m = (a + b) * 0.5f, somma = 0f;
                for (int i = 0; i < 24; i++)
                {
                    float r = RaggioOrlo * (i < 8 ? 0.45f : 0.85f), g = (i < 8 ? i / 8f : (i - 8) / 16f) * Mathf.PI * 2f;
                    somma += Mathf.Clamp(m + giu.x * r * Mathf.Cos(g) + giu.y * r * Mathf.Sin(g), Fondo, alto) - Fondo;
                }
                if (somma / 24f < quanto) a = m; else b = m;
            }
            float asse = (a + b) * 0.5f;
            m_v[0] = new Vector3(0f, Mathf.Clamp(asse, Fondo, alto), 0f);
            for (int s = 0; s < Spicchi; s++)
            {
                float g = s * Mathf.PI * 2f / Spicchi, c = Mathf.Cos(g), d = Mathf.Sin(g);
                for (int k = 0; k < Giri; k++)
                {
                    float r = RaggioFondo * (k + 1) / Giri, y = Mathf.Clamp(asse + (giu.x * c + giu.y * d) * r, Fondo, alto);
                    if (k == Giri - 1) { r = Raggio(y); y = Mathf.Clamp(asse + (giu.x * c + giu.y * d) * r, Fondo, alto); }
                    m_v[1 + k * Spicchi + s] = new Vector3(c * r, y, d * r);
                }
                m_v[1 + Giri * Spicchi + s] = m_v[1 + (Giri - 1) * Spicchi + s];
                m_v[1 + (Giri + 1) * Spicchi + s] = new Vector3(c * RaggioFondo, Fondo, d * RaggioFondo);
            }
            m_mesh.vertices = m_v;
            if (m_mesh.triangles.Length > 0) m_mesh.RecalculateNormals();
            m_mesh.RecalculateBounds();
            if (m_ghiaccio == null) return;
            // i cubetti stanno a galla in mezzo al pelo, pari con lui; dove il pelo è corto restano dentro il vetro
            float ripido = giu.magnitude, s0 = 0f;
            if (ripido > 0.01f) s0 = 0.5f * (Mathf.Max(-RaggioFondo, (Fondo - asse) / ripido) + Mathf.Min(RaggioFondo, (alto - asse) / ripido));
            float coseno = 1f / Mathf.Sqrt(1f + ripido * ripido), posto = Mathf.Max(0f, RaggioFondo - Gruppo * coseno - MezzoCubetto * ripido * coseno);
            s0 = Mathf.Clamp(s0, -posto, posto);
            float sale = Gruppo * ripido * coseno + MezzoCubetto * coseno;
            Vector2 v = ripido > 0.01f ? giu / ripido * s0 : Vector2.zero;
            m_ghiaccio.localPosition = new Vector3(v.x, Mathf.Clamp(asse + ripido * s0, Fondo + Mathf.Min(sale, 0.03f), Mathf.Max(Fondo + 0.03f, Orlo - sale)), v.y);
            m_ghiaccio.localRotation = Quaternion.FromToRotation(Vector3.up, new Vector3(-giu.x, 1f, -giu.y));
        }
    }
}
