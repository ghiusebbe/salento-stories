using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Le mani di chi spinge una porta passando: sopra l'animazione del cammino il braccio si alza, il palmo si appoggia sull'anta e la segue
    /// finché è aperta, poi torna giù. Dove toccare lo dice a ogni fotogramma la porta (World/StanzeVere.cs, PortaVera) con <see cref="Tocca"/>.
    /// </summary>
    public class SpingePorta : MonoBehaviour
    {
        class Mano
        {
            public Vector3 punto, palmo;       // rispetto a chi spinge: se la porta smette di chiamare, la mano non resta indietro
            public float quanto, voluto;
            public readonly Quaternion[] letto = new Quaternion[ManiManubrio.Braccio], scritto = new Quaternion[ManiManubrio.Braccio];
        }
        readonly Mano[] m_mani = { new Mano(), new Mano() };
        readonly Transform[] m_ossa = new Transform[ManiManubrio.Braccio * 2];
        Ped m_ped;
        Animator m_anim;
        bool m_intero;

        public static SpingePorta Di(Ped ped)
        {
            var s = ped.GetComponent<SpingePorta>();
            return s != null ? s : ped.gameObject.AddComponent<SpingePorta>();
        }

        void Awake() => m_ped = GetComponent<Ped>();

        /// <summary>mano: 0 destra, 1 sinistra. punto: dove va il palmo; palmo: da che parte spinge; quanto: 0 il braccio com'è, 1 sulla porta.</summary>
        public void Tocca(int mano, Vector3 punto, Vector3 palmo, float quanto)
        {
            var m = m_mani[mano];
            m.voluto = quanto;
            if (quanto <= 0f) return;
            m.punto = transform.InverseTransformPoint(punto);
            m.palmo = transform.InverseTransformDirection(palmo);
            enabled = true;
        }

        void LateUpdate()
        {
            if (m_ped.Animatore != m_anim)             // il primo giro, o si è cambiato vestito
            {
                m_anim = m_ped.Animatore;
                m_intero = m_anim != null && ManiManubrio.TrovaBraccia(m_anim, m_ossa, 0);
                m_mani[0].quanto = m_mani[1].quanto = 0f;
            }
            bool puo = m_intero && !m_ped.IsDead && !m_ped.ATerra && !m_ped.IsInCraft && !m_ped.IsSwimming;
            bool finito = true;
            for (int i = 0; i < 2; i++)
            {
                var m = m_mani[i];
                if (!puo) { m.quanto = m.voluto = 0f; continue; }
                int b = i * ManiManubrio.Braccio;
                // se l'animazione non ha riscritto le ossa (gioco in pausa) si riparte da com'erano
                for (int k = 0; k < ManiManubrio.Braccio; k++)
                {
                    if (m.quanto > 0f && m_ossa[b + k].localRotation.Equals(m.scritto[k])) m_ossa[b + k].localRotation = m.letto[k];
                    else m.letto[k] = m_ossa[b + k].localRotation;
                }
                m.quanto = Mathf.MoveTowards(m.quanto, m.voluto, Time.deltaTime * (m.voluto > m.quanto ? 7f : 4f));
                m.voluto = 0f;
                if (m.quanto <= 0f) continue;
                finito = false;
                Vector3 palmo = transform.TransformDirection(m.palmo), dentro = transform.right * (i == 0 ? -1f : 1f);
                Presa.Appoggia(m_ossa, b, transform.TransformPoint(m.punto), palmo, Vector3.up + dentro * 0.25f, Mathf.SmoothStep(0f, 1f, m.quanto), transform);
                for (int k = 0; k < ManiManubrio.Braccio; k++) m.scritto[k] = m_ossa[b + k].localRotation;
            }
            if (finito) enabled = false;
        }
    }
}
