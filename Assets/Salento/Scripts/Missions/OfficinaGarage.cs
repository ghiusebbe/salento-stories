using Salento.Core;
using Salento.Geo;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Officina in cui si entra con l'auto o a piedi: quando ti avvicini la serranda si alza, e lo stanzone ("officina_interno",
    /// Tools/modelli/officina.py) è lì dietro, nella casa vera (World/StanzeVere.cs). Fermi sul ponte al volante si apre il menu delle
    /// modifiche (OfficinaModShop); poi si esce guidando. Lo schermo nero c'è solo quando l'auto resta a Don Mimmo.
    /// La crea LandmarkBuilder per i luoghi "negozio" con "garage": true in world.json.
    /// Nella Gym, dove non c'è una facciata, l'interno sta 45 m sotto il luogo e ci si passa con lo schermo nero.
    /// </summary>
    public class OfficinaGarage : MonoBehaviour
    {
        public const float LargaPorta = 3.6f, AltaPorta = 2.45f;
        const float Sotto = 45f;

        enum Stato { Fuori, Entra, Dentro, Esce, Lascia }
        Stato m_stato;
        float m_aperta, m_t;
        bool m_riarmo;          // appena usciti: per rientrare bisogna prima allontanarsi
        bool m_vera, m_visto, m_invita;     // la stanza è dietro la serranda; il menu si è già aperto da solo per quest'auto; il tasto lo riapre
        float m_fondo;                      // metri dalla facciata al centro della stanza
        bool m_accesa = true;
        BoxCollider m_chiusa;
        Mesh m_scivolo;
        readonly System.Collections.Generic.List<Light> m_luci = new System.Collections.Generic.List<Light>();
        readonly Collider[] m_sotto = new Collider[16];
        Transform m_avvolgi, m_interno;
        Car m_auto;
        string m_titolo, m_id;
        static float s_nero;
        /// <summary>Lo schermo è nero, o quasi: si sta entrando o uscendo.</summary>
        public static bool Buio => s_nero > 0f;
        static Texture2D s_px;

        /// <summary>p è in piano sulla facciata; fuori = direzione della strada.</summary>
        public static void Crea(SalentoWorld world, PoiData poi, Vector3 p, Vector3 fuori, SalentoMaterials mats)
        {
            var go = new GameObject("Garage " + poi.name);
            go.transform.SetParent(world.BuildParent, false);
            go.transform.SetPositionAndRotation(Rilievo.A(p), Quaternion.LookRotation(fuori));
            var g = go.AddComponent<OfficinaGarage>();
            g.m_id = poi.id;
            g.m_titolo = string.IsNullOrEmpty(poi.signTitolo) ? poi.name : "Officina " + poi.signTitolo;
            var lib = OsmTownBuilder.Lib(mats);
            var forma = StanzeVere.Di(poi.id);
            g.m_vera = forma != null;

            if (g.m_vera)
            {
                var r = Quaternion.LookRotation(-fuori);
                g.m_fondo = forma.filo + forma.mezzaZ;
                go.transform.position = new Vector3(p.x, StanzeVere.Pavimento(forma, p, r), p.z);
                g.m_chiusa = go.AddComponent<BoxCollider>();
                g.m_chiusa.center = new Vector3(0f, AltaPorta / 2f, 0.1f);
                g.m_chiusa.size = new Vector3(LargaPorta, AltaPorta, 0.1f);
                g.Scivolo(mats);
                var cornice = lib.CreaOggetto("ingresso_officina", go.transform);      // le spallette del vano nello spessore del muro
                if (cornice != null) cornice.Value.oggetto.localRotation = Quaternion.Euler(0f, 180f, 0f);
            }
            else
            {
            // il vano buio dietro la serranda
            var buio = GameObject.CreatePrimitive(PrimitiveType.Quad);
            SalentoWorld.SafeDestroy(buio.GetComponent<Collider>());
            buio.name = "Vano";
            buio.transform.SetParent(go.transform, false);
            buio.transform.localPosition = new Vector3(0f, AltaPorta / 2f, 0.05f);
            buio.transform.localRotation = Quaternion.Euler(0f, 180f, 0f);
            buio.transform.localScale = new Vector3(LargaPorta, AltaPorta, 1f);
            buio.GetComponent<MeshRenderer>().sharedMaterial = new Material(Shader.Find("Unlit/Color")) { color = new Color(0.03f, 0.03f, 0.035f) };
            }

            // la serranda: appesa in alto, si "avvolge" schiacciandosi verso l'architrave
            g.m_avvolgi = new GameObject("Serranda").transform;
            g.m_avvolgi.SetParent(go.transform, false);
            g.m_avvolgi.localPosition = new Vector3(0f, AltaPorta, 0.1f);
            var tela = lib.CreaOggetto("serranda_1", g.m_avvolgi);
            if (tela != null)
            {
                var b = tela.Value.bounds;
                var t = tela.Value.oggetto;
                t.localScale = new Vector3(LargaPorta / b.size.x, AltaPorta / b.size.y, 1f);
                t.localPosition = new Vector3(-b.center.x * LargaPorta / b.size.x, -AltaPorta - b.min.y * AltaPorta / b.size.y, -b.min.z);
            }
            if (g.m_vera)
            {
                // il modello della serranda ha solo la faccia verso la strada: questa è quella che si vede da dentro
                var retro = GameObject.CreatePrimitive(PrimitiveType.Quad);
                SalentoWorld.SafeDestroy(retro.GetComponent<Collider>());
                retro.name = "Retro";
                retro.transform.SetParent(g.m_avvolgi, false);
                retro.transform.localPosition = new Vector3(0f, -AltaPorta / 2f, -0.01f);
                retro.transform.localScale = new Vector3(LargaPorta, AltaPorta, 1f);
                retro.GetComponent<MeshRenderer>().sharedMaterial = mats.Zinco;
            }

            // l'interno: stanza con pavimento e muri solidi e due luci
            g.m_interno = new GameObject("Interno").transform;
            g.m_interno.SetParent(go.transform, false);
            g.m_interno.localPosition = g.m_vera ? new Vector3(0f, 0f, -g.m_fondo) : new Vector3(0f, -Sotto, 0f);
            if (g.m_vera) g.m_interno.localRotation = Quaternion.Euler(0f, 180f, 0f);
            var stanza = lib.CreaOggetto("officina_interno", g.m_interno);
            if (stanza != null) SalaSlotInterno.Accendi(stanza.Value.oggetto);      // neon e lampade; il resto ha già la luce dipinta
            Muro(g.m_interno, new Vector3(0f, -0.15f, 0f), new Vector3(11.6f, 0.3f, 13.6f));
            Muro(g.m_interno, new Vector3(0f, 4.55f, 0f), new Vector3(11.6f, 0.3f, 13.6f));
            Muro(g.m_interno, new Vector3(-5.65f, 2.2f, 0f), new Vector3(0.3f, 4.4f, 13.6f));
            Muro(g.m_interno, new Vector3(5.65f, 2.2f, 0f), new Vector3(0.3f, 4.4f, 13.6f));
            if (g.m_vera)
            {
                PortaVera.Parete(g.m_interno.gameObject, 5.5f, -6.5f, 4.4f, -LargaPorta / 2f, LargaPorta / 2f, AltaPorta);
                foreach (var m in s_mobili) Muro(g.m_interno, new Vector3((m[0] + m[1]) / 2f, m[4] / 2f, (m[2] + m[3]) / 2f), new Vector3(m[1] - m[0], m[4], m[3] - m[2]));
            }
            else
            {
                Muro(g.m_interno, new Vector3(0f, 2.2f, -6.65f), new Vector3(11.6f, 4.4f, 0.3f));
                var chiusa = lib.CreaOggetto("officina_interno_porta", g.m_interno);
                if (chiusa != null) SalaSlotInterno.Accendi(chiusa.Value.oggetto);
            }
            Muro(g.m_interno, new Vector3(0f, 2.2f, 6.65f), new Vector3(11.6f, 4.4f, 0.3f));
            Insegna(g.m_interno, poi, mats);
            foreach (float z in new[] { -3.2f, 3.2f })
            {
                var l = new GameObject("Luce").AddComponent<Light>();
                l.transform.SetParent(g.m_interno, false);
                l.transform.localPosition = new Vector3(0f, 3.7f, z);
                l.type = LightType.Point;
                l.range = 13f;
                l.intensity = 1.5f;
                l.color = new Color(1f, 0.97f, 0.9f);
                l.shadows = LightShadows.None;
                g.m_luci.Add(l);
            }
            SalentoAtmosphere.Interni.Add((g.m_interno, new Bounds(new Vector3(0f, 2.2f, 0f), new Vector3(11.4f, 4.6f, 13.4f))));
        }

        /// <summary>L'insegna dell'officina anche dentro, in alto sulla parete di fondo (si vede entrando con l'auto):
        /// la stessa di fuori, con testi, colori e icona del luogo (signNome, signTitolo, signMotto in world.json).
        /// L'interno è uno per tutte le officine, l'insegna no.</summary>
        static void Insegna(Transform interno, PoiData poi, SalentoMaterials mats)
        {
            if (string.IsNullOrEmpty(poi.signTitolo)) return;
            Color bg = !string.IsNullOrEmpty(poi.color) && ColorUtility.TryParseHtmlString(poi.color, out var c1) ? c1 : new Color(0.15f, 0.25f, 0.4f);
            Color fg = !string.IsNullOrEmpty(poi.signTesto) && ColorUtility.TryParseHtmlString(poi.signTesto, out var c2) ? c2 : Color.white;
            var centro = new Vector3(-2.2f, 3.2f, 6.46f);   // sopra il banco vecchio, accanto allo scaffale
            Pannello(interno, "Insegna bordo", centro, new Vector3(3.34f, 1.14f, 0.06f), mats.Get("insegna_bordo_" + poi.signTesto, fg));
            Pannello(interno, "Insegna fondo", centro + new Vector3(0f, 0f, -0.05f), new Vector3(3.2f, 1.0f, 0.08f), mats.Get("insegna_fondo_" + poi.color, bg));

            var root = new GameObject("Insegna " + poi.name).transform;
            root.SetParent(interno, false);
            root.localPosition = centro + new Vector3(0f, 0f, -0.1f);
            string titolo = poi.signTitolo;
            float fit = Mathf.Min(1f, 12f / Mathf.Max(1, titolo.Length));
            LandmarkBuilder.Text(root, poi.signNome, new Vector3(0.38f, 0.31f, 0f), 0.024f, fg);
            LandmarkBuilder.Text(root, titolo, new Vector3(0.38f, 0f, 0f), 0.05f * fit, fg);
            float fitMotto = Mathf.Min(1f, 30f / Mathf.Max(1, (poi.signMotto ?? "").Length));
            LandmarkBuilder.Text(root, poi.signMotto, new Vector3(0.38f, -0.32f, 0f), 0.018f * fitMotto, fg);
            LandmarkBuilder.Icon(root, poi.icon, new Vector3(-1.18f, -0.03f, 0f), 0.72f, fg);
        }

        static void Pannello(Transform dove, string nome, Vector3 centro, Vector3 misure, Material mat)
        {
            var b = GameObject.CreatePrimitive(PrimitiveType.Cube);
            SalentoWorld.SafeDestroy(b.GetComponent<Collider>());
            b.name = nome;
            b.transform.SetParent(dove, false);
            b.transform.localPosition = centro;
            b.transform.localScale = misure;
            var r = b.GetComponent<MeshRenderer>();
            r.sharedMaterial = mat;
            r.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
        }

        // l'arredo che ferma chi cammina e l'auto: da x a x, da z a z, altezza (nella stanza, come Tools/modelli/officina.py)
        static readonly float[][] s_mobili =
        {
            new[] { -5.5f, -4.7f, -0.05f, 3.7f, 0.92f }, new[] { -5.5f, -4.9f, -3.05f, -1.1f, 0.95f },      // banchi a sinistra
            new[] { -5.5f, -4.75f, -5.7f, -4.25f, 0.8f },                                                   // scrivania
            new[] { -5.2f, -4.4f, 4.2f, 5f, 1.6f }, new[] { -3.3f, -1.45f, 5.55f, 6.5f, 2f },               // gru dei motori, scaffale
            new[] { -0.5f, 1.95f, 5.8f, 6.5f, 1f }, new[] { 2.45f, 3.05f, 5.05f, 6.5f, 1.7f },              // banco vecchio, trapano
            new[] { 3.35f, 5.5f, 5.6f, 6.5f, 0.9f }, new[] { 4.65f, 5.5f, 5f, 5.6f, 0.9f },                 // fusti
            new[] { 4.6f, 5.5f, 0.4f, 2.95f, 1.8f }, new[] { 3.95f, 5.3f, -1.1f, -0.2f, 0.4f },             // gomme
            new[] { 4.5f, 5.3f, -3.7f, -2.8f, 0.9f }, new[] { 2.4f, 3.55f, -5.1f, -4.1f, 0.9f },            // compressore, carrello
            new[] { 3.9f, 5.2f, -6.3f, -5.5f, 2f }, new[] { -3.4f, -2.75f, -0.95f, -0.05f, 0.8f },          // scala, carrellino
            new[] { -1.95f, -1.48f, 0f, 0.55f, 2.4f }, new[] { 1.48f, 1.95f, 0f, 0.55f, 2.4f },             // le colonne del ponte
        };
        static readonly Vector3 Parla = new Vector3(-3.9f, 0.05f, -4f);      // davanti alla scrivania

        /// <summary>Dove si parla col meccanico, a piedi: dentro, accanto alla porta.</summary>
        public static Vector3 Scrivania(StanzeVere.Forma f, Vector3 p, Quaternion r) =>
            new Vector3(p.x, StanzeVere.Pavimento(f, p, r), p.z) + r * (Parla + Vector3.forward * (f.filo + f.mezzaZ));

        /// <summary>Dalla strada al pavimento, che sta un palmo più su dove il terreno scende.</summary>
        void Scivolo(SalentoMaterials mats)
        {
            const float Da = 0.35f, A = -0.4f, Fine = -1.9f;          // z verso dentro: pavimento, orlo, strada
            Vector3 P(float x, float z, bool su)
            {
                var v = transform.TransformPoint(new Vector3(x, 0f, -z));
                return new Vector3(x, su ? 0.005f : Mathf.Min(0f, Rilievo.Quota(v.x, v.z) - transform.position.y) - 0.02f, -z);
            }
            float m = LargaPorta / 2f;
            var b = new MeshBuilder();
            Vector3 ds = P(m, Da, true), dd = P(-m, Da, true), ms = P(m, A, true), md = P(-m, A, true), fs = P(m, Fine, false), fd = P(-m, Fine, false);
            b.AddQuad(ds, dd, md, ms);
            b.AddQuad(ms, md, fd, fs);
            b.AddTriangle(md, new Vector3(md.x, fd.y, md.z), fd);
            b.AddTriangle(ms, fs, new Vector3(ms.x, fs.y, ms.z));
            var go = new GameObject("Scivolo");
            go.transform.SetParent(transform, false);
            go.AddComponent<MeshFilter>().sharedMesh = m_scivolo = b.ToMesh("scivolo");
            go.AddComponent<MeshRenderer>().sharedMaterial = mats.PietraLeccese;
            go.AddComponent<MeshCollider>().sharedMesh = m_scivolo;
        }

        void OnDestroy() { if (m_scivolo != null) Destroy(m_scivolo); }

        static void Muro(Transform dove, Vector3 centro, Vector3 misure)
        {
            var c = dove.gameObject.AddComponent<BoxCollider>();
            c.center = centro;
            c.size = misure;
        }

        void Update()
        {
            if (Time.timeScale == 0f) return;       // in pausa non si entra da nessuna parte
            var ped = Ped.Instance;
            var car = ped != null ? ped.CurrentVehicle : null;
            float dt = Time.unscaledDeltaTime;
            if (m_vera) { DallaStrada(ped, car, dt); return; }
            switch (m_stato)
            {
                case Stato.Fuori:
                {
                    s_nero = Mathf.MoveTowards(s_nero, 0f, dt * 3f);
                    bool vicino = false;
                    if (car != null && !car.IsWrecked && MissionManager.Instance != null && MissionManager.Instance.ActiveMission == null)
                    {
                        // l'auto vista dalla porta: x di lato, z in fuori
                        Vector3 q = transform.InverseTransformPoint(car.transform.position);
                        vicino = q.z > 0f && q.z < 15f && Mathf.Abs(q.x) < 7f && Mathf.Abs(q.y) < 4f;
                        if (!vicino) m_riarmo = false;
                        // sotto la serranda alzata, puntando dentro: si entra
                        bool versoDentro = Vector3.Dot(car.transform.forward, -transform.forward) > 0.6f;
                        if (vicino && !m_riarmo && m_aperta > 0.9f && q.z < 4.2f && Mathf.Abs(q.x) < 1.6f && versoDentro)
                        {
                            m_auto = car;
                            m_stato = Stato.Entra;
                        }
                    }
                    else m_riarmo = false;
                    Serranda(vicino ? 1f : 0f, dt);
                    break;
                }
                case Stato.Entra:
                    s_nero = Mathf.MoveTowards(s_nero, 1f, dt * 3.5f);
                    if (s_nero < 1f) break;
                    if (m_auto == null || ped == null || ped.CurrentVehicle != m_auto) { m_stato = Stato.Fuori; break; }
                    Sposta(m_auto, m_interno.position + Vector3.up * 0.35f, m_interno.rotation);
                    m_aperta = 0f;
                    Serranda(0f, 0f);
                    var lista = AutoSuCommissione.Instance;
                    if (lista != null && m_id == AutoSuCommissione.Officina && lista.LaPrende(m_auto))
                    {
                        // è una di quelle che cerca Don Mimmo: l'auto resta dentro, chi guidava si ritrova in strada coi soldi
                        ped.ExitVehicle();
                        InStrada(ped, Rilievo.A(transform.position + transform.forward * 4.5f));
                        ped.transform.rotation = transform.rotation;
                        lista.Consegna(m_auto);
                        m_auto = null;
                        m_stato = Stato.Fuori;
                        break;
                    }
                    if (SalentoActivities.Instance != null) SalentoActivities.Instance.ApriOfficina(m_titolo, m_auto);
                    m_t = Time.unscaledTime;
                    m_stato = Stato.Dentro;
                    break;
                case Stato.Dentro:
                    s_nero = Mathf.MoveTowards(s_nero, 0f, dt * 3f);
                    if (Time.unscaledTime - m_t > 0.6f && (SalentoActivities.Instance == null || !SalentoActivities.Instance.OfficinaAperta))
                        m_stato = Stato.Esce;
                    break;
                case Stato.Esce:
                    s_nero = Mathf.MoveTowards(s_nero, 1f, dt * 3.5f);
                    if (s_nero < 1f) break;
                    // di nuovo in strada, col muso in fuori; chi è sceso dall'auto là sotto torna su anche lui
                    Vector3 strada = Rilievo.A(transform.position + transform.forward * 6.5f);
                    if (m_auto != null) Sposta(m_auto, strada + Vector3.up * 0.35f, transform.rotation);
                    if (ped != null && !ped.IsInVehicle) InStrada(ped, Rilievo.A(strada + transform.right * 2.2f));
                    m_auto = null;
                    m_aperta = 1f;
                    m_riarmo = true;
                    m_stato = Stato.Fuori;
                    break;
            }
        }

        /// <summary>Lo stanzone dietro la serranda vera: si entra e si esce guidando, o a piedi.</summary>
        void DallaStrada(Ped ped, Car car, float dt)
        {
            m_invita = false;
            if (ped == null) return;
            // z: metri dalla facciata verso la strada (negativi: dentro)
            Vector3 q = transform.InverseTransformPoint(car != null ? car.transform.position : ped.transform.position);
            if (m_stato != Stato.Lascia && m_aperta <= 0f && (Mathf.Abs(q.x) > 40f || Mathf.Abs(q.z) > 40f)) { m_visto = false; Luci(false); return; }

            bool piano = q.y > -1.5f && q.y < 3.5f, dentro = piano && Mathf.Abs(q.x) < 5.6f && q.z < 0f && q.z > -m_fondo - 6.6f;
            var att = SalentoActivities.Instance;
            bool menu = att != null && att.OfficinaAperta;
            float metri = car != null ? 13f : 4f;
            bool apri = piano && !ped.IsInBoat && !ped.IsInPlane && !menu && m_stato != Stato.Lascia
                        && (dentro ? car != null || q.z > -4f : q.z >= 0f && q.z < metri && Mathf.Abs(q.x) < (car != null ? 6f : 3.2f));
            Serranda(apri || QualcosaSotto() ? 1f : 0f, dt);
            m_chiusa.enabled = m_aperta < 0.9f;
            Luci(dentro || m_aperta > 0f);

            if (m_stato == Stato.Lascia)
            {
                s_nero = Mathf.MoveTowards(s_nero, 1f, dt * 3.5f);
                if (s_nero < 1f) return;
                m_stato = Stato.Fuori;
                var lista = AutoSuCommissione.Instance;
                if (m_auto == null || car != m_auto || lista == null || !lista.LaPrende(m_auto)) return;
                // è una di quelle che cerca Don Mimmo: l'auto resta a lui, chi guidava si ritrova in strada coi soldi
                ped.ExitVehicle();
                InStrada(ped, Rilievo.A(transform.position + transform.forward * 3.5f));
                ped.transform.rotation = transform.rotation;
                lista.Consegna(m_auto);
                m_auto = null;
                return;
            }
            s_nero = Mathf.MoveTowards(s_nero, 0f, dt * 3f);

            if (!dentro || car == null) { m_visto = false; return; }
            bool sulPonte = q.z < -4f && !car.IsWrecked && !menu && !PlayerController.UiOpen && MissionManager.Instance != null && MissionManager.Instance.ActiveMission == null
                            && car.RigidBody != null && car.RigidBody.linearVelocity.sqrMagnitude < 0.25f;
            if (!sulPonte) return;
            if (m_id == AutoSuCommissione.Officina && AutoSuCommissione.Instance != null && AutoSuCommissione.Instance.LaPrende(car))
            {
                m_auto = car;
                m_stato = Stato.Lascia;
                return;
            }
            m_invita = m_visto;
            if (m_visto && !Comandi.Giu(KeyCode.E)) return;
            m_visto = true;
            m_invita = false;
            if (att != null) att.ApriOfficina(m_titolo, car);
        }

        void Luci(bool si)
        {
            if (si == m_accesa) return;
            m_accesa = si;
            foreach (var l in m_luci) l.enabled = si;
        }

        /// <summary>Un'auto, o chi gioca, sotto la serranda: non gli si chiude addosso.</summary>
        bool QualcosaSotto()
        {
            if (m_aperta <= 0f) return false;
            int n = Physics.OverlapBoxNonAlloc(transform.TransformPoint(new Vector3(0f, AltaPorta / 2f, 0.1f)), new Vector3(LargaPorta / 2f - 0.1f, AltaPorta / 2f - 0.25f, 0.3f),
                                               m_sotto, transform.rotation, ~0, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
                if (m_sotto[i].GetComponentInParent<Car>() != null || m_sotto[i].GetComponentInParent<Ped>() != null) return true;
            return false;
        }

        static void InStrada(Ped ped, Vector3 dove)
        {
            var cc = ped.GetComponent<CharacterController>();
            if (cc != null) cc.enabled = false;
            ped.transform.position = dove + Vector3.up * 0.1f;
            if (cc != null) cc.enabled = true;
        }

        internal static void Sposta(Car car, Vector3 dove, Quaternion verso)
        {
            car.transform.SetPositionAndRotation(dove, verso);
            if (car.RigidBody != null)
            {
                car.RigidBody.position = dove;
                car.RigidBody.rotation = verso;
                car.RigidBody.linearVelocity = Vector3.zero;
                car.RigidBody.angularVelocity = Vector3.zero;
            }
            Physics.SyncTransforms();
        }

        void Serranda(float verso, float dt)
        {
            m_aperta = Mathf.MoveTowards(m_aperta, verso, dt / 1.1f);
            if (m_avvolgi != null) m_avvolgi.localScale = new Vector3(1f, 1f - 0.94f * m_aperta, 1f);
        }

        void OnDisable() { if (m_stato != Stato.Fuori) s_nero = 0f; m_stato = Stato.Fuori; }

        void OnGUI()
        {
            if (m_invita && Hud.Adesso && !PlayerController.UiOpen && !PlayerController.CutsceneActive) Hud.Invito(KeyCode.E, "Modifica il mezzo");
            if (m_stato == Stato.Fuori && s_nero <= 0f) return;
            if (s_px == null) { s_px = new Texture2D(1, 1); s_px.SetPixel(0, 0, Color.white); s_px.Apply(); }
            GUI.depth = -1000;
            GUI.color = new Color(0f, 0f, 0f, s_nero);
            GUI.DrawTexture(new Rect(0, 0, Screen.width, Screen.height), s_px);
            GUI.color = Color.white;
        }
    }
}
