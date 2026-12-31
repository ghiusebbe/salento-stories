using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Le regole della strada del traffico, senza niente di Unity in scena: chi passa a un incrocio, a che velocità si prende una curva,
    /// quanto si sta dietro a chi è davanti, quante auto girano a ogni ora. Le usano RoadNetwork, VehicleAI e TrafficManager; si provano
    /// fuori dal gioco con Tools/prova_traffico.py, che fa girare le auto sulla rete vera.
    /// </summary>
    public static class Precedenze
    {
        /// <summary>Metri al secondo quadrato: di lato in curva, e in una frenata comoda.</summary>
        public const float DiLato = 2.6f, Frenata = 2.4f;
        /// <summary>Chi è ancora più lontano di così (secondi) non fa aspettare nessuno.</summary>
        public const float Margine = 3.8f;
        /// <summary>Dopo tanti secondi di attesa ci si infila appena c'è un varco: se no quattro auto a un incrocio si aspettano per sempre.</summary>
        public const float Pazienza = 6f;

        /// <summary>Uno che sta per arrivare a un incrocio, o che lo sta passando: da quale braccio a quale, e quanto conta la sua via.</summary>
        public struct Manovra
        {
            public int chi, da, a, rango;
            public float quando;        // quando arriva al centro
            public float fino;          // fino a quando vale
            public float dal;           // da quando sta passando
        }

        /// <summary>Le due traiettorie si tagliano o finiscono nella stessa via? Si guida a destra: due che vanno dritti in versi opposti, o due
        /// che girano a destra, passano insieme; chi gira a sinistra taglia la strada a chi gli viene incontro. In gradi, i bracci visti dal centro.</summary>
        public static bool Incrociano(float da1, float a1, float da2, float a2, bool stessaPartenza, bool stessaUscita)
        {
            if (stessaPartenza) return false;       // uno dietro l'altro
            if (stessaUscita) return true;
            // in un braccio chi arriva e chi esce stanno sui due lati: le due corde del cerchio si tagliano solo se i capi si alternano
            const float corsia = 9f;
            float e1 = da1 + corsia, u1 = a1 - corsia, e2 = da2 + corsia, u2 = a2 - corsia;
            return Fra(e2, e1, u1) != Fra(u2, e1, u1);
        }

        static bool Fra(float x, float da, float a) => Mathf.Repeat(x - da, 360f) < Mathf.Repeat(a - da, 360f);

        /// <summary>Gradi della svolta: 0 dritto, positivi a sinistra, negativi a destra.</summary>
        public static float Svolta(float da, float a) => Mathf.Repeat(a - da, 360f) - 180f;

        /// <summary>L'altro ha la precedenza su di me? Conta la via più importante (e chi ha lo stop o il triangolo conta meno di tutti);
        /// alla pari chi gira a sinistra aspetta chi viene di fronte, e poi vale la destra.</summary>
        public static bool PassaPrima(int suoRango, float suoDa, float suoA, int mioRango, float mioDa, float mioA)
        {
            if (suoRango != mioRango) return suoRango > mioRango;
            float giro = Mathf.Repeat(suoDa - mioDa, 360f);     // da dove arriva, visto da me: 90 = dalla mia destra
            if (giro > 135f && giro < 225f)
            {
                bool iosx = Svolta(mioDa, mioA) > 35f, luisx = Svolta(suoDa, suoA) > 35f;
                return iosx && !luisx;
            }
            return giro > 25f && giro <= 135f;
        }

        /// <summary>A che velocità si passa un punto della via dove si piega di 'gradi', coi tratti prima e dopo lunghi l1 e l2.</summary>
        public static float InCurva(float gradi, float l1, float l2, bool incrocio)
        {
            if (gradi < 5f) return float.PositiveInfinity;
            // il raggio della curva che ci sta: agli incroci è stretta, su una strada disegnata a tratti è lunga quanto i tratti
            float t = incrocio && gradi > 28f ? 7f : Mathf.Clamp(Mathf.Min(l1, l2) * 0.5f, 5f, 35f);
            float raggio = t / Mathf.Tan(Mathf.Min(gradi, 150f) * 0.5f * Mathf.Deg2Rad);
            return Mathf.Max(3.2f, Mathf.Sqrt(DiLato * raggio));
        }

        /// <summary>La velocità di adesso per essere a 'arrivo' fra tanti metri, frenando con dolcezza.</summary>
        public static float Verso(float arrivo, float metri, float frenata = Frenata) =>
            float.IsPositiveInfinity(arrivo) ? arrivo : Mathf.Sqrt(arrivo * arrivo + 2f * frenata * Mathf.Max(0f, metri));

        /// <summary>In coda: la velocità con chi sta davanti a 'spazio' metri. Fermi restano due metri e mezzo, in marcia poco più di un secondo.</summary>
        public static float InCoda(float spazio, float davanti, float mia, float prudenza)
        {
            float v = Mathf.Max(0f, davanti), libero = spazio - 2.5f;
            if (libero <= 0f) return 0f;
            float segue = v + (libero - 1.1f * prudenza * Mathf.Max(0f, mia)) * 0.6f;
            return Mathf.Clamp(segue, 0f, Mathf.Sqrt(v * v + 2f * 3.5f * libero));
        }

        /// <summary>Un'auto nuova, ferma in 'pos' e girata verso 'dir', spunterebbe davanti a questa che sta arrivando da dietro?</summary>
        public static bool TagliaLaStrada(Vector3 pos, Vector3 dir, Vector3 altra, Vector3 velocita)
        {
            Vector3 q = altra - pos;
            q.y = 0f;
            float dietro = -Vector3.Dot(q, dir), v = Vector3.Dot(velocita, dir);
            if (v < 1f || dietro < 0f || dietro > 12f + v * 2f + v * v / (2f * Frenata)) return false;
            return (q + dir * dietro).sqrMagnitude < (6f + dietro * 0.3f) * (6f + dietro * 0.3f);      // più è lontana, più la via può aver girato
        }

        // auto in giro a ogni ora, da 0 a 1: di notte quasi nessuno, la mattina e la sera il pieno, dopo pranzo la controra
        static readonly float[] Ore =
        {
            0.30f, 0.20f, 0.15f, 0.12f, 0.15f, 0.30f, 0.55f, 0.90f, 1.00f, 0.85f, 0.85f, 0.90f,
            1.00f, 0.90f, 0.50f, 0.40f, 0.60f, 0.90f, 1.00f, 1.00f, 0.90f, 0.75f, 0.60f, 0.45f
        };

        /// <summary>Quanta parte del traffico gira a quest'ora (0-24).</summary>
        public static float Traffico(float ora)
        {
            ora = Mathf.Repeat(ora, 24f);
            int h = Mathf.FloorToInt(ora) % 24;
            return Mathf.Lerp(Ore[h], Ore[(h + 1) % 24], ora - Mathf.Floor(ora));
        }
    }
}
