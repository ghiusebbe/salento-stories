using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// I jet della base che ogni tanto passano bassi sui paesi, in coppia, come succede a Galatina nei giorni di volo. Solo di giorno e col tempo
    /// buono; non si toccano e non si fermano: un minuto prima non ci sono e mezzo minuto dopo nemmeno. La gente alza gli occhi (SalentoWalker.Cielo).
    /// </summary>
    public class Sorvolo : MonoBehaviour
    {
        const float Velocita = 125f, Lungo = 1150f, Quota = 165f;
        const float Ogni = 300f, OgniMax = 720f;

        readonly Transform[] m_jet = new Transform[2];
        AudioSource m_suono;
        Vector3 m_da, m_verso;
        float m_prossimo, m_partito = -1f, m_notato;

        void Awake() => m_prossimo = Time.time + Random.Range(100f, 260f);

        void Update()
        {
            if (m_partito >= 0f) { Vola(); return; }
            if (Time.time < m_prossimo) return;
            m_prossimo = Time.time + 20f;                        // se adesso non è il momento si riprova fra poco
            if (Puo()) Parte();
        }

        static bool Puo()
        {
            var world = SalentoWorld.Instance;
            var aria = SalentoAtmosphere.Instance;
            var lui = Ped.Instance;
            if (world == null || !world.IsBuilt || world.AlBuio || aria == null || lui == null || lui.IsInPlane || Gym.Attiva || PlayerController.CutsceneActive) return false;
            return aria.Hours > 8.5f && aria.Hours < 18f && aria.CurrentWeather != SalentoAtmosphere.Weather.TemporaleEstivo;
        }

        void Parte()
        {
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            for (int i = 0; i < m_jet.Length; i++)
            {
                m_jet[i] = lib.CreaOggetto("aer_jet", transform)?.oggetto;
                if (m_jet[i] == null) { Via(); return; }
            }
            // davanti a chi guarda, di traverso: così si vedono passare
            Vector3 qui = Ped.Instance.transform.position;
            var cam = Camera.main;
            float sguardo = cam != null ? cam.transform.eulerAngles.y : 0f;
            m_verso = Quaternion.Euler(0f, sguardo + (Random.value < 0.5f ? 90f : -90f) + Random.Range(-35f, 35f), 0f) * Vector3.forward;
            Vector3 centro = qui + Quaternion.Euler(0f, sguardo, 0f) * Vector3.forward * Random.Range(70f, 150f);
            centro.y = Mathf.Max(Rilievo.Su(centro).y, qui.y) + Quota + Random.Range(-20f, 30f);
            m_da = centro - m_verso * Lungo;
            m_partito = Time.time;
            m_notato = 0f;

            m_suono = m_jet[0].gameObject.AddComponent<AudioSource>();
            m_suono.clip = SalentoAudio.GetClip("jet");
            m_suono.loop = true;
            m_suono.spatialBlend = 1f;
            m_suono.rolloffMode = AudioRolloffMode.Linear;
            m_suono.minDistance = 90f;
            m_suono.maxDistance = 800f;
            m_suono.dopplerLevel = 0.7f;
            m_suono.pitch = 1.1f;
            m_suono.volume = 0f;
            m_suono.Play();
            Posa(0f);
        }

        void Vola()
        {
            float fatta = (Time.time - m_partito) * Velocita;
            if (fatta > Lungo * 2f || (Ped.Instance != null && Ped.Instance.IsInPlane)) { Via(); return; }
            Posa(fatta);
            m_suono.volume = SalentoAudio.SfxVolume * 0.75f;
            if (Ped.Instance == null || Time.time < m_notato) return;
            Vector3 d = m_jet[0].position - Ped.Instance.transform.position;
            if (d.sqrMagnitude > 520f * 520f) return;
            m_notato = Time.time + 2.6f;
            if (Vector3.Dot(d, m_verso) < 250f) SalentoWalker.Cielo(m_jet[0], m_jet[0].position, 5f, false);
        }

        void Posa(float fatta)
        {
            for (int i = 0; i < m_jet.Length; i++)
            {
                // il gregario sta dietro, di lato e un po' più basso, e balla appena
                Vector3 lato = Vector3.Cross(Vector3.up, m_verso);
                float balla = Mathf.Sin(Time.time * 0.9f + i * 2f);
                Vector3 p = m_da + m_verso * (fatta - i * 26f) + lato * (i * 21f + balla * 0.8f) - Vector3.up * (i * 4f - balla * 0.5f);
                m_jet[i].SetPositionAndRotation(p, Quaternion.LookRotation(m_verso) * Quaternion.Euler(0f, 0f, -4f * balla));
            }
        }

        void Via()
        {
            for (int i = 0; i < m_jet.Length; i++) { if (m_jet[i] != null) Destroy(m_jet[i].gameObject); m_jet[i] = null; }
            m_suono = null;
            m_partito = -1f;
            m_prossimo = Time.time + Random.Range(Ogni, OgniMax);
        }
    }
}
