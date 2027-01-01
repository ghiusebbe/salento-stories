using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// La serranda che si apre sul fianco sinistro dell'autopompa e il rullo col tubo che c'è dentro (pezzi SerrandaTelo, SerrandaFondo e Naspo del
    /// modello, da Modelli/officina/autopompa.py). Il telo sale e si accorcia come quando si avvolge: il rettangolo si rifà qui, e le stecche restano
    /// larghe uguali. La muove Core/PrendeLancia.cs; quando nessuno ha più la lancia il tubo rientra e scende da sola.
    /// </summary>
    public sealed class Naspo : MonoBehaviour
    {
        /// <summary>Da dove il tubo lascia il rullo, in metri sul mezzo.</summary>
        public static readonly Vector3 Uscita = Tubo.SulRullo(0f, Tubo.Avvolto);
        const float Chiusa = 0.875f;             // la maniglia a serranda giù
        const float Stecche = 5f;                // giri di texture al metro, come nel modello
        const float Discesa = 1.6f;              // m/s, quando scende da sola

        Car m_car;
        Transform m_fondo, m_rullo, m_cinghia;
        MeshFilter m_telo;
        Light m_luce;
        Mesh m_mesh;
        readonly Vector3[] m_v = new Vector3[4];
        readonly Vector2[] m_uv = new Vector2[4];
        Vector3 m_fondoDa, m_asse;
        Quaternion m_rulloDa;
        float m_z0, m_z1, m_y0, m_y1, m_x, m_alta = Chiusa, m_steso, m_mosso = -1f;

        /// <summary>Quello di questo mezzo; null se il modello non ha la serranda che si apre.</summary>
        public static Naspo Di(Car car)
        {
            if (car == null) return null;
            if (car.TryGetComponent(out Naspo n)) return n;
            Transform telo = null, fondo = null, rullo = null;
            foreach (var t in car.GetComponentsInChildren<Transform>(true))
            {
                if (t.name == "SerrandaTelo") telo = t;
                else if (t.name == "SerrandaFondo") fondo = t;
                else if (t.name == "Naspo") rullo = t;
            }
            if (telo == null || fondo == null || rullo == null || !telo.TryGetComponent(out MeshFilter mf) || mf.sharedMesh == null) return null;
            n = car.gameObject.AddComponent<Naspo>();
            n.m_car = car;
            n.m_telo = mf;
            n.m_fondo = fondo;
            n.m_rullo = rullo;
            n.Prepara();
            return n;
        }

        void Prepara()
        {
            var auto = m_car.transform;
            // il telo di prima, misurato sul mezzo; al suo posto un rettangolo nostro
            Bounds b = m_telo.sharedMesh.bounds;
            Vector3 lo = Vector3.positiveInfinity, hi = Vector3.negativeInfinity;
            for (int k = 0; k < 8; k++)
            {
                var c = b.center + Vector3.Scale(b.extents, new Vector3((k & 1) * 2 - 1, (k & 2) - 1, (k >> 1 & 2) - 1));
                Vector3 p = auto.InverseTransformPoint(m_telo.transform.TransformPoint(c));
                lo = Vector3.Min(lo, p); hi = Vector3.Max(hi, p);
            }
            m_x = (lo.x + hi.x) * 0.5f; m_y0 = lo.y; m_y1 = hi.y; m_z0 = lo.z; m_z1 = hi.z;
            m_mesh = new Mesh { name = "serranda" };
            m_mesh.MarkDynamic();
            Telo(0f);
            m_mesh.triangles = new[] { 0, 2, 1, 0, 3, 2 };
            m_mesh.RecalculateNormals();
            m_telo.sharedMesh = m_mesh;

            m_fondoDa = auto.InverseTransformPoint(m_fondo.position);
            m_rulloDa = m_rullo.localRotation;
            m_asse = Quaternion.Inverse(m_rullo.rotation) * auto.forward;

            // la cinghia per tirarla giù: da chiusa sta dentro
            var go = GameObject.CreatePrimitive(PrimitiveType.Cube);
            go.name = "Cinghia";
            Destroy(go.GetComponent<Collider>());
            go.GetComponent<Renderer>().sharedMaterial = Looks.Material("lancia_nera", new Color(0.07f, 0.07f, 0.08f));
            m_cinghia = go.transform;
            m_cinghia.SetParent(auto, false);
            go.SetActive(false);

            // le strisce a led del vano: si accendono quando la serranda sale
            m_luce = new GameObject("LuceVano").AddComponent<Light>();
            m_luce.transform.SetParent(auto, false);
            m_luce.transform.localPosition = new Vector3(-1.13f, 1.72f, -3.05f);
            m_luce.type = LightType.Point;
            m_luce.range = 1.7f;
            m_luce.intensity = 0.9f;
            m_luce.color = new Color(1f, 0.97f, 0.90f);
            m_luce.shadows = LightShadows.None;
            m_luce.enabled = false;
        }

        /// <summary>Il telo alzato di tanto: dal fondo che sale alla fascia rossa, con le stecche che scorrono in su.</summary>
        void Telo(float su)
        {
            var t = m_telo.transform;
            var auto = m_car.transform;
            float giu = Mathf.Min(m_y0 + su, m_y1 - 0.001f);
            for (int i = 0; i < 4; i++)
            {
                float y = i < 2 ? giu : m_y1, z = i == 1 || i == 2 ? m_z0 : m_z1;         // visti da sinistra del mezzo: basso a sinistra, basso a destra, alto a destra, alto a sinistra
                m_v[i] = t.InverseTransformPoint(auto.TransformPoint(new Vector3(m_x, y, z)));
                m_uv[i] = new Vector2(z * Stecche, (y - su) * Stecche);
            }
            m_mesh.vertices = m_v;
            m_mesh.uv = m_uv;
            m_mesh.RecalculateBounds();
        }

        /// <summary>La lancia che è fuori: il rullo segue il suo tubo, e quando non c'è più si riavvolge e la serranda scende.</summary>
        public Lancia Fuori;

        /// <summary>Porta la maniglia a questa altezza da terra (sul mezzo).</summary>
        public void Porta(float maniglia)
        {
            m_mosso = Time.time;
            Metti(maniglia);
        }

        void Metti(float maniglia)
        {
            maniglia = Mathf.Max(Chiusa, maniglia);
            if (Mathf.Abs(maniglia - m_alta) < 0.0005f) return;
            m_alta = maniglia;
            float su = maniglia - Chiusa;
            var auto = m_car.transform;
            Telo(su);
            m_luce.enabled = su > 0.25f;
            m_fondo.position = auto.TransformPoint(m_fondoDa + Vector3.up * su);
            float lunga = Mathf.Min(0.51f, su - 0.04f);
            m_cinghia.gameObject.SetActive(lunga > 0.05f);
            m_cinghia.localPosition = new Vector3(-1.260f, maniglia - lunga * 0.5f, -3.073f);
            m_cinghia.localScale = new Vector3(0.005f, lunga, 0.036f);
        }

        /// <summary>I metri di tubo fuori: il rullo gira di quello che cambia.</summary>
        public void Srotola(float metri)
        {
            if (Mathf.Abs(metri - m_steso) < 0.001f) return;
            m_steso = metri;
            m_rullo.localRotation = m_rulloDa * Quaternion.AngleAxis(Mathf.Repeat(metri / Tubo.Avvolto * Mathf.Rad2Deg, 360f), m_asse);
        }

        void Update()
        {
            if (Time.time - m_mosso < 0.25f) return;         // la sta muovendo qualcuno
            if (Fuori != null) { Srotola(Fuori.Steso); return; }
            if (m_steso > 0f) { Srotola(Mathf.MoveTowards(m_steso, 0f, 14f * Time.deltaTime)); return; }
            if (m_alta > Chiusa) Metti(Mathf.MoveTowards(m_alta, Chiusa, Discesa * Time.deltaTime));
        }

        void OnDestroy() { if (m_mesh != null) Destroy(m_mesh); }
    }
}
