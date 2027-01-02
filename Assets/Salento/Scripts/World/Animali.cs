using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Gli animali dei paesi: i piccioni in piazza (Piccioni) e i gatti sui muretti e accanto alle porte (Gatto). I cani li portano i passanti (Guinzaglio), le pecore il pastore (Gregge).
    /// Pochi, attorno a chi gioca; nascono e spariscono dove non si vede. Sta insieme a PedestrianManager.
    /// </summary>
    public class Animali : MonoBehaviour
    {
        static Animali s_inst;
        static readonly Dictionary<string, Texture2D> s_fogli = new Dictionary<string, Texture2D>();
        static readonly List<Soglie.Porta> s_porte = new List<Soglie.Porta>();

        readonly Piccioni m_piccioni = new Piccioni();
        readonly List<Gatto> m_gatti = new List<Gatto>();
        readonly System.Random m_rng = new System.Random(19);
        float m_cerca;

        static int Gatti => Cellulare.Attivo ? 1 : 3;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_inst = null; s_fogli.Clear(); }

        internal static Texture2D Foglio(string nome)
        {
            if (!s_fogli.TryGetValue(nome, out var t)) s_fogli[nome] = t = Resources.Load<Texture2D>("Salento/animali/" + nome);
            return t;
        }

        /// <summary>Uno sparo, uno scoppio, un clacson, due auto che si toccano: chi sta entro raggio scappa.</summary>
        public static void Spavento(Vector3 dove, float raggio)
        {
            if (s_inst == null) return;
            s_inst.m_piccioni.Spavento(dove, raggio);
            Gregge.Spavento(dove, raggio);
            foreach (var g in s_inst.m_gatti) if (g != null && (g.transform.position - dove).sqrMagnitude < raggio * raggio * 0.3f) g.Spavento(dove);
            foreach (var g in Guinzaglio.Tutti) if ((g.DoveCane - dove).sqrMagnitude < raggio * raggio * 0.3f) g.Spavento(dove);
        }

        void OnEnable() { s_inst = this; Inquadratura.Disegna(m_piccioni.Disegna); Inquadratura.Disegna(Gregge.Disegna); }
        void OnDisable() { Inquadratura.Togli(m_piccioni.Disegna); Inquadratura.Togli(Gregge.Disegna); if (s_inst == this) s_inst = null; }

        void Update()
        {
            var world = SalentoWorld.Instance;
            var io = Ped.Instance;
            if (world == null || !world.IsBuilt || io == null || Time.deltaTime <= 0f) return;
            m_piccioni.Passo(Time.deltaTime);
            Gregge.Passo(Time.deltaTime);
            if (Time.time < m_cerca) return;
            m_cerca = Time.time + 0.9f;
            Vector3 focus = io.transform.position;
            bool piove = SalentoAtmosphere.Pioggia > 0.05f;
            for (int i = m_gatti.Count - 1; i >= 0; i--)
            {
                var g = m_gatti[i];
                if (g == null) { m_gatti.RemoveAt(i); continue; }
                float d = (g.transform.position - focus).magnitude;
                if (d < 85f && !((g.InFuga || piove) && d > 9f && !PedestrianManager.SiVede(g.transform.position))) continue;
                Destroy(g.gameObject);
                m_gatti.RemoveAt(i);
            }
            if (!piove && !Gym.Attiva && m_gatti.Count < Gatti) Cerca(focus);
        }

        bool Va(Vector3 p, Vector3 focus)
        {
            float d = (p - focus).magnitude;
            if (d < 16f || d > 65f || PedestrianManager.SiVede(p)) return false;
            foreach (var g in m_gatti) if (g != null && (g.transform.position - p).sqrMagnitude < 14f * 14f) return false;
            return true;
        }

        void Cerca(Vector3 focus)
        {
            var net = TrafficManager.Network;
            var vicini = PedestrianManager.LocalSidewalks;
            if (net == null || vicini.Count == 0) return;
            if (m_rng.NextDouble() < 0.3)
            {
                // accanto a una porta, con le spalle al muro
                Soglie.Vicine(focus, 60f, s_porte);
                for (int i = 0; i < 6 && s_porte.Count > 0; i++)
                {
                    var porta = s_porte[m_rng.Next(s_porte.Count)];
                    Vector3 p = Rilievo.A(porta.dove + porta.fuori * 0.35f + Vector3.Cross(Vector3.up, porta.fuori) * (m_rng.NextDouble() < 0.5 ? -0.95f : 0.95f));
                    if (!Va(p, focus) || !Physics.Raycast(p + Vector3.up * 0.9f, Vector3.down, out var h, 1.3f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) || h.normal.y < 0.97f || h.rigidbody != null) continue;
                    if (Physics.CheckSphere(h.point + Vector3.up * 0.28f, 0.18f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) continue;
                    Nasce(h.point, porta.fuori, Vector3.zero);
                    return;
                }
                return;
            }
            // un piano basso ai lati della via: muretti, panchine, cofani
            for (int i = 0; i < 10; i++)
            {
                int k = vicini[m_rng.Next(vicini.Count)];
                if (k >= net.sidewalks.Count) continue;
                var sw = net.sidewalks[k];
                if (!Va(sw.pos, focus)) continue;
                Vector3 lato = Vector3.Cross(Vector3.up, sw.dir).normalized * (m_rng.NextDouble() < 0.5 ? -1f : 1f), suolo = Rilievo.A(sw.pos);
                for (float l = sw.halfWidth + 0.2f; l < sw.halfWidth + 6f; l += 0.3f)
                {
                    if (!Piano(suolo + lato * l, suolo.y, out var p) || !Piano(p + sw.dir * 0.2f, suolo.y, out var a) || !Piano(p - sw.dir * 0.2f, suolo.y, out var b)) continue;
                    if (Mathf.Abs(a.y - p.y) + Mathf.Abs(b.y - p.y) > 0.05f || Physics.CheckSphere(p + Vector3.up * 0.3f, 0.17f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) continue;
                    // è lungo abbastanza da passeggiarci?
                    bool lungo = Piano(p + sw.dir * 1.2f, suolo.y, out a) && Piano(p - sw.dir * 1.2f, suolo.y, out b) && Mathf.Abs(a.y - b.y) < 0.12f;
                    Nasce(p, -lato, lungo ? sw.dir.normalized : Vector3.zero);
                    return;
                }
            }
        }

        static bool Piano(Vector3 p, float suolo, out Vector3 su)
        {
            su = default;
            if (!Physics.Raycast(new Vector3(p.x, suolo + 2f, p.z), Vector3.down, out var h, 2.2f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore)) return false;
            su = h.point;
            float alto = h.point.y - suolo;
            return alto > 0.35f && alto < 1.4f && h.normal.y > 0.97f && !(h.collider is CharacterController) && !(h.collider is CapsuleCollider)
                && (h.rigidbody == null || h.rigidbody.linearVelocity.sqrMagnitude < 0.01f);
        }

        void Nasce(Vector3 p, Vector3 verso, Vector3 lungo)
        {
            var g = Gatto.Crea(p, verso, lungo, m_rng);
            if (g != null) m_gatti.Add(g);
        }
    }
}
