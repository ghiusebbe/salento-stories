using System.Collections.Generic;
using Salento.Core;
using Salento.Geo;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Le stanze in cui si entra a piedi dalla strada, senza schermo nero: la stanza sta dietro la facciata, nella casa vera, e nel muro
    /// c'è il varco (Varchi). Quale stanza: il campo "stanza" del luogo in world.json, oppure chi è una casa da comprare (case.json), un
    /// negozio da rapinare (rapine.json) o un'officina ("garage"). Misure uguali a quelle dei modelli (Tools/modelli/ingressi.py).
    /// </summary>
    public static class StanzeVere
    {
        public class Forma
        {
            public string nome;
            /// <summary>Metà della stanza di lato e in profondità, soffitto, e quanto il modello si stringe di lato per starci.</summary>
            public float mezzaX, mezzaZ, alta, stringi = 1f;
            /// <summary>Il centro della stanza di lato rispetto al luogo; metri fra la facciata e la parete d'ingresso vista da dentro; pavimento sopra il terreno.</summary>
            public float x, filo = 0.3f, soglia = 0.04f;
            /// <summary>I buchi nella facciata: da x a x, da y a y, nelle coordinate del luogo (y dal pavimento).</summary>
            public Vector4[] varchi;
            /// <summary>La porta: cardini a sinistra e a destra, altezza; un'anta sola sta a sinistra.</summary>
            public float porta0, porta1, portaAlta;
            public int ante;
            public string ingresso, anta;
            /// <summary>Di quanto girano le ante: verso dentro, e verso la strada (chi esce spinge anche lui).</summary>
            public float gradi = 95f, fuori = 84f;
            /// <summary>Dove si appoggia la mano: al massimo a tanti metri dal cardine (più in là c'è la maniglia), e mezzo spessore dell'anta lì.</summary>
            public float mano, spessa = 0.004f;
            /// <summary>Dove sta la porta rispetto al luogo (x e z): chi ne ha più d'una, o ha il punto sul marciapiede. E verso dove ci si entra (gradi, 90 = verso x).</summary>
            public float postoX, postoZ, giro;
            /// <summary>Il pavimento sta a "soglia" dal punto del luogo, non dal terreno sotto la stanza: un palazzo "rigido" ha già i suoi gradini.</summary>
            public bool rigida;
            /// <summary>La casa è più piccola della stanza: dove sporge, da fuori si vede un muro.</summary>
            public bool guscio;

            public float FineZ => filo + mezzaZ * 2f;
            public float Larga => mezzaX * stringi;
        }

        static readonly Forma[] s_forme =
        {
            new Forma { nome = "sala_slot", mezzaX = 4.5f, mezzaZ = 6f, alta = 3.4f, varchi = new[] { new Vector4(-1f, 1f, 0f, 2.45f) },
                        porta0 = -0.98f, porta1 = 0.98f, portaAlta = 2.42f, ante = 2, ingresso = "ingresso_sala", anta = "anta_sala", guscio = true, mano = 0.70f, spessa = 0.011f },
            new Forma { nome = "tabacchi", mezzaX = 2.8f, mezzaZ = 3.3f, alta = 3.95f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_tabacchi", anta = "anta_tabacchi", mano = 0.74f },
            new Forma { nome = "ferramenta", mezzaX = 2.8f, mezzaZ = 3.3f, alta = 3.95f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_ferramenta", anta = "anta_ferramenta", mano = 0.74f },
            new Forma { nome = "barbiere", mezzaX = 2.8f, mezzaZ = 3.3f, alta = 3.95f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_barbiere", anta = "anta_barbiere", mano = 0.74f },
            new Forma { nome = "putea", mezzaX = 2.8f, mezzaZ = 3.3f, alta = 3.95f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_putea", anta = "anta_putea", mano = 0.74f },
            new Forma { nome = "radio", mezzaX = 2.8f, mezzaZ = 3.3f, alta = 3.95f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_radio", anta = "anta_radio", mano = 0.74f },
            new Forma { nome = "boutique", mezzaX = 2.8f, mezzaZ = 3.3f, alta = 3.95f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_boutique", anta = "anta_boutique", mano = 0.74f },
            // la catena: quattro negozi da grandi e tre da bambini, stessa stanza con altri colori. A Galatone la casa è più corta: di là si vede il muro
            new Forma { nome = "uvs", mezzaX = 3.6f, mezzaZ = 3.3f, alta = 3.25f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_uvs", anta = "anta_uvs", mano = 0.74f },
            new Forma { nome = "uvs_kids", mezzaX = 3.6f, mezzaZ = 3.3f, alta = 3.25f, varchi = new[] { new Vector4(-0.5f, 0.5f, 0f, 2.3f), new Vector4(-2.4f, -0.56f, 0.6f, 2.3f), new Vector4(0.56f, 2.4f, 0.6f, 2.3f) },
                        porta0 = -0.49f, porta1 = 0.49f, portaAlta = 2.28f, ante = 1, ingresso = "ingresso_uvs_kids", anta = "anta_uvs_kids", guscio = true, mano = 0.74f },
            // il portone di caserme.py: il punto del luogo è 1,2 m davanti alla facciata, l'ingresso a 30 cm da terra e il vano alto 2,45
            new Forma { nome = "caserma", mezzaX = 3.6f, mezzaZ = 3.3f, alta = 3.05f, postoZ = 1.2f, rigida = true, soglia = 0.35f, varchi = new[] { new Vector4(-1f, 1f, 0f, 2.39f) },
                        porta0 = -0.98f, porta1 = 0.98f, portaAlta = 2.38f, ante = 2, ingresso = "ingresso_caserma", anta = "anta_caserma", mano = 0.72f, spessa = 0.022f },
            new Forma { nome = "casa", mezzaX = 2.7f, mezzaZ = 5f, alta = 3.95f, stringi = 0.92f, x = -1.936f, filo = 0.35f, soglia = 0.12f, varchi = new[] { new Vector4(-3.35f, -2.05f, 0f, 2.23f) },
                        porta0 = -2.99f, porta1 = -1.985f, portaAlta = 2.2f, ante = 2, ingresso = "ingresso_casa", anta = "anta_casa", mano = 0.36f, spessa = 0.028f, fuori = 70f },
            new Forma { nome = "officina", mezzaX = 5.5f, mezzaZ = 6.5f, alta = 4.4f, varchi = new[] { new Vector4(-1.8f, 1.8f, 0f, 2.45f) } },
        };

        /// <summary>I luoghi con la stanza già nel loro modello ("interno" in world.json): qui c'è solo la porta. Misure dagli script in Modelli/
        /// (bar e pasticceria: PT, PAV, FI; casa di nonna Tetta: DX, DW, PAV), con z = -d - 0,5; soglia = pavimento del modello.</summary>
        static readonly Forma[] s_modelli =
        {
            new Forma { nome = "galatina_bar", soglia = 0.12f, filo = -0.14f, porta0 = -0.895f, porta1 = 0.895f, portaAlta = 2.115f, ante = 2, anta = "anta_vetrina", gradi = 84f, mano = 0.72f },
            new Forma { nome = "galatina_pasticceria", soglia = 0.12f, filo = -0.14f, porta0 = -0.895f, porta1 = 0.895f, portaAlta = 2.115f, ante = 2, anta = "anta_vetrina", gradi = 84f, mano = 0.72f },
            new Forma { nome = "galatina_casa_nonna", soglia = 0.18f, filo = -0.16f, porta0 = -3.51f, porta1 = -2.09f, portaAlta = 2.015f, ante = 2, anta = "anta_portone", gradi = 86f, mano = 0.54f, spessa = 0.056f },
            // la masseria (z = -d): i tre archi del salone, la porta grande della cantina nell'ala destra, quella dello studio in cima alla scala
            new Forma { nome = "masseria_li_ragni", postoX = -5.2f, postoZ = 11.5f, soglia = 0.06f, filo = 0.26f, porta0 = -1.22f, porta1 = 1.22f, portaAlta = 2.26f, ante = 2, anta = "anta_masseria", gradi = 86f, fuori = 86f, mano = 1.05f, spessa = 0.03f },
            new Forma { nome = "masseria_li_ragni", postoX = 0f, postoZ = 11.5f, soglia = 0.06f, filo = 0.26f, porta0 = -1.22f, porta1 = 1.22f, portaAlta = 2.26f, ante = 2, anta = "anta_masseria", gradi = 86f, fuori = 86f, mano = 1.05f, spessa = 0.03f },
            new Forma { nome = "masseria_li_ragni", postoX = 5.2f, postoZ = 11.5f, soglia = 0.06f, filo = 0.26f, porta0 = -1.22f, porta1 = 1.22f, portaAlta = 2.26f, ante = 2, anta = "anta_masseria", gradi = 86f, fuori = 86f, mano = 1.05f, spessa = 0.03f },
            new Forma { nome = "masseria_li_ragni", postoX = 7.2f, postoZ = 5.4f, giro = 90f, soglia = 0.06f, filo = 0.24f, porta0 = -1.5f, porta1 = 1.5f, portaAlta = 2.27f, ante = 2, anta = "anta_cantina", gradi = 86f, fuori = 86f, mano = 1.33f, spessa = 0.03f },
            new Forma { nome = "masseria_li_ragni", postoX = -8.8f, postoZ = 11.5f, soglia = 4.3f, filo = 0.29f, porta0 = -0.62f, porta1 = 0.62f, portaAlta = 2.24f, ante = 2, anta = "anta_studio", gradi = 84f, fuori = 84f, mano = 0.45f },
            // z = -d anche qui; la cappella ha z = 1 - d
            new Forma { nome = "lecce_studio_avvocato", postoZ = -0.4f, soglia = 0.15f, filo = 0.62f, porta0 = -1.13f, porta1 = 1.13f, portaAlta = 2.38f, ante = 2, anta = "anta_avvocato", gradi = 84f, fuori = 84f, mano = 0.95f, spessa = 0.035f },
            new Forma { nome = "lecce_cartapesta", postoX = -4.5f, postoZ = -0.4f, soglia = 0.12f, filo = 0.61f, porta0 = -1.13f, porta1 = 1.13f, portaAlta = 1.99f, ante = 2, anta = "anta_cartapesta", gradi = 82f, fuori = 82f, mano = 0.95f, spessa = 0.022f },
            new Forma { nome = "lecce_cartapesta", postoX = 2.75f, postoZ = -0.4f, soglia = 0.12f, filo = 0.61f, porta0 = -0.53f, porta1 = 0.53f, portaAlta = 2.26f, ante = 1, anta = "anta_bottega", gradi = 86f, fuori = 84f, mano = 0.84f, spessa = 0.022f },
            new Forma { nome = "cutrofiano_fornace", postoX = -19.9f, soglia = 0.055f, filo = 0.29f, porta0 = -0.89f, porta1 = 0.89f, portaAlta = 2.07f, ante = 2, anta = "anta_fornace", gradi = 86f, fuori = 84f, mano = 0.72f, spessa = 0.022f },
            new Forma { nome = "galatina_cappella", postoZ = 1f, soglia = 0.1f, filo = 0.38f, porta0 = -0.67f, porta1 = 0.67f, portaAlta = 2.58f, ante = 2, anta = "anta_cappella", gradi = 86f, fuori = 80f, mano = 0.52f, spessa = 0.022f },
        };

        /// <summary>Le porte di un luogo che ha la stanza nel modello; nessuna se non ne ha che si aprono.</summary>
        public static Forma[] NelModello(string poi) => System.Array.FindAll(s_modelli, f => f.nome == poi);

        static string Nome(PoiData poi) =>
            !string.IsNullOrEmpty(poi.stanza) ? poi.stanza : poi.garage ? "officina"
            : Missions.Case.Tutte.Exists(c => c.poi == poi.id) ? "casa"
            : Missions.Rapine.R.negozi.Find(n => n.poi == poi.id)?.stanza;

        static readonly Dictionary<string, Forma> s_di = new Dictionary<string, Forma>();

        /// <summary>La stanza dietro la porta di quel luogo; null se non ce n'è una vera.</summary>
        public static Forma Di(string poi) => s_di.TryGetValue(poi, out var f) ? f : null;

        /// <summary>Prima di costruire i paesi: quali luoghi hanno una stanza, e dove vanno aperti i muri.</summary>
        public static void Prepara(SalentoWorld world)
        {
            s_di.Clear();
            Varchi.Azzera();
            if (!Application.isPlaying || Gym.Attiva) return;
            var lib = OsmTownBuilder.Lib(world.Materials);
            foreach (var poi in world.Data.pois)
            {
                string nome = Nome(poi);
                var f = nome == null ? null : System.Array.Find(s_forme, x => x.nome == nome);
                if (f == null || !world.TryGetPoi(poi.id, out var p, out var r)) continue;
                if (poi.landmark == "negozio" && world.NegozioSuMonumento(p)) continue;
                if (f.ingresso != null && !(lib.Has(f.ingresso) && lib.Has(f.anta))) continue;
                s_di[poi.id] = f;
                float suolo = Pavimento(f, p, r);
                p = Posto(f, p, r);
                void Buco(float x0, float x1, float y0, float y1, float z0, float z1) =>
                    Varchi.Aggiungi(new Vector3(p.x, suolo, p.z) + r * new Vector3((x0 + x1) / 2f, (y0 + y1) / 2f, (z0 + z1) / 2f), new Vector3(x1 - x0, y1 - y0, z1 - z0) / 2f, r);
                foreach (var v in f.varchi) Buco(v.x, v.y, v.z + 0.01f, v.w, -0.19f, f.filo + 0.05f);
                Buco(f.x - f.Larga - 0.02f, f.x + f.Larga + 0.02f, 0.01f, f.alta, f.filo - 0.02f, f.FineZ + 0.02f);
            }
        }

        /// <summary>Dove sta la porta di quel luogo, in piano.</summary>
        public static Vector3 Posto(Forma f, Vector3 p, Quaternion r) => p + r * new Vector3(f.postoX, 0f, f.postoZ);

        /// <summary>La quota del pavimento: sopra il punto più alto del terreno che la stanza copre, così non spunta da nessuna parte.</summary>
        public static float Pavimento(Forma f, Vector3 p, Quaternion r)
        {
            if (f.rigida) return Rilievo.Quota(p.x, p.z) + f.soglia;
            p = Posto(f, p, r);
            float q = float.MinValue;
            for (int i = 0; i <= 6; i++)
                for (int k = 0; k <= 8; k++)
                {
                    Vector3 v = p + r * new Vector3(f.x + f.Larga * (i / 3f - 1f), 0f, f.FineZ * k / 8f);
                    q = Mathf.Max(q, Rilievo.Quota(v.x, v.z));
                }
            return q + f.soglia;
        }
    }

    /// <summary>
    /// Una porta vera su una facciata: il vano, le ante che chi gioca spinge con le mani passando (Core/SpingePorta.cs) e che si richiudono da sole, e il richiamo a chi tiene la
    /// stanza dietro (SalaSlotInterno, Tabacchi, Casa). Sta nel luogo, a quota pavimento: x di lato, z verso dentro.
    /// </summary>
    public class PortaVera : MonoBehaviour
    {
        const float Stanza = 110f;              // metri: da qui la stanza è al suo posto; prima, dietro la porta c'è buio
        const float DuraApre = 0.45f, DuraChiude = 0.8f;

        public StanzeVere.Forma Forma { get; private set; }
        public string Poi { get; private set; }
        /// <summary>Chiusa a chiave (l'orario, chi non ti vuole vedere): lo decide la stanza. Chi è già dentro esce sempre.</summary>
        public bool Chiuso;
        /// <summary>Da 0 (chiusa) a 1 (spalancata).</summary>
        public float Aperta { get; private set; }
        /// <summary>Metri da chi gioca.</summary>
        public float Lontano { get; private set; } = float.MaxValue;

        readonly Transform[] m_ante = new Transform[2];
        readonly BoxCollider[] m_ferme = new BoxCollider[2];
        GameObject m_buio;
        float m_prossimo;

        public static void Crea(SalentoWorld world, PoiData poi, StanzeVere.Forma f, Vector3 p, Quaternion r, SalentoMaterials mats)
        {
            var go = new GameObject("Ingresso " + poi.name);
            go.transform.SetParent(world.BuildParent, false);
            Vector3 posto = StanzeVere.Posto(f, p, r);
            go.transform.SetPositionAndRotation(new Vector3(posto.x, StanzeVere.Pavimento(f, p, r), posto.z), r);
            go.AddComponent<PortaVera>().Costruisci(poi, f, mats);
            Interno.Crea(go.transform, poi.interno);        // gente e lampade, se le dice il luogo: z dalla facciata, pavimento a zero
        }

        /// <summary>Le porte di un luogo col modello suo, accanto al modello e girata come lui.</summary>
        public static void Crea(Transform modello, PoiData poi, SalentoMaterials mats)
        {
            if (!Application.isPlaying) return;
            foreach (var f in StanzeVere.NelModello(poi.id))
            {
                if (!OsmTownBuilder.Lib(mats).Has(f.anta)) continue;
                var go = new GameObject("Ingresso " + poi.name);
                go.transform.SetParent(modello.parent, false);
                go.transform.SetPositionAndRotation(modello.position + modello.rotation * new Vector3(f.postoX, f.soglia, f.postoZ), modello.rotation * Quaternion.Euler(0f, f.giro, 0f));
                go.AddComponent<PortaVera>().Costruisci(poi, f, mats);
            }
        }

        static readonly List<PortaVera> s_tutte = new List<PortaVera>();
        void OnEnable() => s_tutte.Add(this);
        void OnDisable() => s_tutte.Remove(this);

        /// <summary>Mette subito la stanza dietro la porta di quel luogo, senza aspettare che chi gioca ci passi: serve a chi ci compare dentro.
        /// Falso se la porta non c'è o la stanza non si può fare.</summary>
        public static bool Prepara(string poi)
        {
            var porta = s_tutte.Find(x => x.Poi == poi);
            if (porta == null || !porta.Qui()) return false;
            if (porta.m_buio != null) porta.m_buio.SetActive(false);
            return true;
        }

        void Costruisci(PoiData poi, StanzeVere.Forma f, SalentoMaterials mats)
        {
            Forma = f;
            Poi = poi.id;
            var lib = OsmTownBuilder.Lib(mats);
            if (f.ingresso != null) lib.CreaOggetto(f.ingresso, transform);
            for (int i = 0; i < f.ante; i++)
            {
                var a = new GameObject("Anta").transform;
                a.SetParent(transform, false);
                a.localPosition = new Vector3(i == 0 ? f.porta0 : f.porta1, 0f, f.filo - 0.04f);
                lib.CreaOggetto(f.anta, a);
                float larga = (f.porta1 - f.porta0) / f.ante;
                var c = a.gameObject.AddComponent<BoxCollider>();
                c.center = new Vector3(larga / 2f, f.portaAlta / 2f, 0f);
                c.size = new Vector3(larga, f.portaAlta, 0.08f);
                m_ante[i] = a;
                m_ferme[i] = c;
            }
            Gira();
            m_prossimo = Time.time + Random.value * 0.3f;
            if (f.ingresso == null) return;             // la stanza è già nel modello: niente da nascondere

            // finché la stanza non c'è, dalla porta e dai vetri si vede buio e non l'altro lato della strada
            m_buio = GameObject.CreatePrimitive(PrimitiveType.Quad);
            SalentoWorld.SafeDestroy(m_buio.GetComponent<Collider>());
            m_buio.name = "Buio";
            m_buio.transform.SetParent(transform, false);
            m_buio.transform.localPosition = new Vector3(f.x, 1.25f, f.filo + 0.06f);
            m_buio.transform.localScale = new Vector3(f.Larga * 2f, 2.5f, 1f);
            var mr = m_buio.GetComponent<MeshRenderer>();
            mr.sharedMaterial = mats.Get("buio_stanza", new Color(0.05f, 0.05f, 0.055f));
            mr.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;

            if (f.guscio) Guscio(mats);
        }

        /// <summary>Muri e tetto della stanza visti da fuori: quasi tutto resta nascosto nella casa.</summary>
        void Guscio(SalentoMaterials mats)
        {
            float x0 = Forma.x - Forma.Larga - 0.15f, x1 = Forma.x + Forma.Larga + 0.15f, z0 = Forma.filo, z1 = Forma.FineZ + 0.15f, y0 = -1f, y1 = Forma.alta + 0.25f;
            var b = new MeshBuilder();
            Vector3 P(float x, float y, float z) => new Vector3(x, y, z);
            b.AddQuad(P(x1, y0, z0), P(x1, y1, z0), P(x1, y1, z1), P(x1, y0, z1));
            b.AddQuad(P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1), P(x0, y0, z1));
            b.AddQuad(P(x0, y0, z1), P(x0, y1, z1), P(x0, y1, z0), P(x0, y0, z0));
            b.AddQuad(P(x0, y1, z0), P(x0, y1, z1), P(x1, y1, z1), P(x1, y1, z0));
            var go = new GameObject("Guscio");
            go.transform.SetParent(transform, false);
            go.AddComponent<MeshFilter>().sharedMesh = m_guscio = b.ToMesh("guscio");
            go.AddComponent<MeshRenderer>().sharedMaterial = mats.Calce;
        }
        Mesh m_guscio;

        void OnDestroy() { if (m_guscio != null) Destroy(m_guscio); }

        /// <summary>Dove sta il centro della stanza, a quota pavimento.</summary>
        public Vector3 Centro => transform.TransformPoint(new Vector3(Forma.x, 0f, Forma.filo + Forma.mezzaZ));
        /// <summary>Sulla strada, a tanti metri dalla porta.</summary>
        public static Vector3 Davanti(StanzeVere.Forma f, Vector3 p, Quaternion r, float metri) => Rilievo.A(StanzeVere.Posto(f, p, r) + r * new Vector3((f.porta0 + f.porta1) / 2f, 0f, -metri));

        /// <summary>Mette la stanza dietro questa porta.</summary>
        public void Posa(Transform stanza)
        {
            stanza.SetPositionAndRotation(Centro, transform.rotation);
            stanza.localScale = new Vector3(Forma.stringi, 1f, 1f);
            Physics.SyncTransforms();
        }

        /// <summary>I muri della stanza verso la strada: due spalle e l'architrave, col vano della porta in mezzo. x e z sono quelle della stanza.</summary>
        public static void Parete(GameObject stanza, float mezzaX, float z, float alta, float porta0, float porta1, float portaAlta)
        {
            void Muro(float x0, float x1, float y0, float y1)
            {
                var c = stanza.AddComponent<BoxCollider>();
                c.center = new Vector3((x0 + x1) / 2f, (y0 + y1) / 2f, z - 0.15f);
                c.size = new Vector3(x1 - x0, y1 - y0, 0.3f);
            }
            Muro(-mezzaX, porta0, 0f, alta);
            Muro(porta1, mezzaX, 0f, alta);
            Muro(porta0, porta1, portaAlta, alta);
        }

        void Update()
        {
            var io = Ped.Instance;
            if (io == null) return;
            Vector3 q = transform.InverseTransformPoint(io.transform.position);
            if (Time.time >= m_prossimo)
            {
                m_prossimo = Time.time + 0.3f;
                Lontano = new Vector2(q.x, q.z).magnitude;
                if (m_buio != null) m_buio.SetActive(Lontano > Stanza || !Qui());
                m_altri = Lontano < 30f ? Altri(io) : 0f;
            }
            if (Lontano > 30f && Aperta <= 0f) return;

            float prima = Aperta, filo = Forma.filo - 0.04f, dt = Time.deltaTime;
            bool nelVano = q.x > Forma.porta0 - 0.15f && q.x < Forma.porta1 + 0.15f && Mathf.Abs(q.y) < 1.5f;
            bool libero = nelVano && !io.IsInCraft && !io.IsDead && !io.ATerra && (q.z > filo || !Chiuso) && (m_buio == null || !m_buio.activeSelf);

            // chi spinge: le viene incontro guardandola. Da che parte gira l'anta lo decide lui, e non cambia finché non si è richiusa
            float senso = m_spinge ? m_senso : q.z < filo ? 1f : -1f;
            float avanti = (q.z - filo) * senso;                                   // metri oltre il filo della porta; prima, sotto zero
            float guarda = transform.InverseTransformDirection(io.transform.forward).z * senso;
            bool viene = transform.InverseTransformDirection(io.Movement).z * senso > 0.2f;      // vuole passare, anche se l'anta lo sta fermando
            bool spingeva = m_spinge;
            m_spinge = libero && guarda > 0.35f && avanti > -Vede && avanti < Mathf.Max(0.35f, Forma.mano * 0.82f - Braccio) && (Aperta <= 0f || m_senso == senso) && (viene || spingeva || Aperta > 0f);
            if (m_spinge)
            {
                if (!spingeva) Mani(io, q);
                m_senso = senso;
                // l'anta è dove la porta la mano: a un braccio da chi cammina
                float gira = 0f;
                for (int i = 0; i < Forma.ante; i++)
                {
                    gira = Mathf.Max(gira, Mathf.Asin(Mathf.Clamp01((avanti + Braccio) / m_r[i])) * Mathf.Rad2Deg);
                    // e non resta addosso alla spalla dalla parte del cardine
                    float spalla = Mathf.Max((i == 0 ? q.x - Forma.porta0 : Forma.porta1 - q.x) - Spalla, 0.1f);
                    if (avanti > -Petto) gira = Mathf.Max(gira, Mathf.Min(Mathf.Atan2(avanti + Petto, spalla) * Mathf.Rad2Deg, Giro));
                }
                if (gira > Lancia || Aperta * Giro > Lancia) gira = Mathf.Max(gira, Aperta * Giro + 230f * dt);       // poi va per conto suo
                if (gira > Aperta * Giro) Aperta = Mathf.MoveTowards(Aperta, Mathf.Clamp01(gira / Giro), 800f / Giro * dt);
                if (avanti > -0.7f && Aperta * Giro < Lancia) io.Frena(2.8f);
            }
            else if (m_altri != 0f)
            {
                if (Aperta <= 0f) m_senso = m_altri;
                Aperta = Mathf.MoveTowards(Aperta, 1f, dt / DuraApre);
            }
            else if (Aperta > 0f)
            {
                // finché lui è lì resta aperta (e se sta dalla parte dove gira l'anta finisce di aprirsi); poi si richiude piano
                bool qui = nelVano && Mathf.Abs(avanti) < 1.5f;
                if (!qui) Aperta = Mathf.MoveTowards(Aperta, 0f, dt / DuraChiude);
                else if ((q.z - filo) * m_senso > -0.1f) Aperta = Mathf.MoveTowards(Aperta, 1f, dt / DuraApre);
            }
            if (Aperta != prima && (prima == 0f || Aperta == 0f))
                SalentoAudio.PlayAnta(transform.TransformPoint(new Vector3((Forma.porta0 + Forma.porta1) / 2f, 1.1f, Forma.filo)), prima == 0f);
            if (Aperta != prima || m_spinge != spingeva) Gira();
            if (m_spinge) Tocca(io, avanti);
        }

        /// <summary>Metri dal corpo al palmo col braccio che spinge; da dove si alza la mano; gradi a cui lascia l'anta, che finisce il giro da sola.</summary>
        const float Braccio = 0.41f, Vede = 1.1f, Lancia = 55f, AltaMano = 1.39f, Spalla = 0.24f, Petto = 0.30f;
        readonly float[] m_r = new float[2];            // per ogni anta, a quanti metri dal cardine spinge
        readonly int[] m_mano = new int[2];             // e con quale mano: 0 destra, 1 sinistra, -1 nessuna
        float m_senso = 1f;                             // da che parte gira: 1 verso dentro, -1 verso la strada
        bool m_spinge;
        float Giro => m_senso > 0f ? Forma.gradi : Forma.fuori;

        /// <summary>Quale mano su quale anta: con due ante una per mano, con una sola quella più lontana dal cardine, se non tiene niente.</summary>
        void Mani(Ped io, Vector3 q)
        {
            float verso = q.z < Forma.filo - 0.04f ? 1f : -1f;                      // chi esce ha la destra dall'altra parte
            for (int i = 0; i < Forma.ante; i++)
            {
                int mano = (i == 0 ? 1 : -1) * verso > 0f == (Forma.ante == 2) ? 1 : 0;
                bool c_e = mano == 0 ? io.DestraLibera : io.SinistraLibera;
                if (!c_e && Forma.ante == 1) { mano = 1 - mano; c_e = mano == 0 ? io.DestraLibera : io.SinistraLibera; }
                float x = q.x + (mano == 0 ? 0.17f : -0.17f) * verso, r = i == 0 ? x - Forma.porta0 : Forma.porta1 - x;
                // chi passa tutto da una parte di un portone largo ne spinge una sola: l'altra è troppo lontana
                m_mano[i] = c_e && !LanciaGiocatore.InMano && (r < Forma.mano + 0.3f || Forma.ante == 1) ? mano : -1;
                m_r[i] = Mathf.Clamp(r, Mathf.Min(Forma.mano * 0.6f, 0.45f), Forma.mano);
            }
        }

        void Tocca(Ped io, float avanti)
        {
            float g = Aperta * Giro, peso = Mathf.InverseLerp(-Vede, -Braccio - 0.12f, avanti) * (1f - Mathf.InverseLerp(Lancia - 12f, Lancia + 6f, g));
            if (peso <= 0f) return;
            var mani = SpingePorta.Di(io);
            float sen = Mathf.Sin(g * Mathf.Deg2Rad), cos = Mathf.Cos(g * Mathf.Deg2Rad);
            for (int i = 0; i < Forma.ante; i++)
            {
                if (m_mano[i] < 0) continue;
                float lato = i == 0 ? 1f : -1f;
                Vector3 lungo = new Vector3(lato * cos, 0f, m_senso * sen), spinta = new Vector3(-lato * sen, 0f, m_senso * cos);
                Vector3 p = new Vector3(i == 0 ? Forma.porta0 : Forma.porta1, AltaMano, Forma.filo - 0.04f) + lungo * m_r[i] - spinta * Forma.spessa;
                p.z -= m_senso * Mathf.Max(0f, -avanti - Braccio);                 // non ci arriva ancora: la mano è già avanti, pronta
                mani.Tocca(m_mano[i], transform.TransformPoint(p), transform.TransformDirection(spinta), peso);
            }
        }

        /// <summary>Nelle stanze fatte col modello ci vive gente, e ci passano quelli delle missioni: la porta si apre anche a loro, se no li ferma.
        /// Da che parte la spingono (1 verso dentro, -1 verso la strada); 0 se non c'è nessuno.</summary>
        float Altri(Ped io)
        {
            if (m_buio != null) return 0f;
            foreach (var p in Ped.All)
            {
                if (p == null || p == io || p.IsDead || p.IsInCraft) continue;
                // da vicino: chi passa sul marciapiede non deve farla sbattere
                Vector3 q = transform.InverseTransformPoint(p.transform.position);
                if (Mathf.Abs(q.z - Forma.filo) < 1f && q.x > Forma.porta0 - 0.2f && q.x < Forma.porta1 + 0.2f && Mathf.Abs(q.y) < 2f) return q.z < Forma.filo ? 1f : -1f;
            }
            return 0f;
        }
        float m_altri;

        bool Qui() => Forma.nome switch
        {
            "sala_slot" => Missions.SalaSlotInterno.Dietro(this),
            "tabacchi" or "putea" => Missions.Tabacchi.Dietro(this),
            "casa" => Missions.Casa.Dietro(this),
            "ferramenta" or "barbiere" or "radio" or "boutique" or "caserma" or "uvs" or "uvs_kids" => StanzaFerma.Dietro(this),
            _ => true,
        };

        void Gira()
        {
            float g = Aperta * Giro * m_senso;
            for (int i = 0; i < m_ante.Length; i++)
            {
                if (m_ante[i] == null) continue;
                m_ante[i].localRotation = Quaternion.Euler(0f, i == 0 ? -g : 180f + g, 0f);
                // appena si muove non ferma più nessuno: se no spingerebbe chi ci passa
                m_ferme[i].enabled = Aperta < 0.15f && !m_spinge;
            }
        }
    }
}
