using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Le frecce del traffico: due punti arancioni che lampeggiano sui fanali, davanti e dietro. Una mesh sola per tutte, con lo stesso
    /// disegno delle luci dei semafori (LuceSemaforo.shader). Da che parte lo decide VehicleAI.Freccia.
    /// </summary>
    public class Frecce : MonoBehaviour
    {
        const float Acceso = 0.36f, Giro = 0.7f;        // secondi: un'ottantina di lampi al minuto, come quelle vere
        static readonly Color Arancio = new Color(1f, 0.42f, 0.03f);

        Mesh m_mesh;
        Material m_mat;
        readonly List<Vector3> m_v = new List<Vector3>(), m_n = new List<Vector3>();
        readonly List<Color> m_c = new List<Color>();
        readonly List<Vector2> m_uv = new List<Vector2>();
        readonly List<int> m_t = new List<int>();

        void LateUpdate()
        {
            m_v.Clear(); m_n.Clear(); m_c.Clear(); m_uv.Clear(); m_t.Clear();
            var tutte = VehicleAI.InGiro;
            for (int i = 0; i < tutte.Count; i++)
            {
                var ai = tutte[i];
                if (ai == null || ai.Freccia == 0 || ai.Vehicle == null || ai.Vehicle.IsWrecked) continue;
                if (Mathf.Repeat(Time.time + i * 0.23f, Giro) > Acceso) continue;      // non tutte insieme
                ai.Vehicle.Fanali(ai.Freccia, out var davanti, out var dietro);
                Vector3 f = ai.transform.forward, fuori = ai.transform.right * (ai.Freccia * 0.5f);
                Punto(davanti, f + fuori);
                Punto(dietro, fuori - f);
            }
            if (m_v.Count == 0) return;
            if (m_mat == null)
            {
                var sh = Resources.Load<Shader>("Salento/LuceSemaforo");
                if (sh == null) { enabled = false; return; }
                m_mat = new Material(sh);
                m_mat.SetFloat("_Size", 0.17f);
                m_mesh = new Mesh { name = "Frecce" };
                m_mesh.MarkDynamic();
            }
            m_mesh.Clear();
            m_mesh.SetVertices(m_v); m_mesh.SetNormals(m_n); m_mesh.SetColors(m_c); m_mesh.SetUVs(0, m_uv); m_mesh.SetTriangles(m_t, 0);
            m_mesh.bounds = new Bounds(m_v[0], Vector3.one * 2000f);
            Graphics.DrawMesh(m_mesh, Matrix4x4.identity, m_mat, 0, null, 0, null, false, false);
        }

        void Punto(Vector3 p, Vector3 verso)
        {
            int o = m_v.Count;
            for (int k = 0; k < 4; k++)
            {
                m_v.Add(p); m_n.Add(verso); m_c.Add(Arancio);
                m_uv.Add(new Vector2(k == 1 || k == 2 ? 1f : 0f, k > 1 ? 1f : 0f));
            }
            m_t.Add(o); m_t.Add(o + 1); m_t.Add(o + 2); m_t.Add(o); m_t.Add(o + 2); m_t.Add(o + 3);
        }

        void OnDestroy()
        {
            if (m_mesh != null) Destroy(m_mesh);
            if (m_mat != null) Destroy(m_mat);
        }
    }
}
