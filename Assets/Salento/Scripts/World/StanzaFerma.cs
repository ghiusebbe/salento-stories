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
        // centro e misure, nelle coordinate della stanza (x di lato, z verso il fondo): quelle di Tools/modelli/ferramenta.py
        static readonly (Vector3 centro, Vector3 misure)[] s_ferramenta =
        {
            (new Vector3(0f, 0.51f, 1.46f), new Vector3(5.6f, 1.02f, 0.68f)),          // bancone, da parete a parete
            (new Vector3(-0.7f, 0.8f, 3.13f), new Vector3(4.16f, 1.6f, 0.36f)),        // cassettini della minuteria
            (new Vector3(-2.55f, 0.35f, -1.32f), new Vector3(0.5f, 0.7f, 2.14f)),      // cassoni dei chiodi
            (new Vector3(-2.48f, 0.2f, 0.38f), new Vector3(0.6f, 0.4f, 1.1f)),         // cassetta degli attrezzi, corde
            (new Vector3(2.61f, 1.08f, -0.4f), new Vector3(0.38f, 2.16f, 2.74f)),      // scaffale delle vernici
            (new Vector3(2.4f, 0.9f, -2.65f), new Vector3(0.7f, 1.8f, 0.7f)),          // scala
            (new Vector3(-2.25f, 0.7f, -2.88f), new Vector3(0.52f, 1.4f, 0.52f)),      // bidone degli attrezzi
            (new Vector3(1f, 0.25f, -3f), new Vector3(0.34f, 0.5f, 0.34f)),            // secchi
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
            if (f.nome == "ferramenta") foreach (var (centro, misure) in s_ferramenta) Muro(centro, misure);
            return stanza;
        }
    }
}
