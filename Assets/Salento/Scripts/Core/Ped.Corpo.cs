using UnityEngine;

namespace Salento.Core
{
    /// <summary>Il corpo che sente: il peso di chi passeggia, i colpi da una parte o dall'altra, gli occhi che seguono qualcuno. La posa la fa Movenze.</summary>
    public partial class Ped
    {
        /// <summary>È un passante per i fatti suoi (lo scrive SalentoWalker): parte, si ferma e si gira con calma.</summary>
        public bool Passeggia;
        /// <summary>Chi gli piega il corpo sopra l'animazione; null se è lontano.</summary>
        public Movenze Movenze;

        // ------------------------------------------------ girarsi
        Vector3 m_volta;

        /// <summary>Si volta da quella parte restando sul posto, con calma. Se cammina non conta.</summary>
        public void VoltaVerso(Vector3 dir) { dir.y = 0f; m_volta = dir; }

        void Voltati()
        {
            var giro = Quaternion.LookRotation(m_volta);
            transform.rotation = Quaternion.RotateTowards(transform.rotation, giro, MovenzeConti.GiroPassante * Time.deltaTime);
            if (Quaternion.Angle(transform.rotation, giro) < 1f) m_volta = Vector3.zero;
        }

        // ------------------------------------------------ guardare
        Transform m_occhiChi;
        Vector3 m_occhiDove;
        float m_occhiFino;
        const float Occhi = 1.6f;

        /// <summary>Segue qualcuno con la testa per qualche secondo.</summary>
        public void Guarda(Transform chi, float secondi) { m_occhiChi = chi; m_occhiFino = Time.time + secondi; }
        /// <summary>Guarda un punto del mondo per qualche secondo.</summary>
        public void Guarda(Vector3 dove, float secondi) { m_occhiChi = null; m_occhiDove = dove; m_occhiFino = Time.time + secondi; }
        public void NonGuardarePiu() => m_occhiFino = 0f;

        /// <summary>Da che parte sta guardando (dagli occhi a quello che guarda); falso se non guarda niente di preciso.</summary>
        public bool Sguardo(out Vector3 verso)
        {
            verso = Vector3.zero;
            if (Time.time >= m_occhiFino) return false;
            Vector3 dove = m_occhiChi != null ? m_occhiChi.position + Vector3.up * Occhi : m_occhiDove;
            verso = dove - (transform.position + Vector3.up * Occhi);
            return verso.sqrMagnitude > 0.05f;
        }

        bool m_riprende;
        /// <summary>Tiene il telefono alzato davanti agli occhi e riprende quello che sta guardando (Telefonino).</summary>
        public bool Riprende
        {
            get => m_riprende;
            set
            {
                if (value && GetComponent<Telefonino>() == null) gameObject.AddComponent<Telefonino>();
                m_riprende = value;
            }
        }

        // ------------------------------------------------ colpi e spallate
        /// <summary>Quanto è messo male, da 0 a 1: zoppica. Chi gioca resiste di più.</summary>
        public float Ferito => this == Instance ? Mathf.InverseLerp(0.32f, 0.10f, Health / MaxHealth) : Mathf.InverseLerp(0.75f, 0.35f, Health / MaxHealth);

        /// <summary>Lo spinge a metri al secondo da una parte: fa i passi che servono per restare in piedi. Chi non passeggia scivola e basta.</summary>
        public void Barcolla(Vector3 verso, float velocita)
        {
            verso.y = 0f;
            if (IsDead || IsInCraft || verso.sqrMagnitude < 0.0001f) return;
            if (Passeggia || this == Instance) m_andando = Vector3.ClampMagnitude(m_andando + verso.normalized * velocita, runSpeed);
            else Spingi(verso, velocita * 0.16f, 0.2f);
        }

        /// <summary>Un colpo che arriva: il corpo cede da quella parte. Vero se l'ha preso davanti (o non si sa da dove).</summary>
        bool Accusa(float quanto, Ped chi, Vector3? da, bool muore)
        {
            m_cade = Vector3.zero;
            if (!da.HasValue && (chi == null || chi == this)) return true;
            Vector3 verso = transform.position - (da ?? chi.transform.position);
            verso.y = 0f;
            if (verso.sqrMagnitude < 0.0001f) return true;
            verso.Normalize();
            m_cade = verso;
            if (muore || IsInCraft || ATerra) return true;
            bool davanti = Vector3.Dot(verso, transform.forward) < -0.35f;
            if (Movenze != null && Movenze.Attiva)
            {
                float forza = Mathf.Clamp(9f + quanto * 0.45f, 10f, 30f);
                Movenze.Botta(verso, davanti ? forza * 0.7f : forza, forza * Random.Range(-1f, 1f));
            }
            else davanti = true;                               // lontano: resta la clip di sempre
            Barcolla(verso, this == Instance ? 0.35f : Mathf.Clamp(quanto * 0.03f, 0.3f, 1.3f));
            return davanti;
        }

        Vector3 m_cade;                                        // da che parte l'ha buttato l'ultimo colpo

        /// <summary>Il parametro Morte: 2 in avanti se preso alle spalle, se no 0 o 1 all'indietro. Preso di lato, cadendo si gira verso chi l'ha colpito.</summary>
        int ComeCade()
        {
            int come = Random.value < 0.5f ? 0 : 1;
            if (m_cade.sqrMagnitude < 0.01f) return come;
            bool avanti = Vector3.Dot(m_cade, transform.forward) > 0.45f;
            StartCoroutine(GiraCadendo(Quaternion.LookRotation(avanti ? m_cade : -m_cade)));
            return avanti ? 2 : come;
        }

        System.Collections.IEnumerator GiraCadendo(Quaternion verso)
        {
            for (float t = 0f; t < 0.3f; t += Time.deltaTime)
            {
                transform.rotation = Quaternion.RotateTowards(transform.rotation, verso, 260f * Time.deltaTime);
                yield return null;
            }
        }
    }
}
