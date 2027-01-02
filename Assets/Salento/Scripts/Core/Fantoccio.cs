using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il corpo di chi cade, in balia di peso, suolo, gradini, muri e auto (ragdoll). I conti sono in Fantoccio.Conti.cs e si provano senza Unity
    /// (Tools/prova_fantoccio.py); qui si leggono le ossa dell'ultima animazione, si guarda che cosa c'è attorno e si riscrivono le ossa. Chi è vivo,
    /// quando si è fermato, si rialza: dalla posa in cui sta passa piano alla mossa giusta, a pancia in su o a faccia in giù.
    /// Lo fa partire Ped (Ped.Cade.cs); se non si può (lontano, già troppi, un altro scheletro) resta la caduta dell'animazione.
    /// </summary>
    [DefaultExecutionOrder(70)]      // l'ultimo: le ossa adesso le decide lui
    public class Fantoccio : MonoBehaviour
    {
        const float Altezza = 0.93f;                       // le anche di chi sta in piedi
        const float ManoDaTerra = 0.05f;                   // il polso di chi si appoggia
        const float Passa = 0.5f;                          // secondi dalla posa a terra alla mossa che si rialza
        const float TempoSupino = 1.35f, TempoProno = 2.05f;
        // dove la mossa comincia con le anche, rispetto a dove resta in piedi (Rialzati e RialzatiAvanti)
        const float AncheSupino = -0.239f, AncheProno = 0.26f;

        static int s_quanti;
        static SphereCollider s_palla;
        static readonly RaycastHit[] s_giu = new RaycastHit[8];
        static readonly Collider[] s_vicini = new Collider[16];

        readonly FantoccioConti m_conti = new FantoccioConti();
        readonly Transform[] m_ossa = new Transform[FantoccioConti.Quanti], m_misure = new Transform[7];
        readonly Vector3[] m_p = new Vector3[FantoccioConti.Quanti], m_m = new Vector3[7];
        readonly Quaternion[] m_r = new Quaternion[FantoccioConti.Quanti];
        Transform[] m_tutte;
        Quaternion[] m_da;
        Ped m_ped;
        Animator m_anim;
        bool m_cade, m_sale, m_supino, m_conta, m_tonfo;
        float m_t, m_aspetta, m_guarda;
        Vector3 m_dove, m_ancheDa;
        Quaternion m_girateDa;

        /// <summary>È per terra o ci sta andando, e non decide lui.</summary>
        public bool InCorso => m_cade;
        public FantoccioConti Conti => m_conti;

        void Awake() => m_ped = GetComponent<Ped>();

        /// <summary>Si lascia andare da come sta adesso. Falso se non si può: allora si usa l'animazione.</summary>
        public bool Comincia(Vector3 va, bool morto)
        {
            if (m_cade) { if (morto) m_conti.Muore(); return true; }
            var cam = Camera.main;
            if (s_quanti >= Cellulare.Fantocci || cam == null || (cam.transform.position - transform.position).sqrMagnitude > Cellulare.FantocciEntro * Cellulare.FantocciEntro) return false;
            if (!Prendi()) return false;
            for (int i = 0; i < m_ossa.Length; i++) m_ossa[i].GetPositionAndRotation(out m_p[i], out m_r[i]);
            for (int i = 0; i < m_misure.Length; i++) m_m[i] = m_misure[i].position;
            m_conti.Tocca = Attorno;
            m_conti.Comincia(m_p, m_r, m_m, va, morto, Random.Range(1, int.MaxValue));
            m_anim.enabled = false;
            m_cade = true;
            m_sale = m_tonfo = false;
            m_t = 0f;
            m_aspetta = m_ped == Ped.Instance ? 0f : Random.Range(0.2f, 1f);
            m_dove = transform.position;
            Conta(true);
            enabled = true;
            return true;
        }

        void Conta(bool si) { if (m_conta != si) { m_conta = si; s_quanti += si ? 1 : -1; } }
        void OnDisable() => Conta(false);
        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_quanti = 0; s_palla = null; }

        /// <summary>Basta: torna tutto all'animazione, di colpo (salito su un mezzo, spostato da una scena).</summary>
        public void Smetti()
        {
            if (!m_cade && !m_sale) return;
            bool cadeva = m_cade;
            m_cade = m_sale = false;
            if (m_anim != null) m_anim.enabled = true;
            if (cadeva) m_ped.DiNuovoSu(0f);
            enabled = false;
        }

        void LateUpdate()
        {
            if (!m_cade && !m_sale) { enabled = false; return; }
            if (m_ped.Animatore != m_anim || m_anim == null || m_ped.IsInCraft || (transform.position - m_dove).sqrMagnitude > 0.64f) { Smetti(); return; }
            float dt = Time.deltaTime;
            if (m_sale) { Sale(dt); return; }
            if (m_anim.enabled) m_anim.enabled = false;      // chi era seduto a un tavolo la riaccende alzandosi
            if (m_conti.Fermo && m_ped.IsDead) { Riposa(); return; }
            if (dt <= 0f) return;
            m_conti.Avanza(dt);
            m_t += dt;
            Vector3 anche = m_conti.Posa(m_r);
            // chi lo segue (telecamera, passanti, mappa) guarda il suo posto: sotto le anche, per terra
            float suolo = Suolo(anche, 0.3f, out _, out Vector3 sotto) ? sotto.y : anche.y - Altezza;
            m_dove = new Vector3(anche.x, Mathf.Max(suolo, anche.y - Altezza), anche.z);
            transform.position = m_dove;
            Scrivi(anche);
            if (!m_tonfo && m_conti.Dove(FantoccioConti.Torace).y - m_dove.y < 0.26f)
            {
                m_tonfo = true;
                SalentoAudio.PlayTonfo(m_dove, Mathf.Clamp01(0.35f + m_conti.Corre * 0.06f));
            }
            if (m_ped.IsDead) return;
            m_ped.RestaGiu();
            bool gioca = m_ped == Ped.Instance;
            if (!(m_conti.Fermo || m_t > 6f || (m_t > (gioca ? 0.9f : 1.2f) && m_conti.Corre < (gioca ? 1.1f : 0.5f))) || anche.y - m_dove.y > 0.6f) return;
            m_aspetta -= dt;
            if (m_aspetta <= 0f) Rialza(anche);
        }

        void Scrivi(Vector3 anche)
        {
            m_ossa[0].position = anche;
            for (int i = 0; i < m_ossa.Length; i++) m_ossa[i].rotation = m_r[i];
        }

        /// <summary>Un morto fermo non costa niente; se gli arriva addosso un'auto si muove di nuovo.</summary>
        void Riposa()
        {
            Conta(false);
            if ((m_guarda -= Time.deltaTime) > 0f) return;
            m_guarda = 0.1f;
            for (int i = 0; i < Car.All.Count; i++)
            {
                var car = Car.All[i];
                if (car == null || Mathf.Abs(car.Speed) < 1f) continue;
                float r = car.BodySize.z * 0.5f + 1f + Mathf.Abs(car.Speed) * 0.15f;
                if ((car.transform.position - m_dove).sqrMagnitude < r * r) { m_conti.Sveglia(); Conta(true); return; }
            }
        }

        // ------------------------------------------------ rialzarsi
        void Rialza(Vector3 anche)
        {
            m_supino = m_conti.Supino(out Vector3 testa);
            Vector3 avanti = testa.sqrMagnitude > 0.01f ? testa.normalized * (m_supino ? -1f : 1f) : transform.forward;
            Vector3 posto = anche - avanti * (m_supino ? AncheSupino : AncheProno);
            posto.y = m_dove.y;
            if (!CiSta(ref posto))                         // contro un muro o sotto un'auto: dove c'è posto, lì vicino
                for (int i = 0; i < 16; i++)
                {
                    Vector3 q = new Vector3(anche.x, m_dove.y, anche.z) + Quaternion.Euler(0f, i * 45f, 0f) * Vector3.forward * (i < 8 ? 0.45f : 0.9f);
                    if (!CiSta(ref q)) continue;
                    posto = q;
                    break;
                }
            transform.SetPositionAndRotation(posto, Quaternion.LookRotation(avanti));
            m_dove = posto;
            Scrivi(anche);
            for (int i = 0; i < m_tutte.Length; i++) m_da[i] = m_tutte[i].localRotation;
            m_ancheDa = transform.InverseTransformPoint(anche);
            m_girateDa = Quaternion.Inverse(transform.rotation) * m_ossa[0].rotation;

            string stato = m_supino || !m_anim.HasState(0, Animator.StringToHash("RialzatiAvanti")) ? "Rialzati" : "RialzatiAvanti";
            m_anim.enabled = true;
            m_anim.Play(stato, 0, 0f);
            m_anim.Update(0f);
            m_cade = false;
            m_sale = true;
            m_t = 0f;
            Conta(false);
            m_ped.DiNuovoSu(m_supino ? TempoSupino : TempoProno);
            Sale(0f);
        }

        bool CiSta(ref Vector3 p)
        {
            if (!Suolo(p + Vector3.up * 0.3f, 0.3f, out _, out Vector3 terra) || Mathf.Abs(terra.y - m_dove.y) > 0.5f) return false;
            p.y = terra.y;
            return !Physics.CheckCapsule(p + Vector3.up * 0.5f, p + Vector3.up * 1.5f, 0.26f, ~0, QueryTriggerInteraction.Ignore);
        }

        void Sale(float dt)
        {
            m_t += dt;
            m_dove = transform.position;
            float u = Mathf.SmoothStep(0f, 1f, m_t / Passa);
            // la clip di chi sta supino comincia un po' dentro il pavimento: si tiene su finché serve
            float su = m_supino ? 0.15f * (1f - Mathf.Clamp01(m_t / TempoSupino)) : 0f;
            if (dt > 0f || m_t <= 0f)                       // in pausa le ossa sono già a posto
            {
                Vector3 anche = transform.InverseTransformPoint(m_ossa[0].position) + Vector3.up * su;
                m_ossa[0].position = transform.TransformPoint(Vector3.Lerp(m_ancheDa, anche, u));
                if (u < 1f)
                {
                    m_ossa[0].rotation = transform.rotation * Quaternion.Slerp(m_girateDa, Quaternion.Inverse(transform.rotation) * m_ossa[0].rotation, u);
                    for (int i = 0; i < m_tutte.Length; i++)
                        if (m_tutte[i] != null && m_tutte[i] != m_ossa[0]) m_tutte[i].localRotation = Quaternion.Slerp(m_da[i], m_tutte[i].localRotation, u);
                    SopraTerra(m_ossa[4], m_misure[1]);
                    SopraTerra(m_ossa[6], m_misure[2]);
                }
            }
            if (m_t > TempoSupino || (!m_supino && m_t > Passa)) { m_sale = false; enabled = false; }
        }

        /// <summary>Passando dal fianco a davanti la mano finirebbe sotto il pavimento: si alza il braccio quanto basta.</summary>
        void SopraTerra(Transform braccio, Transform mano)
        {
            Vector3 v = mano.position - braccio.position, piano = new Vector3(v.x, 0f, v.z);
            float manca = transform.position.y + ManoDaTerra - mano.position.y, lungo = v.magnitude;
            if (manca <= 0f || lungo < 0.05f || piano.sqrMagnitude < 0.0001f) return;
            float alza = Mathf.Asin(Mathf.Clamp((v.y + manca) / lungo, -1f, 1f)) - Mathf.Asin(Mathf.Clamp(v.y / lungo, -1f, 1f));
            braccio.rotation = Quaternion.AngleAxis(alza * Mathf.Rad2Deg, Vector3.Cross(piano, Vector3.up).normalized) * braccio.rotation;
        }

        // ------------------------------------------------ che cosa c'è attorno
        static bool Suolo(Vector3 p, float sopra, out Vector3 norma, out Vector3 punto, float sotto = 3f)
        {
            norma = Vector3.up;
            punto = p;
            int n = Physics.RaycastNonAlloc(p + Vector3.up * sopra, Vector3.down, s_giu, sopra + sotto, ~0, QueryTriggerInteraction.Ignore);
            float alto = float.MinValue;
            for (int i = 0; i < n; i++)
            {
                var h = s_giu[i];
                if (h.point.y <= alto || h.normal.y < 0.3f || h.distance <= 0f || Salta(h.collider)) continue;
                alto = h.point.y;
                norma = h.normal;
                punto = h.point;
            }
            return alto > float.MinValue;
        }

        /// <summary>Le persone e le cose piccole che si spostano non tengono su nessuno.</summary>
        static bool Salta(Collider c)
        {
            if (c is CharacterController || c.gameObject.layer == World.CrolloMuretti.Livello) return true;
            var rb = c.attachedRigidbody;
            return rb != null && !rb.isKinematic && rb.mass < 40f;
        }

        static int Attorno(Vector3 c, float r, Vector3[] norme, float[] quote, Vector3[] velocita)
        {
            int k = 0;
            // il suolo anche da appena sopra: una palla veloce può esserci già finita sotto col centro
            if (Suolo(c, Mathf.Min(r, 0.3f), out Vector3 su, out Vector3 punto, r))
            {
                norme[k] = su;
                quote[k] = Vector3.Dot(su, punto);
                velocita[k++] = Vector3.zero;
            }
            if (s_palla == null)
            {
                var go = new GameObject("PallaDiMisura") { layer = 2, hideFlags = HideFlags.HideInHierarchy };
                DontDestroyOnLoad(go);
                go.transform.position = Vector3.down * 5000f;
                s_palla = go.AddComponent<SphereCollider>();
                s_palla.isTrigger = true;
            }
            int n = Physics.OverlapSphereNonAlloc(c, r, s_vicini, ~0, QueryTriggerInteraction.Ignore);
            s_palla.radius = r;
            for (int i = 0; i < n && k < norme.Length; i++)
            {
                var col = s_vicini[i];
                if (Salta(col) || col is WheelCollider || col is TerrainCollider) continue;
                var t = col.transform;
                if (!Physics.ComputePenetration(s_palla, c, Quaternion.identity, col, t.position, t.rotation, out Vector3 via, out float dentro) || dentro <= 0f) continue;
                float quota = Vector3.Dot(via, c) - r + dentro;
                bool gia = false;
                for (int j = 0; j < k; j++) gia |= Vector3.Dot(norme[j], via) > 0.96f && Mathf.Abs(quote[j] - quota) < 0.04f;
                if (gia) continue;
                var rb = col.attachedRigidbody;
                norme[k] = via;
                quote[k] = quota;
                velocita[k++] = rb != null && !rb.isKinematic ? rb.GetPointVelocity(c) : Vector3.zero;
            }
            return k;
        }

        bool Prendi()
        {
            if (m_ped.Animatore == null) return false;
            if (m_anim == m_ped.Animatore && m_tutte != null) return m_ossa[0] != null;
            m_anim = m_ped.Animatore;
            m_tutte = null;
            System.Array.Clear(m_ossa, 0, m_ossa.Length);
            System.Array.Clear(m_misure, 0, m_misure.Length);
            foreach (var t in m_anim.GetComponentsInChildren<Transform>())
            {
                int i = System.Array.IndexOf(FantoccioConti.Ossa, t.name), j = System.Array.IndexOf(FantoccioConti.Misure, t.name);
                if (i >= 0) m_ossa[i] = t;
                if (j >= 0) m_misure[j] = t;
            }
            foreach (var t in m_ossa) if (t == null) return false;
            foreach (var t in m_misure) if (t == null) return false;
            m_tutte = m_ossa[0].GetComponentsInChildren<Transform>();
            m_da = new Quaternion[m_tutte.Length];
            return true;
        }
    }
}
