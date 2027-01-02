using System.Collections.Generic;
using Salento.Missions;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Una bottega dietro la porta di strada in cui non c'è niente di particolare da comandare: il modello con la luce già dentro e gli ingombri dei
    /// mobili. Lampade, gente e banco li dice il campo "interno" del luogo in world.json (<see cref="Interno"/>). Un'altra bottega così: il suo modello
    /// in Props/&lt;nome&gt;_interno.json, la sua forma in StanzeVere e i suoi ingombri qui.
    /// </summary>
    public static class StanzaFerma
    {
        // il negozio della catena (Tools/modelli/uvs.py); quelli da bambini hanno la stessa stanza
        static readonly (Vector3 centro, Vector3 misure)[] s_uvs =
        {
            (new Vector3(-1.15f, 0.45f, -0.95f), new Vector3(1.5f, 0.9f, 0.95f)),                       // isola, a due piani
            (new Vector3(1.35f, 0.875f, -1.25f), new Vector3(0.9f, 1.75f, 0.9f)),                       // giostra delle grucce
            (new Vector3(-3.4f, 1.25f, -1.3f), new Vector3(0.41f, 2.5f, 2.3f)),                         // casellario della maglieria
            (new Vector3(-3.34f, 1.25f, 0.55f), new Vector3(0.52f, 2.5f, 1.34f)),                       // cappotti: pedana e asta
            (new Vector3(3.36f, 1.25f, -0.99f), new Vector3(0.48f, 2.5f, 2.72f)),                       // parete delle aste
            (new Vector3(-2.125f, 0.5f, 1.925f), new Vector3(2.38f, 1f, 0.58f)),                        // banco
            (new Vector3(-2.325f, 1.45f, 3.1f), new Vector3(2.25f, 0.6f, 0.4f)),                        // mensole dietro al banco
            (new Vector3(-2.15f, 0.9f, -2.84f), new Vector3(1.1f, 1.8f, 0.5f)),                         // vetrina di sinistra: i due manichini
            (new Vector3(2.75f, 0.55f, -2.88f), new Vector3(1.5f, 1.1f, 0.74f)),                        // angolo dei bambini
            (new Vector3(0.685f, 1.1f, 2.65f), new Vector3(0.05f, 2.2f, 1.3f)),                         // camerini: le tre pareti
            (new Vector3(2.13f, 1.1f, 2.65f), new Vector3(0.05f, 2.2f, 1.3f)),
            (new Vector3(3.575f, 1.1f, 2.65f), new Vector3(0.05f, 2.2f, 1.3f)),
            (new Vector3(2.13f, 2.41f, 2f), new Vector3(2.94f, 0.42f, 0.08f)),                          // cimasa
            (new Vector3(1.01f, 1.1f, 2.07f), new Vector3(0.6f, 2.2f, 0.1f)),                           // tenda tirata da parte
            (new Vector3(2.85f, 1.1f, 2.07f), new Vector3(1.4f, 2.2f, 0.1f)),                           // tenda chiusa
            (new Vector3(1.835f, 0.245f, 2.95f), new Vector3(0.34f, 0.49f, 0.34f)),                     // sgabello del primo camerino
            (new Vector3(2.05f, 0.23f, 0.95f), new Vector3(1.24f, 0.46f, 0.42f)),                       // panca
            (new Vector3(0.34f, 0.45f, 3f), new Vector3(0.45f, 0.9f, 0.45f)),                           // pianta
            (new Vector3(-0.72f, 0.16f, 2f), new Vector3(0.26f, 0.32f, 0.26f)),                         // cestino
            (new Vector3(3.51f, 0.4f, 1.45f), new Vector3(0.18f, 0.8f, 0.66f)),                         // termosifone
        };

        // centro e misure, nelle coordinate della stanza (x di lato, z verso il fondo): quelle di Tools/modelli/<nome>.py
        static readonly Dictionary<string, (Vector3 centro, Vector3 misure)[]> s_mobili = new Dictionary<string, (Vector3, Vector3)[]>
        {
            ["ferramenta"] = new[]
            {
                (new Vector3(0f, 0.51f, 1.46f), new Vector3(5.6f, 1.02f, 0.68f)),          // bancone, da parete a parete
                (new Vector3(-0.7f, 0.8f, 3.13f), new Vector3(4.16f, 1.6f, 0.36f)),        // cassettini della minuteria
                (new Vector3(-2.55f, 0.35f, -1.32f), new Vector3(0.5f, 0.7f, 2.14f)),      // cassoni dei chiodi
                (new Vector3(-2.48f, 0.2f, 0.38f), new Vector3(0.6f, 0.4f, 1.1f)),         // cassetta degli attrezzi, corde
                (new Vector3(2.61f, 1.08f, -0.4f), new Vector3(0.38f, 2.16f, 2.74f)),      // scaffale delle vernici
                (new Vector3(2.4f, 0.9f, -2.65f), new Vector3(0.7f, 1.8f, 0.7f)),          // scala
                (new Vector3(-2.25f, 0.7f, -2.88f), new Vector3(0.52f, 1.4f, 0.52f)),      // bidone degli attrezzi
                (new Vector3(1f, 0.25f, -3f), new Vector3(0.34f, 0.5f, 0.34f)),            // secchi
            },
            ["barbiere"] = new[]
            {
                (new Vector3(-2.63f, 1.1f, 0.05f), new Vector3(0.34f, 2.2f, 3.12f)),       // mensola e specchi
                (new Vector3(-1.25f, 0.55f, -0.85f), new Vector3(0.74f, 1.1f, 0.68f)),     // poltrone, e davanti le pedane
                (new Vector3(-1.25f, 0.55f, 0.95f), new Vector3(0.74f, 1.1f, 0.68f)),
                (new Vector3(-1.82f, 0.15f, -0.85f), new Vector3(0.4f, 0.3f, 0.42f)),
                (new Vector3(-1.82f, 0.15f, 0.95f), new Vector3(0.4f, 0.3f, 0.42f)),
                (new Vector3(2.5f, 0.43f, -0.8f), new Vector3(0.6f, 0.86f, 2.9f)),         // chi aspetta: sedie e tavolino
                (new Vector3(1.5f, 0.49f, 1.975f), new Vector3(1.5f, 0.98f, 0.45f)),       // cassa
                (new Vector3(1.5f, 0.47f, 3.12f), new Vector3(1.8f, 0.94f, 0.36f)),        // credenza
                (new Vector3(-2.05f, 0.5f, 3.03f), new Vector3(0.64f, 1f, 0.6f)),          // lavatesta
                (new Vector3(2.42f, 0.9f, -2.9f), new Vector3(0.36f, 1.8f, 0.36f)),        // appendiabiti
            },
            ["radio"] = new[]
            {
                (new Vector3(-1.1f, 0.4f, 0.43f), new Vector3(3.24f, 0.8f, 0.74f)),                         // banco della regia
                (new Vector3(0.98f, 0.65f, 0.5f), new Vector3(0.72f, 1.3f, 0.6f)),                          // mobile degli apparati
                (new Vector3(-0.65f, 1.32f, 0.85f), new Vector3(4.3f, 2.64f, 0.1f)),                        // vetro fra regia e studio
                (new Vector3(2.61f, 1.32f, 0.85f), new Vector3(0.38f, 2.64f, 0.1f)),                        // e di là dal passaggio
                (new Vector3(1.96f, 2.41f, 0.85f), new Vector3(0.92f, 0.46f, 0.1f)),                        // architrave
                (new Vector3(-0.25f, 0.38f, 1.71f), new Vector3(3.3f, 0.76f, 0.7f)),                        // tavolo dei microfoni
                (new Vector3(-2.62f, 1.05f, -1.79f), new Vector3(0.36f, 2.1f, 1.86f)),                      // scaffale dei dischi
                (new Vector3(2.34f, 0.425f, -1.35f), new Vector3(0.88f, 0.85f, 1.76f)),                     // divano
                (new Vector3(1.48f, 0.21f, -1.4f), new Vector3(0.56f, 0.42f, 1f)),                          // tavolino
                (new Vector3(2.42f, 0.45f, -2.82f), new Vector3(0.6f, 0.9f, 0.6f)),                         // pianta
            },
            ["boutique"] = new[]
            {
                (new Vector3(-2.58f, 1.23f, -1.475f), new Vector3(0.44f, 2.46f, 2.69f)),                    // stand a sinistra
                (new Vector3(2.58f, 1.23f, -1.325f), new Vector3(0.44f, 2.46f, 2.09f)),                     // stand a destra
                (new Vector3(0f, 0.39f, -0.75f), new Vector3(1.3f, 0.78f, 0.72f)),                          // tavolo dell'esposizione
                (new Vector3(-0.875f, 0.5f, 1.825f), new Vector3(2.45f, 1f, 0.55f)),                        // banco
                (new Vector3(-0.725f, 1.5f, 3.14f), new Vector3(3.65f, 0.9f, 0.32f)),                       // mensole
                (new Vector3(-2.16f, 0.39f, 0.52f), new Vector3(1.12f, 0.78f, 0.64f)),                      // scatoloni
                (new Vector3(-2.44f, 0.35f, 1.26f), new Vector3(0.56f, 0.7f, 0.48f)),                       // pianta
                (new Vector3(-1.75f, 0.8f, -2.82f), new Vector3(0.5f, 1.6f, 0.5f)),                         // manichini
                (new Vector3(1.55f, 0.825f, -2.84f), new Vector3(0.5f, 1.65f, 0.5f)),
                (new Vector3(2.625f, 0.99f, 1.15f), new Vector3(0.35f, 1.98f, 0.84f)),                      // specchio grande
                (new Vector3(2.29f, 0.36f, 0.27f), new Vector3(0.68f, 0.72f, 0.66f)),                       // poltrona
                (new Vector3(1.375f, 1.15f, 2.6f), new Vector3(0.05f, 2.3f, 1.4f)),                         // camerino: fianco
                (new Vector3(1.62f, 1.15f, 2f), new Vector3(0.36f, 2.3f, 0.1f)),                            // tenda
                (new Vector3(2.075f, 2.47f, 1.93f), new Vector3(1.45f, 0.34f, 0.08f)),                      // architrave
                (new Vector3(2.45f, 0.235f, 2.55f), new Vector3(0.36f, 0.47f, 0.36f)),                      // sgabello
            },
            ["caserma"] = new[]
            {
                (new Vector3(-3.11f, 1.5f, 0.965f), new Vector3(0.98f, 3f, 0.13f)),                         // cella: sbarre davanti, col cancello aperto
                (new Vector3(-1.54f, 1.5f, 1f), new Vector3(0.48f, 3f, 0.08f)),
                (new Vector3(-2.2f, 2.55f, 1f), new Vector3(0.84f, 0.9f, 0.08f)),                           // sopra il cancello
                (new Vector3(-1.3f, 1.5f, 2.15f), new Vector3(0.08f, 3f, 2.3f)),                            // sbarre di lato
                (new Vector3(-2.49f, 0.275f, 2.865f), new Vector3(2.06f, 0.55f, 0.81f)),                    // branda
                (new Vector3(-0.42f, 0.975f, 3.08f), new Vector3(1.44f, 1.95f, 0.44f)),                     // scaffale dei corpi del reato
                (new Vector3(1.7f, 0.38f, 1.68f), new Vector3(1.9f, 0.76f, 0.76f)),                         // scrivania del Maresciallo
                (new Vector3(1.2f, 0.425f, 0.7f), new Vector3(0.5f, 0.85f, 0.5f)),                          // sedie delle visite
                (new Vector3(2.2f, 0.425f, 0.7f), new Vector3(0.5f, 0.85f, 0.5f)),
                (new Vector3(3.31f, 0.82f, 2.5f), new Vector3(0.58f, 1.64f, 1.44f)),                        // schedari
                (new Vector3(2.575f, 0.5f, -0.65f), new Vector3(2.05f, 1f, 0.6f)),                          // sportello delle denunce
                (new Vector3(3.31f, 0.425f, -2.18f), new Vector3(0.5f, 0.85f, 1.54f)),                      // sedie d'attesa
                (new Vector3(-3.575f, 1.6f, -1.5f), new Vector3(0.05f, 1.4f, 2.3f)),                        // bacheca
                (new Vector3(-3.51f, 0.4f, 0.2f), new Vector3(0.18f, 0.8f, 0.62f)),                         // termosifone
                (new Vector3(-3.41f, 0.68f, -3.02f), new Vector3(0.34f, 1.36f, 0.32f)),                     // distributore dell'acqua
            },
            ["uvs"] = s_uvs,
            ["uvs_kids"] = s_uvs,
        };

        static readonly Dictionary<string, (Transform stanza, PortaVera porta)> s_fatte = new Dictionary<string, (Transform, PortaVera)>();

        /// <summary>La stanza va dietro questa porta. La chiede PortaVera quando chi gioca è in zona; vero quando c'è.</summary>
        public static bool Dietro(PortaVera porta)
        {
            string nome = porta.Forma.nome;
            s_fatte.TryGetValue(nome, out var f);
            if (f.stanza != null && f.porta == porta) return true;
            if (f.stanza == null) f.stanza = Costruisci(porta.Forma);
            if (f.stanza == null) return false;
            f.porta = porta;
            s_fatte[nome] = f;
            porta.Posa(f.stanza);
            return true;
        }

        /// <summary>La stanza con quel nome, se c'è già: le coordinate sono quelle del suo modello. null = chi gioca non è ancora passato di lì.</summary>
        public static Transform Stanza(string nome) => s_fatte.TryGetValue(nome, out var f) ? f.stanza : null;

        /// <summary>Quel punto è dentro la stanza con quel nome?</summary>
        public static bool Dentro(string nome, Vector3 p)
        {
            if (!s_fatte.TryGetValue(nome, out var f) || f.stanza == null || f.porta == null) return false;
            Vector3 q = f.stanza.InverseTransformPoint(p);
            return Mathf.Abs(q.x) < f.porta.Forma.mezzaX && Mathf.Abs(q.z) < f.porta.Forma.mezzaZ && q.y > -0.5f && q.y < f.porta.Forma.alta;
        }

        static Transform Costruisci(StanzeVere.Forma f)
        {
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            string modello = f.nome + "_interno";
            if (!lib.Has(modello)) return null;
            var stanza = new GameObject(f.nome + " (interno)").transform;
            SalaSlotInterno.Accendi(lib.CreaOggetto(modello, stanza).Value.oggetto);

            void Muro(Vector3 centro, Vector3 misure)
            {
                var c = stanza.gameObject.AddComponent<BoxCollider>();
                c.center = centro;
                c.size = misure;
            }
            float x = f.mezzaX, z = f.mezzaZ;
            const float Alto = 3f;                                      // la volta comincia qui: la telecamera resta sotto
            Muro(new Vector3(0f, -0.15f, 0f), new Vector3(x * 2f + 0.6f, 0.3f, z * 2f + 0.6f));
            Muro(new Vector3(0f, Alto + 0.15f, 0f), new Vector3(x * 2f + 0.6f, 0.3f, z * 2f + 0.6f));
            foreach (float s in new[] { -1f, 1f }) Muro(new Vector3(s * (x + 0.15f), Alto / 2f, 0f), new Vector3(0.3f, Alto, z * 2f + 0.6f));
            Muro(new Vector3(0f, Alto / 2f, z + 0.15f), new Vector3(x * 2f, Alto, 0.3f));
            PortaVera.Parete(stanza.gameObject, x, -z, Alto, f.porta0 - 0.01f, f.porta1 + 0.01f, f.portaAlta + 0.02f);
            if (s_mobili.TryGetValue(f.nome, out var mobili)) foreach (var (centro, misure) in mobili) Muro(centro, misure);
            return stanza;
        }
    }
}
