using UnityEngine;

namespace Salento.Core
{
    /// <summary>
    /// La chitarra di chi suona in piazza, fatta dal codice (nessuna registrazione): corde pizzicate alla Karplus-Strong, una pizzica in la minore di otto
    /// battute da dodici ottavi che si ripete. Gli accordi sono nell'ordine delle dita in ArneseConti. Conti puri: si ascolta con Tools/prova_arnesi.py.
    /// </summary>
    public static class SuonoChitarra
    {
        public const float Ottavo = 0.172f;        // secondi: 116 al minuto
        public const int Battute = 8;
        public const float Dura = Ottavo * 12 * Battute;

        // tasto per corda, dalla più grave (mi) alla più acuta; -1 non suona. La minore, sol, la minore, mi
        static readonly int[][] s_accordi =
        {
            new[] { -1, 0, 2, 2, 1, 0 }, new[] { 3, 2, 0, 0, 0, 3 }, new[] { -1, 0, 2, 2, 1, 0 }, new[] { 0, 2, 2, 1, 0, 0 }
        };
        static readonly float[] s_corde = { 82.41f, 110f, 146.83f, 196f, 246.94f, 329.63f };
        // la melodia sulle due corde alte, una nota a ottavo: semitoni sopra il la di 440, 99 = niente
        static readonly int[] s_canto =
        {
            0, 99, 0, 2, 3, 2, 0, 99, 0, -2, -4, -5,   -2, 99, -2, -4, -5, -4, -2, 99, 3, 2, 0, -2,
            0, 99, 0, 2, 3, 5, 7, 99, 5, 3, 2, 0,      -1, 99, -1, 0, 2, 0, -1, 99, -4, -1, 2, -1,
        };

        public static float[] Campioni(int freq)
        {
            int n = Mathf.RoundToInt(Dura * freq);
            var s = new float[n];
            var caso = new System.Random(7);
            for (int b = 0; b < Battute; b++)
            {
                var acc = s_accordi[b % 4];
                for (int o = 0; o < 12; o++)
                {
                    int sei = o % 6;
                    bool giu = sei % 2 == 0;
                    float forza = sei == 0 ? 1f : sei == 3 ? 0.8f : 0.42f, quando = (b * 12 + o) * Ottavo + (float)caso.NextDouble() * 0.006f;
                    if (sei == 0 || sei == 3) Corda(s, freq, caso, Nota(acc, o == 0 ? 0 : 1), quando, 0.9f, 1.1f, 0.5f);      // il basso
                    for (int k = 0; k < 4; k++)
                    {
                        int c = giu ? 2 + k : 5 - k;
                        if (!giu && k > 2) break;                        // in su prende solo le corde alte
                        float f = Nota(acc, c);
                        if (f > 0f) Corda(s, freq, caso, f, quando + k * 0.009f, forza * 0.5f, sei == 0 ? 0.55f : 0.28f, 0.62f);
                    }
                    int m = b < 4 ? 99 : s_canto[((b - 4) * 12 + o) % s_canto.Length];      // quattro battute di giro, poi il canto
                    if (m != 99) Corda(s, freq, caso, 440f * Mathf.Pow(2f, m / 12f), quando + 0.004f, 0.95f, 0.6f, 0.45f);
                }
            }
            // la cassa: un filo di corpo sui bassi, e il volume a posto
            float y = 0f, max = 0.001f;
            for (int i = 0; i < n; i++) { y += (s[i] - y) * 0.06f; s[i] = s[i] * 0.8f + y * 0.9f; max = Mathf.Max(max, Mathf.Abs(s[i])); }
            for (int i = 0; i < n; i++) s[i] *= 0.85f / max;
            return s;
        }

        static float Nota(int[] acc, int corda)
        {
            if (acc[corda] < 0) return corda == 0 ? s_corde[1] : 0f;
            return s_corde[corda] * Mathf.Pow(2f, acc[corda] / 12f);
        }

        /// <summary>Una corda pizzicata: un soffio di rumore che gira in un anello lungo un periodo e si spegne. La coda passa oltre la fine e rientra dall'inizio.</summary>
        static void Corda(float[] s, int freq, System.Random caso, float f, float quando, float forte, float dura, float scuro)
        {
            if (f <= 0f) return;
            float giro = freq / f - 0.5f;
            int p = Mathf.Max(2, (int)giro);
            float resto = giro - p, prima = 0f;
            var anello = new float[p + 1];
            for (int i = 0; i <= p; i++) { float r = (float)caso.NextDouble() * 2f - 1f; prima += (r - prima) * (1f - scuro); anello[i] = prima; }
            float cala = Mathf.Pow(0.001f, 1f / (f * dura * 2.2f));
            int da = Mathf.Max(0, (int)(quando * freq)), quanti = (int)(dura * 1.3f * freq), j = 0;
            float passa = 0f;
            for (int i = 0; i < quanti; i++)
            {
                int k = j + 1 > p ? 0 : j + 1;
                float a = anello[j], ora = a + (anello[k] - a) * (1f - resto);
                float nuovo = (ora + passa) * 0.5f * cala;
                passa = ora;
                anello[j] = nuovo;
                j = k;
                s[(da + i) % s.Length] += ora * forte * Mathf.Min(1f, (quanti - i) / (0.02f * freq));
            }
        }
    }
}
