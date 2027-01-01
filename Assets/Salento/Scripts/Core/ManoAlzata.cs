using System.Collections.Generic;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Le braccia in alto, sopra l'animazione che c'è (le clip gesti così non ce li hanno). <see cref="Su"/>: il braccio destro che si
    /// agita di chi chiama il taxi. <see cref="Arresa"/>: le mani in alto, ferme e aperte, di chi si trova una pistola puntata.
    /// Si accendono e si spengono così, e le braccia salgono e scendono piano.
    /// </summary>
    public class ManoAlzata : MonoBehaviour
    {
        const int Braccio = 0, Avambraccio = 1, Mano = 2;

        public bool Su, Arresa;

        /// <summary>Un braccio con la sua mano: le ossa dell'animazione, e come le abbiamo lasciate noi.</summary>
        class Lato
        {
            public float segno;                       // 1 destra, -1 sinistra
            public float quanto;
            public readonly Transform[] ossa = new Transform[3];
            public readonly Quaternion[] letto = new Quaternion[3], scritto = new Quaternion[3];
            public Transform medio, indice, mignolo;
            public readonly List<Transform> dita = new List<Transform>();
            public readonly List<Quaternion> tese = new List<Quaternion>(), ditaLetto = new List<Quaternion>(), ditaScritto = new List<Quaternion>();
            public bool Intero => ossa[Braccio] != null && ossa[Avambraccio] != null && ossa[Mano] != null && medio != null && indice != null && mignolo != null;
        }
        readonly Lato m_destro = new Lato { segno = 1f }, m_sinistro = new Lato { segno = -1f };
        Ped m_ped;
        float m_fase;
        bool m_fermo;                                 // l'ultima volta le mani erano alzate per arrendersi: scendono da lì

        void Awake()
        {
            m_ped = GetComponent<Ped>();
            m_fase = transform.position.x;
            foreach (var t in GetComponentsInChildren<Transform>())
            {
                var l = t.name.EndsWith(".R") ? m_destro : t.name.EndsWith(".L") ? m_sinistro : null;
                if (l == null || !t.name.StartsWith("DEF-")) continue;
                string nome = t.name.Substring(4, t.name.Length - 6);
                if (nome.StartsWith("f_"))
                {
                    l.dita.Add(t);
                    l.tese.Add(t.localRotation);      // appena creato è ancora nella posa del modello, con la mano aperta
                    l.ditaLetto.Add(t.localRotation);
                    l.ditaScritto.Add(t.localRotation);
                }
                switch (nome)
                {
                    case "upper_arm": l.ossa[Braccio] = t; break;
                    case "forearm": l.ossa[Avambraccio] = t; break;
                    case "hand": l.ossa[Mano] = t; break;
                    case "f_middle.01": l.medio = t; break;
                    case "f_index.01": l.indice = t; break;
                    case "f_pinky.01": l.mignolo = t; break;
                }
            }
            if (!m_destro.Intero || !m_sinistro.Intero) enabled = false;
        }

        void LateUpdate()
        {
            bool puo = m_ped != null && !m_ped.IsDead && !m_ped.ATerra;
            if (puo && (Su || Arresa)) m_fermo = Arresa;
            Muovi(m_destro, puo && (Su || Arresa));
            Muovi(m_sinistro, puo && Arresa);
        }

        void Muovi(Lato l, bool su)
        {
            if (l.quanto <= 0f && !su) return;
            // se l'animazione non ha riscritto le ossa (gioco in pausa, fuori vista) si riparte da com'erano
            for (int i = 0; i < 3; i++)
            {
                if (l.quanto > 0f && l.ossa[i].localRotation.Equals(l.scritto[i])) l.ossa[i].localRotation = l.letto[i];
                else l.letto[i] = l.ossa[i].localRotation;
            }
            for (int i = 0; i < l.dita.Count; i++)
            {
                if (l.quanto > 0f && l.dita[i].localRotation.Equals(l.ditaScritto[i])) l.dita[i].localRotation = l.ditaLetto[i];
                else l.ditaLetto[i] = l.dita[i].localRotation;
            }
            l.quanto = Mathf.MoveTowards(l.quanto, su ? 1f : 0f, Time.deltaTime * 3f);
            float k = Mathf.SmoothStep(0f, 1f, l.quanto);
            Alza(l, k, m_fermo ? 0f : Mathf.Sin(Time.time * 7f + m_fase));
            for (int i = 0; i < l.dita.Count; i++)
                l.ditaScritto[i] = l.dita[i].localRotation = Quaternion.Slerp(l.ditaLetto[i], l.tese[i], 0.8f * k);
            for (int i = 0; i < 3; i++) l.scritto[i] = l.ossa[i].localRotation;
        }

        // Misure provate in Blender: il saluto su un uomo e una donna della folla, le mani in alto sulle quattro anziane.
        void Alza(Lato l, float k, float onda)
        {
            Transform braccio = l.ossa[Braccio], avambraccio = l.ossa[Avambraccio], mano = l.ossa[Mano];
            Vector3 fuori = transform.right * l.segno, avanti = transform.forward, su = Vector3.up;
            Quaternion braccio0 = braccio.localRotation, avambraccio0 = avambraccio.localRotation, mano0 = mano.localRotation;

            // chi chiama: il polso sopra la testa, un po' in fuori e avanti; il gomito resta di lato.
            // chi si arrende: i polsi all'altezza della testa, coi gomiti in fuori e in basso
            Vector3 spalla = braccio.position, verso = m_fermo ? su * 0.27f + fuori * 0.20f + avanti * 0.16f : su * 0.46f + fuori * (0.16f + 0.07f * onda) + avanti * 0.12f;
            float a = (avambraccio.position - spalla).magnitude, b = (mano.position - avambraccio.position).magnitude;
            float d = Mathf.Min(verso.magnitude, (a + b) * 0.96f);
            verso.Normalize();
            float h = (a * a - b * b + d * d) / (2f * d);
            Vector3 polo = Vector3.ProjectOnPlane(m_fermo ? fuori - su * 0.9f : fuori + avanti * 0.25f, verso).normalized;
            Vector3 gomito = spalla + verso * h + polo * Mathf.Sqrt(Mathf.Max(0f, a * a - h * h));
            braccio.rotation = Quaternion.FromToRotation(avambraccio.position - spalla, gomito - spalla) * braccio.rotation;
            avambraccio.rotation = Quaternion.FromToRotation(mano.position - avambraccio.position, spalla + verso * d - avambraccio.position) * avambraccio.rotation;

            // la mano aperta verso la strada (che dondola col braccio), o verso chi tiene la pistola
            Vector3 dita = m_fermo ? (su + fuori * 0.12f + avanti * 0.05f).normalized : (su + fuori * (0.12f + 0.28f * onda) + avanti * 0.12f).normalized;
            Vector3 faccia = Vector3.ProjectOnPlane(avanti, dita).normalized;
            Vector3 polso = mano.position, medio = (l.medio.position - polso).normalized;
            Vector3 palmo = Vector3.Cross(l.mignolo.position - polso, l.indice.position - polso).normalized * l.segno;
            mano.rotation = Quaternion.LookRotation(dita, faccia) * Quaternion.Inverse(Quaternion.LookRotation(medio, palmo)) * mano.rotation;

            braccio.localRotation = Quaternion.Slerp(braccio0, braccio.localRotation, k);
            avambraccio.localRotation = Quaternion.Slerp(avambraccio0, avambraccio.localRotation, k);
            mano.localRotation = Quaternion.Slerp(mano0, mano.localRotation, k);
        }
    }
}
