using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// I versi degli animali, fatti dal codice come gli altri suoni del gioco: il piccione che tuba e le ali che partono, il gatto, il cane.
    /// Conti puri: si ascoltano con Tools/prova_animali.py --suoni.
    /// </summary>
    public static class VersiAnimali
    {
        const float Giro = Mathf.PI * 2f;

        /// <summary>Un filtro che lascia passare attorno a una frequenza: la gola e la bocca.</summary>
        struct Formante
        {
            float m_a, m_b;
            public float Passa(float x, float f, float stretto, int freq)
            {
                float w = 2f * Mathf.Sin(Mathf.PI * Mathf.Min(f, freq * 0.22f) / freq);
                m_a += w * m_b;
                float alto = x - m_a - stretto * m_b;
                m_b += w * alto;
                return m_b * stretto;
            }
        }

        static float[] Volume(float[] s, float picco)
        {
            float max = 0.001f;
            foreach (float x in s) max = Mathf.Max(max, Mathf.Abs(x));
            for (int i = 0; i < s.Length; i++) s[i] *= picco / max;
            return s;
        }

        static float Liscio(float x) { x = Mathf.Clamp01(x); return x * x * (3f - 2f * x); }
        static float Busta(float t, float dura, float sale, float scende) => Liscio(t / sale) * Liscio((dura - t) / scende);

        /// <summary>"Gru-uuu-gru": tre note basse, quella di mezzo lunga e tremolante.</summary>
        public static float[] Tuba(int freq)
        {
            float[] da = { 0f, 0.34f, 1.02f }, dura = { 0.26f, 0.60f, 0.34f }, nota = { 255f, 300f, 240f };
            var s = new float[(int)(1.45f * freq)];
            var caso = new System.Random(5);
            float fase = 0f, soffio = 0f;
            for (int i = 0; i < s.Length; i++)
            {
                float t = (float)i / freq;
                for (int k = 0; k < 3; k++)
                {
                    float x = t - da[k];
                    if (x < 0f || x > dura[k]) continue;
                    float e = Busta(x, dura[k], 0.05f, 0.11f), trema = 1f - 0.35f * (0.5f + 0.5f * Mathf.Sin(x * Giro * 24f));
                    fase += Giro * nota[k] * (1f + 0.10f * Mathf.Sin(x / dura[k] * Mathf.PI)) / freq;
                    soffio += ((float)caso.NextDouble() * 2f - 1f - soffio) * 0.10f;
                    s[i] = (Mathf.Sin(fase) + 0.22f * Mathf.Sin(fase * 2f) + 0.05f * Mathf.Sin(fase * 3f) + soffio * 0.35f) * e * trema;
                }
            }
            return Volume(s, 0.55f);
        }

        /// <summary>Uno stormo che parte: gli schiocchi delle ali sopra la schiena, fitti e poi sempre più lontani.</summary>
        public static float[] Ali(int freq)
        {
            var s = new float[(int)(2.1f * freq)];
            var caso = new System.Random(11);
            for (int u = 0; u < 9; u++)
            {
                float t = (float)caso.NextDouble() * 0.45f, passo = 0.088f + (float)caso.NextDouble() * 0.022f, forte = 0.6f + (float)caso.NextDouble() * 0.4f;
                for (int b = 0; b < 17; b++, t += passo * (1f + 0.02f * ((float)caso.NextDouble() - 0.5f)))
                {
                    int da = (int)(t * freq), n = (int)(0.05f * freq);
                    float y = 0f, z = 0f, k = forte * Mathf.Exp(-b * 0.17f);
                    for (int i = 0; i < n && da + i < s.Length; i++)
                    {
                        float x = (float)i / n, r = (float)caso.NextDouble() * 2f - 1f;
                        y += (r - y) * 0.30f; z += (y - z) * 0.045f;        // un soffio, senza i bassi
                        s[da + i] += (y - z) * k * Mathf.Exp(-x * 4.2f) * Mathf.Min(1f, x * 14f);
                    }
                }
            }
            return Volume(s, 0.7f);
        }

        /// <summary>"Miau": la bocca si apre e si richiude, la voce sale e poi cala.</summary>
        public static float[] Miao(int freq)
        {
            const float D = 0.72f;
            var s = new float[(int)((D + 0.05f) * freq)];
            Formante uno = default, due = default, tre = default;
            var caso = new System.Random(3);
            float fase = 0f;
            for (int i = 0; i < s.Length; i++)
            {
                float t = (float)i / freq, x = t / D;
                if (x > 1f) break;
                float voce = Mathf.Lerp(520f, 690f, Liscio(x / 0.35f)) - 260f * Liscio((x - 0.45f) / 0.55f) + 8f * Mathf.Sin(t * Giro * 6.5f);
                fase += voce / freq;
                fase -= Mathf.Floor(fase);
                float gola = 2f * fase - 1f + ((float)caso.NextDouble() - 0.5f) * 0.18f;
                float apre = Mathf.Sin(Mathf.Clamp01((x - 0.08f) / 0.92f) * Mathf.PI);      // mi - a - u
                float f1 = Mathf.Lerp(420f, 1050f, apre), f2 = x < 0.3f ? Mathf.Lerp(2500f, 1750f, x / 0.3f) : Mathf.Lerp(1750f, 950f, (x - 0.3f) / 0.7f);
                s[i] = (uno.Passa(gola, f1, 0.16f, freq) + 0.75f * due.Passa(gola, f2, 0.13f, freq) + 0.18f * tre.Passa(gola, 3400f, 0.2f, freq)) * Busta(t, D, 0.07f, 0.28f) * (0.55f + 0.45f * apre);
            }
            return Volume(s, 0.6f);
        }

        /// <summary>Un abbaio solo, secco: chi lo usa ne fa due o tre di fila, a tono diverso.</summary>
        public static float[] Abbaia(int freq)
        {
            const float D = 0.20f;
            var s = new float[(int)(0.30f * freq)];
            Formante uno = default, due = default;
            var caso = new System.Random(9);
            float fase = 0f, r = 0f;
            for (int i = 0; i < s.Length; i++)
            {
                float t = (float)i / freq, x = t / D;
                float voce = x < 0.25f ? Mathf.Lerp(330f, 560f, Liscio(x / 0.25f)) : Mathf.Lerp(560f, 260f, Mathf.Clamp01((x - 0.25f) / 0.75f));
                fase += voce / freq;
                fase -= Mathf.Floor(fase);
                r += ((float)caso.NextDouble() * 2f - 1f - r) * 0.55f;
                float gola = (2f * fase - 1f) * 0.75f + r * 0.85f;             // roco
                float e = Mathf.Min(1f, t / 0.012f) * (x < 1f ? 1f - 0.35f * x : 0.65f * Mathf.Exp(-(t - D) * 60f));
                s[i] = (float)System.Math.Tanh((uno.Passa(gola, Mathf.Lerp(950f, 620f, Mathf.Clamp01(x)), 0.28f, freq) + 0.7f * due.Passa(gola, 1750f, 0.22f, freq)) * 5f) * e;
            }
            return Volume(s, 0.75f);
        }
    }
}
