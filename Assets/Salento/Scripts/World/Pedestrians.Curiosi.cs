using Salento.Core;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Il passante e quello che succede per strada: un clacson, un incidente, i jet della base, i fuochi. Uno si scansa, uno dà un'occhiata e tira dritto,
    /// uno si avvicina a guardare, uno tira fuori il telefono e riprende. Ognuno coi suoi tempi: mai tutti insieme e mai tutti uguali.
    /// Chi fa succedere le cose chiama Clacson, Incidente o Cielo; qui si decide chi se ne accorge.
    /// </summary>
    public partial class SalentoWalker
    {
        const int CuriosiMax = 6;           // quanti si fermano per lo stesso fatto: una scena, non un'adunata

        Transform m_fattoChi;
        Vector3 m_fattoDove;
        float m_fattoDa, m_fattoDura;       // quando se ne accorge (0 = niente) e quanto lo guarda
        float m_assisteFino, m_arrivaEntro, m_vicino, m_riprendeDa;
        bool m_resta, m_riprende, m_faGesto;
        static float s_ultimoUrto = -10f, s_ultimoCielo = -10f, s_ultimaVoce = -100f, s_ultimaLite = -100f, s_primoColpo = -10f;
        static int s_colpi;

        bool Sveglio => enabled && m_ped != null && !m_ped.IsDead && !m_ped.IsInCraft && !m_ped.ATerra && !m_ped.IsSwimming && !InFuga && Time.time >= m_coverUntil;

        /// <summary>Si accorge di una cosa fra un attimo. resta: si ferma a guardarla (arrivando a 'vicino' metri), se no le dà un'occhiata.</summary>
        void Nota(Transform chi, Vector3 dove, float fra, float secondi, bool resta = false, float vicino = 0f, bool riprende = false)
        {
            if (Scenetta != null) { m_ped.Guarda(dove, secondi); return; }      // chi sta seduto o lavora ci butta un occhio e basta
            resta &= !m_riparo.HasValue && !SiBagna;              // sotto la pioggia non ci si ferma in mezzo alla strada
            if (Time.time < m_assisteFino && !resta) return;      // sta già guardando qualcosa di meglio
            m_fattoChi = chi;
            m_fattoDove = dove;
            m_fattoDa = Time.time + fra;
            m_fattoDura = secondi;
            m_resta = resta;
            m_vicino = vicino;
            m_riprende = riprende && m_ped.DestraLibera && !m_ped.Armato;
        }

        /// <summary>C'è qualcuno che suona: qualche passante lì vicino si ferma ad ascoltare per un po', mai più di 'quanti' insieme.</summary>
        public static void Ascolta(Transform chi, float entro, int quanti)
        {
            SalentoWalker uno = null;
            int fermi = 0, visti = 0;
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++)
            {
                var w = gente[i];
                if (w == null || w.transform == chi) continue;
                if (w.m_fattoChi == chi && Time.time < w.m_assisteFino) { fermi++; continue; }
                if (!w.Libero || (w.transform.position - chi.position).sqrMagnitude > entro * entro) continue;
                if (Random.Range(0, ++visti) == 0) uno = w;
            }
            if (uno != null && fermi < quanti) uno.Nota(chi, chi.position, 0.2f, Random.Range(8f, 20f), true, Random.Range(2.6f, 3.6f));
        }

        /// <summary>Un colpo di clacson. Chi è davanti al muso si toglie, chi è attorno si gira; a chi insiste qualcuno risponde.</summary>
        public static void Clacson(Car auto, bool chiGioca)
        {
            if (auto == null) return;
            Animali.Spavento(auto.transform.position, 14f);
            Vector3 qui = auto.transform.position, avanti = Flat(auto.transform.forward).normalized, destra = Vector3.Cross(Vector3.up, avanti);
            if (chiGioca)
            {
                if (Time.time - s_primoColpo > 7f) { s_primoColpo = Time.time; s_colpi = 0; }
                s_colpi++;
            }
            bool insiste = chiGioca && s_colpi >= 4 && Time.time - s_ultimaLite > 15f;
            float meno = 11f;
            SalentoWalker stufo = null;
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++)
            {
                var w = gente[i];
                if (w == null || !w.Sveglio) continue;
                Vector3 d = w.transform.position - qui;
                if (Mathf.Abs(d.y) > 4f) continue;
                d.y = 0f;
                float lontano = d.magnitude, lungo = Vector3.Dot(avanti, d), lato = Vector3.Dot(destra, d);
                if (lontano > 18f) continue;
                if (lungo > 0f && lungo < auto.BodySize.z * 0.5f + 9f && Mathf.Abs(lato) < auto.HalfWidth + 0.9f)
                {
                    // ce l'ha con lui: sobbalza e si toglie di mezzo, dalla parte in cui fa prima
                    w.Chiacchiera?.Lascia(w);
                    w.SmetteDiGuardare();
                    w.m_ped.Movenze?.Botta(avanti, 7f, 0f);
                    w.m_ped.Guarda(auto.transform, 1.6f);
                    w.m_pauseUntil = 0f;
                    w.m_dest = w.transform.position + destra * ((lato < 0f ? -1f : 1f) * (auto.HalfWidth + 2.2f - Mathf.Abs(lato)));
                    w.m_giveUpAt = Time.time + 2.5f;
                    w.m_fleeUntil = Mathf.Max(w.m_fleeUntil, Time.time + 0.9f);
                    if (chiGioca && Random.value < 0.4f) Voce(w, SalentoChatter.DiceClacson);
                    continue;
                }
                if (lontano < meno) { meno = lontano; stufo = w; }
                if (Random.value < Mathf.Lerp(0.85f, 0.25f, lontano / 18f)) w.Nota(auto.transform, qui, Random.Range(0.12f, 0.5f), Random.Range(0.8f, 1.8f));
            }
            if (!insiste || stufo == null) return;
            s_ultimaLite = Time.time;
            s_colpi = 0;
            stufo.Chiacchiera?.Lascia(stufo);
            stufo.SmetteDiGuardare();
            stufo.m_dest = null;
            stufo.m_pauseUntil = Time.time + 4f;
            stufo.m_ped.IsTalking = false;
            stufo.Stand();
            stufo.m_ped.VoltaVerso(qui - stufo.transform.position);
            stufo.m_ped.Guarda(auto.transform, 4f);
            stufo.m_protestaA = 0f;
            stufo.m_ped.Gesto(Gesti.Per("Protesta", stufo.m_ped.Donna), 0f, 0.35f);
            s_ultimaVoce = Time.time;
            SalentoChatter.DiceClacson(stufo.m_ped);
        }

        /// <summary>Un botto fra macchine, o contro un muro. forza: da 0 a 1.</summary>
        public static void Incidente(Vector3 dove, Transform chi, float forza)
        {
            if (Time.time - s_ultimoUrto < 1.5f || Ped.Instance == null || (Ped.Instance.transform.position - dove).sqrMagnitude > 80f * 80f) return;
            s_ultimoUrto = Time.time;
            Animali.Spavento(dove, Mathf.Lerp(18f, 45f, forza));
            float raggio = Mathf.Lerp(20f, 42f, forza), quanti = Mathf.Lerp(0.15f, 0.55f, forza);
            int fermi = 0, telefoni = 0;
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++) if (gente[i] != null && Time.time < gente[i].m_assisteFino) fermi++;
            for (int i = 0; i < gente.Count; i++)
            {
                var w = gente[i];
                if (w == null || !w.Sveglio) continue;
                Vector3 d = w.transform.position - dove;
                if (Mathf.Abs(d.y) > 5f) continue;
                d.y = 0f;
                float lontano = d.magnitude;
                if (lontano > raggio) continue;
                float fra = 0.1f + lontano * 0.006f + Random.Range(0f, 0.35f);
                if (lontano < 12f) w.m_ped.Movenze?.Botta(d, Mathf.Lerp(8f, 3f, lontano / 12f) * (0.5f + forza), 0f);
                if (fermi >= CuriosiMax || Random.value > quanti) { w.Nota(chi, dove, fra, Random.Range(1.5f, 3.5f)); continue; }
                fermi++;
                bool riprende = telefoni < 2 && Random.value < 0.35f;
                if (riprende) telefoni++;
                w.Nota(chi, dove, fra, Random.Range(6f, 9f) + 5f * forza, true, Random.Range(6f, 9f), riprende);
                if (forza > 0.25f && Random.value < 0.5f) Voce(w, SalentoChatter.DiceIncidente);
            }
        }

        /// <summary>Qualcosa in cielo che si sente e si vede da lontano: tutti alzano gli occhi, qualcuno si ferma, uno o due riprendono. fuochi: se no sono aerei.</summary>
        public static void Cielo(Transform chi, Vector3 dove, float secondi, bool fuochi)
        {
            if (Time.time - s_ultimoCielo < 2.5f) return;
            s_ultimoCielo = Time.time;
            int telefoni = 0;
            var gente = PedestrianManager.Passanti;
            for (int i = 0; i < gente.Count; i++) if (gente[i] != null && gente[i].m_riprende && Time.time < gente[i].m_assisteFino) telefoni++;
            for (int i = 0; i < gente.Count; i++)
            {
                var w = gente[i];
                if (w == null || !w.Sveglio || Time.time < w.m_assisteFino || w.m_fattoDa > 0f) continue;
                float caso = Random.value, fra = Random.Range(0.1f, 1.6f);
                if (caso > 0.8f) continue;                       // c'è chi ci è abituato
                bool resta = caso < (fuochi ? 0.5f : 0.3f), riprende = resta && telefoni < 3 && Random.value < 0.35f;
                if (riprende) telefoni++;
                w.Nota(chi, dove, fra, secondi * Random.Range(0.6f, 1.1f), resta, 0f, riprende);
                if (resta && Random.value < 0.3f) Voce(w, fuochi ? SalentoChatter.DiceFuochi : (System.Action<Ped>)SalentoChatter.DiceAerei);
            }
        }

        /// <summary>Una voce sola per volta, e solo se chi gioca è lì a sentirla.</summary>
        static void Voce(SalentoWalker w, System.Action<Ped> dice)
        {
            if (Time.time - s_ultimaVoce < 6f || Ped.Instance == null || (Ped.Instance.transform.position - w.transform.position).sqrMagnitude > 20f * 20f) return;
            s_ultimaVoce = Time.time;
            dice(w.m_ped);
        }

        void SmetteDiGuardare()
        {
            m_fattoDa = m_assisteFino = 0f;
            m_riprende = false;
            if (m_ped.Riprende) m_ped.Riprende = false;
        }

        Vector3 DovE => m_fattoChi != null ? m_fattoChi.position + Vector3.up * 0.6f : m_fattoDove;

        /// <summary>Quello che sta guardando. Vero se per adesso fa solo questo.</summary>
        bool Assiste(bool scappa)
        {
            if (scappa) { if (m_fattoDa > 0f || m_assisteFino > 0f) SmetteDiGuardare(); return false; }
            if (m_fattoDa > 0f && Time.time >= m_fattoDa)
            {
                m_fattoDa = 0f;
                m_prossimaOcchiata = Time.time + m_fattoDura + 1f;
                if (!m_resta)
                {
                    if (m_fattoChi != null) m_ped.Guarda(m_fattoChi, m_fattoDura); else m_ped.Guarda(m_fattoDove, m_fattoDura);
                    return false;
                }
                Chiacchiera?.Lascia(this);
                m_ped.IsTalking = false;
                m_dest = null;
                m_arrivaEntro = Time.time + 6f;
                m_assisteFino = Time.time + m_fattoDura;
                m_riprendeDa = Time.time + Random.Range(0.8f, 1.8f);
                m_faGesto = !m_riprende;
            }
            if (m_assisteFino <= 0f) return false;
            Vector3 d = Flat(DovE - transform.position);
            // finito, o se n'è andato chi si guardava: via per la propria strada
            if (Time.time >= m_assisteFino || (m_vicino > 0f && d.sqrMagnitude > 45f * 45f))
            {
                SmetteDiGuardare();
                Riparte(Random.Range(0.3f, 1.2f));
                return false;
            }
            m_ped.Guarda(DovE, 0.5f);
            if (m_vicino > 0f && Time.time < m_arrivaEntro && d.magnitude > m_vicino && !m_ped.Riprende)
            {
                m_ped.IsWalkOn = true;
                m_ped.IsRunOn = false;
                m_ped.Movement = Scansa(m_ped.PathDirection(transform.position + d.normalized * (d.magnitude - m_vicino + 0.5f)));
                m_ped.Heading = Vector3.zero;
                m_riprendeDa = Mathf.Max(m_riprendeDa, Time.time + 0.5f);
                return true;
            }
            m_arrivaEntro = 0f;                                  // arrivato: da qui non si muove più
            Stand();
            if (d.sqrMagnitude > 0.5f && Vector3.Angle(d, transform.forward) > 20f) m_ped.VoltaVerso(d);
            if (Time.time >= m_riprendeDa)
            {
                if (m_riprende && !m_ped.Riprende) m_ped.Riprende = true;
                if (m_faGesto && m_vicino > 0f) { m_faGesto = false; m_ped.Gesto("Guarda", 0f, 0.35f); }
            }
            return true;
        }
    }
}
