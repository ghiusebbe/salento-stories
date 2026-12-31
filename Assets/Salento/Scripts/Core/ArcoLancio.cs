using Salento.Missions;
using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// L'arco che fa la granata finché si mira, col cerchio dove tocca la prima volta. Il cerchio è rosso se quel punto è così vicino che lo
    /// scoppio prende anche chi la tira. Va chiesto a ogni fotogramma: appena si smette sparisce.
    /// </summary>
    public class ArcoLancio : MonoBehaviour
    {
        const int Punti = 48, Giro = 24;
        const float Passo = 0.065f, Cerchio = 0.4f;
        static ArcoLancio s_inst;

        readonly Vector3[] m_punti = new Vector3[Punti], m_giro = new Vector3[Giro];
        LineRenderer m_arco, m_cerchio;
        int m_visto;

        public static void Mostra(Vector3 da, Vector3 v, Transform io)
        {
            if (s_inst == null)
            {
                s_inst = new GameObject("ArcoLancio").AddComponent<ArcoLancio>();
                s_inst.m_arco = Linea(s_inst.transform, 0.03f, 0.055f);
                s_inst.m_cerchio = Linea(s_inst.transform, 0.05f, 0.05f);
                s_inst.m_cerchio.loop = true;
            }
            s_inst.Disegna(da, v, io);
        }

        static LineRenderer Linea(Transform padre, float inizio, float fine)
        {
            var l = new GameObject("Linea").AddComponent<LineRenderer>();
            l.transform.SetParent(padre, false);
            l.sharedMaterial = Weapons.MaterialeScia;
            l.startWidth = inizio;
            l.endWidth = fine;
            l.numCornerVertices = 2;
            l.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            l.receiveShadows = false;
            return l;
        }

        void Disegna(Vector3 da, Vector3 v, Transform io)
        {
            var w = Weapons.Get(Weapons.Granata);
            int n = 1;
            bool tocca = false;
            Vector3 su = Vector3.up;
            m_punti[0] = da;
            for (; n < Punti && !tocca && n * Passo < w.miccia; n++)
            {
                m_punti[n] = Granata.InVolo(da, v, n * Passo);
                if (!Physics.Linecast(m_punti[n - 1], m_punti[n], out var h, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) || h.collider.transform.root == io.root) continue;
                m_punti[n] = h.point;
                su = h.normal;
                tocca = true;
            }
            Vector3 fine = m_punti[n - 1];
            Color c = (fine - io.position).sqrMagnitude < w.blast * w.blast ? Hud.Rosso : Hud.Panna;
            m_arco.positionCount = n;
            m_arco.SetPositions(m_punti);
            c.a = 0.1f;
            m_arco.startColor = c;
            c.a = 0.85f;
            m_arco.endColor = c;
            m_arco.enabled = true;

            m_cerchio.enabled = tocca;
            if (tocca)
            {
                Vector3 a = Vector3.Cross(su, Mathf.Abs(su.y) > 0.9f ? Vector3.right : Vector3.up).normalized, b = Vector3.Cross(su, a);
                for (int i = 0; i < Giro; i++)
                {
                    float g = i * 2f * Mathf.PI / Giro;
                    m_giro[i] = fine + su * 0.04f + (a * Mathf.Cos(g) + b * Mathf.Sin(g)) * Cerchio;
                }
                m_cerchio.positionCount = Giro;
                m_cerchio.SetPositions(m_giro);
                m_cerchio.startColor = m_cerchio.endColor = c;
            }
            m_visto = Time.frameCount;
        }

        void LateUpdate()
        {
            if (Time.frameCount != m_visto) m_arco.enabled = m_cerchio.enabled = false;
        }
    }
}
