using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// La vita di campagna: chi batte le olive con la pertica e chi le raccoglie dalla rete, con l'Ape carica accanto; chi zappa fra le file; chi richiude il
    /// buco in un muretto a secco; il pastore col gregge e il cane. Dove lo dicono i campi veri (Colture, MurettiCampi, i tronchi di DettagliCampagna), nello stesso campo
    /// alla stessa ora sempre la stessa cosa. Poche: la campagna resta quasi vuota, e alla controra non c'è nessuno.
    /// </summary>
    public partial class Scenetta
    {
        static readonly List<Colture.Campo> s_campi = new List<Colture.Campo>();
        static readonly List<NucleiMuretti.Modulo> s_rotti = new List<NucleiMuretti.Modulo>();
        static readonly List<Vector3> s_alberi = new List<Vector3>();
        static readonly string[] s_contadini = { "anziano", "paese", "paese" }, s_raccolta = { "donna", "anziana", "paese" };
        static float s_neiCampi;

        const int ApeCar = 600;
        const float Cassa = 0.6f;                  // chi raccoglie: dalla cassetta alle sue ginocchia
        const float Filo = 0.68f;                  // chi aggiusta il muretto: dal mezzo del muro ai suoi piedi
        const float GiroCarriola = 165f;

        Gregge m_gregge;
        Car m_ape;
        Vector3 m_apeDove;
        // la raccolta
        Vector3 m_cassa;
        float m_terra;
        // la zappa
        Colture.Campo m_campo;
        float m_da, m_a;
        // il muretto
        readonly List<GameObject> m_pietre = new List<GameObject>();
        Vector3 m_muro;
        float m_alto, m_sbircia;
        // il gregge
        float m_sposta;

        public bool InCampagna => m_tipo >= Tipo.Ulivi;

        // ---------------------------------------------------------------- quando e dove
        static float OraDeiCampi(Tipo t, float h)
        {
            static float Fra(float h, float da, float a) => Mathf.Clamp01(Mathf.Min((h - da) / 0.5f, (a - h) / 0.5f));
            switch (t)
            {
                case Tipo.Ulivi: return Mathf.Max(Fra(h, 6.8f, 12.6f), 0.7f * Fra(h, 15f, 18.5f));
                case Tipo.Zappa: return Mathf.Max(Fra(h, 5.8f, 11f), 0.9f * Fra(h, 16.8f, 20f));
                case Tipo.Muretto: return Mathf.Max(Fra(h, 6.3f, 11.8f), 0.8f * Fra(h, 16f, 19.5f));
                default: return Mathf.Max(0.8f * Fra(h, 6f, 11.3f), Fra(h, 16f, 20f));
            }
        }

        /// <summary>È ora di tornare a casa: il sole è alto, o è sceso.</summary>
        bool FineGiornata() => SalentoAtmosphere.Instance != null && OraDeiCampi(m_tipo, SalentoAtmosphere.Instance.Hours) <= 0f;

        /// <summary>Che cosa si fa in quel campo in queste tre ore; falso se non c'è nessuno.</summary>
        static bool CheSiFa(in Colture.Campo f, float h, out Tipo t)
        {
            float s = f.c.Caso(200 + (int)(h / 3f) * 7);
            t = Tipo.Zappa;
            switch (f.uso)
            {
                case Colture.Uso.Uliveto:
                    t = s < 0.07f ? Tipo.Ulivi : Tipo.Gregge;
                    return s < 0.07f * OraDeiCampi(Tipo.Ulivi, h) || (s >= 0.07f && s < 0.07f + 0.035f * OraDeiCampi(Tipo.Gregge, h));
                case Colture.Uso.Orto: return s < 0.25f * OraDeiCampi(t, h);
                case Colture.Uso.Vigna: return f.c.Caso(9) < 0.5f && s < 0.10f * OraDeiCampi(t, h);
                case Colture.Uso.Arato:
                    t = s < 0.07f ? Tipo.Zappa : Tipo.Gregge;
                    return s < 0.07f * OraDeiCampi(Tipo.Zappa, h) || (s >= 0.07f && s < 0.07f + 0.06f * OraDeiCampi(Tipo.Gregge, h));
                case Colture.Uso.Fiorito: t = Tipo.Gregge; return s < 0.09f * OraDeiCampi(t, h);
                default: return false;
            }
        }

        /// <summary>Ogni tanto mette su una scena in un campo qui attorno, dove non si vede nascere. Falso se non ha fatto niente.</summary>
        internal static bool CercaCampagna(Vector3 focus, System.Random rng, bool buio, bool coiMezzi)
        {
            if (Time.time < s_neiCampi && !buio) return false;
            s_neiCampi = Time.time + 1.4f;
            if (SalentoAtmosphere.Pioggia > 0.03f || Gym.Attiva || (WantedSystem.Instance != null && WantedSystem.Instance.Stars > 1)) return false;
            float h = SalentoAtmosphere.Instance != null ? SalentoAtmosphere.Instance.Hours : 12f;
            if (h < 5.8f || h > 20f) return false;
            int gia = 0;
            foreach (var s in s_tutte) if (s.InCampagna) gia++;
            if (gia >= (Cellulare.Attivo ? 1 : 3)) return false;
            float da = coiMezzi ? 60f : 40f, a = coiMezzi ? 165f : 120f;
            bool Va(Vector3 p)
            {
                p = Rilievo.A(p);
                float d = Vector3.Distance(p, focus);
                // in aperta campagna, lontano così, uno che compare è alto pochi punti dello schermo
                if (d < (buio ? 15f : da) || d > a || (!buio && d < 105f && PedestrianManager.SiVede(p))) return false;
                foreach (var s in s_tutte) if ((s.m_dove - p).sqrMagnitude < 45f * 45f) return false;
                return true;
            }
            bool Cè(Tipo t, int massimo) { int n = 0; foreach (var s in s_tutte) if (s.m_tipo == t) n++; return n >= massimo; }

            if (rng.NextDouble() < 0.3)
            {
                if (Cè(Tipo.Muretto, 1)) return false;
                CrolloMuretti.Rotti(focus, a, s_rotti);
                float ora = OraDeiCampi(Tipo.Muretto, h);
                foreach (var m in s_rotti)
                {
                    var p = new Vector3(m.x, 0f, m.z);
                    if (Caso(p, Tipo.Muretto, h) < 0.05f * ora && Va(p) && AggiustaIlMuro(p, m, rng)) return true;
                }
                return false;
            }
            Colture.CampiVicini(focus, a + 60f, s_campi);
            for (int i = 0, k = s_campi.Count, via = k > 0 ? rng.Next(k) : 0; i < k; i++)
            {
                var f = s_campi[(i + via) % k];
                if (!CheSiFa(f, h, out var t) || Cè(t, t == Tipo.Zappa ? 2 : 1)) continue;
                f.Prepara();
                if (t == Tipo.Ulivi ? Raccolta(f, rng, Va) : t == Tipo.Zappa ? NellOrto(f, rng, Va) : Pascolo(f, rng, Va)) return true;
            }
            return false;
        }

        /// <summary>Terreno steso: niente gobbe più alte di così attorno al punto.</summary>
        static bool Steso(Vector3 p, float raggio, float gobba)
        {
            Vector3 c = Rilievo.A(p), n = Rilievo.Normale(p.x, p.z);
            if (n.y < 0.985f) return false;
            for (int i = 0; i < 8; i++)
            {
                float g = i * Mathf.PI / 4f, x = Mathf.Sin(g) * raggio, z = Mathf.Cos(g) * raggio;
                if (Mathf.Abs(Rilievo.Quota(c.x + x, c.z + z) - (c.y - (n.x * x + n.z * z) / n.y)) > gobba) return false;
            }
            return true;
        }

        static bool DagliAlberi(Vector3 p, float metri)
        {
            foreach (var t in s_alberi) { float dx = t.x - p.x, dz = t.z - p.z, r = t.y + metri; if (dx * dx + dz * dz < r * r) return false; }
            return true;
        }

        static Vector3 Verso(float gradi) => new Vector3(Mathf.Sin(gradi * Mathf.Deg2Rad), 0f, Mathf.Cos(gradi * Mathf.Deg2Rad));
        static Vector3 Piano(Vector3 v) { v.y = 0f; return v; }

        void OggettoATerra(string modello, Vector3 p, float giro)
        {
            Vector3 su = Rilievo.Normale(p.x, p.z);
            Oggetto(modello, Rilievo.A(p), Vector3.forward);
            if (m_cose.Count > 0) m_cose[m_cose.Count - 1].transform.rotation = Quaternion.FromToRotation(Vector3.up, su) * Quaternion.Euler(0f, giro, 0f);
        }

        // ---------------------------------------------------------------- le olive
        static bool Raccolta(in Colture.Campo f, System.Random rng, System.Func<Vector3, bool> va)
        {
            var qui = new Vector3(f.c.centro.x, 0f, f.c.centro.y);
            DettagliCampagna.Tronchi(qui, Mathf.Sqrt(f.c.mezzoU * f.c.mezzoU + f.c.mezzoV * f.c.mezzoV), true, s_alberi);
            int quanti = s_alberi.Count;
            if (quanti == 0) return false;
            Vector3 albero = default, fuori = default;
            bool trovato = false;
            for (int i = 0, via = rng.Next(quanti); i < Mathf.Min(quanti, 12) && !trovato; i++)
            {
                albero = s_alberi[(i + via) % quanti];
                var piede = new Vector3(albero.x, 0f, albero.z);
                if (!va(piede) || !f.Buono(piede, 5f)) continue;
                float g0 = (float)rng.NextDouble() * 360f;
                for (int g = 0; g < 6 && !trovato; g++)
                {
                    fuori = Verso(g0 + g * 60f);
                    Vector3 n = piede + fuori * 3.3f;
                    trovato = Steso(n, 2.9f, 0.07f) && f.Buono(n + fuori * 3f, 3f);
                    foreach (var t in s_alberi) if (t != albero && Piano(new Vector3(t.x, 0f, t.z) - n).sqrMagnitude < 4.3f * 4.3f) trovato = false;
                }
            }
            if (!trovato) return false;
            DettagliCampagna.Tronchi(new Vector3(albero.x, 0f, albero.z), 30f, false, s_alberi);      // di tutte le specie, per l'Ape

            Vector3 tronco = new Vector3(albero.x, 0f, albero.z), lato = Vector3.Cross(Vector3.up, fuori), rete = tronco + fuori * 3.3f;
            float giro = Mathf.Atan2(fuori.x, fuori.z) * Mathf.Rad2Deg;
            var s = new Scenetta(Tipo.Ulivi, Rilievo.A(tronco), fuori) { m_terra = Rilievo.Quota(rete.x, rete.z) };
            s.OggettoATerra("rete_olive", rete, giro);
            if (Steso(tronco - fuori * 3.3f, 2.9f, 0.07f) && DagliAlberi(tronco - fuori * 3.6f, 2.6f)) s.OggettoATerra("rete_olive", tronco - fuori * 3.3f, giro + 180f);
            s.m_cassa = rete + lato * 1.3f + fuori * 0.9f;
            s.OggettoATerra("cassa_olive", s.m_cassa, giro + 20f);
            Vector3 mucchio = rete - lato * 0.8f + fuori * 3.5f;
            if (DagliAlberi(mucchio, 0.6f)) for (int i = 0; i < 3; i++) s.OggettoATerra("cassa_olive", mucchio + lato * (i * 0.55f), giro + rng.Next(-14, 15));

            var b = s.Entra(s_contadini, Rilievo.A(rete + fuori * 0.1f), -fuori, rng, false, ArneseConti.Cosa.Pertica);
            b.meta = b.w.transform.position;
            b.attorno = s.m_dove;
            b.fatti = giro;
            Vector3 r = s.m_cassa + Verso(giro + 200f) * Cassa;
            var c = s.Entra(s_raccolta, Rilievo.A(r), Piano(s.m_cassa - r), rng, false, ArneseConti.Cosa.Niente);
            c.attorno = s.m_cassa;
            c.fatti = giro + 200f;
            c.cambia = Time.time + Random.Range(12f, 30f);
            s.InGinocchio(c, false);
            s.Ape(f, rete, fuori, lato, rng);
            return true;
        }

        /// <summary>L'Ape col cassone verso la rete, già mezza carica.</summary>
        void Ape(in Colture.Campo f, Vector3 rete, Vector3 fuori, Vector3 lato, System.Random rng)
        {
            for (int i = 0; i < 6; i++)
            {
                Vector3 p = rete + fuori * (6.3f + i * 0.5f) + lato * (i % 2 == 0 ? 1.2f : -2.6f), muso = Quaternion.AngleAxis(rng.Next(-35, 36), Vector3.up) * fuori;
                if (!f.Buono(p, 4f) || !f.Buono(p + muso * 2f, 3f) || !DagliAlberi(p, 1.7f) || !DagliAlberi(p + muso * 1.3f, 1.3f) || !Steso(p, 1.4f, 0.12f)) continue;
                var giro = Quaternion.LookRotation(muso);
                if (!TrafficManager.FitsAt(ApeCar, Rilievo.A(p), giro)) continue;
                m_ape = Car.Create(ApeCar, Rilievo.A(p), giro);
                m_apeDove = m_ape.transform.position;
                var world = SalentoWorld.Instance;
                var lib = world != null ? OsmTownBuilder.Lib(world.Materials) : null;
                int casse = rng.Next(5, 11);      // sei sul fondo del cassone, le altre sopra
                for (int k = 0; k < casse && lib != null; k++)
                {
                    var o = lib.CreaOggetto("cassa_olive", m_ape.transform);
                    if (!o.HasValue) break;
                    int q = k % 6;
                    o.Value.oggetto.localPosition = new Vector3(q % 2 == 0 ? -0.24f : 0.24f, k < 6 ? 0.525f : 0.78f, -0.92f + q / 2 * 0.35f);
                    o.Value.oggetto.localRotation = Quaternion.Euler(0f, rng.Next(-3, 4), 0f);
                }
                return;
            }
        }

        /// <summary>Fixing_Kneeling: si mette in ginocchio (fino a 0,8 s), lavora con le mani (fino a 4), si rialza (fino a 5). Il mezzo si ripete.</summary>
        void InGinocchio(Uno u, bool ancora)
        {
            u.gesto = "Raccoglie";
            u.ped.Gesto("Raccoglie", 0f, ancora ? 0.35f : 0.4f, ancora ? 0.9f : 0f);
            u.ped.Petto = 0.6f;
            u.scade = Time.time + (ancora ? 2.9f : 3.8f);
        }

        void Raccoglie(Uno u)
        {
            if (!u.va)
            {
                if (Time.time < u.scade) return;
                if (Time.time < u.cambia) { InGinocchio(u, true); return; }
                u.va = true;
                u.fatti += Random.Range(50f, 110f);
                u.meta = Rilievo.A(u.attorno + Verso(u.fatti) * Cassa);
                u.cambia = Time.time + 1.2f;       // il tempo di alzarsi
                u.scade = u.cambia + 9f;
                return;
            }
            if (Time.time < u.cambia) return;
            if (u.gesto == "Raccoglie") { Fa(u, "A piedi", 0.3f); u.ped.Petto = 1.05f; }
            // gira attorno alla cassa, non ci passa sopra
            Vector3 d = Piano(u.meta - u.w.transform.position), c = Piano(u.w.transform.position - u.attorno);
            if (d.magnitude > 0.16f && Time.time < u.scade)
            {
                if (c.magnitude < 0.55f) d += c.normalized * 0.8f;
                Passo(u, d, 0.7f);
                return;
            }
            if (!Volta(u, u.attorno - u.w.transform.position, 130f)) return;
            u.va = false;
            u.cambia = Time.time + Random.Range(14f, 38f);
            InGinocchio(u, false);
        }

        void Batte(Uno u)
        {
            Turni(u, 10f, 22f, 4f, 9f);
            if (u.va)
            {
                // un altro ramo: due passi attorno all'albero con la pertica dritta
                Vector3 d = Piano(u.meta - u.w.transform.position);
                if (d.magnitude > 0.2f && Time.time < u.scade) { Passo(u, d, 0.7f); return; }
                u.va = false;
            }
            bool dritto = Volta(u, u.attorno - u.w.transform.position, 120f);
            if (u.arnese == null) return;
            u.arnese.Lavora = u.lavora && dritto;
            if (!u.arnese.Colpito) return;
            Vector3 p = u.arnese.Punta(2.7f);
            Effetti.Olive(p, p.y - m_terra, Random.Range(2, 6));
        }

        // ---------------------------------------------------------------- la zappa
        static bool NellOrto(in Colture.Campo f, System.Random rng, System.Func<Vector3, bool> va)
        {
            for (int i = 0; i < 10; i++)
            {
                float passo = Colture.File(f, out float da, out float a, out float largo), b;
                if (passo > 0f)
                {
                    int file = Mathf.FloorToInt(largo / passo);
                    b = (rng.Next(-file, file) + 0.5f) * passo;
                }
                else if (f.uso == Colture.Uso.Arato) { b = ((float)rng.NextDouble() * 2f - 1f) * largo; passo = 2.2f; }
                else return false;
                float qui = Mathf.Lerp(da + 4f, a - 4f, (float)rng.NextDouble());
                Vector2 q = f.c.Punto(qui, b);
                var p = new Vector3(q.x, 0f, q.y);
                if (!va(p) || !f.Buono(p, 6f)) continue;
                var s = new Scenetta(Tipo.Zappa, Rilievo.A(p), new Vector3(f.c.u.x, 0f, f.c.u.y)) { m_campo = f, m_da = da + 1f, m_a = a - 1f };
                s.Zappatore(p, rng);
                if (rng.NextDouble() < 0.4)
                {
                    // in due, due file più in là
                    q = f.c.Punto(qui + 2.5f, b + passo * (b > 0f ? -2f : 2f));
                    if (f.Buono(p = new Vector3(q.x, 0f, q.y), 6f)) s.Zappatore(p, rng);
                }
                return true;
            }
            return false;
        }

        void Zappatore(Vector3 p, System.Random rng)
        {
            Vector3 lungo = m_fuori * (rng.NextDouble() < 0.5 ? -1f : 1f);
            var u = Entra(s_contadini, Rilievo.A(p), lungo, rng, false, ArneseConti.Cosa.Zappa);
            u.lungo = lungo;
            u.meta = u.attorno = u.w.transform.position;
            u.colpi = rng.Next(2);
        }

        void ZappaLaTerra(Uno u)
        {
            Turni(u, 14f, 30f, 5f, 12f);
            var t = u.w.transform;
            if (u.arnese == null) return;
            if (u.arnese.Colpito)
            {
                Vector3 ferro = u.arnese.Punta(0f);
                ferro.y = Rilievo.Quota(ferro.x, ferro.z);
                Effetti.Impatto(ferro, Vector3.up, false);
                if (++u.colpi % 2 == 0)
                {
                    // ogni due colpi un passo; in fondo alla fila si volta e torna indietro
                    Vector3 avanti = t.position + u.lungo * 1.6f;
                    float lungo = Vector2.Dot(new Vector2(avanti.x, avanti.z) - m_campo.c.centro, m_campo.c.u);
                    if (lungo < m_da || lungo > m_a || Vector3.Dot(avanti - u.attorno, u.lungo) > 11f || !SulCampo(avanti)) u.lungo = -u.lungo;
                    u.meta = t.position + u.lungo * 0.34f;
                    u.meta += Piano(u.attorno - u.meta) - u.lungo * Vector3.Dot(Piano(u.attorno - u.meta), u.lungo);      // resta nella sua fila
                    u.scade = Time.time + 2.1f;
                }
            }
            bool dritto = Volta(u, u.lungo, 110f);
            u.arnese.Lavora = u.lavora && dritto;
            Vector3 d = Piano(u.meta - t.position);
            if (dritto && d.magnitude > 0.1f && Time.time < u.scade && Time.time > u.scade - 1.3f) Passo(u, d, 0.45f);      // dopo aver tirato la terra a sé
        }

        /// <summary>m_campo.Buono vuole prima Prepara: qui si chiede di rado, un punto per volta.</summary>
        bool SulCampo(Vector3 p) { m_campo.Prepara(); return m_campo.Buono(p, 5f); }

        // ---------------------------------------------------------------- il muretto
        /// <summary>Quanto è alto lì il muretto, da terra; 0 se non c'è.</summary>
        static float Altezza(Vector3 p)
        {
            Vector3 a = Rilievo.A(p);
            return Physics.Raycast(a + Vector3.up * 1.6f, Vector3.down, out var h, 1.5f, Abbattibili.TuttoMenoPali, QueryTriggerInteraction.Ignore) && h.rigidbody == null && h.normal.y > 0.8f ? h.point.y - a.y : 0f;
        }

        static bool AggiustaIlMuro(Vector3 p, in NucleiMuretti.Modulo m, System.Random rng)
        {
            var world = SalentoWorld.Instance;
            if (world == null || !Muretto.Buco(m, out Vector3 fuori, out float fondo) || Altezza(p) < 0.2f || world.IsInsideAnyTown(new Vector2(p.x, p.z), 0f)) return false;
            Vector3 q = p + fuori * Filo;
            if (Suolo.Classe(q.x, q.z) != Suolo.Coltura || Colture.Fichi(p) || world.DistanceToNearestRoad(new Vector2(q.x, q.z), out _) < 4.5f) return false;
            DettagliCampagna.Tronchi(p, 8f, false, s_alberi);
            for (int i = 0, k = rng.Next(2); i < 2; i++)
            {
                float mano = (i + k) % 2 == 0 ? -1f : 1f;
                Vector3 alla = Quaternion.AngleAxis(GiroCarriola * mano, Vector3.up) * -fuori, carriola = q + alla * 0.58f;      // sta fra le stanghe
                if (!DagliAlberi(q, 0.8f) || !DagliAlberi(carriola, 1.2f) || !Libero(Rilievo.A(q + fuori * 0.06f), 0.28f) || !Libero(Rilievo.A(carriola + alla * 0.3f), 0.4f)) continue;
                float piedi = Rilievo.Quota(q.x, q.z);
                if (Mathf.Abs(Rilievo.Quota(carriola.x, carriola.z) - piedi) > 0.08f || Mathf.Abs(Rilievo.Quota(p.x, p.z) - piedi) > 0.08f) continue;
                var s = new Scenetta(Tipo.Muretto, Rilievo.A(q), fuori) { m_muro = p, m_alto = fondo + Rilievo.Quota(p.x, p.z) - piedi };
                s.OggettoATerra("carriola", carriola, Mathf.Atan2(alla.x, alla.z) * Mathf.Rad2Deg);
                var u = s.Entra(s_contadini, s.m_dove, -fuori, rng, false, ArneseConti.Cosa.Pietra);
                u.fatti = mano;
                u.lungo = -fuori;
                s.Prossima(u);
                return true;
            }
            return false;
        }

        // dove vanno le pietre, nel buco: due sotto e due sopra, e il muro è di nuovo pari (gradi di lato, strato)
        static readonly Vector2[] s_posti = { new Vector2(-14f, 0f), new Vector2(14f, 0f), new Vector2(-15f, 1f), new Vector2(13f, 1f) };

        void Prossima(Uno u)
        {
            if (u.colpi >= s_posti.Length || u.arnese == null) return;
            u.arnese.PosaLi = new Vector3(0f, m_alto + 0.06f + s_posti[u.colpi].y * 0.145f, 0.54f);
            u.lungo = Quaternion.AngleAxis(s_posti[u.colpi].x, Vector3.up) * -m_fuori;
            u.va = false;
        }

        bool AlMuro(Uno u)
        {
            if (Time.time >= m_sbircia)
            {
                m_sbircia = Time.time + 0.5f;
                // ci sono finiti addosso con l'auto: le sue pietre vengono giù col resto, e lui via
                if (Altezza(m_muro) < 0.15f)
                {
                    foreach (var g in m_pietre) Cade(g);
                    u.w.PanicFrom(m_muro, 6f);
                    return false;
                }
            }
            if (u.arnese == null) return true;
            var io = Ped.Instance;
            bool finito = u.colpi >= s_posti.Length, c = io != null && (io.transform.position - m_dove).sqrMagnitude < 55f * 55f;      // se no finirebbe senza che nessuno lo veda
            if (u.arnese.HaPosato(out var dove))
            {
                Oggetto("pietra_muro", dove.position, dove.rotation * Vector3.forward);
                if (m_cose.Count > 0) m_pietre.Add(m_cose[m_cose.Count - 1]);
                u.colpi++;
                u.va = true;                       // la prossima va da un'altra parte: lo decide quando è girato verso la carriola
                if (u.colpi % 2 == 0) u.cambia = Time.time + Random.Range(6f, 13f);
                finito = u.colpi >= s_posti.Length;
            }
            u.lavora = !finito && c && Time.time >= u.cambia;
            u.arnese.Lavora = u.lavora;
            float voltato = u.arnese.Voltato;
            if (u.va && (voltato > 0.95f || (!u.lavora && voltato < 0.02f))) Prossima(u);
            Quaternion giro = Quaternion.LookRotation(Vector3.Slerp(u.lungo, -m_fuori, voltato)) * Quaternion.Euler(0f, GiroCarriola * u.fatti * voltato, 0f);
            if (finito && voltato < 0.02f) giro = Quaternion.LookRotation(Quaternion.AngleAxis(-70f * u.fatti, Vector3.up) * -m_fuori);      // finito: si gira a guardare la via
            u.w.transform.rotation = Quaternion.RotateTowards(u.w.transform.rotation, giro, 260f * Time.deltaTime);
            return true;
        }

        static void Cade(GameObject g)
        {
            if (g == null) return;
            g.layer = CrolloMuretti.Livello;
            g.AddComponent<BoxCollider>().size = new Vector3(0.25f, 0.14f, 0.19f);
            var rb = g.AddComponent<Rigidbody>();
            rb.mass = 8f;
            rb.linearVelocity = Random.insideUnitSphere * 1.5f;
            Object.Destroy(g, 30f);
        }

        // ---------------------------------------------------------------- il gregge
        static bool Pascolo(in Colture.Campo f, System.Random rng, System.Func<Vector3, bool> va)
        {
            const float Passo = 3f;
            const int N = 36;
            for (int i = 0; i < 8; i++)
            {
                Vector2 q = f.c.Punto(((float)rng.NextDouble() * 2f - 1f) * f.c.mezzoU * 0.7f, ((float)rng.NextDouble() * 2f - 1f) * f.c.mezzoV * 0.7f);
                var p = new Vector3(q.x, 0f, q.y);
                if (!va(p) || !f.Buono(p, 9f)) continue;
                // il campo in una griglia: chiederlo ogni volta costerebbe troppo
                var si = new bool[N * N];
                float x0 = p.x - N * Passo * 0.5f, z0 = p.z - N * Passo * 0.5f;
                int buone = 0;
                for (int z = 0; z < N; z++) for (int x = 0; x < N; x++) if (si[z * N + x] = f.Buono(new Vector3(x0 + (x + 0.5f) * Passo, 0f, z0 + (z + 0.5f) * Passo), 3.5f)) buone++;
                if (buone < 90) return false;      // troppo stretto per un gregge
                bool Dentro(Vector3 o)
                {
                    int x = Mathf.FloorToInt((o.x - x0) / Passo), z = Mathf.FloorToInt((o.z - z0) / Passo);
                    return x >= 0 && z >= 0 && x < N && z < N && si[z * N + x];
                }
                DettagliCampagna.Tronchi(p, N * Passo * 0.72f, false, s_alberi);
                var tronchi = s_alberi.ToArray();
                int quante = Cellulare.Attivo ? 7 : rng.Next(10, 17);
                Vector3 verso = Verso((float)rng.NextDouble() * 360f);
                float raggio = 1.5f + 0.95f * Mathf.Sqrt(quante) + 1.8f;
                for (int g = 0; g < 6 && !(Dentro(p + verso * raggio) && DagliAlberi(p + verso * raggio, 0.5f)); g++) verso = Quaternion.AngleAxis(60f, Vector3.up) * verso;
                Vector3 lui = Rilievo.A(p + verso * raggio);
                var gregge = Gregge.Nasce(Rilievo.A(p), lui, quante, rng.Next(), Dentro, tronchi);
                if (gregge == null) return false;
                var s = new Scenetta(Tipo.Gregge, Rilievo.A(p), verso) { m_gregge = gregge, m_sposta = Time.time + Random.Range(25f, 60f) };
                var u = s.Entra(s_vecchi, lui, -verso, rng, false, ArneseConti.Cosa.Bastone);
                u.meta = lui;
                s.m_dentro = Dentro;
                s.m_tronchi = tronchi;
                return true;
            }
            return false;
        }

        System.Func<Vector3, bool> m_dentro;
        Vector3[] m_tronchi;

        void AlPascolo(Uno u)
        {
            var t = u.w.transform;
            m_gregge.Pastore = t.position;
            if (Time.time >= m_sposta && !m_gregge.InFuga)
            {
                // le porta un po' più in là, dove c'è ancora erba
                m_sposta = Time.time + Random.Range(45f, 100f);
                for (int i = 0; i < 10; i++)
                {
                    Vector3 p = m_gregge.Meta + Verso(Random.Range(0f, 360f)) * Random.Range(9f, 17f);
                    if (!m_dentro(p) || !Sgombro(p, 1.2f)) continue;
                    m_gregge.Porta(Rilievo.A(p));
                    break;
                }
            }
            // sta dietro alle sue pecore, dalla parte da cui sono venute
            Vector3 d = Piano(t.position - m_gregge.Meta);
            float raggio = m_gregge.Raggio + 1.8f;
            if (!u.va && (d.magnitude > raggio + 2.5f || d.magnitude < raggio - 2.5f))
            {
                Vector3 dir = d.sqrMagnitude > 0.1f ? d.normalized : m_fuori;
                for (int i = 0; i < 8; i++)
                {
                    u.meta = m_gregge.Meta + Quaternion.AngleAxis((i + 1) / 2 * (i % 2 == 0 ? 30f : -30f), Vector3.up) * dir * raggio;
                    if (m_dentro(u.meta) && Sgombro(u.meta, 0.6f)) break;
                }
                u.va = true;
                u.cambia = Time.time + Random.Range(0.5f, 4f);      // prima si avviano loro
                u.scade = u.cambia + 30f;
            }
            if (u.va && Time.time >= u.cambia)
            {
                d = Piano(u.meta - t.position);
                if (d.magnitude > 0.5f && Time.time < u.scade) { Passo(u, d.magnitude > 3f ? u.ped.PathDirection(u.meta) : d, 0.9f); return; }
                u.va = false;
            }
            if (!u.va) Volta(u, m_gregge.Centro - t.position, 70f);
        }

        bool Sgombro(Vector3 p, float metri)
        {
            foreach (var o in m_tronchi) { float dx = o.x - p.x, dz = o.z - p.z, r = o.y + metri; if (dx * dx + dz * dz < r * r) return false; }
            return true;
        }

        // ---------------------------------------------------------------- per tutti
        /// <summary>Un po' lavora, un po' si riposa appoggiato a quello che ha in mano.</summary>
        void Turni(Uno u, float daL, float aL, float daR, float aR)
        {
            if (Time.time < u.cambia) return;
            u.lavora = !u.lavora;
            u.cambia = Time.time + (u.lavora ? Random.Range(daL, aL) : Random.Range(daR, aR));
            u.occhi = Time.time + 0.5f;
            if (u.lavora && m_tipo == Tipo.Ulivi)
            {
                // ricomincia da un altro ramo, restando sulla rete
                float g = u.fatti + Random.Range(-38f, 38f);
                u.meta = Rilievo.A(u.attorno + Verso(g) * 3.4f);
                u.va = true;
                u.scade = Time.time + 6f;
            }
        }

        static void Passo(Uno u, Vector3 verso, float svelto)
        {
            u.ped.IsWalkOn = true;
            u.ped.Frena(svelto);
            u.ped.Movement = Piano(verso).normalized;
        }

        /// <summary>Si gira da quella parte. Vero quando ci guarda già.</summary>
        static bool Volta(Uno u, Vector3 verso, float gradi)
        {
            verso = Piano(verso);
            var t = u.w.transform;
            if (verso.sqrMagnitude < 0.001f || Vector3.Angle(t.forward, verso) < 4f) return true;
            t.rotation = Quaternion.RotateTowards(t.rotation, Quaternion.LookRotation(verso), gradi * Time.deltaTime);
            return Vector3.Angle(t.forward, verso) < 12f;
        }

        /// <summary>Quello che fa a ogni fotogramma. Falso se ha appena lasciato la scena.</summary>
        bool Campagna(Uno u)
        {
            switch (m_tipo)
            {
                case Tipo.Ulivi: if (u.arnese != null) Batte(u); else Raccoglie(u); return true;
                case Tipo.Zappa: ZappaLaTerra(u); return true;
                case Tipo.Muretto: return AlMuro(u);
                default: AlPascolo(u); return true;
            }
        }

        /// <summary>Guarda quello che fa, non chi passa.</summary>
        bool Occupato(Uno u)
        {
            bool si = m_tipo == Tipo.Ulivi && u.arnese == null ? Random.value < 0.75f : u.lavora;
            if (m_tipo == Tipo.Gregge && Random.value < 0.5f)
            {
                u.ped.Guarda(m_gregge.Centro + Vector3.up * 0.4f, 3f);      // le sue pecore
                u.occhi = Time.time + Random.Range(2f, 5f);
                return true;
            }
            if (si) u.occhi = Time.time + 1.5f;
            return si;
        }

        /// <summary>Se ne va con calma: zappa e pertica le stende a terra, il bastone se lo porta.</summary>
        void PosaATerra(Uno u)
        {
            var t = u.w.transform;
            var che = u.arnese.Che;
            if (che == ArneseConti.Cosa.Bastone || che == ArneseConti.Cosa.Niente) return;
            Vector3 p = Rilievo.A(t.position + t.right * 0.5f) + Vector3.up * (che == ArneseConti.Cosa.Pietra ? 0.08f : 0.04f);
            var o = u.arnese.Appoggia(p, che == ArneseConti.Cosa.Pietra ? t.rotation : Quaternion.LookRotation(t.right, t.forward));
            if (o != null) m_cose.Add(o.gameObject); else u.arnese.Molla();
        }

        /// <summary>L'Ape delle olive: se qualcuno se la prende non è più della scena.</summary>
        void Mezzo()
        {
            if (m_ape == null || (m_ape.Driver == null && (m_ape.transform.position - m_apeDove).sqrMagnitude < 9f)) return;
            if (m_ape.Driver != null) foreach (var u in m_chi) if (u.ped != null && u.w != null) { u.ped.Guarda(m_ape.transform, 7f); u.occhi = Time.time + 7f; }
            ParkedVehicles.Abbandonata(m_ape);
            m_ape = null;
        }

        void ViaCampagna()
        {
            m_gregge?.Via();
            m_gregge = null;
            if (m_ape != null) Object.Destroy(m_ape.gameObject);
            m_ape = null;
        }
    }
}
