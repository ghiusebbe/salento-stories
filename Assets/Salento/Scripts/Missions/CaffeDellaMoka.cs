using System.Collections;
using UnityEngine;
using Salento.Core;
using Salento.World;

namespace Salento.Missions
{
    /// <summary>
    /// Il caffè a casa: ci si accosta ai fornelli, si prende la moka per il manico, si versa nella tazzina che sta sul marmo, si rimette la moka sul
    /// fuoco e si beve (Core/Spuntino.cs). Moka e tazzina sono oggetti del gioco, non della stanza: qui si mettono a posto e si rimettono.
    /// Pose e tempi li rilegge Tools/mangia_panino.py (moka): cambiati qui, si rilancia e si guarda.
    /// </summary>
    public class CaffeDellaMoka
    {
        // ---- coordinate del piano di cucina (x a destra di chi beve, y dal piano, z verso il muro): dove si stringono moka e tazzina
        static readonly Vector3 SulFuoco = new Vector3(-0.208f, 0.1035f, 0.22f), SulMarmo = new Vector3(0f, 0.0425f, 0.19f);
        static readonly Vector3 Versando = new Vector3(0.143f, 0.180f, 0.19f);      // la moka inclinata: il becco sta sopra la tazzina
        static readonly Vector3 Becco = new Vector3(0.150f, 0.055f, 0f);            // dal manico, coi versi della moka (x verso il becco)
        static readonly Vector3 Scansa = new Vector3(0.12f, 0.17f, 0.02f);          // lasciata la moka la mano gira al largo, se no passa dentro la tazzina
        const float RaggioManico = 0.011f, Pende = 48f, ChinaMoka = 30f, ChinaVersa = 24f, ChinaTazza = 30f, Su = 0.07f;
        // istanti, in secondi: la mano sul manico, stringe, la moka è sopra la tazzina, esce il caffè, smette, è di nuovo sul fuoco, la lascia, la mano sulla tazzina, stringe
        const float MPrende = 0.65f, MStringe = 0.85f, MSopra = 1.60f, MVersa = 1.95f, MSmette = 2.95f, MTorna = 4.05f, MLascia = 4.25f, MTazza = 5.00f, MFine = 5.18f;

        readonly AlBanco.Banco m_piano;      // rispetto alla stanza
        readonly Transform m_stanza, m_moka, m_filo;
        Transform m_tazza, m_piatto;

        /// <summary>Finché dura non si fa altro in casa.</summary>
        public bool InCorso { get; private set; }

        /// <param name="piano">Il piano di cucina, con le misure della stanza.</param>
        public CaffeDellaMoka(Transform stanza, AlBanco.Banco piano)
        {
            m_stanza = stanza;
            m_piano = piano;
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            m_moka = lib.CreaOggetto("moka", stanza)?.oggetto;
            m_filo = lib.CreaOggetto("caffe_filo", stanza)?.oggetto;
            if (m_filo != null) m_filo.gameObject.SetActive(false);
            Apparecchia();
        }

        static float Fra(float a, float b, float t) => Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(a, b, t));
        Vector3 Sul(Vector3 p) => m_piano.A(p + Vector3.up * m_piano.alto);      // dal piano alla stanza

        /// <summary>La moka sul fuoco, e sul marmo una tazzina vuota col suo piattino.</summary>
        void Apparecchia()
        {
            if (m_moka != null) { m_moka.localPosition = Sul(SulFuoco); m_moka.localRotation = m_piano.verso * Quaternion.Euler(0f, 180f, 0f); }
            if (m_filo != null) m_filo.gameObject.SetActive(false);
            if (m_tazza != null) Object.Destroy(m_tazza.gameObject);
            if (m_piatto != null) Object.Destroy(m_piatto.gameObject);
            m_tazza = AlBanco.Forme(Cibo.Tazzina).cosa;
            if (m_tazza == null) return;
            m_tazza.SetParent(m_stanza, false);
            m_tazza.localPosition = Sul(SulMarmo);
            m_tazza.localRotation = m_piano.verso;
            m_tazza.GetComponent<Liquido>().Livello = 0f;
            m_tazza.gameObject.SetActive(true);
            m_piatto = m_tazza.Find(AlBanco.Piatto);
            if (m_piatto != null) m_piatto.SetParent(m_stanza, true);
        }

