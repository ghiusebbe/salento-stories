using System.Collections.Generic;
using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Il corpo di un gatto o di un cane: le ossa, la pelle, la testa che si gira verso chi passa. Non decide niente: lo guidano Gatto e Guinzaglio.
    /// Nessun collider: non si urta e non gli si può fare del male.
    /// </summary>
    public class Bestia : MonoBehaviour
    {
        static readonly Dictionary<string, BestiaDati> s_dati = new Dictionary<string, BestiaDati>();
        static readonly Dictionary<string, Mesh> s_forme = new Dictionary<string, Mesh>();
        const float Lontano = 40f;          // più in là si muove un fotogramma sì e uno no

        BestiaMosse m_mosse;
        Transform[] m_ossa;
        SkinnedMeshRenderer m_pelle;
        int m_collo, m_testa, m_bocca, m_conta;
        float m_lato, m_alto, m_fino, m_dt, m_verso = -1f;
        Transform m_chi;
        Vector3 m_dove;
        bool m_guarda;

        public BestiaMosse Mosse => m_mosse;
        public float Ritmo = 1f;
        public Vector3 Collare => m_ossa[m_mosse.Dati.collare].TransformPoint(m_mosse.Dati.collareDove);
        public Vector3 Testa => m_ossa[m_testa].position;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() { s_dati.Clear(); s_forme.Clear(); }

        /// <summary>specie: il nome del file in Resources/Salento/animali. Dà null se non c'è.</summary>
        public static Bestia Crea(string specie, Vector3 p, Quaternion r, params Material[] mat)
        {
            if (!s_dati.TryGetValue(specie, out var d))
            {
                var f = Resources.Load<TextAsset>("Salento/animali/" + specie);
                s_dati[specie] = d = f != null ? BestiaDati.Leggi(f.bytes) : null;
            }
            if (d == null) return null;
            var go = new GameObject(specie);
            go.transform.SetPositionAndRotation(p, r);
            var b = go.AddComponent<Bestia>();
            b.Monta(specie, d, mat);
            return b;
        }

        void Monta(string specie, BestiaDati d, Material[] mat)
        {
            m_mosse = new BestiaMosse(d);
            m_ossa = new Transform[d.nomi.Length];
            for (int i = 0; i < m_ossa.Length; i++)
            {
                m_ossa[i] = new GameObject(d.nomi[i]).transform;
                m_ossa[i].SetParent(d.padri[i] < 0 ? transform : m_ossa[d.padri[i]], false);
                m_ossa[i].SetLocalPositionAndRotation(d.p0[i], d.q0[i]);
            }
            if (!s_forme.TryGetValue(specie, out var mesh) || mesh == null)
            {
                mesh = new Mesh { name = specie, vertices = d.punti, normals = d.normali, uv = d.uv, subMeshCount = d.facce.Length };
                for (int i = 0; i < d.facce.Length; i++) mesh.SetTriangles(i == 0 ? d.facce[i] : DueFacce(d.facce[i]), i);
                var pesi = new BoneWeight[d.punti.Length];
                for (int i = 0; i < pesi.Length; i++)
                    pesi[i] = new BoneWeight
                    {
                        boneIndex0 = d.ossa[i * 4], boneIndex1 = d.ossa[i * 4 + 1], boneIndex2 = d.ossa[i * 4 + 2], boneIndex3 = d.ossa[i * 4 + 3],
                        weight0 = d.pesi[i * 4] / 255f, weight1 = d.pesi[i * 4 + 1] / 255f, weight2 = d.pesi[i * 4 + 2] / 255f, weight3 = d.pesi[i * 4 + 3] / 255f
                    };
                mesh.boneWeights = pesi;
                var riposo = new Matrix4x4[m_ossa.Length];
                for (int i = 0; i < riposo.Length; i++) riposo[i] = m_ossa[i].worldToLocalMatrix * transform.localToWorldMatrix;
                mesh.bindposes = riposo;
                s_forme[specie] = mesh;
            }
            m_pelle = gameObject.AddComponent<SkinnedMeshRenderer>();
            m_pelle.sharedMesh = mesh;
            m_pelle.bones = m_ossa;
            m_pelle.rootBone = transform;
            m_pelle.sharedMaterials = mat;
            m_pelle.localBounds = new Bounds(new Vector3(0f, 0.3f, 0f), new Vector3(0.9f, 0.9f, 1.5f));
            m_pelle.quality = SkinQuality.Bone4;
            m_collo = d.Osso("collo");
            m_testa = d.Osso("testa");
            m_bocca = d.Osso("bocca");
        }

        /// <summary>I ciuffi di pelo sono foglietti: si devono vedere anche da dietro.</summary>
        static int[] DueFacce(int[] t)
        {
            var d = new int[t.Length * 2];
            for (int i = 0; i < t.Length; i += 3)
            {
                d[i] = t[i]; d[i + 1] = t[i + 1]; d[i + 2] = t[i + 2];
                d[t.Length + i] = t[i]; d[t.Length + i + 1] = t[i + 2]; d[t.Length + i + 2] = t[i + 1];
            }
            return d;
        }

        /// <summary>Gira la testa verso qualcuno per qualche secondo.</summary>
        public void Guarda(Transform chi, float secondi) { m_chi = chi; m_guarda = true; m_fino = Time.time + secondi; }
        public void Guarda(Vector3 dove, float secondi) { m_chi = null; m_dove = dove; m_guarda = true; m_fino = Time.time + secondi; }
        public void NonGuarda() => m_guarda = false;

        /// <summary>Fa il suo verso: il cane apre la bocca e dà un colpo di testa a ogni abbaio.</summary>
        public void Verso(string suono, float volume, float tono)
        {
            SalentoAudio.PlayVerso(suono, Testa, volume, tono);
            m_verso = 0f;
        }

        void LateUpdate()
        {
            m_dt += Time.deltaTime;
            var cam = Camera.main;
            if (cam == null || m_dt <= 0f) return;
            float d = (cam.transform.position - transform.position).sqrMagnitude;
            if (d > Lontano * Lontano && (++m_conta & 1) == 0) return;
            float dt = m_dt;
            m_dt = 0f;
            m_mosse.Avanza(dt, Ritmo);
            if (!m_pelle.isVisible) return;
            for (int i = 0; i < m_ossa.Length; i++) m_ossa[i].SetLocalPositionAndRotation(m_mosse.P[i], m_mosse.Q[i]);
            Gira(dt);
        }

        void Gira(float dt)
        {
            float lato = 0f, alto = 0f;
            if (m_guarda && (Time.time > m_fino || (m_chi == null && m_dove == default))) m_guarda = false;
            if (m_guarda)
            {
                // alle persone si guarda la faccia
                Vector3 v = transform.InverseTransformDirection((m_chi != null ? m_chi.position + Vector3.up * 1.2f : m_dove) - m_ossa[m_testa].position);
                float a = Mathf.Atan2(v.x, v.z) * Mathf.Rad2Deg;
                if (Mathf.Abs(a) < 130f)
                {
                    lato = Mathf.Clamp(a, -75f, 75f);
                    alto = Mathf.Clamp(-Mathf.Atan2(v.y, Mathf.Max(0.2f, new Vector2(v.x, v.z).magnitude)) * Mathf.Rad2Deg, -42f, 30f);
                }
            }
            float k = 1f - Mathf.Exp(-dt * 6f);
            m_lato += (lato - m_lato) * k;
            m_alto += (alto - m_alto) * k;
            float colpo = 0f;
            if (m_verso >= 0f)
            {
                m_verso += dt;
                colpo = Mathf.Sin(Mathf.Clamp01(m_verso / 0.22f) * Mathf.PI);
                if (m_verso > 0.25f) m_verso = -1f;
            }
            if (m_bocca >= 0 && colpo > 0f) m_ossa[m_bocca].rotation = Quaternion.AngleAxis(colpo * 20f, transform.right) * m_ossa[m_bocca].rotation;
            if (Mathf.Abs(m_lato) + Mathf.Abs(m_alto) + colpo < 0.2f) return;
            var mezzo = Quaternion.AngleAxis(m_lato * 0.5f, transform.up) * Quaternion.AngleAxis(m_alto * 0.5f - colpo * (m_bocca >= 0 ? 5f : 1.5f), transform.right);
            m_ossa[m_collo].rotation = mezzo * m_ossa[m_collo].rotation;
            m_ossa[m_testa].rotation = mezzo * m_ossa[m_testa].rotation;
        }
    }
}
