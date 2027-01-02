using System.Collections;
using System.Collections.Generic;
using Salento.Core;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>La poltrona, la mantella, la visuale, e Mesciu Rafeli che lavora: forbici o macchinetta in una mano, l'altra sulla spalla del cliente, le ciocche che cadono.</summary>
    public partial class Barbiere
    {
        // nella stanza (Tools/modelli/barbiere.py): la poltrona più vicina alla porta, che guarda gli specchi sul muro di sinistra
        static readonly Vector3 s_sedile = new Vector3(-1.25f, 0.10f, -0.85f);      // il sedile è 10 cm più alto di una sedia
        static readonly Quaternion s_verso = Quaternion.Euler(0f, -90f, 0f);

        // dove sta lui mentre taglia, rispetto a chi è seduto (di lato, avanti): dietro la spalla destra per i capelli, di fianco per la barba, e in disparte quando ha finito
        static readonly Vector2 s_daDietro = new Vector2(0.52f, -0.30f), s_daFianco = new Vector2(0.60f, 0.12f), s_inDisparte = new Vector2(0.95f, -0.55f);

        // i punti della testa dove lavora, visti da lui: a destra, in alto, verso di lui
        static readonly Vector3[] s_punti =
        {
            new Vector3(0.5f, 0.3f, 0.8f), new Vector3(0f, 0.7f, 0.7f), new Vector3(-0.4f, 0.5f, 0.75f), new Vector3(0.6f, -0.05f, 0.8f), new Vector3(0.2f, 0.9f, 0.4f), new Vector3(0.7f, 0.5f, 0.5f),
        };
        static readonly Vector3[] s_puntiBarba = { new Vector3(0.1f, -0.1f, 1f), new Vector3(0.5f, -0.4f, 0.75f), new Vector3(-0.3f, -0.3f, 0.9f), new Vector3(0.3f, 0.3f, 0.9f) };

        const float DuraTaglio = 6f, Braccio = 0.56f;

        Transform m_stanza;
        Ped m_lui;                               // Mesciu Rafeli
        GameObject m_mantella, m_arnese;
        string m_eranoCapelli, m_eraBarba;       // quello che aveva prima di pagare
        bool m_alLavoro;                         // la telecamera si allontana e si vede anche lui
        Transform m_spalla;                      // la sua spalla destra: fin dove arriva
        Coroutine m_parla;

        Vector3 Testa => m_io.Occhi - m_io.transform.forward * 0.03f;

        void Prepara()
        {
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            var m = lib?.CreaOggetto("barbiere_mantella", m_stanza);
            if (m != null)
            {
                m_mantella = m.Value.oggetto.gameObject;
                m.Value.oggetto.localPosition = new Vector3(s_sedile.x, 0f, s_sedile.z);
                m.Value.oggetto.localRotation = s_verso;
            }
            m_io.Guarda = Testa + m_io.transform.forward * 1.2f;
        }

        /// <summary>A schermo nero o quando si scappa: via mantella e arnesi, e lui torna alla cassa.</summary>
        void Sgombera()
        {
            m_alLavoro = false;
            if (m_mantella != null) Destroy(m_mantella);
            m_mantella = null;
            ViaArnese();
            ViaCiocche();
            if (m_lui != null) { Interno.AlSuoPosto(m_lui); Faccia.Of(m_lui)?.Umore(null); }
            if (Ped.Instance != null) Faccia.Of(Ped.Instance)?.Umore(null);
        }

        void ViaArnese() { if (m_arnese != null) Destroy(m_arnese); m_arnese = null; }

        // ------------------------------------------------------------------ lui

        void Mettilo(Vector2 dove)
        {
            var io = m_io.transform;
            Vector3 p = m_stanza.TransformPoint(new Vector3(s_sedile.x, 0f, s_sedile.z)) + io.right * dove.x + io.forward * dove.y;
            Vector3 verso = Testa - p;
            verso.y = 0f;
            Interno.Sposta(m_lui, p, Quaternion.LookRotation(verso));
        }

        /// <summary>Un lavoro intero: il buio, lui al posto suo, il taglio, il buio, e come è venuto.</summary>
        IEnumerator Lavora(Voce v)
        {
            bool barba = m_scheda == 1;
            string capelliOra = Save.taglio, barbaOra = Save.barba;
            m_neroMeta = 1f;
            while (m_nero < 1f) { yield return null; if (!m_seduto) yield break; }       // l'hanno interrotto: fermare Seduta non ferma questo
            Taglio.Scegli(m_eranoCapelli, m_eraBarba, true);
            Mettilo(barba ? s_daFianco : s_daDietro);
            m_arnese = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials)?.CreaOggetto("barbiere_" + v.con, m_stanza)?.oggetto.gameObject;
            m_spalla = null;
            foreach (var t in m_lui.GetComponentsInChildren<Transform>()) if (t.name == "DEF-upper_arm.R") { m_spalla = t; break; }
            m_alLavoro = true;
            yield return Al(barba, v.con == "macchinetta", 0.3f);      // il braccio è già su quando si riapre
            if (!m_seduto) yield break;
            m_neroMeta = 0f;
            Dice("lavora");
            yield return Al(barba, v.con == "macchinetta", DuraTaglio);
            if (!m_seduto) yield break;

            m_neroMeta = 1f;
            while (m_nero < 1f) { Mano(barba, v.con == "macchinetta", DuraTaglio); yield return null; if (!m_seduto) yield break; }
            ViaArnese();
            Mettilo(s_inDisparte);
            m_alLavoro = false;
            m_giro = 35f;
            Taglio.Scegli(capelliOra, barbaOra, true);
            yield return null;
            if (!m_seduto) yield break;
            m_neroMeta = 0f;
            Faccia.Of(Ped.Instance)?.Umore("felice");
            SalentoAudio.PlayUi("ui_ok");
            Dice(v.id == "riporto" ? "riporto" : "fatto");
            for (float t = 0f; t < 1.8f; t += Time.deltaTime) { m_giro = Mathf.SmoothStep(35f, 0f, t / 1.8f); yield return null; if (!m_seduto) yield break; }
            Faccia.Of(Ped.Instance)?.Umore(null);
            Resources.UnloadUnusedAssets();
        }

        float m_suono, m_ciocca;

        /// <summary>Lui lavora per tanti secondi. A schermo aperto il tasto di conferma taglia corto.</summary>
        IEnumerator Al(bool barba, bool macchinetta, float dura)
        {
            m_suono = m_ciocca = 0f;
            for (float t = 0f; t < dura; t += Time.deltaTime)
            {
                if (m_lui == null || !m_seduto) yield break;
                Mano(barba, macchinetta, t);
                if (m_neroMeta < 1f)
                {
                    if (t > 0.8f && (ConfermaTasto || Clic)) yield break;
                    Vector3 qui = m_arnese != null ? m_arnese.transform.position : Testa;
                    if (t >= m_suono)
                    {
                        SalentoAudio.PlayLavoro(macchinetta ? "macchinetta" : "forbici", qui);
                        m_suono = t + (macchinetta ? 0.95f : Random.Range(0.26f, 0.42f));
                    }
                    if (t >= m_ciocca) { Cade(m_punta, barba); m_ciocca = t + Random.Range(0.10f, 0.28f); }
                }
                yield return null;
            }
        }

        Vector3 m_punta;                         // dove taglia, nel mondo

        /// <summary>Le sue mani in questo fotogramma: la destra con l'arnese su un punto della testa, che cambia ogni secondo; la sinistra sulla spalla di chi è seduto.</summary>
        void Mano(bool barba, bool macchinetta, float t)
        {
            if (m_lui == null || m_io == null) return;
            var lui = m_lui.transform;
            Vector3 destra = lui.right, avanti = lui.forward, su = Vector3.up, centro = barba ? m_io.Bocca - m_io.transform.forward * 0.07f : Testa;
            var punti = barba ? s_puntiBarba : s_punti;
            float passo = t / 1.1f;
            int k = Mathf.FloorToInt(passo);
            float u = Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(0.7f, 1f, passo - k));
            Vector3 n = Vector3.Slerp(punti[k % punti.Length], punti[(k + 1) % punti.Length], u).normalized;
            m_punta = centro + (destra * n.x + su * n.y - avanti * n.z) * (barba ? 0.085f : 0.115f);

            // le lame vanno un po' di traverso e un po' verso la testa; il pugno sta di qua, con le dita che seguono l'avambraccio
            Vector3 asse = (avanti * 0.3f - destra * 0.95f + su * 0.1f).normalized;
            Vector3 dita = Vector3.ProjectOnPlane(avanti * 1f + su * 0.8f - destra * 0f, asse).normalized, palmo = Vector3.Cross(dita, asse);
            float lungo = macchinetta ? 0.12f : 0.155f;
            Vector3 dove = m_punta - asse * lungo;
            dove += macchinetta ? su * (Mathf.PingPong(t * 1.6f, 1f) * 0.05f - 0.025f) : asse * (Mathf.Sin(t * 19f) * 0.007f) + su * (Mathf.Sin(t * 3.1f) * 0.008f);
            if (m_spalla != null) dove = m_spalla.position + Vector3.ClampMagnitude(dove - m_spalla.position, Braccio);      // l'arnese non scappa di mano
            Spuntino.Di(m_lui).Tieni(dove, asse, palmo, macchinetta ? 0.021f : 0.014f, 1f, 1f, 7f);
            if (m_arnese != null) m_arnese.transform.SetPositionAndRotation(dove, Quaternion.LookRotation(asse, -palmo));

            var io = m_io.transform;
            SpingePorta.Di(m_lui).Tocca(1, m_io.Occhi + io.right * 0.165f - io.forward * 0.115f - su * 0.172f, avanti * 0.15f - io.right * 0.35f - su, 1f);      // sulla stoffa, che lì pende in fuori
        }

        // ------------------------------------------------------------------ le ciocche che cadono

        class Ciocca { public Transform t; public Vector3 va, gira; public bool ferma; }
        readonly List<Ciocca> m_ciocche = new List<Ciocca>();
        static Mesh s_ciocca;
        const int Massimo = 40;

        /// <summary>Un ciuffetto tagliato: scivola sulla mantella e resta per terra finché non ci si alza.</summary>
        void Cade(Vector3 da, bool barba)
        {
            if (m_ciocche.Count >= Massimo) return;
            if (s_ciocca == null)
            {
                // una strisciolina curva, con le due facce
                var v = new Vector3[8];
                var tri = new List<int>();
                for (int i = 0; i < 4; i++)
                {
                    float x = (i - 1.5f) * 0.009f, y = -x * x * 18f, l = i == 0 || i == 3 ? 0.0012f : 0.0035f;
                    v[i * 2] = new Vector3(x, y, -l);
                    v[i * 2 + 1] = new Vector3(x, y, l);
                    if (i == 3) break;
                    int a = i * 2;
                    tri.AddRange(new[] { a, a + 1, a + 2, a + 2, a + 1, a + 3, a + 2, a + 1, a, a + 3, a + 1, a + 2 });
                }
                s_ciocca = new Mesh { name = "ciocca_tagliata", vertices = v, triangles = tri.ToArray() };
                s_ciocca.RecalculateNormals();
            }
            var go = new GameObject("Ciocca") { layer = m_mantella != null ? m_mantella.layer : 0 };
            go.transform.SetParent(m_stanza, true);
            go.transform.SetPositionAndRotation(da, Random.rotation);
            go.transform.localScale = Vector3.one * (barba ? Random.Range(0.4f, 0.7f) : Random.Range(0.7f, 1.5f));
            go.AddComponent<MeshFilter>().sharedMesh = s_ciocca;
            var r = go.AddComponent<MeshRenderer>();
            r.sharedMaterial = SalentoWorld.Instance.Materials.Get("capelli_tagliati", new Color(0.11f, 0.075f, 0.05f), 0.15f);
            r.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.Off;
            m_ciocche.Add(new Ciocca { t = go.transform, va = Random.insideUnitSphere * 0.15f, gira = Random.insideUnitSphere * 360f });
        }

        void MuoviCiocche(float dt)
        {
            float terra = m_stanza.position.y + 0.004f;
            Vector3 collo = m_stanza.TransformPoint(new Vector3(s_sedile.x, 0f, s_sedile.z));
            foreach (var c in m_ciocche)
            {
                if (c.ferma) continue;
                c.va.y = Mathf.Max(c.va.y - 5f * dt, -0.9f);            // leggere: arrivano presto alla loro velocità
                Vector3 p = c.t.position + c.va * dt, fuori = p - collo;
                float alto = p.y - m_stanza.position.y;
                fuori.y = 0f;
                // la mantella è quasi un cono, dal collo alle ginocchia, con le spalle tonde
                float largo = alto > 0.33f ? Mathf.Max(0f, Mathf.Min(0.72f - 0.405f * alto, (1.36f - alto) * 2.2f)) : 0f;
                if (fuori.magnitude < largo) p += (fuori.sqrMagnitude > 1e-5f ? fuori.normalized : m_io.transform.right) * (largo - fuori.magnitude);
                if (p.y <= terra)
                {
                    p.y = terra;
                    c.ferma = true;
                    c.t.rotation = Quaternion.Euler(0f, Random.Range(0f, 360f), 0f);
                }
                else c.t.Rotate(c.gira * dt);
                c.t.position = p;
            }
        }

        void ViaCiocche()
        {
            foreach (var c in m_ciocche) if (c.t != null) Destroy(c.t.gameObject);
            m_ciocche.Clear();
        }

        // ------------------------------------------------------------------ la visuale

        void LateUpdate()
        {
            if (!m_seduto || m_cam == null || m_io == null) return;
            m_puntatore = m_menu;
            TieniMouse();
            MuoviCiocche(Time.deltaTime);
            var io = m_io.transform;
            Vector3 testa = Testa;
            if (m_alLavoro)
            {
                // dalla parte degli specchi, di tre quarti: si vedono tutti e due
                Vector3 da = testa + io.forward * 1.0f - io.right * 0.62f + Vector3.up * 0.06f, a = testa + io.right * 0.16f - Vector3.up * 0.03f;
                m_cam.fieldOfView = 46f;
                m_cam.transform.SetPositionAndRotation(da, Quaternion.LookRotation(a - da));
                return;
            }
            const float Campo = 34f, Lontano = 0.95f;
            m_cam.fieldOfView = Campo;
            Vector3 verso = Quaternion.AngleAxis(m_giro, Vector3.up) * io.forward, mira = testa - Vector3.up * 0.03f, qui = mira + verso * Lontano + Vector3.up * 0.05f;
            // il pannello copre la parte sinistra dello schermo: la testa va in mezzo a quello che resta
            float coperto = m_menu ? Mathf.Clamp01(m_fuori.x / Mathf.Max(1f, Screen.width)) : 0f;
            m_sposta = Mathf.MoveTowards(m_sposta, Mathf.Min(coperto, 0.6f), Time.deltaTime * 2f);
            float gradi = Mathf.Atan(Mathf.Tan(Campo * 0.5f * Mathf.Deg2Rad) * m_cam.aspect * m_sposta) * Mathf.Rad2Deg;
            m_cam.transform.SetPositionAndRotation(qui, Quaternion.AngleAxis(-gradi, Vector3.up) * Quaternion.LookRotation(mira - qui));
        }
        float m_sposta;

        // ------------------------------------------------------------------ le parole

        /// <summary>Una delle battute per quel momento.</summary>
        void Dice(string quando)
        {
            var quali = D.battute.FindAll(b => b.quando == quando);
            if (quali.Count == 0 || m_lui == null) return;
            if (m_parla != null) { StopCoroutine(m_parla); Zitti(); }
            m_parla = StartCoroutine(Parlano(quali[Random.Range(0, quali.Count)].righe));
        }

        void Zitti()
        {
            if (m_lui != null) Faccia.Of(m_lui)?.Zitto();
            if (Ped.Instance != null) Faccia.Of(Ped.Instance)?.Zitto();
        }

        IEnumerator Parlano(List<DialogueLine> righe)
        {
            foreach (var riga in righe)
            {
                bool io = riga.speaker == "{io}";
                var chi = io ? Ped.Instance : m_lui;
                if (chi == null || chi.IsDead || MissionManager.Instance == null) yield break;
                MissionManager.Instance.ShowSubtitle(new DialogueLine { speaker = io ? Looks.PlayerName : D.nome, text = riga.text, it = riga.it });
                Faccia.Of(chi)?.Parla(riga.text, riga.Durata);
                yield return Aspetta(riga.Durata + 0.1f);
            }
            m_parla = null;
        }
    }
}