        /// <summary>Se lo versa e se lo beve. finito: quando l'ha mandato giù. Se non arriva ai fornelli se lo ritrova in mano dov'è; se lo buttano a terra, niente caffè.</summary>
        public IEnumerator Fai(MonoBehaviour regia, Ped io, System.Action finito)
        {
            InCorso = true;
            io.ColCibo = true;
            Apparecchia();
            // da qui in poi nel mondo
            var b = new AlBanco.Banco { origine = m_stanza.TransformPoint(m_piano.origine), verso = m_stanza.rotation * m_piano.verso, alto = m_piano.alto, largo = m_piano.largo };
            Vector3 A(Vector3 p) => b.A(p + Vector3.up * b.alto);
            Vector3 posto = b.A(AlBanco.PostoCompra), su = Vector3.up, sinistra = b.verso * Vector3.left;
            Vector3 Piano() { var p = posto; p.y = io.transform.position.y; return p; }
            bool Buono() => io != null && !io.IsDead && !io.ATerra;
            bool Arrivato() => (Piano() - io.transform.position).sqrMagnitude < 0.3f * 0.3f;
            yield return regia.StartCoroutine(io.Accostati(Piano, () => b.verso, Buono));

            bool fatto = false;
            if (Buono() && Arrivato() && m_moka != null && m_tazza != null)
            {
                var mio = Spuntino.Di(io);
                var caffe = m_tazza.GetComponent<Liquido>();
                Vector3 fuoco = A(SulFuoco), marmo = A(SulMarmo);
                bool versa = false, posata = false;
                float t = 0f;
                for (; t < MFine && Buono() && Arrivato(); t += Time.deltaTime)
                {
                    float sopra = Fra(MStringe, MSopra, t) * (1f - Fra(MSmette + 0.15f, MTorna, t));
                    float g = Pende * Fra(MSopra - 0.15f, MVersa, t) * (1f - Fra(MSmette - 0.1f, MSmette + 0.35f, t)) * Mathf.Deg2Rad;
                    Vector3 moka = Vector3.Lerp(fuoco, A(Versando), sopra) + su * (Su * Mathf.Sin(Mathf.PI * sopra));
                    Vector3 asse = su * Mathf.Cos(g) + sinistra * Mathf.Sin(g), palmo = sinistra * Mathf.Cos(g) - su * Mathf.Sin(g);
                    m_moka.SetPositionAndRotation(moka, Quaternion.LookRotation(Vector3.Cross(palmo, asse), asse));
                    if (t < MLascia)
                    {
                        Vector3 mano = Vector3.Lerp(b.A(AlBanco.PrimaDiTendere), moka, Fra(0.25f, MPrende, t));
                        float china = Mathf.Lerp(ChinaMoka, ChinaVersa, sopra) * Fra(0.1f, MPrende, t);
                        mio.Tieni(mano, asse, palmo, RaggioManico, Fra(0f, 0.38f, t), Fra(MPrende, MStringe, t) * (1f - Fra(MTorna, MLascia, t)), china);
                    }
                    else
                    {
                        Vector3 mano = Vector3.Lerp(Vector3.Lerp(fuoco, A(Scansa), Fra(MLascia, MLascia + 0.42f, t)), marmo, Fra(MLascia + 0.30f, MTazza, t));
                        mio.Tieni(mano, su, sinistra, Cibo.Tazzina.Raggio, 1f, Fra(MTazza, MFine, t), Mathf.Lerp(ChinaMoka, ChinaTazza, Fra(MLascia, MTazza, t)));
                    }
                    if (t > MVersa && !versa) { versa = true; SalentoAudio.PlayVersa(marmo); }
                    if (t > MTorna && !posata) { posata = true; SalentoAudio.PlayTocco(fuoco); }
                    caffe.Livello = Mathf.InverseLerp(MVersa, MSmette, t);
                    Filo(t > MVersa && t < MSmette, marmo);
                    yield return null;
                }
                Filo(false, marmo);
                if (t >= MFine && Buono())
                {
                    fatto = true;
                    mio.Mangia(Cibo.Tazzina, m_tazza, null, 0f, marmo, finito);
                }
            }
            if (!fatto)
            {
                Apparecchia();               // la moka non resta per aria
                if (io != null) io.ColCibo = false;
                if (Buono()) AlBanco.InMano(io, Cibo.Tazzina, 0f, finito);      // qualcosa in mezzo: se lo beve dov'è
            }
            if (io != null) io.Lasciato();
            while (io != null && io.ColCibo) yield return null;
            yield return null;
            Apparecchia();                   // la tazzina torna pulita sul piattino, anche se l'ha portata via
            InCorso = false;
        }

        /// <summary>Il filo di caffè dal becco della moka alla tazzina.</summary>
        void Filo(bool esce, Vector3 tazza)
        {
            if (m_filo == null) return;
            m_filo.gameObject.SetActive(esce);
            if (!esce) return;
            Vector3 da = m_moka.TransformPoint(Becco);
            m_filo.SetPositionAndRotation(da, Quaternion.identity);
            m_filo.localScale = new Vector3(1f, Mathf.Max(0.01f, da.y - tazza.y + 0.005f), 1f);
        }
    }
}
