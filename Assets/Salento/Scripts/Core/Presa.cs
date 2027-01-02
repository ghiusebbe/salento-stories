using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Una mano che stringe davvero una cosa tonda: il braccio ci arriva, il palmo ci si appoggia e le dita le girano attorno finché la toccano,
    /// falange per falange, qualunque sia il suo spessore. Come ManiManubrio.Stringi, che è fatta per le manopole delle moto, ma col palmo dalla
    /// parte che si vuole e le dita che si possono aprire. Gli stessi conti sono in Tools/prende_lancia.py (Braccio.stringi): si cambiano insieme.
    /// </summary>
    public static class Presa
    {
        const float Carne = 0.013f, Dito = 0.0085f;             // dalle ossa alla pelle: del palmo e delle dita
        const float Falange = 0.022f;                           // l'ultima, che non ha un osso dopo

        static readonly Quaternion[] s_prima = new Quaternion[ManiManubrio.Braccio];

        /// <summary>
        /// b: il braccio (0 destro, ManiManubrio.Braccio sinistro); capo, punta: la cosa, col capo dalla parte dell'indice; raggio: il suo;
        /// palmo: da che parte guarda il palmo (zero = come viene al braccio); peso: 0 il braccio dell'animazione, 1 la mano sulla cosa;
        /// chiude: 0 le dita aperte, pronte a prendere, 1 strette; versoGomito: da che parte sta il gomito (zero = in basso e in fuori). Va rifatta a ogni fotogramma, sopra l'animazione.
        /// </summary>
        public static void Stringi(Transform[] o, int b, Vector3 capo, Vector3 punta, float raggio, Vector3 palmo, float peso, float chiude, Transform io, Vector3 versoGomito = default)
        {
            if (peso <= 0f) return;
            for (int i = 0; i < ManiManubrio.Braccio; i++) s_prima[i] = o[b + i].localRotation;
            float lato = b == 0 ? 1f : -1f;
            Transform spalla = o[b], gomito = o[b + 1], mano = o[b + 2], medio = o[b + ManiManubrio.Medio];
            Vector3 barra = (punta - capo).normalized, centro = (capo + punta) * 0.5f, s = spalla.position;
            float l1 = Vector3.Distance(s, gomito.position), l2 = Vector3.Distance(gomito.position, mano.position);
            float lunga = Vector3.Distance(mano.position, medio.position);

            bool scelto = palmo.sqrMagnitude > 0.01f;
            Vector3 dita = Vector3.zero, arriva = centro - s, polso = centro, piega = s;
            if (scelto)
            {
                palmo = Vector3.ProjectOnPlane(palmo, barra).normalized;
                dita = Vector3.Cross(-barra, palmo * lato);
            }
            for (int giro = 0; giro < 3; giro++)
            {
                if (!scelto)
                {
                    dita = Vector3.ProjectOnPlane(arriva, barra).normalized;
                    palmo = lato * Vector3.Cross(dita, -barra);
                }
                // la cosa sta di traverso alla radice delle dita; con la mano ancora aperta il palmo ne resta un po' staccato
                polso = centro - dita * (lunga * 0.86f) - palmo * (raggio + Carne + 0.02f * (1f - chiude));
                Vector3 v = polso - s;
                float d = Mathf.Min(v.magnitude, (l1 + l2) * 0.995f);
                v.Normalize();
                float x = (l1 * l1 - l2 * l2 + d * d) / (2f * d);
                Vector3 fuori = Vector3.ProjectOnPlane(versoGomito.sqrMagnitude > 0.01f ? versoGomito : io.right * (lato * 0.55f) - io.up - io.forward * 0.25f, v).normalized;   // gomiti in basso e in fuori, se non si dice altro
                piega = s + v * x + fuori * Mathf.Sqrt(Mathf.Max(l1 * l1 - x * x, 0f));
                polso = s + v * d;
                arriva = polso - piega;
            }
            Gira(spalla, Quaternion.FromToRotation(gomito.position - s, piega - s));
            Gira(gomito, Quaternion.FromToRotation(mano.position - gomito.position, polso - gomito.position));

            // metà della torsione la fa l'avambraccio, se no il polso si strizza
            Quaternion q = GiraMano(o, b, lato, dita, palmo);
            Vector3 asse = (polso - piega).normalized, nocche = o[b + ManiManubrio.Indice].position - o[b + ManiManubrio.Mignolo].position;
            float torsione = Vector3.SignedAngle(Vector3.ProjectOnPlane(nocche, asse), Vector3.ProjectOnPlane(q * nocche, asse), asse);
            Gira(gomito, Quaternion.AngleAxis(torsione * 0.5f, asse));
            Gira(mano, GiraMano(o, b, lato, dita, palmo));

            Vector3 attorno = Vector3.Cross(dita, palmo).normalized;     // le dita girano così, il pollice al contrario
            for (int f = ManiManubrio.Indice; f < ManiManubrio.Pollice; f += 3)
            {
                Vector3 prima = Vector3.zero;
                for (int k = 0; k < 3; k++)
                {
                    Transform osso = o[b + f + k];
                    Vector3 ora = k < 2 ? o[b + f + k + 1].position - osso.position : prima;
                    Vector3 stretta = Tocca(osso.position, centro, barra, attorno, k < 2 ? ora.magnitude : Falange, raggio + Dito);
                    Vector3 aperta = Verso(dita, palmo, 14f + 16f * k);
                    prima = Vector3.Slerp(aperta, stretta, chiude);
                    Gira(osso, Quaternion.FromToRotation(ora, prima));
                }
            }
            // il pollice scavalca la cosa dall'altra parte
            Vector3 base0 = dita * 0.62f - barra * 0.50f + palmo * 0.60f;
            Punta(o, b + ManiManubrio.Pollice, base0.normalized);
            Transform p1 = o[b + ManiManubrio.Pollice + 1], p2 = o[b + ManiManubrio.Pollice + 2];
            Vector3 w1 = Vector3.Slerp((dita * 0.75f - barra * 0.35f + palmo * 0.45f).normalized, Tocca(p1.position, centro, barra, -attorno, Vector3.Distance(p1.position, p2.position), raggio + Dito + 0.002f), chiude);
            Punta(o, b + ManiManubrio.Pollice + 1, w1);
            Vector3 w2 = Vector3.Slerp((dita * 0.85f - barra * 0.20f + palmo * 0.35f).normalized, Tocca(p2.position, centro, barra, -attorno, 0.028f, raggio + Dito), chiude);
            Gira(p2, Quaternion.FromToRotation(w1, w2));

            if (peso >= 1f) return;
            for (int i = 0; i < ManiManubrio.Braccio; i++) o[b + i].localRotation = Quaternion.Slerp(s_prima[i], o[b + i].localRotation, peso);
        }

        /// <summary>
        /// La mano aperta appoggiata su una cosa piatta (una porta che si spinge). punto: dove tocca il centro del palmo; palmo: da che parte
        /// guarda, cioè dove spinge; su: da che parte stanno le dita; versoGomito come in Stringi, e anche il resto.
        /// </summary>
        public static void Appoggia(Transform[] o, int b, Vector3 punto, Vector3 palmo, Vector3 su, float peso, Transform io, Vector3 versoGomito = default)
        {
            if (peso <= 0f) return;
            for (int i = 0; i < ManiManubrio.Braccio; i++) s_prima[i] = o[b + i].localRotation;
            float lato = b == 0 ? 1f : -1f;
            Transform spalla = o[b], gomito = o[b + 1], mano = o[b + 2];
            palmo.Normalize();
            Vector3 dita = Vector3.ProjectOnPlane(su, palmo).normalized, pollice = -lato * Vector3.Cross(dita, palmo), s = spalla.position;
            float l1 = Vector3.Distance(s, gomito.position), l2 = Vector3.Distance(gomito.position, mano.position);
            float lunga = Vector3.Distance(mano.position, o[b + ManiManubrio.Medio].position);

            Vector3 v = punto - dita * (lunga * 0.6f) - palmo * (Carne + 0.020f) - s;
            float d = Mathf.Min(v.magnitude, (l1 + l2) * 0.985f);
            v.Normalize();
            float x = (l1 * l1 - l2 * l2 + d * d) / (2f * d);
            Vector3 fuori = Vector3.ProjectOnPlane(versoGomito.sqrMagnitude > 0.01f ? versoGomito : io.right * (lato * 0.55f) - io.up - io.forward * 0.25f, v).normalized;
            Vector3 piega = s + v * x + fuori * Mathf.Sqrt(Mathf.Max(l1 * l1 - x * x, 0f)), polso = s + v * d;
            Gira(spalla, Quaternion.FromToRotation(gomito.position - s, piega - s));
            Gira(gomito, Quaternion.FromToRotation(mano.position - gomito.position, polso - gomito.position));

            Quaternion q = GiraMano(o, b, lato, dita, palmo);
            Vector3 asse = (polso - piega).normalized, nocche = o[b + ManiManubrio.Indice].position - o[b + ManiManubrio.Mignolo].position;
            float torsione = Vector3.SignedAngle(Vector3.ProjectOnPlane(nocche, asse), Vector3.ProjectOnPlane(q * nocche, asse), asse);
            Gira(gomito, Quaternion.AngleAxis(torsione * 0.5f, asse));
            Gira(mano, GiraMano(o, b, lato, dita, palmo));

            for (int f = ManiManubrio.Indice; f < ManiManubrio.Pollice; f += 3)
            {
                // le dita distese, appena a ventaglio: l'indice verso il pollice, il mignolo dall'altra parte
                Vector3 ora = Vector3.zero, tesa = (dita + pollice * (0.10f - 0.02f * (f - ManiManubrio.Indice))).normalized;
                for (int k = 0; k < 3; k++)
                {
                    if (k < 2) ora = o[b + f + k + 1].position - o[b + f + k].position; else ora = tesa;
                    Gira(o[b + f + k], Quaternion.FromToRotation(ora, tesa));
                }
            }
            for (int k = 0; k < 2; k++) Punta(o, b + ManiManubrio.Pollice + k, (dita * (0.45f + 0.25f * k) + pollice * 0.8f).normalized);

            if (peso >= 1f) return;
            for (int i = 0; i < ManiManubrio.Braccio; i++) o[b + i].localRotation = Quaternion.Slerp(s_prima[i], o[b + i].localRotation, peso);
        }

        /// <summary>Da che parte va una falange lunga l che parte da p perché la sua punta stia a distanza r dall'asse della cosa, girandole attorno.</summary>
        static Vector3 Tocca(Vector3 p, Vector3 centro, Vector3 barra, Vector3 attorno, float l, float r)
        {
            Vector3 v = Vector3.ProjectOnPlane(p - centro, barra);
            float d = Mathf.Max(v.magnitude, 0.001f);
            v /= d;
            float c = Mathf.Clamp((d * d + l * l - r * r) / (2f * d * l), -0.5f, 1f);
            return -v * c + Vector3.Cross(attorno, v) * Mathf.Sqrt(1f - c * c);
        }

        static Quaternion GiraMano(Transform[] o, int b, float lato, Vector3 dita, Vector3 palmo)
        {
            Vector3 f = o[b + ManiManubrio.Medio].position - o[b + 2].position;
            Vector3 p = lato * Vector3.Cross(f, o[b + ManiManubrio.Indice].position - o[b + ManiManubrio.Mignolo].position);
            return Quaternion.LookRotation(dita, palmo) * Quaternion.Inverse(Quaternion.LookRotation(f, p));
        }

        static Vector3 Verso(Vector3 dita, Vector3 palmo, float gradi) => dita * Mathf.Cos(gradi * Mathf.Deg2Rad) + palmo * Mathf.Sin(gradi * Mathf.Deg2Rad);

        static void Gira(Transform t, Quaternion q) => t.rotation = q * t.rotation;

        static void Punta(Transform[] o, int i, Vector3 verso) => Gira(o[i], Quaternion.FromToRotation(o[i + 1].position - o[i].position, verso));
    }
}
