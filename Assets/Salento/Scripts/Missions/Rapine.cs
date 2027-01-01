using System;
using System.Collections.Generic;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Le regole delle rapine ai negozi: quali negozi, quanto c'è nella cassa, quanto ci mette a uscire, quando parte la chiamata ai
    /// carabinieri e che cosa si dicono. Solo conti e testi, da Resources/Salento/rapine.json; che cosa succede dentro è in Tabacchi.cs,
    /// il passamontagna in Passamontagna.cs.
    /// </summary>
    public static class Rapine
    {
        [Serializable] public class Scena { public List<DialogueLine> righe = new List<DialogueLine>(); }

        /// <summary>Chi sta alla cassa. Le liste "Senza" valgono quando la nonna non c'entra (si gioca con Gino, o lei crede Uccio morto).</summary>
        [Serializable]
        public class Cassiera
        {
            public string nome;
            public int model;
            public List<DialogueLine> saluta = new List<DialogueLine>(), salutaSenza = new List<DialogueLine>(), mani = new List<DialogueLine>(), tardi = new List<DialogueLine>(),
                svuota = new List<DialogueLine>(), svuotaMuto = new List<DialogueLine>(), vuota = new List<DialogueLine>(), chiuso = new List<DialogueLine>();
            public List<Scena> riconosce = new List<Scena>(), riconosceSenza = new List<Scena>();
        }

        /// <summary>Che cosa si compra al banco: l'invito, il prezzo, quanta vita ridà (0 = è un caffè) e che cosa si legge dopo; sotto è la riga alla porta, diario quella nell'elenco.</summary>
        [Serializable] public class Banco { public string invito = "Prendi un caffè", sotto = "Un caffè al banco. E una cassa", diario = "Un caffè al banco, o la cassa con le cattive", dopo; public int prezzo = 1; public float vita; }

        [Serializable]
        public class Negozio
        {
            public string id, poi, nome, paese;
            /// <summary>La porta, in metri dal luogo: est e nord.</summary>
            public float[] offset;
            public float apre = 7.5f, chiude = 20.5f;
            /// <summary>Che stanza c'è dietro la porta: il modello è stanza + "_interno", la porta una Forma di StanzeVere.</summary>
            public string stanza = "tabacchi";
            public Banco banco = new Banco();
            public Cassiera cassiera = new Cassiera();
            /// <summary>Che cosa dice la nonna al telefono quando lì hanno riconosciuto Uccio: una scena per volta.</summary>
            public List<Scena> chiamate = new List<Scena>();

            public bool Aperto(float ora) => ora >= apre && ora < chiude;
        }

        /// <summary>prezzo in ferramenta; a quanti metri spaventa, quanti spaventati prima che uno chiami, secondi fra uno e l'altro.</summary>
        [Serializable] public class Maschera { public int prezzo = 40, passanti = 4; public float spaventa = 9f, dopo = 3f; }

        /// <summary>Secondi sicuri, probabilità al secondo appena finiti, di quanto cresce ogni secondo, quante volte tanto se non la si tiene sotto tiro.</summary>
        [Serializable] public class Allarme { public float dopo = 6f, parte = 0.01f, cresce = 0.006f, distratto = 2f; public int stelle = 2; }

        /// <summary>Ore di gioco: cassa vuota, non ti vogliono vedere, chiuso perché qualcuno si è fatto male.</summary>
        [Serializable] public class Ore { public float vuota = 24f, offesa = 48f, ferita = 72f; }

        [Serializable] public class Nonna { public string nome = "Nonna Tetta"; public float[] dopo = { 25f, 60f }; }

        [Serializable]
        public class Regole
        {
            public Maschera maschera = new Maschera();
            public int[] cassa = { 260, 480 };
            public int mazzette = 10;
            /// <summary>Secondi dalle mani in alto alla prima mazzetta, e fra una mazzetta e l'altra.</summary>
            public float primo = 2.2f, passo = 1.7f;
            public Allarme allarme = new Allarme();
            public Ore ore = new Ore();
            public Nonna nonna = new Nonna();
            public List<Negozio> negozi = new List<Negozio>();
        }

        static Regole s_regole;
        public static Regole R
        {
            get
            {
                if (s_regole != null) return s_regole;
                var ta = Resources.Load<TextAsset>("Salento/rapine");
                return s_regole = ta != null ? JsonUtility.FromJson<Regole>(ta.text) : new Regole();
            }
        }

        /// <summary>Il negozio di quel luogo; nella Gym il primo della lista, col suo totem.</summary>
        public static Negozio Di(string poi) => Salento.World.Gym.Attiva && R.negozi.Count > 0 ? R.negozi[0] : R.negozi.Find(n => n.poi == poi);

        // ------------------------------------------------------------------ com'è messo un negozio (nel salvataggio)

        [Serializable]
        public class Stato
        {
            public string id;
            /// <summary>Ore di gioco che mancano: la cassa si riempie, ti fanno entrare di nuovo, riapre.</summary>
            public float vuota, offesa, ferita;
            /// <summary>Quante volte l'hanno riconosciuto lì, e quante ha già telefonato la nonna per questo.</summary>
            public int riconosciuto, chiamate;
        }

        public static Stato Di(SalentoSave save, Negozio n)
        {
            foreach (var s in save.negoziRapinati) if (s.id == n.id) return s;
            var nuovo = new Stato { id = n.id };
            save.negoziRapinati.Add(nuovo);
            return nuovo;
        }

        public static void Passano(SalentoSave save, float ore)
        {
            foreach (var s in save.negoziRapinati)
            {
                s.vuota = Mathf.Max(0f, s.vuota - ore);
                s.offesa = Mathf.Max(0f, s.offesa - ore);
                s.ferita = Mathf.Max(0f, s.ferita - ore);
            }
        }

        // ------------------------------------------------------------------ conti

        /// <summary>Quanto c'è nella cassa, e quanto vale la mazzetta numero i (da 0): in tutto fanno la cassa giusta.</summary>
        public static int Cassa(System.Random caso) => caso.Next(R.cassa[0], R.cassa[1] + 1);
        public static int Mazzetta(int cassa, int i) => cassa * (i + 1) / R.mazzette - cassa * i / R.mazzette;

        /// <summary>Probabilità che in questo secondo qualcuno chiami i carabinieri.</summary>
        /// <param name="da">secondi da quando ha alzato le mani</param>
        public static float Rischio(float da, bool sottoTiro)
        {
            var a = R.allarme;
            return da < a.dopo ? 0f : Mathf.Clamp01((a.parte + a.cresce * (da - a.dopo)) * (sottoTiro ? 1f : a.distratto));
        }

        /// <summary>Le battute coi nomi e i soldi al posto giusto.</summary>
        public static List<DialogueLine> Righe(List<DialogueLine> da, string lui, int soldi = 0, bool alTelefono = false)
        {
            string io = Telefono.SonoGino ? "Gino" : "Uccio", quanti = Hud.Migliaia(soldi);
            string Metti(string s) => string.IsNullOrEmpty(s) ? s : s.Replace("{io}", io).Replace("{lui}", lui).Replace("{soldi}", quanti);
            var righe = new List<DialogueLine>();
            foreach (var l in da)
                righe.Add(new DialogueLine { speaker = l.speaker == "{lui}" && alTelefono ? lui + " (al telefono)" : Metti(l.speaker), text = Metti(l.text), it = Metti(l.it), duration = l.duration });
            return righe;
        }

        /// <summary>Una sola riga, a caso.</summary>
        public static List<DialogueLine> Una(List<DialogueLine> da, string lui, System.Random caso) =>
            da.Count == 0 ? new List<DialogueLine>() : Righe(da.GetRange(caso.Next(da.Count), 1), lui);

        /// <summary>La scena numero 'volta' (da 0), poi si ricomincia.</summary>
        public static List<DialogueLine> Volta(List<Scena> scene, int volta) => scene.Count == 0 ? new List<DialogueLine>() : scene[Mathf.Abs(volta) % scene.Count].righe;
    }
}
