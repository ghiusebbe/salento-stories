using System;
using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// Uno stormo di piccioni: passeggiano e beccano, si scansano da chi cammina, e quando uno si spaventa davvero partono tutti, girano sui tetti e
    /// tornano giù. Conti puri: il terreno e gli ostacoli glieli dice chi lo usa (World/Piccioni.cs). Si prova con Tools/prova_animali.py.
    /// </summary>
    public class StormoConti
    {
        public enum Fa { Fermo, Passo, Becca, Parte, Vola, Scende, Posa }

        public struct Uno
        {
            public Vector3 pos, vel, meta, da;
            public float verso, rollio;                 // gradi
            public Fa fa;
            public float t, dura, attesa, seme;         // attesa: fra quanto si alza in volo (sotto zero = no)
            public bool corto, plana;                   // corto: solo un saltello più in là
            public int beccate;
        }

        /// <summary>Uno di cui aver paura. persona: un passante qualunque, a cui in piazza sono abituati.</summary>
        public struct Paura { public Vector3 pos, vel; public bool persona; }

        public readonly Uno[] Chi;
        public Vector3 Centro;
        public float Raggio = 3.5f, Tetti = 12f;        // quanto sono larghi a terra; a che altezza girano
        public Func<Vector3, Vector3?> Terra;           // il punto a terra lì sotto, se ci si può posare
        public Func<Vector3, Vector3, bool> Passa;      // si può andare a piedi da qui a lì
        public Func<Vector3?> Nuovo;                    // dove tornare giù; null = ancora niente
        public readonly System.Random Caso;
        /// <summary>Quanti sono partiti in questo fotogramma: chi li ascolta fa il rumore d'ali.</summary>
        public int Partiti;
        public bool InVolo { get; private set; }
        public float DaQuando { get; private set; }

        float m_fase, m_angolo, m_giu, m_senso = 1f;
        Vector3 m_perno, m_nuovo;
        bool m_torna;

        // metri e secondi
        public const float Passo = 0.30f, Svelto = 0.62f;
        const float Crociera = 9.5f, Largo = 13f, Atterra = 0.75f;

        public StormoConti(int quanti, int seme) { Chi = new Uno[quanti]; Caso = new System.Random(seme); m_senso = seme % 2 == 0 ? 1f : -1f; }

        float R(float a, float b) => a + (float)Caso.NextDouble() * (b - a);
        static float Liscio(float x) { x = Mathf.Clamp01(x); return x * x * (3f - 2f * x); }
        static Vector3 Piatto(Vector3 v) { v.y = 0f; return v; }
        static float Gradi(Vector3 v) => Mathf.Atan2(v.x, v.z) * Mathf.Rad2Deg;
        static float Volta(float a, float b, float passo) { float d = Mathf.Repeat(b - a + 180f, 360f) - 180f; return a + Mathf.Clamp(d, -passo, passo); }

        Vector3 Posto(Vector3 centro)
        {
            for (int i = 0; i < 6; i++)
            {
                float a = R(0f, Mathf.PI * 2f), r = Raggio * Mathf.Sqrt(R(0f, 1f));
                var p = Terra(centro + new Vector3(Mathf.Cos(a) * r, 0f, Mathf.Sin(a) * r));
                if (!p.HasValue) continue;
                bool occupato = false;
                foreach (var u in Chi) if (((u.fa < Fa.Parte ? u.pos : u.meta) - p.Value).sqrMagnitude < 0.3f * 0.3f) { occupato = true; break; }
                if (!occupato) return p.Value;
            }
            return Terra(centro) ?? centro;
        }

        /// <summary>Già a terra, sparsi attorno al centro.</summary>
        public void ATerra()
        {
            InVolo = false; m_fase = 0f;
            for (int i = 0; i < Chi.Length; i++)
            {
                Chi[i] = new Uno { pos = Posto(Centro), verso = R(0f, 360f), seme = R(0f, 100f), attesa = -1f };
                Fermo(ref Chi[i]);
            }
        }

        /// <summary>Arrivano in volo da lontano, e poi scendono.</summary>
        public void DaLontano(Vector3 da)
        {
            InVolo = true; DaQuando = 0f; m_fase = 1f; m_giu = 4f; m_perno = Centro; m_torna = false;
            m_angolo = Mathf.Atan2(da.z - Centro.z, da.x - Centro.x);
            Vector3 v = (Centro - da).normalized * Crociera;
            for (int i = 0; i < Chi.Length; i++)
                Chi[i] = new Uno { pos = da + new Vector3(R(-3f, 3f), R(-1.5f, 1.5f), R(-3f, 3f)), vel = v, verso = Gradi(v), fa = Fa.Vola, seme = R(0f, 100f), attesa = -1f };
        }

        void Fermo(ref Uno u) { u.fa = Fa.Fermo; u.t = 0f; u.dura = R(0.3f, 2.2f); u.vel = Vector3.zero; }

        /// <summary>Un botto, uno sparo, un clacson: via tutti.</summary>
        public void Via(float prontezza = 0.35f)
        {
            for (int i = 0; i < Chi.Length; i++) if (Chi[i].fa < Fa.Parte && Chi[i].attesa < 0f) { Chi[i].attesa = R(0f, prontezza); Chi[i].corto = false; }
        }

        public void Avanza(float dt, Paura[] paure, int quante)
        {
            Partiti = 0;
            int alti = 0;
            for (int i = 0; i < Chi.Length; i++) if ((Chi[i].fa >= Fa.Parte && !Chi[i].corto) || (Chi[i].attesa >= 0f && !Chi[i].corto)) alti++;
            if (!InVolo && alti > Mathf.Max(1, Chi.Length / 4))
            {
                // abbastanza spaventati: è una partenza di tutti
                InVolo = true; DaQuando = 0f; m_fase = 0f; m_perno = Centro; m_torna = false; m_giu = R(9f, 19f); m_angolo = R(0f, Mathf.PI * 2f);
                Via(0.55f);
            }
            if (InVolo) Guida(dt);
            for (int i = 0; i < Chi.Length; i++)
            {
                ref Uno u = ref Chi[i];
                u.t += dt;
                if (u.fa < Fa.Parte) { Terreno(ref u, dt, paure, quante); continue; }
                if (u.fa == Fa.Posa) { Posando(ref u, dt); continue; }
                if (u.fa == Fa.Scende || u.corto) Scendendo(ref u, dt);
                else Volando(ref u, i, dt);
                u.pos += u.vel * dt;
            }
        }

        // ---------------------------------------------------------------- a terra
        void Terreno(ref Uno u, float dt, Paura[] paure, int quante)
        {
            if (u.attesa >= 0f)
            {
                u.attesa -= dt;
                if (u.attesa < 0f) Decolla(ref u);
                return;
            }
            for (int i = 0; i < quante; i++)
            {
                Vector3 d = u.pos - paure[i].pos;
                if (Mathf.Abs(d.y) > 4f) continue;
                d.y = 0f;
                float l = d.magnitude, v = Piatto(paure[i].vel).magnitude;
                bool addosso = Vector3.Dot(Piatto(paure[i].vel), d) > 0f || l < 0.8f;
                if (!addosso) continue;
                float vola = paure[i].persona ? 0.35f + 0.22f * v : 0.55f + Mathf.Min(0.78f * v, 9f);      // dalla gente si scansano e basta
                if (l < vola)
                {
                    bool corto = paure[i].persona ? v < 4f : v < 1.9f;
                    u.attesa = R(0f, corto ? 0.05f : 0.3f);
                    u.corto = corto;
                    if (corto)
                    {
                        Vector3 via = l > 0.05f ? d / l : Vector3.forward;
                        float a = R(-50f, 50f) * Mathf.Deg2Rad;
                        via = new Vector3(via.x * Mathf.Cos(a) + via.z * Mathf.Sin(a), 0f, via.z * Mathf.Cos(a) - via.x * Mathf.Sin(a));
                        var p = Terra(u.pos + via * R(2f, 4.5f));
                        if (p.HasValue && Passa(u.pos, p.Value)) u.meta = p.Value; else u.corto = false;
                    }
                    return;
                }
                if (l < vola + 1.1f && u.fa != Fa.Passo)
                {
                    // gambe in spalla, ma senza volare
                    Vector3 p = u.pos + d / Mathf.Max(0.05f, l) * R(0.8f, 1.6f);
                    if (Passa(u.pos, p)) { u.meta = p; u.fa = Fa.Passo; u.corto = false; u.beccate = -1; u.t = 0f; }
                }
            }
            switch (u.fa)
            {
                case Fa.Fermo:
                    if (u.t < u.dura) return;
                    double c = Caso.NextDouble();
                    if (c < 0.5) { u.fa = Fa.Becca; u.beccate = Caso.Next(1, 5); u.t = 0f; return; }
                    if (c < 0.85)
                    {
                        // due passi, di solito verso il gruppo
                        Vector3 p = u.pos + new Vector3(R(-1f, 1f), 0f, R(-1f, 1f)) * 1.3f + Piatto(Centro - u.pos) * 0.15f;
                        foreach (var x in Chi) if ((x.pos - p).sqrMagnitude < 0.28f * 0.28f) { Fermo(ref u); return; }
                        var q = Terra(p);
                        if (q.HasValue && Passa(u.pos, q.Value)) { u.meta = q.Value; u.fa = Fa.Passo; u.beccate = 0; u.t = 0f; return; }
                    }
                    Fermo(ref u);
                    return;
                case Fa.Becca:
                    if (u.t < 0.72f) return;
                    u.t = R(-0.25f, 0f);
                    if (--u.beccate <= 0) Fermo(ref u);
                    return;
                default:
                    Vector3 m = Piatto(u.meta - u.pos);
                    float resta = m.magnitude, va = u.beccate < 0 ? Svelto : Passo;
                    if (resta < 0.04f || u.t > 7f) { Fermo(ref u); return; }
                    u.verso = Volta(u.verso, Gradi(m), 320f * dt);
                    float storto = Mathf.Abs(Mathf.Repeat(Gradi(m) - u.verso + 180f, 360f) - 180f), passo = Mathf.Min(resta, va * dt * Mathf.Clamp01(1.2f - storto / 70f));
                    u.pos.y += (u.meta.y - u.pos.y) * passo / resta;
                    u.pos += m / resta * passo;
                    return;
            }
        }

        void Decolla(ref Uno u)
        {
            Partiti++;
            u.fa = Fa.Parte; u.t = 0f; u.da = u.pos; u.attesa = -1f; u.plana = false;
            float a = u.verso * Mathf.Deg2Rad;
            if (u.corto) { Vector3 d = Piatto(u.meta - u.pos); u.vel = d.normalized * 1.5f + Vector3.up * 2.2f; u.verso = Gradi(d); u.fa = Fa.Scende; return; }
            u.vel = new Vector3(Mathf.Sin(a), 0f, Mathf.Cos(a)) * 1.2f + Vector3.up * R(2.4f, 3.4f);
        }

        // ---------------------------------------------------------------- in aria
        /// <summary>Il punto che seguono tutti: sale a spirale dalla piazza, gira sui tetti, e a spirale riscende.</summary>
        void Guida(float dt)
        {
            DaQuando += dt;
            m_giu -= dt;
            if (!m_torna)
            {
                m_fase = Mathf.Min(1f, m_fase + dt / 4.2f);
                if (m_giu <= 0f)
                {
                    var p = Nuovo();
                    if (p.HasValue) { m_nuovo = p.Value; m_torna = true; } else m_giu = 2f;
                }
            }
            else
            {
                Vector3 d = m_nuovo - m_perno;
                float l = d.magnitude;
                if (l > 0.5f) m_perno += d / l * Mathf.Min(l, 7f * dt);
                if (l < 12f) m_fase = Mathf.Max(0f, m_fase - dt / 4.6f);
                if (m_fase <= 0.12f && l < 1f)
                {
                    // giù, uno dopo l'altro
                    Centro = m_nuovo; InVolo = false;
                    for (int i = 0; i < Chi.Length; i++)
                    {
                        ref Uno u = ref Chi[i];
                        if (u.fa != Fa.Parte && u.fa != Fa.Vola) continue;
                        u.meta = Posto(Centro); u.fa = Fa.Scende; u.t = -R(0f, 1.1f); u.corto = false;
                    }
                }
            }
            m_angolo += m_senso * dt * Crociera * 0.92f / Mathf.Max(4.5f, Mathf.Lerp(3f, Largo, Liscio(m_fase)));
        }

        Vector3 DoveVanno(float avanti)
        {
            float r = Mathf.Lerp(2.2f, Largo, Liscio(m_fase)), a = m_angolo + m_senso * avanti;
            return m_perno + new Vector3(Mathf.Cos(a) * r, Mathf.Lerp(3.2f, Tetti, m_fase), Mathf.Sin(a) * r);
        }

        void Sterza(ref Uno u, Vector3 voluta, float acc, float dt)
        {
            Vector3 d = voluta - u.vel, prima = Piatto(u.vel);
            u.vel += Vector3.ClampMagnitude(d, acc * dt);
            Vector3 h = Piatto(u.vel);
            if (h.sqrMagnitude < 0.2f) return;
            float v = Volta(u.verso, Gradi(h), 420f * dt), gira = prima.sqrMagnitude > 1f ? (Mathf.Repeat(v - u.verso + 180f, 360f) - 180f) / Mathf.Max(dt, 1e-4f) : 0f;
            u.verso = v;
            u.rollio += (Mathf.Clamp(-gira * 0.35f, -45f, 45f) - u.rollio) * Mathf.Min(1f, dt * 5f);
        }

        void Volando(ref Uno u, int i, float dt)
        {
            if (u.fa == Fa.Parte && u.t > 0.62f) { u.fa = Fa.Vola; u.t = R(0f, 0.4f); }
            // ognuno il suo posto nel gruppo, che si sposta piano
            float s = u.seme + DaQuando * 0.5f;
            Vector3 posto = new Vector3(Mathf.Sin(s * 1.3f) * 2.4f, Mathf.Sin(s * 1.9f + 2f) * 1.1f, Mathf.Cos(s + u.seme) * 2.4f);
            Vector3 d = DoveVanno(0.25f) + posto - u.pos;
            foreach (var x in Chi)
            {
                Vector3 v = u.pos - x.pos;
                float l = v.sqrMagnitude;
                if (l > 1e-4f && l < 0.8f) d += v / l * 0.9f;      // non si toccano le ali
            }
            float lontano = d.magnitude;
            Vector3 voluta = d / Mathf.Max(0.01f, lontano) * Mathf.Clamp(lontano * 1.6f, 4.5f, Crociera * 1.25f);
            if (u.fa == Fa.Parte) voluta.y = Mathf.Max(voluta.y, 3.5f);
            voluta.y = Mathf.Clamp(voluta.y, -5f, 5.2f);
            Sterza(ref u, voluta, u.fa == Fa.Parte ? 11f : 16f, dt);
            if (u.t > 1.1f) { u.t = 0f; u.plana = u.vel.y < 0.4f && R(0f, 1f) < 0.45f; }
        }

        void Scendendo(ref Uno u, float dt)
        {
            if (!u.corto && u.t < 0f) { Volando(ref u, 0, dt); return; }
            Vector3 d = u.meta - u.pos, h = Piatto(d);
            float l = h.magnitude, alto = u.pos.y - u.meta.y;
            if (l < 0.45f && alto < 0.55f && (!u.corto || u.t > 0.35f) || u.t > 9f)
            {
                u.fa = Fa.Posa; u.da = u.pos; u.t = 0f; u.corto = false; u.plana = false;
                return;
            }
            Vector3 voluta = h / Mathf.Max(0.05f, l) * Mathf.Clamp(l * 1.5f, 0.9f, 7f);
            float quota = u.corto ? 0.25f + Mathf.Min(l * 0.45f, 0.9f) : 0.3f + l * 0.9f;
            voluta.y = Mathf.Clamp((quota - alto) * 2.6f, -4.5f, 2.6f);
            Sterza(ref u, voluta, 15f, dt);
            u.plana = !u.corto && l > 3f && u.vel.y < -1f;
        }

        void Posando(ref Uno u, float dt)
        {
            float k = Liscio(u.t / Atterra);
            // arriva col suo slancio e si ferma sul posto
            Vector3 p = u.da + (u.meta - u.da) * k;
            u.vel = Vector3.zero;
            u.pos = new Vector3(p.x, Mathf.Lerp(u.da.y, u.meta.y, Mathf.Min(1f, k * 1.25f)), p.z);
            u.rollio *= Mathf.Max(0f, 1f - dt * 8f);
            if (u.t >= Atterra) { u.rollio = 0f; u.pos = u.meta; Fermo(ref u); }
        }
    }
}
