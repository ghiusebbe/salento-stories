using System.Collections.Generic;
using Salento.World;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// La granata (arma 342) da quando lascia la mano: vola e rimbalza con la fisica del gioco, scoppia quando finisce la miccia, in mare si
    /// spegne. Danno, raggio, forza del braccio e miccia sono in <see cref="Weapons"/>; la mossa del braccio in <see cref="Ped"/>; dove cadrà
    /// lo fa vedere <see cref="ArcoLancio"/>. Chi scappa: i passanti appena tocca terra, i nemici dopo un attimo (<see cref="DaScansare"/>).
    /// </summary>
    public partial class Granata : MonoBehaviour
    {
        const float Mezza = 0.036f;             // il raggio della palla che rimbalza
        const float SeNeAccorgono = 0.7f;       // secondi da quando tocca terra; il più lento ci mette il doppio
        static readonly List<Granata> s_accese = new List<Granata>();
        static PhysicsMaterial s_ghisa;

        Ped m_chi;
        Rigidbody m_rb;
        float m_scoppia, m_aTerraDa = -1f, m_ultimoTocco;

        /// <summary>
        /// Con che velocità parte per arrivare da un punto all'altro: un tiro teso ma ad arco, piano da vicino e più forte da lontano. Oltre la
        /// forza del braccio cade prima, nella stessa direzione.
        /// </summary>
        public static Vector3 Velocita(Vector3 da, Vector3 a, Vector3 avanti, float massima)
        {
            Vector3 piano = a - da;
            float su = piano.y, g = -Physics.gravity.y;
            piano.y = 0f;
            float d = piano.magnitude;
            Vector3 verso = d > 0.3f ? piano / d : avanti;
            // a 45 gradi più mezzo dislivello si arriva con meno forza; dieci in meno, e il tiro è più teso
            float alzo = (35f + 0.5f * Mathf.Atan2(su, d) * Mathf.Rad2Deg) * Mathf.Deg2Rad;
            float cos = Mathf.Cos(alzo), sotto = d * Mathf.Tan(alzo) - su;
            float v = sotto > 0.01f ? d / cos * Mathf.Sqrt(0.5f * g / sotto) : massima;
            v = Mathf.Clamp(v, 2f, massima);
            return verso * (v * cos) + Vector3.up * (v * Mathf.Sin(alzo));
        }

        /// <summary>Dov'è dopo t secondi di volo, contando i passi della fisica del gioco (che cade un po' prima della formula di scuola).</summary>
        public static Vector3 InVolo(Vector3 da, Vector3 v, float t) => da + v * t + Physics.gravity * (0.5f * t * (t + Time.fixedDeltaTime));

        public static Granata Tira(Vector3 da, Vector3 v, Ped chi)
        {
            var go = new GameObject("Granata") { layer = CrolloMuretti.Livello };       // tocca tutto, ma la telecamera e il traffico non ci badano
            go.transform.SetPositionAndRotation(da, Random.rotation);
            Modello(go.transform, go.layer);
            var g = go.AddComponent<Granata>();
            g.m_chi = chi;
            g.m_scoppia = Time.time + Weapons.Get(Weapons.Granata).miccia;

            if (s_ghisa == null)
                s_ghisa = new PhysicsMaterial("granata") { bounciness = 0.34f, dynamicFriction = 0.6f, staticFriction = 0.6f, bounceCombine = PhysicsMaterialCombine.Maximum };
            var palla = go.AddComponent<SphereCollider>();
            palla.radius = Mezza;
            palla.sharedMaterial = s_ghisa;
            if (chi != null) foreach (var c in chi.GetComponentsInChildren<Collider>()) Physics.IgnoreCollision(palla, c);
            g.m_rb = go.AddComponent<Rigidbody>();
            g.m_rb.mass = 0.6f;
            g.m_rb.interpolation = RigidbodyInterpolation.Interpolate;
            g.m_rb.collisionDetectionMode = CollisionDetectionMode.ContinuousDynamic;   // è piccola e veloce: se no passa i muri
            g.m_rb.linearVelocity = v;
            g.m_rb.angularVelocity = Random.onUnitSphere * 7f;

            // un filo di scia: è grande come un mandarino, senza non si vede dove va
            var scia = go.AddComponent<TrailRenderer>();
            scia.sharedMaterial = Weapons.MaterialeScia;
            scia.time = 0.28f;
            scia.startWidth = 0.045f;
            scia.endWidth = 0f;
            scia.startColor = new Color(1f, 1f, 1f, 0.5f);
            scia.endColor = new Color(1f, 1f, 1f, 0f);
            scia.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            return g;
        }

        void OnEnable() => s_accese.Add(this);
        void OnDisable() => s_accese.Remove(this);

        void OnCollisionEnter(Collision c)
        {
            float botta = c.relativeVelocity.magnitude;
            if (botta > 0.8f && Time.time - m_ultimoTocco > 0.08f)
            {
                m_ultimoTocco = Time.time;
                SalentoAudio.PlayRimbalzo(transform.position, botta);
            }
            if (m_aTerraDa >= 0f) return;
            m_aTerraDa = Time.time;
            m_rb.linearDamping = 0.5f;          // da qui rotola poco: deve scoppiare più o meno dove l'arco diceva
            m_rb.angularDamping = 5f;
            // chi se la vede cadere accanto scappa subito
            for (int i = 0; i < Ped.All.Count; i++)
            {
                var p = Ped.All[i];
                if (p == null || p == m_chi || p.IsDead || p.IsInVehicle || (p.transform.position - transform.position).sqrMagnitude > 9f * 9f) continue;
                if (p.TryGetComponent<SalentoWalker>(out var passante)) passante.PanicFrom(transform.position, 9f);
            }
        }

        void FixedUpdate()
        {
            Vector3 p = transform.position;
            var world = SalentoWorld.Instance;
            float pelo = Laghi.Pelo(p, out float lago) ? lago : Boat.WaterY;
            if (p.y < pelo - 0.05f && world != null && world.SullAcqua(p, out _))
            {
                p.y = pelo;
                Effetti.Spruzzo(p);
                Destroy(gameObject);
            }
            else if (Time.time >= m_scoppia) Scoppia();
        }

        void Scoppia()
        {
            var w = Weapons.Get(Weapons.Granata);
            Vector3 c = transform.position + Vector3.up * 0.15f;
            Car.Botto(c, m_chi, 0.7f);
            bool preso = Car.Onda(c, w.blast, w.damage, w.damage * w.vehicles, w.damage, 5f, m_chi, this, out bool ucciso, true);
            var io = Ped.Instance;
            if (io != null)
            {
                float vicino = 1f - Vector3.Distance(c, io.transform.position) / 28f;
                if (vicino > 0f) FollowCamera.Colpo(0f, vicino * vicino);
                if (m_chi == io)
                {
                    if (preso) Weapons.RecordPlayerHit(ucciso);
                    if (Aeroporto.Dentro(c)) WantedSystem.ReportCrime(ZonaMilitare.Stelle);       // come i colpi del cannone
                }
            }
            enabled = false;
            Destroy(gameObject);
        }

        /// <summary>C'è una granata lì vicino, già a terra da un attimo? Allora via da lì. Ognuno se ne accorge coi suoi tempi: se scappassero
        /// tutti subito non ne prenderebbe mai nessuno.</summary>
        public static bool DaScansare(Ped chi, out Vector3 via)
        {
            via = Vector3.zero;
            if (s_accese.Count == 0) return false;
            Vector3 p = chi.transform.position;
            float pronto = SeNeAccorgono * (1f + Mathf.Repeat(chi.GetHashCode() * 0.618f, 1f));
            for (int i = 0; i < s_accese.Count; i++)
            {
                var g = s_accese[i];
                if (g.m_aTerraDa < 0f || Time.time - g.m_aTerraDa < pronto) continue;
                Vector3 d = p - g.transform.position;
                if (Mathf.Abs(d.y) > 3f) continue;
                d.y = 0f;
                float raggio = Weapons.Get(Weapons.Granata).blast + 1f;
                if (d.sqrMagnitude > raggio * raggio) continue;
                via += d.sqrMagnitude > 0.01f ? d.normalized : Vector3.forward;
            }
            via = via.normalized;
            return via != Vector3.zero;
        }
    }
}
