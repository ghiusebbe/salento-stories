using System.Collections;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Prendere la lancia dall'autopompa, e rimetterla: alza la serranda, sgancia la lancia, tira fuori il tubo a bracciate facendo due passi
    /// indietro mentre il rullo gira; al ritorno la riaggancia e tira giù la serranda dalla cinghia. Il corpo lo muovono le clip Prende_Lancia e
    /// Ripone_Lancia di Tools/prende_lancia.py; qui vanno insieme serranda, rullo (Core/Naspo), lancia e tubo (Core/Lancia), e le mani
    /// stringono quelli veri. Lo usano chi gioca (World/LanciaGiocatore.cs) e i pompieri (World/Pompieri.cs).
    /// </summary>
    public sealed class PrendeLancia : MonoBehaviour
    {
        // Le tabelle qui sotto le legge anche Tools/prende_lancia.py: cambiate, va rilanciato. Metri e secondi; x a destra, y su, z verso il mezzo,
        // dai piedi di chi sta nel posto. Ogni riga è un istante e i suoi valori: in mezzo si passa morbidi (Curva).
        const float PrendeFine = 4.45f, RiponeFine = 2.70f;
        const float Sgancia = 1.80f, Aggancia = 0.95f;          // quando la lancia lascia i ganci, e quando ci torna
        // la maniglia della serranda: altezza
        static readonly float[] s_apre = { 0.50f, 0.875f,  0.72f, 1.02f,  1.06f, 1.93f,  1.26f, 2.375f };
        static readonly float[] s_chiude = { 1.42f, 2.375f,  1.60f, 2.20f,  1.90f, 1.42f,  2.04f, 0.875f };
        // di quanto è indietreggiato
        static readonly float[] s_indietro = { 2.50f, 0f,  3.05f, 0.35f,  3.42f, 0.35f,  3.95f, 0.70f };
        // la lancia: impugnatura, verso della punta
        static readonly float[] s_fuori =
        {
            1.80f, 0.133f, 1.48f, 0.67f, -1f, 0f, 0f,
            2.00f, 0.14f, 1.55f, 0.60f, -1f, 0f, 0.05f,
            2.30f, 0.20f, 1.24f, 0.28f, -0.85f, -0.10f, 0.50f,
            2.60f, 0.23f, 1.06f, 0.06f, -0.25f, -0.42f, 0.87f,
            3.90f, 0.23f, 1.06f, 0.06f, -0.25f, -0.42f, 0.87f,
            4.30f, 0.19f, 1.12f, 0.08f, -0.549f, -0.249f, 0.798f,
        };
        static readonly float[] s_dentro =
        {
            0.00f, 0.19f, 1.12f, 0.08f, -0.549f, -0.249f, 0.798f,
            0.45f, 0.17f, 1.38f, 0.34f, -0.95f, 0.02f, 0.30f,
            0.76f, 0.14f, 1.55f, 0.63f, -1f, 0f, 0f,
            0.95f, 0.133f, 1.48f, 0.67f, -1f, 0f, 0f,
        };
        // la mano sinistra sul tubo: due bracciate
        static readonly float[] s_bracciate = { 2.45f, -0.13f, 1.10f, 0.46f,  3.05f, -0.27f, 0.97f, 0.08f,  3.40f, -0.15f, 1.08f, 0.45f,  3.95f, -0.27f, 0.95f, 0.06f };
        // chi stringe cosa: mano (0 destra, 1 sinistra), cosa (0 maniglia, 1 lancia, 2 tubo, 3 cinghia), comincia, stretta, allenta, lasciata
        static readonly float[] s_presePrende =
        {
            0, 0, 0.20f, 0.46f, 1.06f, 1.18f,
            0, 1, 1.45f, 1.72f, 9f, 9.1f,
            1, 1, 1.34f, 1.76f, 2.14f, 2.30f,
            1, 2, 2.30f, 2.46f, 3.04f, 3.13f,
            1, 2, 3.20f, 3.41f, 3.92f, 4.10f,
            1, 1, 4.00f, 4.34f, 9f, 9.1f,
        };
        static readonly float[] s_preseRipone =
        {
            0, 1, -1f, -0.5f, 0.96f, 1.16f,
            1, 1, -1f, -0.5f, 0.93f, 1.05f,
            0, 3, 1.16f, 1.42f, 1.90f, 2.10f,
        };

        /// <summary>Dove si mettono i piedi, in metri sul mezzo: davanti alla serranda dietro a sinistra, guardandola.</summary>
        static readonly Vector3 s_posto = new Vector3(-1.70f, 0f, -2.95f);
        const float Traverso = 0.123f, Fuori = 0.46f;           // la maniglia dal posto: di lato e in avanti
        const float Cinghia = 0.45f;                            // dalla maniglia a dove si afferra la cinghia

        Ped m_ped;
        Car m_car;
        Naspo m_naspo;
        Lancia m_lancia;
        Animator m_anim;
        readonly Transform[] m_ossa = new Transform[ManiManubrio.Braccio * 2];
        readonly Quaternion[] m_prima = new Quaternion[ManiManubrio.Braccio];
        readonly float[] m_r = new float[6];
        bool m_mani, m_prende, m_clip, m_rumore;
        float m_t, m_ritmo, m_dietro;
        int m_stato;

        /// <summary>Sta andando davanti alla serranda, o è a metà della mossa.</summary>
        public bool Attivo { get; private set; }
        /// <summary>La lancia che ha in mano, da quando l'ha sganciata; null se è stato interrotto prima, e quando l'ha riposta.</summary>
        public Lancia InMano { get; private set; }

        static float Morbido(float da, float a, float t) => Mathf.SmoothStep(0f, 1f, (t - da) / (a - da));

        /// <summary>Dal posto (x a destra, z verso il mezzo) ai metri sul mezzo.</summary>
        static Vector3 SulMezzo(Vector3 p) => new Vector3(s_posto.x + p.z, p.y, s_posto.z - p.x);

        /// <summary>Dove ci si mette per prenderla o riporla.</summary>
        public static Vector3 Posto(Car car)
        {
            SaleScende.Libero(car, s_posto, null, out var p);
            return p;
        }

        static Quaternion Verso(Car car) => Quaternion.LookRotation(Vector3.ProjectOnPlane(car.transform.right, Vector3.up));

        /// <summary>Va davanti alla serranda e prende la lancia. Quando non è più <see cref="Attivo"/>, <see cref="InMano"/> dice com'è andata.</summary>
        public static PrendeLancia Prende(Ped ped, Car car) => Comincia(ped, car, null);

        /// <summary>Va davanti alla serranda e ripone questa lancia.</summary>
        public static PrendeLancia Ripone(Ped ped, Car car, Lancia lancia) => Comincia(ped, car, lancia);

        static PrendeLancia Comincia(Ped ped, Car car, Lancia lancia)
        {
            var p = ped.GetComponent<PrendeLancia>();
            if (p == null) p = ped.gameObject.AddComponent<PrendeLancia>();
            if (p.Attivo) return p;
            p.m_ped = ped;
            p.m_car = car;
            p.m_naspo = Naspo.Di(car);
            p.m_lancia = p.InMano = lancia;
            p.m_prende = lancia == null;
            p.m_clip = false;
            p.Attivo = p.enabled = true;
            p.StartCoroutine(p.Va());
            return p;
        }

        bool Buono => m_ped != null && !m_ped.IsDead && !m_ped.IsInCraft && !m_ped.IsSwimming && m_ped.isActiveAndEnabled
            && m_car != null && !m_car.IsWrecked && !m_car.IsBurning && Mathf.Abs(m_car.Speed) < 1.5f;

        IEnumerator Va()
        {
            // c'è un muro o un'altra auto accanto alla serranda: la prende da dove sta
            bool posto = SaleScende.Libero(m_car, s_posto, m_ped, out Vector3 dove) && SaleScende.Tranquilla(m_car);
            if (posto)
            {
                yield return m_ped.Accostati(() => m_car != null ? Posto(m_car) : m_ped.transform.position, () => m_car != null ? Verso(m_car) : m_ped.transform.rotation, () => Attivo && Buono);
                if (!Attivo) yield break;
                posto = Buono && Vector3.ProjectOnPlane(Posto(m_car) - m_ped.transform.position, Vector3.up).sqrMagnitude < 0.1f * 0.1f;
            }
            if (!Buono || (m_lancia == null && !m_prende)) { Ferma(); yield break; }
            m_anim = m_ped.Animatore;
            string nome = m_prende ? "PrendeLancia" : "RiponeLancia";
            m_stato = Animator.StringToHash(nome);
            m_mani = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_ossa, 0);
            if (!posto || m_anim == null || !m_anim.HasState(0, m_stato))     // o un corpo senza questa mossa: allunga la mano e basta
            {
                m_ped.TriggerInteract();
                yield return new WaitForSeconds(0.5f);
                if (Attivo && Buono)
                {
                    if (m_prende) { Crea(false); if (m_naspo != null) { m_naspo.Porta(s_apre[s_apre.Length - 1]); m_naspo.Fuori = m_lancia; } }
                    else Riposta();
                }
                Ferma();
                yield break;
            }
            m_t = m_dietro = 0f;
            m_rumore = false;
            m_ritmo = m_anim.speed;
            m_anim.speed = 1f;                                      // la clip va a tempo con la serranda
            m_ped.ArmaVia = true;
            m_ped.Gesto(nome, 0f, 0.15f);
            if (m_prende) Crea(true); else m_lancia.Guidata = true;
            m_clip = true;
        }

        void Crea(bool guidata)
        {
            m_lancia = Lancia.InMano(m_ped, m_car.transform, Naspo.Uscita);
            m_lancia.Guidata = guidata;
            if (!guidata) InMano = m_lancia;
        }

        void Riposta()
        {
            if (m_lancia != null) Destroy(m_lancia);
            m_lancia = InMano = null;
        }

        /// <summary>Finita, o interrotta: chi aveva già la lancia in mano se la tiene, se no resta sul mezzo e la serranda scende da sola (Naspo).</summary>
        void Ferma()
        {
            if (!Attivo) return;
            Attivo = false;
            enabled = false;
            if (m_clip && m_anim != null)
            {
                m_anim.speed = m_ritmo;
                if (m_t < (m_prende ? PrendeFine : RiponeFine) * 0.97f && m_ped != null && !m_ped.IsDead && m_ped.isActiveAndEnabled && NellaMossa()) m_ped.Gesto("A piedi", 0f, 0.2f);
            }
            if (m_clip && (m_prende ? m_t < Sgancia : m_t >= Aggancia)) Riposta();
            if (m_lancia != null) { m_lancia.Guidata = false; InMano = m_lancia; }
            if (m_naspo != null) m_naspo.Fuori = m_lancia;
            if (m_ped != null) m_ped.Lasciato();
            m_clip = false;
        }

        /// <summary>Smette subito, e la lancia torna sul mezzo anche se l'aveva già in mano.</summary>
        public void Annulla()
        {
            enabled = false;
            Riposta();
        }

        void OnDisable() { if (Attivo) Ferma(); }

        bool NellaMossa()
        {
            if (!m_anim.isActiveAndEnabled) return false;
            return (m_anim.IsInTransition(0) ? m_anim.GetNextAnimatorStateInfo(0) : m_anim.GetCurrentAnimatorStateInfo(0)).shortNameHash == m_stato;
        }

        void LateUpdate()
        {
            if (!m_clip) return;
            m_t += Time.deltaTime;
            float fine = m_prende ? PrendeFine : RiponeFine;
            if (!Buono || m_lancia == null || m_ped.Animatore != m_anim || (m_t > 0.3f && m_t < fine - 0.5f && !NellaMossa())) { Ferma(); return; }
            if (m_t >= fine || (m_t > fine - 0.35f && m_ped.Movement.sqrMagnitude > 0.04f)) { Ferma(); return; }      // in fondo si sta solo raddrizzando: chi vuole va

            // i passi indietro li fa lui davvero, tirando
            if (m_prende)
            {
                float d = Curva(s_indietro, m_t);
                m_ped.Scosta(-m_ped.transform.forward * (d - m_dietro));
                m_dietro = d;
            }

            float alta = Curva(m_prende ? s_apre : s_chiude, m_t);
            if (m_naspo != null) m_naspo.Porta(alta);
            if (!m_rumore && m_t >= (m_prende ? s_apre[0] : s_chiude[0])) { m_rumore = true; SalentoAudio.PlaySerranda(m_car.transform.TransformPoint(SulMezzo(new Vector3(0f, 1.6f, 0.47f)))); }

            // la lancia: finché è sui ganci sta col mezzo, poi con chi la porta
            Curva(m_prende ? s_fuori : s_dentro, 6, m_t, m_r);
            Vector3 p = new Vector3(m_r[0], m_r[1], m_r[2]), v = new Vector3(m_r[3], m_r[4], m_r[5]);
            float sua = m_prende ? Morbido(Sgancia, 2.3f, m_t) : 1f - Morbido(0.3f, 0.76f, m_t);
            Transform io = m_ped.transform, auto = m_car.transform;
            Vector3 dove = Vector3.Lerp(auto.TransformPoint(SulMezzo(p)), io.TransformPoint(p), sua);
            Vector3 verso = Vector3.Slerp(auto.TransformDirection(new Vector3(v.z, v.y, -v.x)).normalized, io.TransformDirection(v).normalized, sua);
            m_lancia.Mettila(dove, verso);

            // il tubo: la mano che lo tira, e il resto che si posa a terra man mano che esce
            Curva(s_bracciate, 3, m_t, m_r);
            Vector3 mano = io.TransformPoint(new Vector3(m_r[0], m_r[1], m_r[2]));
            float tira = m_prende ? Morbido(2.30f, 2.46f, m_t) * (1f - Morbido(3.95f, 4.2f, m_t)) : 0f;
            float cala = m_prende ? Morbido(2.75f, 3.95f, m_t) : 1f - Morbido(0.05f, 0.7f, m_t);
            float posa = m_prende ? Morbido(3.95f, 4.4f, m_t) : 1f - Morbido(0f, 0.5f, m_t);
            m_lancia.Stendi(mano, tira, cala, posa, !m_prende);
            if (m_naspo != null) m_naspo.Srotola(m_lancia.Steso);

            if (!m_mani) return;
            var prese = m_prende ? s_presePrende : s_preseRipone;
            for (int i = 0; i < prese.Length; i += 6)
            {
                float peso = Morbido(prese[i + 2], prese[i + 3], m_t) * (1f - Morbido(prese[i + 4], prese[i + 5], m_t));
                if (peso <= 0f) continue;
                bool destra = prese[i] < 0.5f;
                Vector3 capo, punta;
                switch ((int)prese[i + 1])
                {
                    case 0:
                        capo = auto.TransformPoint(SulMezzo(new Vector3(Traverso + 0.05f, alta, Fuori)));
                        punta = auto.TransformPoint(SulMezzo(new Vector3(Traverso - 0.05f, alta, Fuori)));
                        break;
                    case 1:
                        capo = dove + verso * (destra ? 0.08f : 0.25f);
                        punta = dove + verso * (destra ? -0.02f : 0.15f);
                        break;
                    case 2:
                        Vector3 lungo = (auto.TransformPoint(Naspo.Uscita) - mano).normalized * 0.05f;
                        capo = mano + lungo;
                        punta = mano - lungo;
                        break;
                    default:
                        capo = auto.TransformPoint(SulMezzo(new Vector3(Traverso, alta - Cinghia + 0.05f, Fuori)));
                        punta = auto.TransformPoint(SulMezzo(new Vector3(Traverso, alta - Cinghia - 0.05f, Fuori)));
                        break;
                }
                Stringi(destra ? 0 : ManiManubrio.Braccio, destra ? 1f : -1f, capo, punta, peso, io);
            }
        }

        /// <summary>Come ManiManubrio.Stringi, ma solo per una parte: 0 = il braccio della clip, 1 = la mano stretta attorno alla cosa.</summary>
        void Stringi(int b, float lato, Vector3 capo, Vector3 punta, float peso, Transform io)
        {
            for (int i = 0; i < ManiManubrio.Braccio; i++) m_prima[i] = m_ossa[b + i].localRotation;
            ManiManubrio.Stringi(m_ossa, b, lato, capo, punta, io.right, io.up, io.forward);
            if (peso >= 1f) return;
            for (int i = 0; i < ManiManubrio.Braccio; i++) m_ossa[b + i].localRotation = Quaternion.Slerp(m_prima[i], m_ossa[b + i].localRotation, peso);
        }

        static readonly float[] s_uno = new float[1];

        static float Curva(float[] k, float t)
        {
            Curva(k, 1, t, s_uno);
            return s_uno[0];
        }

        /// <summary>Passa per le chiavi senza mai superarle (Hermite con pendenze monotone): gli stessi conti di "morbida" in Tools/sale_scende.py.</summary>
        static void Curva(float[] k, int quanti, float t, float[] esce)
        {
            int riga = quanti + 1, n = k.Length / riga, i = 0;
            while (i < n - 2 && t >= k[(i + 1) * riga]) i++;
            float h = k[(i + 1) * riga] - k[i * riga], u = Mathf.Clamp01((t - k[i * riga]) / h);
            for (int c = 1; c <= quanti; c++)
            {
                float a = k[i * riga + c], b = k[(i + 1) * riga + c];
                esce[c - 1] = (1f + 2f * u) * (1f - u) * (1f - u) * a + u * (1f - u) * (1f - u) * h * Pendenza(k, riga, n, i, c)
                    + u * u * (3f - 2f * u) * b + u * u * (u - 1f) * h * Pendenza(k, riga, n, i + 1, c);
            }
        }

        static float Pendenza(float[] k, int riga, int n, int i, int c)
        {
            if (i == 0 || i == n - 1) return 0f;
            float h0 = k[i * riga] - k[(i - 1) * riga], h1 = k[(i + 1) * riga] - k[i * riga];
            float d0 = (k[i * riga + c] - k[(i - 1) * riga + c]) / h0, d1 = (k[(i + 1) * riga + c] - k[i * riga + c]) / h1;
            if (d0 * d1 <= 0f) return 0f;
            float w1 = 2f * h1 + h0, w2 = h1 + 2f * h0;
            return (w1 + w2) / (w1 / d0 + w2 / d1);
        }
    }
}
