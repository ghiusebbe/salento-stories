using System.Collections.Generic;
using Unity.Collections;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Le persone non spostano i mezzi col corpo. Per la fisica un CharacterController pesa all'infinito: chi camminava
    /// contro un'auto ferma la trascinava via. Qui, prima che la fisica risolva il contatto, si toglie al pedone la spinta:
    /// può solo fermare la velocità che l'auto ha già verso di lui, mai dargliene di nuova.
    /// La fisica chiama <see cref="Limita"/> anche da altri thread: lì dentro si leggono solo i due elenchi, che cambiano
    /// soltanto fuori dal passo di fisica (nascita e fine di auto e persone, FixedUpdate).
    /// </summary>
    public static class Spinte
    {
        struct Mezzo
        {
            public float massa;
            public bool gas;      // chi guida sta accelerando: il motore spinge ancora contro la persona
        }

        static readonly HashSet<EntityId> s_persone = new HashSet<EntityId>();
        static readonly Dictionary<EntityId, Mezzo> s_mezzi = new Dictionary<EntityId, Mezzo>();

        static readonly HashSet<EntityId> s_sassi = new HashSet<EntityId>();

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Ascolta()
        {
            s_persone.Clear();
            s_mezzi.Clear();
            s_sassi.Clear();
            Physics.ContactModifyEvent -= Limita;
            Physics.ContactModifyEventCCD -= Limita;
            Physics.ContactModifyEvent += Limita;
            Physics.ContactModifyEventCCD += Limita;
        }

        public static void Persona(Collider c) { if (c != null) s_persone.Add(c.GetEntityId()); }
        public static void TogliPersona(Collider c) { if (!ReferenceEquals(c, null)) s_persone.Remove(c.GetEntityId()); }

        /// <summary>La carrozzeria di un mezzo: da chiamare alla nascita e quando chi guida preme o lascia il gas.</summary>
        public static void Carrozzeria(Collider c, float massa, bool gas)
        {
            if (!c.hasModifiableContacts) c.hasModifiableContacts = true;
            s_mezzi[c.GetEntityId()] = new Mezzo { massa = massa, gas = gas };
        }

        public static void TogliCarrozzeria(Collider c) { if (!ReferenceEquals(c, null)) s_mezzi.Remove(c.GetEntityId()); }

        /// <summary>Una pietra di muretto caduta (CrolloMuretti): i mezzi la spingono via come se non pesasse niente. Quello che
        /// il muro toglie all'auto è già stato contato quando si è rotto.</summary>
        public static void Sasso(Collider c) => s_sassi.Add(c.GetEntityId());
        public static void TogliSassi() => s_sassi.Clear();

        static void Limita(PhysicsScene scena, NativeArray<ModifiableContactPair> coppie)
        {
            for (int k = 0; k < coppie.Length; k++)
            {
                var p = coppie[k];
                Mezzo m;
                bool primo;     // il mezzo è il primo dei due
                if (s_sassi.Count > 0 && ((primo = s_sassi.Contains(p.otherColliderEntityId)) || s_sassi.Contains(p.colliderEntityId)))
                {
                    if (!s_mezzi.ContainsKey(primo ? p.colliderEntityId : p.otherColliderEntityId)) continue;
                    var masse = p.massProperties;
                    if (primo) masse.inverseMassScale = masse.inverseInertiaScale = 0f;
                    else masse.otherInverseMassScale = masse.otherInverseInertiaScale = 0f;
                    p.massProperties = masse;
                    continue;
                }
                if (s_mezzi.TryGetValue(p.colliderEntityId, out m) && s_persone.Contains(p.otherColliderEntityId)) primo = true;
                else if (s_mezzi.TryGetValue(p.otherColliderEntityId, out m) && s_persone.Contains(p.colliderEntityId)) primo = false;
                else continue;

                Vector3 vel = primo ? p.bodyVelocity : p.otherBodyVelocity;
                Vector3 giro = primo ? p.bodyAngularVelocity : p.otherBodyAngularVelocity;
                Vector3 mezzo = primo ? p.position : p.otherPosition, persona = primo ? p.otherPosition : p.position;
                int n = p.contactCount;
                for (int i = 0; i < n; i++)
                {
                    Vector3 punto = p.GetPoint(i), verso = p.GetNormal(i);
                    if (Vector3.Dot(verso, persona - punto) < 0f) verso = -verso;     // dal mezzo verso la persona
                    float va = Vector3.Dot(vel + Vector3.Cross(giro, punto - mezzo), verso);   // quanto il mezzo le va addosso
                    p.SetMaxImpulse(i, SpintaMassima(m.massa, va, m.gas, n));
                }
            }
        }

        /// <summary>La spinta (kg·m/s) che una persona può dare al mezzo in un punto di contatto: quella che lo ferma e basta.</summary>
        public static float SpintaMassima(float massa, float versoPersona, bool gas, int punti)
        {
            // col gas premuto il motore aggiunge velocità dentro il passo stesso: senza questo margine la passerebbe piano da parte a parte
            float ferma = Mathf.Max(0f, versoPersona + (gas ? 0.12f : 0f));
            return versoPersona < -0.01f ? 0f : massa * ferma / Mathf.Max(1, punti);
        }
    }
}
