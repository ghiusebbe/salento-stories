using System;
using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Quanta gente e quante auto ci stanno in un posto a una certa ora: la mattina i negozi e i bar, la controra quasi nessuno, la sera
    /// il passeggio in centro e i locali, di notte il vuoto. I numeri sono in Resources/Salento/affluenza.json; qui ci sono solo i conti,
    /// senza oggetti di Unity (si provano fuori dal gioco con Tools/prova_affluenza.py). La usano Pedestrians.cs e Traffic.cs.
    /// </summary>
    public static class Affluenza
    {
        [Serializable] public class Curve { public float[] casa, negozi, bar, tavole, passeggio; }
        [Serializable] public class Pesi { public float casa, negozi, bar, tavole, passeggio; }
        [Serializable] public class Parole { public string[] bar, tavole; }

        [Serializable]
        public class Numeri
        {
            public float raggio = 60f;          // m: fin dove un negozio porta gente sulla via
            public float raggioCentro = 150f;   // m: su quanto si guarda quanto sono fitti i negozi, per sapere dov'è il centro
            public float pieno = 1.7f;          // l'affluenza a cui ci sono tutti i passanti che il gioco può avere
            public float esponente = 0.65f;     // sotto 1: nei posti tranquilli qualcuno si vede lo stesso
            public float contrasto = 0.6f;      // 1 = la gente si ammassa dove c'è di più; 0 = sparsa uguale dappertutto
            public Curve curve;
            public Pesi peso;
            public Parole parole;
            public float[] strade;              // quanto traffico porta una via, per priorità (RoadNetwork.Edge): da 0 vicolo a 3 statale
            public float ztl = 0.25f;
        }

        public enum Tipo { Negozi, Bar, Tavole }

        /// <summary>Che cosa c'è attorno a un punto, ogni voce da 0 a 1. Non cambia con l'ora.</summary>
        public struct Posto { public float casa, negozi, bar, tavole, passeggio; }

        public static Numeri N;

        static readonly Dictionary<Vector2Int, List<(Vector2 p, Tipo tipo)>> s_celle = new Dictionary<Vector2Int, List<(Vector2, Tipo)>>();
        static readonly Dictionary<string, float> s_fitto = new Dictionary<string, float>();     // per paese: dove i negozi sono più fitti, quanto
        const float CentroVero = 6f;         // meno fitto di così è una frazione con due botteghe: il passeggio è a metà
        static object s_di;      // il mondo di cui sono segnati i negozi

        /// <summary>Legge i numeri e segna i negozi del mondo; la prima volta sola.</summary>
        public static bool Pronta(SalentoWorld world)
        {
            if (ReferenceEquals(s_di, world)) return N != null;
            s_di = world;
            s_celle.Clear();
            s_fitto.Clear();
            var ta = Resources.Load<TextAsset>("Salento/affluenza");
            N = ta != null ? JsonUtility.FromJson<Numeri>(ta.text) : null;
            if (N == null) { Debug.LogWarning("[Salento] Manca affluenza.json: gente e traffico uguali dappertutto"); return false; }
            var negozi = new List<(string paese, Vector2 p)>();
            foreach (var poi in world.Data.pois)
                if (Conta(poi.landmark) && world.TryGetPoi(poi.id, out var p, out _))
                {
                    var q = new Vector2(p.x, p.z);
                    Segna(q, DiChe(string.IsNullOrEmpty(poi.signNome) ? poi.name : poi.signNome));
                    if (!string.IsNullOrEmpty(poi.town)) negozi.Add((poi.town, q));
                }
            foreach (var (paese, q) in negozi) CercaCentro(paese, q);
            return true;
        }

        static bool Conta(string landmark) => landmark == "negozio" || landmark == "insegna" || landmark == "bar" || landmark == "pasticceria";

        public static void Segna(Vector2 p, Tipo tipo)
        {
            var c = Cella(p);
            if (!s_celle.TryGetValue(c, out var l)) s_celle[c] = l = new List<(Vector2, Tipo)>();
            l.Add((p, tipo));
        }

        /// <summary>Un negozio del paese: se qui attorno sono più fitti che altrove, il centro è questo. Il centro della mappa di un paese
        /// spesso è un altro (a Gallipoli, Maglie, Nardò, Galatone sta a 300-500 m dalla piazza). Da chiamare dopo averli segnati tutti.</summary>
        public static void CercaCentro(string paese, Vector2 negozio)
        {
            float qui = Fitto(negozio);
            if (!s_fitto.TryGetValue(paese, out float max) || qui > max) s_fitto[paese] = qui;
        }

        static float Fitto(Vector2 p)
        {
            float tot = 0f;
            var c = Cella(p);
            for (int i = -1; i <= 1; i++)
            for (int j = -1; j <= 1; j++)
                if (s_celle.TryGetValue(new Vector2Int(c.x + i, c.y + j), out var l))
                    foreach (var (q, _) in l) tot += Mathf.Max(0f, 1f - (q - p).magnitude / N.raggioCentro);
            return tot;
        }

        static float Lato => Mathf.Max(N.raggio, N.raggioCentro);
        static Vector2Int Cella(Vector2 p) => new Vector2Int(Mathf.FloorToInt(p.x / Lato), Mathf.FloorToInt(p.y / Lato));

        /// <summary>Dalla prima parola del nome ("Bar Stazione", "Pizzeria"): "Barbiere" non è un bar.</summary>
        public static Tipo DiChe(string nome)
        {
            if (string.IsNullOrEmpty(nome)) return Tipo.Negozi;
            int fine = nome.IndexOf(' ');
            string prima = (fine < 0 ? nome : nome.Substring(0, fine)).ToLowerInvariant();
            return Array.IndexOf(N.parole.bar, prima) >= 0 ? Tipo.Bar : Array.IndexOf(N.parole.tavole, prima) >= 0 ? Tipo.Tavole : Tipo.Negozi;
        }

        /// <param name="genere">il tipo di via di OpenStreetMap ("residential", "pedestrian"...)</param>
        /// <param name="paese">il paese, per sapere quanto si è in centro; null = non importa (le auto)</param>
        public static Posto Attorno(Vector2 p, string genere, bool piazza, bool ztl, string paese)
        {
            float fitto = 0f, negozi = 0f, bar = 0f, tavole = 0f;
            var c = Cella(p);
            for (int i = -1; i <= 1; i++)
            for (int j = -1; j <= 1; j++)
            {
                if (!s_celle.TryGetValue(new Vector2Int(c.x + i, c.y + j), out var l)) continue;
                foreach (var (q, tipo) in l)
                {
                    float d = (q - p).magnitude, v = 1f - d / N.raggio;
                    fitto += Mathf.Max(0f, 1f - d / N.raggioCentro);
                    if (v <= 0f) continue;
                    if (tipo == Tipo.Negozi) negozi += v; else if (tipo == Tipo.Bar) bar += v; else tavole += v;
                }
            }
            // il secondo negozio porta meno gente del primo, il decimo quasi niente
            var r = new Posto { negozi = 1f - Mathf.Exp(-negozi), bar = 1f - Mathf.Exp(-bar * 1.5f), tavole = 1f - Mathf.Exp(-tavole) };
            r.casa = genere == "service" || genere == "path" || genere == "steps" ? 0.4f : genere == "footway" ? 0.7f : 1f;
            // si passeggia nelle piazze e nelle vie senza auto, verso il centro, e di più dove ci sono vetrine e tavolini
            float viva = Mathf.Max(r.negozi, Mathf.Max(r.bar, r.tavole));
            float apiedi = piazza || genere == "pedestrian" || genere == "living_street" ? 1f : ztl || genere == "footway" ? 0.6f : 0.35f;
            float centro = paese != null && s_fitto.TryGetValue(paese, out float max) ? Mathf.Pow(Mathf.Clamp01(fitto / Mathf.Max(max, CentroVero)), 0.6f) : 0f;
            r.passeggio = apiedi * (0.25f + 0.75f * centro) * (0.3f + 0.7f * viva);
            return r;
        }

        /// <summary>Il valore di una curva di 24 numeri all'ora data (0-24).</summary>
        public static float A(float[] curva, float ora)
        {
            ora = Mathf.Repeat(ora, 24f);
            int h = Mathf.FloorToInt(ora) % 24;
            return Mathf.Lerp(curva[h], curva[(h + 1) % 24], ora - Mathf.Floor(ora));
        }

        /// <summary>Le curve a quest'ora, già coi loro pesi: si leggono una volta e valgono per tutti i punti.</summary>
        public static Posto Ora(float ora) => new Posto
        {
            casa = A(N.curve.casa, ora) * N.peso.casa, negozi = A(N.curve.negozi, ora) * N.peso.negozi, bar = A(N.curve.bar, ora) * N.peso.bar,
            tavole = A(N.curve.tavole, ora) * N.peso.tavole, passeggio = A(N.curve.passeggio, ora) * N.peso.passeggio
        };

        /// <summary>Quanta gente sta in un posto: 0 nessuno, oltre <see cref="Numeri.pieno"/> è pieno.</summary>
        public static float Gente(in Posto p, in Posto ora) =>
            p.casa * ora.casa + p.negozi * ora.negozi + p.bar * ora.bar + p.tavole * ora.tavole + p.passeggio * ora.passeggio;

        /// <summary>Quanto spesso la gente sceglie un posto: la differenza fra pieno e vuoto si sente ma non è netta.</summary>
        public static float Morbida(float gente) => Mathf.Pow(Mathf.Max(0f, gente), N.contrasto);

        /// <summary>Quanto traffico porta una via, da 0 a 1,5: conta che strada è, e un po' se c'è da andarci (negozi aperti, locali).</summary>
        public static float Auto(in Posto p, in Posto ora, int priorita, bool ztl)
        {
            float via = N.strade[Mathf.Clamp(priorita, 0, N.strade.Length - 1)] * (ztl ? N.ztl : 1f);
            return via * (1f + 0.5f * Mathf.Clamp01(p.negozi * ora.negozi + p.bar * ora.bar + p.tavole * ora.tavole));
        }

        /// <summary>Di 'massimo' persone, quante ce ne sono dove l'affluenza media è questa.</summary>
        public static int Quanti(int massimo, float media) =>
            Mathf.RoundToInt(massimo * Mathf.Pow(Mathf.Clamp01(media / N.pieno), N.esponente));
    }
}
