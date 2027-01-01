using System.Collections;
using UnityEngine;
using Salento.Core;
using Salento.World;

namespace Salento.Missions
{
    /// <summary>
    /// Il panino al banco: chi serve si sposta dove il bancone è libero, lo prende da sotto e lo porge; chi compra allunga la mano, lo prende dalla
    /// parte della carta e se ne va mangiando (Core/Panino.cs). Le misure le rilegge Tools/mangia_panino.py.
    /// </summary>
    public partial class Tabacchi
    {
        // nella stanza (x di lato, y su, z verso il fondo): fra la vetrina dei formaggi e la bilancia il piano è libero
        static readonly Vector3 PostoCompra = new Vector3(-0.46f, 0f, 0.80f), PostoServe = new Vector3(-0.20f, 0f, 2.12f);
        static readonly Vector3 Passaggio = new Vector3(-0.28f, 1.24f, 1.44f);           // dove il panino cambia mano
        static readonly Vector3 SottoBanco = new Vector3(-0.30f, 0.94f, 1.88f), SopraBanco = new Vector3(-0.29f, 1.24f, 1.78f);
        static readonly Vector3 MentreTorna = new Vector3(-0.28f, 1.20f, 1.92f);
        static readonly Vector3 PrimaDiTendere = new Vector3(-0.24f, 1.17f, 1.06f);     // la mano sale qui, davanti a lui, e poi va avanti: se no attraversa il bancone
        const float Scosta = 0.10f;                                     // chi lo porge lo tiene dall'altro capo
        const float ChinaServe = 30f, ChinaCompra = 24f;                // gradi di busto in avanti
        // istanti, in secondi: la mano sotto il banco, su, porta avanti, arriva la mano di chi compra, stringe, l'altro lascia, il braccio torna
        const float TSotto = 0.35f, TSu = 0.75f, TPorge = 1.15f, TTende = 0.70f, TArriva = 1.30f, TStringe = 1.48f, TLascia = 1.62f, TTorna = 2.35f;

        bool m_porge;                                 // finché dura non si rapina e non si compra altro

        static float Fra(float a, float b, float t) => Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(a, b, t));

        IEnumerator Porge(Ped io, Rapine.Banco banco)
        {
            m_porge = io.ColPanino = true;             // l'arma in tasca
            var lei = m_lei;
            bool Buono() => io != null && !io.IsDead && !io.ATerra && lei != null && !lei.IsDead && !lei.ATerra;
            Vector3 A(Vector3 p) => m_stanza.TransformPoint(p);
            Vector3 Piano(Vector3 p, Ped chi) { var q = A(p); q.y = chi.transform.position.y; return q; }
            Quaternion avanti = Quaternion.LookRotation(m_stanza.forward), indietro = Quaternion.LookRotation(-m_stanza.forward);

            var uno = StartCoroutine(io.Accostati(() => Piano(PostoCompra, io), () => avanti, Buono));
            var due = StartCoroutine(lei.Accostati(() => Piano(PostoServe, lei), () => indietro, Buono));
            yield return uno;
            yield return due;

            var (cosa, forme) = FormePanino();
            bool dato = false;
            bool Arrivato(Ped chi, Vector3 posto) => (Piano(posto, chi) - chi.transform.position).sqrMagnitude < 0.3f * 0.3f;
            if (Buono() && cosa != null && !(Arrivato(io, PostoCompra) && Arrivato(lei, PostoServe)))
            {
                // qualcosa era in mezzo: se lo ritrova in mano dov'è
                var chi = io.transform;
                Panino.Di(io).Tieni(chi.TransformPoint(0.15f, 1.2f, 0.4f), -chi.right, -chi.up, 1f, 1f, 0f);
                cosa.gameObject.SetActive(true);
                Panino.Di(io).Mangia(cosa, forme, banco.vita);
                dato = true;
            }
            else if (Buono() && cosa != null)
            {
                Panino suo = Panino.Di(lei), mio = Panino.Di(io);
                Vector3 asse = -m_stanza.right, su = m_stanza.up;
                for (float t = 0f; t < TTorna && Buono(); t += Time.deltaTime)
                {
                    // il panino lo porta chi serve, e quando l'altro l'ha stretto non si muove più finché non lo lascia
                    Vector3 p = A(Vector3.Lerp(Vector3.Lerp(SottoBanco, SopraBanco, Fra(TSotto, TSu, t)), Passaggio, Fra(TSu - 0.1f, TPorge, t)));
                    Vector3 sua = Vector3.Lerp(p, A(MentreTorna), Fra(TLascia, TLascia + 0.45f, t));      // lasciato il panino, la mano torna indietro alta
                    suo.Tieni(sua + asse * Scosta, asse, su, Fra(0f, TSotto, t) * (1f - Fra(TLascia + 0.34f, TTorna, t)), 1f - Fra(TStringe, TLascia, t), ChinaServe * Fra(TSu, TPorge, t) * (1f - Fra(TLascia, TTorna, t)));
                    if (!dato)
                    {
                        cosa.gameObject.SetActive(t > TSotto);          // prima è sotto il bancone, e non si vede
                        cosa.SetPositionAndRotation(p, Quaternion.LookRotation(-m_stanza.forward, asse));
                        Vector3 mia = Vector3.Lerp(A(PrimaDiTendere), p, Fra(TTende + 0.22f, TArriva, t));
                        mio.Tieni(mia, asse, -su, Fra(TTende, TTende + 0.38f, t), Fra(TArriva, TStringe, t), ChinaCompra * Fra(TTende + 0.1f, TArriva, t));
                        if (t >= TLascia)
                        {
                            dato = true;
                            mio.Mangia(cosa, forme, banco.vita);
                            Avvisa(banco.dopo, 4f);
                        }
                    }
                    yield return null;
                }
            }
            if (!dato)
            {
                // qualcosa li ha interrotti: è pagato lo stesso
                if (cosa != null) Destroy(cosa.gameObject);
                if (io != null) io.ColPanino = false;
                if (io != null && !io.IsDead) io.Health = Mathf.Min(io.MaxHealth, io.Health + banco.vita);
            }
            if (io != null) io.Lasciato();
            if (lei != null && !lei.IsDead)                            // torna alla cassa
                yield return lei.Accostati(() => Piano(PostoCassiera, lei), () => indietro, Buono);
            if (lei != null) lei.Lasciato();
            m_porge = false;
        }

        /// <summary>Un panino nuovo, incartato: un pezzo per ogni boccone, acceso uno alla volta.</summary>
        (Transform cosa, GameObject[] forme) FormePanino()
        {
            var lib = OsmTownBuilder.Lib(SalentoWorld.Instance.Materials);
            if (lib == null) return (null, null);
            var cosa = new GameObject("Panino").transform;
            cosa.SetParent(m_stanza, false);
            var forme = new GameObject[Panino.Bocconi + 2];
            for (int i = 0; i < forme.Length; i++)
            {
                var o = lib.CreaOggetto("panino_" + i, cosa)?.oggetto;
                if (o == null) continue;
                forme[i] = o.gameObject;
                forme[i].SetActive(i == 0);
            }
            cosa.gameObject.SetActive(false);
            return (cosa, forme);
        }
    }
}
