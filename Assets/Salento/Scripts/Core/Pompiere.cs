using UnityEngine;

namespace Salento.Core
{
    /// <summary>Un pompiere sceso dall'autopompa: va dove gli dice World/Pompieri.cs, di corsa se serve, e poi resta a guardare un punto.</summary>
    public class Pompiere : MonoBehaviour
    {
        public Ped Ped { get; private set; }
        /// <summary>È arrivato dove doveva.</summary>
        public bool Arrivato => !m_va;
        /// <summary>Dove si gira quando è arrivato.</summary>
        public Vector3 Guarda;
        /// <summary>Piantato sulle gambe, di tre quarti: la lancia sta sul fianco destro e l'acqua spinge.</summary>
        public bool Saldo;

        public const float TreQuarti = 35f;        // con il busto dritto la mano sinistra non arriva alla lancia

        Vector3 m_meta;
        float m_vicino, m_limite;
        bool m_va;

        public static Pompiere Su(Ped p)
        {
            var c = p.gameObject.AddComponent<Pompiere>();
            c.Ped = p;
            return c;
        }

        public void Vai(Vector3 dove, float vicino = 0.6f)
        {
            m_meta = dove;
            m_vicino = vicino;
            m_va = true;
            m_limite = Time.time + 6f + Vector3.Distance(transform.position, dove) * 0.8f;
        }

        void Update()
        {
            if (Ped == null || Ped.IsDead || Ped.IsInCraft) return;
            Vector3 verso = m_meta - transform.position;
            verso.y = 0f;
            float d = verso.magnitude;
            // non ci si arriva (un muretto, un'auto in mezzo): dopo un po' si ferma dov'è
            if (m_va && (d < m_vicino || Time.time > m_limite)) m_va = false;
            Ped.IsRunOn = m_va && d > 2.5f;
            Ped.IsWalkOn = m_va && !Ped.IsRunOn;
            Ped.Movement = m_va ? Ped.PathDirection(m_meta) : Vector3.zero;
            Vector3 guarda = Vector3.ProjectOnPlane(Guarda - transform.position, Vector3.up).normalized;
            Ped.Heading = m_va ? Vector3.zero : Saldo ? Quaternion.Euler(0f, TreQuarti, 0f) * guarda : guarda;
            if (Saldo && !m_va) Ped.InGuardia();
        }

        void OnDestroy()
        {
            if (Ped == null) return;
            Ped.Movement = Ped.Heading = Vector3.zero;
            Ped.IsRunOn = Ped.IsWalkOn = false;
        }
    }
}
