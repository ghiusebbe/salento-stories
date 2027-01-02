using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Come si muove chi ha qualcosa in mano: la scopa, la chitarra, il bastone, la busta della spesa, la zappa, la pertica delle olive, le pietre del muretto. Conti puri, nel sistema di chi la tiene (x a destra,
    /// y in su, z avanti, coi piedi nello zero): li usa Arnese e li prova Tools/prova_arnesi.py. Le forme sono in Tools/modelli/arnesi.py: le misure vanno insieme.
    /// </summary>
    public class ArneseConti
    {
        public enum Cosa { Niente, Scopa, Chitarra, Bastone, Busta, Guinzaglio, Zappa, Pertica, Pietra }

        /// <summary>Quello che una mano stringe (Presa.Stringi).</summary>
        public struct Mano { public Vector3 capo, punta, palmo, gomito; public float raggio, chiude, peso; }

        /// <summary>Le ossa che servono, prima di muovere le braccia ma col busto già piegato.</summary>
        public struct Corpo
        {
            public Vector3 spallaD, spallaS, testa, anche, manoD;      // manoD: dove la porta l'animazione
            public float braccio;                                       // spalla-polso disteso
        }

        public Cosa Che;
        public bool Seduto;
        /// <summary>Scopa: sta spazzando (se no si riposa appoggiato al manico).</summary>
        public bool Lavora = true;
        /// <summary>Chitarra: a che ottavo di battuta è la musica.</summary>
        public float Battito;
        /// <summary>Guinzaglio: verso dove tira il cane, e quanto (0-1 di lunghezza).</summary>
        public Vector3 Tira;

        /// <summary>Pietra: dove la prende (in cima alla carriola) e dove la posa (sul muretto), nel suo sistema mentre le ha davanti: fra una e l'altro si volta (Voltato).</summary>
        public Vector3 Prende = new Vector3(0f, 0.81f, 0.43f), PosaLi = new Vector3(0f, 0.90f, 0.52f);

        // quello che esce
        /// <summary>Pietra: ne ha una in mano. Zappa e pertica: falso, tranne nell'istante del colpo.</summary>
        public bool Carica { get; private set; }
        public bool Colpito { get; private set; }
        /// <summary>Pietra: quanto è girato verso la carriola (0 = verso il muretto, 1 = tutto).</summary>
        public float Voltato { get; private set; }
        public float Piega, Torce, Pende;          // il busto, in gradi: avanti, verso destra, verso la spalla destra
        public float Capo;                         // la testa, in gradi, avanti
        public Vector3 Dove, Su, Davanti;          // la cosa: dov'è il suo zero, il suo asse y, il suo asse z
        public Mano Destra, Sinistra;

        const float Giro = Mathf.PI * 2f;
        float m_t, m_lavora = 1f, m_tasto = 0.42f;

        // ---- scopa: metri e secondi
        public const float Colpo = 1.25f;          // una spazzata, andata e ritorno
        const float ManicoAlto = 1.30f;
        // ---- bastone
        const float AltoBastone = 0.846f, Gancio = 0.046f;
        const float PassoBastone = 0.30f;          // di quanto lo porta avanti
        Vector3 m_terra, m_terraDa;
        float m_scatto = 1f;
        bool m_piantato;
        // ---- busta
        float m_dondola, m_dondolaV, m_manoZ, m_manoV;
        bool m_appesa;
        // ---- guinzaglio
        Vector3 m_tira;

        // ---- zappa
        public const float Zappata = 2.0f;         // un colpo: su, giù, tira
        const float ManicoZappa = 1.16f, LamaZappa = 0.215f;
        // ---- pertica
        public const float Battuta = 0.85f;
        const float ManicoPertica = 2.8f;
        // ---- pietra
        public const float GiroPietra = 7.5f;      // prenderla, posarla, assestarla, tornare
        const float Afferra = 0.10f, Arriva = 0.40f, Molla = 0.68f;

        static float Liscio(float x) { x = Mathf.Clamp01(x); return x * x * (3f - 2f * x); }
        static Vector3 Mezzo(Vector3 a, Vector3 b, float k) => a + (b - a) * k;
        static Vector3 Piano(Vector3 v, Vector3 n) => (v - n * Vector3.Dot(v, n)).normalized;

        /// <summary>Il tempo che passa, e il busto. vel: a che velocità va, nel suo sistema.</summary>
        public void Avanza(float dt, Vector3 vel)
        {
            m_t += dt;
            Colpito = false;
            Piega = Torce = Pende = Capo = 0f;
            switch (Che)
            {
                case Cosa.Niente:
                    if (Seduto) { Piega = 2f + Mathf.Sin(m_t * 1.1f) * 0.7f; Pende = Mathf.Sin(m_t * 0.37f) * 1.5f; }
                    break;
                case Cosa.Scopa:
                    m_lavora = Mathf.MoveTowards(m_lavora, Lavora ? 1f : 0f, dt / 0.7f);
                    float w = Liscio(m_lavora), x = Spazza(out _);
                    Piega = 4f + 13f * w;
                    Torce = x * 34f * w;
                    Pende = (1f - w) * 2.5f;
                    break;
                case Cosa.Chitarra:
                    Piega = 9f + Mathf.Sin(Battito / 12f * Giro) * 1.2f;
                    Pende = Mathf.Sin(Battito / 24f * Giro) * 2.2f;
                    Torce = -4f;
                    Capo = 12f + Mathf.Max(0f, Mathf.Cos(Battito / 6f * Giro)) * 4f;
                    break;
                case Cosa.Bastone:
                    if (Seduto) { Piega = 10f + Mathf.Sin(m_t * 1.1f) * 0.6f; Capo = -7f; }
                    else { Piega = 5f; Pende = 4f; Pianta(dt, vel); }      // ci si appoggia
                    break;
                case Cosa.Zappa: BustoZappa(dt); break;
                case Cosa.Pertica: BustoPertica(dt); break;
                case Cosa.Pietra: BustoPietra(dt); break;
                case Cosa.Busta:
                    Pende = 2.5f;                  // il peso tira da quella parte
                    break;
            }
        }

        /// <summary>Dove va la cosa e che cosa stringono le mani.</summary>
        public void Posa(in Corpo c, float dt)
        {
            Destra = Sinistra = default;
            switch (Che)
            {
                case Cosa.Scopa: Scopa(c); break;
                case Cosa.Chitarra: Chitarra(c, dt); break;
                case Cosa.Bastone: if (Seduto) BastoneSeduto(c); else BastoneInPiedi(c); break;
                case Cosa.Busta: Busta(c, dt); break;
                case Cosa.Zappa: Zappa(c); break;
                case Cosa.Pertica: Pertica(c); break;
                case Cosa.Pietra: Pietra(c); break;
                case Cosa.Guinzaglio: Guinzaglio(c, dt); break;
            }
        }

        // ---------------------------------------------------------------- scopa
        /// <summary>Dove sta la saggina in una spazzata: da destra a sinistra rasente a terra, e indietro un po' alzata.</summary>
        float Spazza(out float alza)
        {
            float f = m_t / Colpo % 1f;
            const float Andata = 0.56f;
            alza = f < Andata ? 0f : Mathf.Sin((f - Andata) / (1f - Andata) * Mathf.PI) * 0.07f;
            return f < Andata ? Mathf.Lerp(0.34f, -0.30f, Liscio(f / Andata)) : Mathf.Lerp(-0.30f, 0.34f, Liscio((f - Andata) / (1f - Andata)));
        }

        void Scopa(in Corpo c)
        {
            float w = Liscio(m_lavora), x = Spazza(out float alza);
            Vector3 terra = Mezzo(new Vector3(0.17f, 0f, 0.34f), new Vector3(x, alza, 0.47f + Mathf.Cos(m_t / Colpo * Giro) * 0.04f), w);
            Vector3 alta = Mezzo(new Vector3(0.06f, Mathf.Min(c.spallaS.y - 0.10f, ManicoAlto - 0.02f), 0.24f), new Vector3(-0.04f + x * 0.22f, c.spallaS.y - 0.12f, c.spallaS.z + 0.21f), w);
            Vector3 d = alta - terra;
            float lunga = Mathf.Min(d.magnitude, ManicoAlto);
            Su = d.normalized;
            alta = terra + Su * lunga;
            Dove = terra;
            Davanti = Piano(Mezzo(new Vector3(0.1f, 0f, 1f), new Vector3(1f, 0f, 0.25f), w), Su);
            Vector3 bassa = terra + Su * (lunga - Mathf.Lerp(0.11f, 0.26f, w));
            Sinistra = Impugna(alta, Su, 0.0125f, new Vector3(0.9f, 0f, -0.35f));
            Destra = Impugna(bassa, Su, 0.0125f, Mezzo(new Vector3(-0.9f, 0f, -0.35f), new Vector3(-0.8f, 0f, 0.45f), w));
        }

        static Mano Impugna(Vector3 p, Vector3 indice, float raggio, Vector3 palmo) =>
            new Mano { capo = p + indice * 0.05f, punta = p - indice * 0.05f, palmo = palmo, raggio = raggio, chiude = 1f, peso = 1f };

        // ---------------------------------------------------------------- chitarra
        /// <summary>Il giro di accordi (SuonoChitarra suona gli stessi): a che distanza dalla buca sta la mano sulla tastiera.</summary>
        static readonly float[] s_tasti = { 0.425f, 0.385f, 0.425f, 0.345f };

        void Chitarra(in Corpo c, float dt)
        {
            Su = new Vector3(-0.875f, 0.39f, 0.29f).normalized;
            Davanti = Piano(new Vector3(0.20f, 0.20f, 0.96f), Su);
            Dove = c.anche + new Vector3(0.05f, 0.335f, 0.275f);
            Vector3 alto = Vector3.Cross(Davanti, Su);              // dalla parte della spalla: le corde gravi
            if (alto.y < 0f) alto = -alto;

            int battuta = Mathf.FloorToInt(Battito / 12f);
            m_tasto += (s_tasti[((battuta % 4) + 4) % 4] - m_tasto) * Mathf.Min(1f, dt * 14f);
            Vector3 tasto = Dove + Su * m_tasto - Davanti * 0.004f;
            Sinistra = Impugna(tasto, Su, 0.023f, Vector3.up * 0.95f - Davanti * 0.30f);
            Sinistra.chiude = 0.9f;

            // un colpo a ottavo, giù e su; gli accenti della pizzica sul primo e sul quarto di ogni sei
            float o = Battito - Mathf.Floor(Battito);
            int n = ((Mathf.FloorToInt(Battito) % 6) + 6) % 6;
            float forza = n == 0 ? 1f : n == 3 ? 0.85f : 0.55f, dopo = (n + 1) % 6 == 0 ? 1f : (n + 1) % 6 == 3 ? 0.85f : 0.55f;
            float scende = (n % 2 == 0 ? 1f : -1f) * Mathf.Cos(o * Mathf.PI) * Mathf.Lerp(forza, dopo, o) * 0.055f;
            Vector3 dita = (Su * 0.45f - alto * 0.85f).normalized, palmo = -Davanti;
            Vector3 mano = Dove - Su * 0.055f + Davanti * 0.045f + alto * (scende + 0.015f);
            Vector3 barra = Vector3.Cross(dita, palmo).normalized;
            Destra = new Mano { capo = mano - barra * 0.04f, punta = mano + barra * 0.04f, palmo = palmo, raggio = 0.012f, chiude = 0.55f, peso = 1f, gomito = new Vector3(1f, 0.15f, 0.25f) };
        }

        // ---------------------------------------------------------------- bastone
        void BastoneSeduto(in Corpo c)
        {
            // piantato fra i piedi, le due mani una sull'altra sul manico
            Vector3 terra = new Vector3(0.02f, 0f, 0.40f), cima = new Vector3(0.01f, 0.80f, 0.13f);
            Su = (cima - terra).normalized;
            Dove = terra;
            Davanti = Piano(Vector3.right, Su);
            Vector3 p = terra + Su * AltoBastone + Davanti * Gancio * 0.9f;
            Destra = Impugna(p, -Davanti, 0.0125f, Vector3.down);
            Sinistra = Impugna(p + Su * 0.030f - Vector3.forward * 0.012f, Davanti, 0.020f, Vector3.down);
            Sinistra.chiude = 0.8f;
        }

        /// <summary>La punta resta dov'è piantata finché il corpo non la lascia indietro, poi va avanti di un passo.</summary>
        void Pianta(float dt, Vector3 vel)
        {
            vel.y = 0f;
            float va = vel.magnitude;
            if (!m_piantato) { m_piantato = true; m_terra = new Vector3(0.25f, 0f, 0.10f); }
            m_terra -= vel * dt;
            m_terraDa -= vel * dt;
            Vector3 meta = new Vector3(0.25f, 0f, 0.10f + Mathf.Min(va, 1.3f) * 0.22f);
            if (m_scatto >= 1f)
            {
                Vector3 d = m_terra - new Vector3(0.25f, 0f, 0.10f);
                if (d.z < -0.06f - va * 0.10f || Mathf.Abs(d.x) > 0.10f || d.z > PassoBastone + 0.1f) { m_scatto = 0f; m_terraDa = m_terra; }
                else return;
            }
            m_scatto = Mathf.Min(1f, m_scatto + dt / Mathf.Lerp(0.42f, 0.30f, va));
            m_terra = Mezzo(m_terraDa, meta, Liscio(m_scatto));
            m_terra.y = Mathf.Sin(m_scatto * Mathf.PI) * 0.055f;
            if (m_scatto >= 1f) m_terra.y = 0f;
        }

        void BastoneInPiedi(in Corpo c)
        {
            Vector3 cima = new Vector3(c.spallaD.x + 0.055f, 0f, c.spallaD.z + 0.11f), d = cima - m_terra;
            d.y = 0f;
            d = Vector3.ClampMagnitude(d, 0.40f);
            d.y = Mathf.Sqrt(AltoBastone * AltoBastone - d.sqrMagnitude);
            Su = d.normalized;
            Dove = m_terra;
            Davanti = Piano(Vector3.back, Su);
            Destra = Impugna(m_terra + Su * AltoBastone + Davanti * Gancio * 0.8f, Vector3.forward, 0.0125f, new Vector3(-0.75f, -0.65f, 0f));
        }

        // ---------------------------------------------------------------- guinzaglio
        void Guinzaglio(in Corpo c, float dt)
        {
            // il pugno davanti al fianco, il gomito piegato; si allunga un po' dalla parte del cane
            m_tira += (Vector3.ClampMagnitude(Tira, 1f) - m_tira) * Mathf.Min(1f, dt * 6f);
            Vector3 p = c.spallaD + new Vector3(0.07f, -c.braccio * 0.74f, 0.17f + Mathf.Clamp(c.manoD.z - c.spallaD.z, -0.3f, 0.3f) * 0.22f);
            p += new Vector3(m_tira.x * 0.07f, Mathf.Min(0f, m_tira.y) * 0.03f, m_tira.z * 0.10f);
            Dove = p;
            Davanti = (Vector3.forward * 0.65f + Vector3.up * 0.75f).normalized;
            Su = Piano(Vector3.up, Davanti);
            Destra = Impugna(p, Davanti, 0.009f, new Vector3(-1f, -0.15f, 0f));
        }

        // ---------------------------------------------------------------- zappa
        /// <summary>f: a che punto è il colpo. su: quanto è alzata (0-1); giu: quanto è nella terra (0-1); tira: quanto l'ha tirata a sé (0-1).</summary>
        void FaseZappa(out float su, out float giu, out float tira)
        {
            float f = m_t / Zappata % 1f;
            su = f < 0.42f ? Liscio(f / 0.42f) : f < 0.58f ? 1f - Mathf.Pow((f - 0.42f) / 0.16f, 2f) : 0f;      // giù accelera: pesa
            giu = f < 0.55f ? 1f - Liscio(f / 0.12f) : Liscio((f - 0.55f) / 0.03f);
            tira = f < 0.42f ? 1f - Liscio(f / 0.3f) : Liscio((f - 0.68f) / 0.30f);
        }

        void BustoZappa(float dt)
        {
            m_lavora = Mathf.MoveTowards(m_lavora, Lavora ? 1f : 0f, dt / 0.9f);
            float w = Liscio(m_lavora), f = m_t / Zappata % 1f;
            FaseZappa(out float su, out _, out float tira);
            Colpito = Lavora && f >= 0.58f && f - dt / Zappata < 0.58f;
            Piega = Mathf.Lerp(7f, Mathf.Lerp(37f - tira * 5f, 15f, su), w);
            Pende = (1f - w) * 2f;
            Capo = w * (4f - 10f * su);
        }

        void Zappa(in Corpo c)
        {
            FaseZappa(out float su, out float giu, out float tira);
            float w = Liscio(m_lavora);
            Vector3 s = (c.spallaD + c.spallaS) * 0.5f;
            // il mezzo fra le due mani: in basso davanti alle ginocchia, e alzata davanti al petto
            Vector3 m = s + Mezzo(new Vector3(0.02f, -0.34f, Mathf.Lerp(0.17f, -0.02f, tira)), new Vector3(0.05f, -0.17f, 0.34f), su);
            float occhio = Mathf.Lerp(Mathf.Lerp(0.17f, 0.11f, giu), s.y + 0.16f, su);             // a che altezza sta il ferro
            const float Fin = ManicoZappa - 0.19f;
            float seno = Mathf.Clamp((m.y - occhio) / Fin, -0.95f, 0.95f), coseno = Mathf.Sqrt(1f - seno * seno);
            Vector3 dir = new Vector3(-0.05f, seno, -coseno).normalized;
            // si riposa: il ferro a terra, dritta davanti, le mani una sull'altra in cima
            Vector3 terra = new Vector3(0.10f, LamaZappa * 0.3f, 0.36f), alta = new Vector3(0.02f, terra.y + ManicoZappa * 0.985f, 0.24f);
            Su = Mezzo((alta - terra).normalized, dir, w).normalized;
            Vector3 cima = Mezzo(terra + (alta - terra).normalized * ManicoZappa, m + dir * 0.19f, w);
            Dove = cima - Su * ManicoZappa;
            Davanti = Piano(Mezzo(new Vector3(0.3f, 0f, -1f), new Vector3(0f, -1f, -0.4f), w), Su);      // la lama guarda in basso, verso di lui
            Sinistra = Impugna(cima - Su * 0.06f, Su, 0.0155f, Mezzo(new Vector3(0.9f, 0f, -0.35f), new Vector3(0.75f, -0.5f, -0.3f), w));
            Destra = Impugna(cima - Su * Mathf.Lerp(0.16f, 0.36f, w), -Su, 0.0155f, Mezzo(new Vector3(-0.9f, 0f, -0.35f), new Vector3(-0.75f, 0.45f, 0.3f), w));
            if (w < 0.5f) Destra = Impugna(cima - Su * Mathf.Lerp(0.16f, 0.36f, w), Su, 0.0155f, Destra.palmo);
        }

        // ---------------------------------------------------------------- pertica
        /// <summary>Quanto è abbassata la punta (gradi): un colpo secco, e il rimbalzo.</summary>
        float Batte()
        {
            float f = m_t / Battuta % 1f;
            return f < 0.55f ? -5f * Liscio(f / 0.55f) : f < 0.72f ? Mathf.Lerp(-5f, 8f, Mathf.Pow((f - 0.55f) / 0.17f, 1.6f)) : Mathf.Lerp(8f, 0f, Liscio((f - 0.72f) / 0.28f));
        }

        void BustoPertica(float dt)
        {
            m_lavora = Mathf.MoveTowards(m_lavora, Lavora ? 1f : 0f, dt / 1.1f);
            float w = Liscio(m_lavora), f = m_t / Battuta % 1f;
            Colpito = Lavora && f >= 0.72f && f - dt / Battuta < 0.72f;
            Piega = w * (-4f + Mathf.Max(0f, Batte()) * 0.35f);
            Torce = w * Lato() * 0.5f;
            Capo = -24f * w;                        // guarda su, fra i rami
        }

        /// <summary>Verso dove batte: ogni pochi colpi si sposta un po' di lato.</summary>
        float Lato() => Mathf.Sin(m_t * 0.43f) * 13f + Mathf.Sin(m_t * 0.19f + 1f) * 9f;

        void Pertica(in Corpo c)
        {
            float w = Liscio(m_lavora), giu = (27f + Batte() + Mathf.Sin(m_t * 0.31f) * 4f) * Mathf.Deg2Rad, lato = Lato() * Mathf.Deg2Rad;
            Vector3 dir = new Vector3(Mathf.Sin(lato) * Mathf.Sin(giu), Mathf.Cos(giu), Mathf.Cos(lato) * Mathf.Sin(giu));
            Vector3 destra = (c.spallaD + c.spallaS) * 0.5f + new Vector3(0.04f, -0.07f - Mathf.Max(0f, Batte()) * 0.006f, 0.33f);
            // in riposo è piantata a terra di fianco, come un bastone alto
            Vector3 terra = new Vector3(0.17f, 0f, 0.33f), ritta = new Vector3(-0.03f, 1f, -0.02f).normalized;
            Su = Mezzo(ritta, dir, w).normalized;
            Dove = Mezzo(terra, destra - dir * 0.66f, w);
            Davanti = Piano(Vector3.forward, Su);
            Destra = Impugna(Dove + Su * Mathf.Lerp(1.26f, 0.66f, w), Su, 0.0165f, Mezzo(new Vector3(-0.8f, 0f, 0.3f), new Vector3(-0.75f, 0.1f, 0.5f), w));
            Sinistra = Impugna(Dove + Su * Mathf.Lerp(1.10f, 0.26f, w), Su, 0.0165f, Mezzo(new Vector3(0.9f, 0f, 0.2f), new Vector3(0.9f, 0.1f, -0.1f), w));
        }

        // ---------------------------------------------------------------- pietra
        void BustoPietra(float dt)
        {
            // finisce il giro che ha cominciato, poi si ferma con le mani libere
            float f = m_t / GiroPietra % 1f;
            bool gira = f - dt / GiroPietra < 0f;
            m_lavora = Mathf.MoveTowards(m_lavora, Lavora || m_lavora > 0f && Carica ? 1f : 0f, dt / 0.8f);
            if (!Lavora && gira) m_t -= dt;
            if (!Lavora && f > Molla && f < 1f && m_lavora <= 0f) { m_t -= dt; f = m_t / GiroPietra % 1f; }
            Carica = (Lavora || m_lavora > 0f) && f >= Afferra * 0.6f && f < Molla && m_lavora > 0.5f;
            float w = Liscio(m_lavora), k = Portata(f);
            Voltato = w * (1f - k);
            float a = Mathf.Atan2(Prende.x, Prende.z) * Mathf.Rad2Deg, b = Mathf.Atan2(PosaLi.x, PosaLi.z) * Mathf.Rad2Deg;
            float su = Mathf.Sin(k * Mathf.PI);
            Torce = w * Mathf.Lerp(Mathf.Min(a, 40f), b * 0.6f, k);
            Piega = w * (Mathf.Lerp(66f, Mathf.Lerp(54f, 36f, (PosaLi.y - 0.6f) / 0.35f), k) - 32f * su);
            Capo = w * 6f;
            Colpito = Carica && f > Arriva + 0.06f && Mathf.Repeat(f * GiroPietra, 0.55f) < dt;      // la assesta
        }

        /// <summary>0: sulla carriola; 1: sul muretto.</summary>
        static float Portata(float f) => f < Afferra ? 0f : f < Arriva ? Liscio((f - Afferra) / (Arriva - Afferra)) : f < Molla + 0.05f ? 1f : 1f - Liscio((f - Molla - 0.05f) / (0.95f - Molla));

        void Pietra(in Corpo c)
        {
            float f = m_t / GiroPietra % 1f, k = Portata(f), w = Liscio(m_lavora), su = Mathf.Sin(k * Mathf.PI);
            Vector3 p = Mezzo(Prende, PosaLi, k);
            p.y += su * 0.16f;
            p -= new Vector3(p.x, 0f, p.z).normalized * (su * 0.16f);      // la porta vicino alla pancia
            if (f > Arriva + 0.06f && f < Molla) { float q = Mathf.Repeat(f * GiroPietra, 0.55f) / 0.55f; p += new Vector3(Mathf.Sin(q * Giro) * 0.008f, Mathf.Max(0f, Mathf.Sin(q * Giro)) * 0.010f, 0f); }
            float vuote = f >= Molla ? Liscio((f - Molla) / 0.06f) : f < Afferra * 0.6f ? 1f - Liscio(f / (Afferra * 0.6f)) : 0f;
            Dove = p;
            Su = Vector3.up;
            float gira = Mathf.Lerp(Mathf.Atan2(Prende.x, Prende.z), Mathf.Atan2(PosaLi.x, PosaLi.z) * 0.4f, k);
            Davanti = new Vector3(Mathf.Sin(gira), 0f, Mathf.Cos(gira));
            Vector3 destra = Vector3.Cross(Su, Davanti);
            // le mani ai due lati, sotto; vuote si allargano e salgono un po'
            float largo = MezzaPietra + vuote * 0.05f;
            Vector3 mani = p + Su * (-0.005f + vuote * 0.05f) - Davanti * 0.02f;
            Destra = Impugna(mani + destra * largo, Davanti, 0.018f, (-destra + Su * 0.55f).normalized);
            Sinistra = Impugna(mani - destra * largo, Davanti, 0.018f, (destra + Su * 0.55f).normalized);
            Destra.chiude = Sinistra.chiude = 0.55f;
            Destra.peso = Sinistra.peso = w;
        }
        public const float MezzaPietra = 0.135f;

        // ---------------------------------------------------------------- busta della spesa
        void Busta(in Corpo c, float dt)
        {
            // la mano va avanti e indietro meno dell'altra, perché pesa; la busta è un pendolo appeso lì
            Vector3 p = new Vector3(c.spallaD.x + 0.075f, 0f, c.spallaD.z + 0.02f + Mathf.Clamp(c.manoD.z - c.spallaD.z, -0.35f, 0.35f) * 0.38f);
            float lungo = c.braccio * 0.985f + 0.065f, fuori = p.x - c.spallaD.x, avanti = p.z - c.spallaD.z;
            p.y = c.spallaD.y - Mathf.Sqrt(Mathf.Max(0.05f, lungo * lungo - fuori * fuori - avanti * avanti));
            if (!m_appesa) { m_appesa = true; m_manoZ = p.z; m_manoV = m_dondola = m_dondolaV = 0f; }
            if (dt > 0f)
            {
                float v = (p.z - m_manoZ) / dt, a = Mathf.Clamp((v - m_manoV) / dt, -12f, 12f);
                m_manoZ = p.z;
                m_manoV += (v - m_manoV) * Mathf.Min(1f, dt * 12f);
                float resta = Mathf.Min(dt, 0.1f);
                while (resta > 0f)
                {
                    float h = Mathf.Min(resta, 0.012f);
                    resta -= h;
                    m_dondolaV += (-9.81f / 0.32f * m_dondola - a * 0.5f - m_dondolaV * 2.2f) * h;
                    m_dondola = Mathf.Clamp(m_dondola + m_dondolaV * h, -0.5f, 0.5f);
                }
            }
            Su = new Vector3(-0.05f, 1f, -m_dondola).normalized;     // sfiora la gamba: resta un po' in fuori
            Dove = p;
            Davanti = Piano(Vector3.right, Su);
            Destra = Impugna(p, Vector3.forward, 0.008f, Vector3.left);
        }
    }
}
