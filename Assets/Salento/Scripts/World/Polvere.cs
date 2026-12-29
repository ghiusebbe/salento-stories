using UnityEngine;
using UnityEngine.Rendering;
using Salento.Core;

namespace Salento.World
{
    /// <summary>
    /// Polvere e pollini nell'aria attorno a chi gioca (29/12/2026): pochi granelli chiari che salgono piano, spinti dal vento.
    /// Di giorno e all'aperto; di notte, al chiuso e con il temporale si spengono. Un solo particellare, che segue la telecamera.
    /// </summary>
    public class Polvere : MonoBehaviour
    {
        /// <summary>Granelli emessi al secondo col sole pieno: su telefono dimezzati.</summary>
        const float PerSecondo = 14f;

        ParticleSystem m_ps;
        Transform m_cam;

        void Start()
        {
            var go = new GameObject("PolvereNellAria");
            go.transform.SetParent(transform, false);
            m_ps = go.AddComponent<ParticleSystem>();
            m_ps.Stop(true, ParticleSystemStopBehavior.StopEmittingAndClear);

            var main = m_ps.main;
            main.simulationSpace = ParticleSystemSimulationSpace.World;
            main.loop = true;
            main.startLifetime = new ParticleSystem.MinMaxCurve(5f, 9f);
            main.startSpeed = 0f;
            main.startSize = new ParticleSystem.MinMaxCurve(0.05f, 0.11f);
            main.startColor = new Color(1f, 0.96f, 0.84f, 0.5f);
            main.maxParticles = 160;

            var em = m_ps.emission;
            em.rateOverTime = 0f;   // lo regola Update, secondo ora e luogo

            var sh = m_ps.shape;
            sh.shapeType = ParticleSystemShapeType.Box;
            sh.scale = new Vector3(26f, 8f, 26f);

            var vel = m_ps.velocityOverLifetime;
            vel.enabled = true;
            vel.space = ParticleSystemSimulationSpace.World;
            vel.x = new ParticleSystem.MinMaxCurve(0.15f, 0.55f);
            vel.y = new ParticleSystem.MinMaxCurve(0.05f, 0.25f);
            vel.z = new ParticleSystem.MinMaxCurve(-0.4f, -0.05f);

            var noise = m_ps.noise;
            noise.enabled = true;
            noise.strength = 0.25f;
            noise.frequency = 0.4f;

            // compaiono e svaniscono piano, senza scatti
            var col = m_ps.colorOverLifetime;
            col.enabled = true;
            var g = new Gradient();
            g.SetKeys(new[] { new GradientColorKey(Color.white, 0f), new GradientColorKey(Color.white, 1f) },
                      new[] { new GradientAlphaKey(0f, 0f), new GradientAlphaKey(1f, 0.2f), new GradientAlphaKey(1f, 0.8f), new GradientAlphaKey(0f, 1f) });
            col.color = g;

            var r = m_ps.GetComponent<ParticleSystemRenderer>();
            r.renderMode = ParticleSystemRenderMode.Billboard;
            r.shadowCastingMode = ShadowCastingMode.Off;
            r.receiveShadows = false;
            r.sharedMaterial = Effetti.Materiale("alone", false);
            m_ps.Play();
        }

        void LateUpdate()
        {
            if (m_ps == null) return;
            if (m_cam == null) { var c = Camera.main; if (c != null) m_cam = c.transform; else return; }
            m_ps.transform.position = m_cam.position + m_cam.forward * 10f;

            float quanto = 0f;
            var atm = SalentoAtmosphere.Instance;
            if (atm != null && !atm.IsIndoors)
            {
                float h = atm.Hours;
                float giorno = Mathf.Clamp01(Mathf.Min(h - 6.5f, 19.5f - h) / 1.5f);   // alba e tramonto: sfuma
                if (atm.CurrentWeather == SalentoAtmosphere.Weather.TemporaleEstivo) giorno = 0f;
                quanto = giorno * PerSecondo * (Cellulare.Attivo ? 0.5f : 1f);
            }
            var em = m_ps.emission;
            em.rateOverTime = quanto;
        }
    }
}
