using System.Collections;
using UnityEngine;
using Salento.Core;
using Salento.World;

namespace Salento.Missions
{
    /// <summary>
    /// Comprare al banco qualcosa da mandare giù. <see cref="Porge"/>: chi serve prende l'incarto da sotto il banco e lo porge, chi compra allunga la
    /// mano, lo prende dalla parte della carta e se ne va mangiando (panino, pasticciotto). <see cref="Posa"/>: il barista si gira a preparare il
    /// caffè, posa il bicchiere o la tazzina sul marmo, e chi compra lo prende da lì. Poi fa tutto Core/Spuntino.cs. A casa: CaffeDellaMoka.cs.
    /// Pose e tempi li rilegge Tools/mangia_panino.py: cambiati qui, si rilancia e si guarda.
    /// </summary>
    public static class AlBanco
    {
        /// <summary>Un punto del bancone dove si serve: origine sul pavimento, sul filo davanti, e si guarda verso chi serve.</summary>
        public struct Banco
        {
            public Vector3 origine;
            public Quaternion verso;
            public float alto, largo;        // il piano dal pavimento, e quanto è profondo il bancone
            public Vector3? macchina;        // dove si mette chi prepara il caffè, girato verso il fondo; null = dov'è già
            public Vector3 A(Vector3 p) => origine + verso * p;
        }

        // ---- coordinate del bancone (x a destra di chi compra, y dal pavimento, z verso chi serve)
        internal static readonly Vector3 PostoCompra = new Vector3(-0.18f, 0f, -0.32f);
        const float ServeX = 0.08f, ServeDietro = 0.32f, ServeArriva = 1.00f;      // chi serve sta 32 cm dietro al bancone; se è profondo si stringe di più
        static readonly Vector3 Passaggio = new Vector3(0f, 1.21f, 0.32f);         // dove l'incarto cambia mano
        static readonly Vector3 SottoBanco = new Vector3(-0.02f, 0.94f, 0.78f), SopraBanco = new Vector3(-0.01f, 1.21f, 0.66f);
        static readonly Vector3 MentreTorna = new Vector3(0f, 1.18f, 0.80f);
        internal static readonly Vector3 PrimaDiTendere = new Vector3(0.04f, 1.14f, -0.06f);     // la mano sale qui, davanti a lui, e poi va avanti: se no attraversa il bancone
        const float Scosta = 0.10f;                                     // chi lo porge lo tiene dall'altro capo
        const float ChinaServe = 30f, ChinaCompra = 24f;                // gradi di busto in avanti
        // istanti, in secondi: la mano sotto il banco, su, porta avanti, arriva la mano di chi compra, stringe, l'altro lascia, il braccio torna
        const float TSotto = 0.35f, TSu = 0.75f, TPorge = 1.15f, TTende = 0.70f, TArriva = 1.30f, TStringe = 1.48f, TLascia = 1.62f, TTorna = 2.35f;

        // ---- il bicchiere: dove si posa (y dal piano, z in parti della profondità del bancone), come lo porta il barista (coi versi suoi), quanto sta girato alla macchina
        static readonly Vector3 Marmo = new Vector3(0f, 0.0425f, 0.42f);      // la tazzina sul piattino sta alla stessa altezza
        static readonly Vector3 Macchina = new Vector3(0.16f, 1.10f, 0.46f), Porta = new Vector3(0.14f, 1.13f, 0.34f);
        static readonly Vector3 PoiTorna = new Vector3(-0.19f, 1.16f, 0.07f);      // dal filo dietro del bancone: la mano se ne torna di lato, non contro la pancia
        const float PosaDietro = 0.21f, Prepara = 1.30f, ChinaPosa = 44f, ChinaPrende = 36f;
        const float PPosa = 0.60f, PApre = 0.76f, PVia = 1.15f, PGiu = 1.60f, PTende = 0.70f, PArriva = 1.35f, PStringe = 1.52f;

        static Transform s_vuoto, s_piatto;  // l'ultimo bicchiere rimasto sul banco, o la tazzina col suo piattino
        static Ped s_serve;                  // chi sta servendo: finché non è tornato al suo posto non si ricomincia, se no il suo posto si perde

        public static bool Occupato(Ped chi) => s_serve != null && s_serve == chi;

        static float Fra(float a, float b, float t) => Mathf.SmoothStep(0f, 1f, Mathf.InverseLerp(a, b, t));
        static bool Vivo(Ped p) => p != null && !p.IsDead && !p.ATerra;
        static Vector3 Piano(Vector3 p, Ped chi) { p.y = chi.transform.position.y; return p; }
        static bool Arrivato(Ped chi, Vector3 posto) => (Piano(posto, chi) - chi.transform.position).sqrMagnitude < 0.3f * 0.3f;
        static Vector3 PostoServe(in Banco b, bool posa) => b.A(new Vector3(ServeX, 0f, posa ? b.largo + PosaDietro : Mathf.Min(b.largo + ServeDietro, Mathf.Max(ServeArriva, b.largo + 0.20f))));

        /// <summary>L'incarto passato di mano. dato: quando ce l'ha in mano; finito: quando l'ha mandato giù. Se qualcosa li interrompe è pagato lo stesso.</summary>
        public static IEnumerator Porge(MonoBehaviour regia, Ped io, Ped lei, Banco b, Cibo cibo, float vita, System.Action dato, System.Action finito)
        {
            io.ColCibo = true;             // l'arma in tasca
            s_serve = lei;
            bool Buono() => Vivo(io) && Vivo(lei);
            Quaternion avanti = b.verso, indietro = b.verso * Quaternion.Euler(0f, 180f, 0f);
            Vector3 casa = lei.transform.position, compra = b.A(PostoCompra), serve = PostoServe(b, false);
            Quaternion casaVerso = lei.transform.rotation;
            var uno = regia.StartCoroutine(io.Accostati(() => Piano(compra, io), () => avanti, Buono));
            var due = regia.StartCoroutine(lei.Accostati(() => Piano(serve, lei), () => indietro, Buono));
            yield return uno;
            yield return due;

            Vector3 sotto = b.A(new Vector3(SottoBanco.x, SottoBanco.y, Mathf.Max(SottoBanco.z, b.largo + 0.08f)));      // mai dentro un bancone profondo
            bool fatto = false;
            var (cosa, forme) = Buono() && Arrivato(io, compra) && Arrivato(lei, serve) ? Forme(cibo) : (null, null);
            if (cosa != null)
            {
                Spuntino suo = Spuntino.Di(lei), mio = Spuntino.Di(io);
                Vector3 asse = b.verso * Vector3.left, su = Vector3.up;
                for (float t = 0f; t < TTorna && Buono(); t += Time.deltaTime)
                {
                    // l'incarto lo porta chi serve, e quando l'altro l'ha stretto non si muove più finché non lo lascia
                    Vector3 p = Vector3.Lerp(Vector3.Lerp(sotto, b.A(SopraBanco), Fra(TSotto, TSu, t)), b.A(Passaggio), Fra(TSu - 0.1f, TPorge, t));
                    Vector3 sua = Vector3.Lerp(p, b.A(MentreTorna), Fra(TLascia, TLascia + 0.45f, t));      // lasciato l'incarto, la mano torna indietro alta
                    suo.Tieni(sua + asse * Scosta, asse, su, cibo.Raggio, Fra(0f, TSotto, t) * (1f - Fra(TLascia + 0.34f, TTorna, t)), 1f - Fra(TStringe, TLascia, t), ChinaServe * Fra(TSu, TPorge, t) * (1f - Fra(TLascia, TTorna, t)));
                    if (!fatto)
                    {
                        cosa.gameObject.SetActive(t > TSotto);          // prima è sotto il bancone, e non si vede
                        cosa.SetPositionAndRotation(p, Quaternion.LookRotation(b.verso * Vector3.back, asse));
                        Vector3 mia = Vector3.Lerp(b.A(PrimaDiTendere), p, Fra(TTende + 0.22f, TArriva, t));
                        mio.Tieni(mia, asse, -su, cibo.Raggio, Fra(TTende, TTende + 0.38f, t), Fra(TArriva, TStringe, t), ChinaCompra * Fra(TTende + 0.1f, TArriva, t));
                        if (t >= TLascia)
                        {
                            fatto = true;
                            mio.Mangia(cibo, cosa, forme, vita, null, finito);
                            dato?.Invoke();
                        }
                    }
                    yield return null;
                }
            }
            yield return Congeda(regia, io, lei, cibo, vita, fatto, cosa, dato, finito, casa, casaVerso);
        }

        /// <summary>Il barista prepara, posa sul marmo, e chi compra prende da lì.</summary>
        public static IEnumerator Posa(MonoBehaviour regia, Ped io, Ped lui, Banco b, Cibo cibo, float vita, System.Action dato, System.Action finito)
        {
            io.ColCibo = true;
            s_serve = lui;
            Sparecchia();
            bool Buono() => Vivo(io) && Vivo(lui);
            Quaternion avanti = b.verso, indietro = b.verso * Quaternion.Euler(0f, 180f, 0f);
            Vector3 casa = lui.transform.position, compra = b.A(PostoCompra), serve = PostoServe(b, true), su = Vector3.up;
            Quaternion casaVerso = lui.transform.rotation;
            Transform piatto = null;
            bool pronto = false;
            IEnumerator Viene() { yield return io.Accostati(() => Piano(compra, io), () => avanti, Buono); pronto = true; }
            var uno = regia.StartCoroutine(Viene());
            Vector3 prepara = b.macchina ?? casa;
            yield return regia.StartCoroutine(lui.Accostati(() => Piano(prepara, lui), () => avanti, Buono));

            bool fatto = false;
            var (cosa, forme) = Buono() ? Forme(cibo) : (null, null);
            if (cosa != null)
            {
                Spuntino suo = Spuntino.Di(lui), mio = Spuntino.Di(io);
                // girato di spalle: tende la mano alla macchina, si sente versare, e si rigira col bicchiere pieno
                void InMano(Vector3 dove, float peso, float china)
                {
                    Vector3 p = lui.transform.TransformPoint(dove);
                    suo.Tieni(p, su, -lui.transform.right, cibo.Raggio, peso, 1f, china);
                    cosa.SetPositionAndRotation(p, lui.transform.rotation);
                }
                SalentoAudio.PlayVersa(lui.transform.position + su * 1.1f);
                for (float t = 0f; t < Prepara && Buono(); t += Time.deltaTime)
                {
                    InMano(Vector3.Lerp(Macchina, Porta, Fra(Prepara - 0.4f, Prepara, t)), Fra(0f, 0.4f, t), 0f);
                    cosa.gameObject.SetActive(t > 0.5f);
                    yield return null;
                }
                bool girato = false;
                IEnumerator Gira() { yield return lui.Accostati(() => Piano(serve, lui), () => indietro, Buono); girato = true; }
                regia.StartCoroutine(Gira());
                while (!(girato && pronto) && Buono()) { InMano(Porta, 1f, 0f); yield return null; }
                Appoggiato(lui, true);
                yield return uno;

                if (Buono() && Arrivato(io, compra) && Arrivato(lui, serve))
                {
                    Vector3 marmo = b.A(new Vector3(Marmo.x, b.alto + Marmo.y, Marmo.z * b.largo)), porta = lui.transform.TransformPoint(Porta);
                    bool toccato = false;
                    for (float t = 0f; t < PStringe && Buono(); t += Time.deltaTime)
                    {
                        Posando(suo, lui, b, cibo, marmo, porta, t, out Vector3 dove);
                        if (t < PPosa) cosa.SetPositionAndRotation(dove, lui.transform.rotation);
                        else if (!toccato) { toccato = true; cosa.SetPositionAndRotation(marmo, avanti); SalentoAudio.PlayTocco(marmo); }
                        Vector3 mia = Vector3.Lerp(b.A(PrimaDiTendere), marmo, Fra(PTende + 0.22f, PArriva, t));
                        mio.Tieni(mia, su, b.verso * Vector3.left, cibo.Raggio, Fra(PTende, PTende + 0.38f, t), Fra(PArriva, PStringe, t), Spuntino.Sporge(ChinaPrende, Marmo.z * b.largo - PostoCompra.z) * Fra(PTende + 0.1f, PArriva, t));
                        yield return null;
                    }
                    if (Buono())
                    {
                        fatto = true;
                        s_vuoto = cosa;
                        s_piatto = piatto = cosa.Find(Piatto);
                        if (piatto != null) piatto.SetParent(null, true);      // il piattino resta lì
                        mio.Mangia(cibo, cosa, forme, vita, marmo, finito);
                        dato?.Invoke();
                        for (float t = PStringe; t < PGiu && Buono(); t += Time.deltaTime) { Posando(suo, lui, b, cibo, marmo, porta, t, out _); yield return null; }
                    }
                }
            }
            else yield return uno;
            Appoggiato(lui, false);
            yield return Congeda(regia, io, lui, cibo, vita, fatto, cosa, dato, finito, casa, casaVerso);

            // il vuoto resta sul banco finché non ci si allontana
            bool Resta(Transform t) => t != null && (t.parent != null || io != null && (io.transform.position - t.position).sqrMagnitude < 6f * 6f);
            while (fatto && (Resta(cosa) || Resta(piatto))) yield return new WaitForSeconds(0.5f);
            if (fatto && cosa != null) Object.Destroy(cosa.gameObject);
            if (piatto != null) Object.Destroy(piatto.gameObject);
        }

        /// <summary>La mano del barista: porta il bicchiere sul marmo, si apre, torna indietro e scende.</summary>
        static void Posando(Spuntino suo, Ped lui, in Banco b, Cibo cibo, Vector3 marmo, Vector3 porta, float t, out Vector3 dove)
        {
            dove = Vector3.Lerp(porta, marmo, Fra(0f, PPosa, t)) + Vector3.up * (0.05f * Mathf.Sin(Mathf.PI * Mathf.Clamp01(t / PPosa)));
            Vector3 mano = Vector3.Lerp(dove, b.A(PoiTorna + Vector3.forward * b.largo), Fra(PApre, PVia, t));
            suo.Tieni(mano, Vector3.up, b.verso * Vector3.right, cibo.Raggio, 1f - Fra(PVia - 0.1f, PGiu, t), 1f - Fra(PPosa, PApre, t), Spuntino.Sporge(ChinaPosa, b.largo * (1f - Marmo.z) + PosaDietro) * Fra(0f, PPosa, t) * (1f - Fra(PApre, PGiu - 0.2f, t)));
        }

        /// <summary>Per posare sta a ridosso del bancone, più vicino di quanto è largo il suo ingombro: per quel momento il bancone non lo respinge.</summary>
        static void Appoggiato(Ped chi, bool si)
        {
            var cc = chi != null && !chi.IsDead ? chi.GetComponent<CharacterController>() : null;
            if (cc != null) cc.enabled = !si;
        }

        static void Sparecchia()
        {
            if (s_vuoto != null && s_vuoto.parent == null) Object.Destroy(s_vuoto.gameObject);
            if (s_piatto != null) Object.Destroy(s_piatto.gameObject);
            s_vuoto = s_piatto = null;
        }

        static IEnumerator Congeda(MonoBehaviour regia, Ped io, Ped lei, Cibo cibo, float vita, bool fatto, Transform cosa, System.Action dato, System.Action finito, Vector3 casa, Quaternion casaVerso)
        {
            if (!fatto)
            {
                if (cosa != null) Object.Destroy(cosa.gameObject);
                if (Vivo(io)) { InMano(io, cibo, vita, finito); dato?.Invoke(); }
                else if (io != null) io.ColCibo = false;
            }
            if (io != null) io.Lasciato();
            if (Vivo(lei)) yield return lei.Accostati(() => casa, () => casaVerso, () => Vivo(lei));      // torna al suo posto
            if (lei != null) lei.Lasciato();
            s_serve = null;
        }

        /// <summary>Dove non c'è chi serve (un chiosco), o se qualcosa era in mezzo: se lo ritrova in mano dov'è.</summary>
        public static void InMano(Ped io, Cibo cibo, float vita, System.Action finito)
        {
            var (cosa, forme) = Forme(cibo);
            if (cosa == null)
            {
                io.ColCibo = false;
                io.Health = Mathf.Min(io.MaxHealth, io.Health + vita);
                finito?.Invoke();
                return;
            }
            var t = io.transform;
            cosa.gameObject.SetActive(true);
            var piatto = cosa.Find(Piatto);
            if (piatto != null) piatto.gameObject.SetActive(false);
            Spuntino.Di(io).Tieni(t.TransformPoint(0.15f, 1.15f, 0.36f), cibo.Beve ? t.up : -t.right, cibo.Beve ? -t.right : -t.up, cibo.Raggio, 1f, 1f, 0f);
            Spuntino.Di(io).Mangia(cibo, cosa, forme, vita, null, finito);
        }

        internal const string Piatto = "piattino";

        /// <summary>Una porzione nuova, spenta: un pezzo per ogni boccone, acceso uno alla volta; oppure il bicchiere pieno, o la tazzina sul piattino.</summary>
        internal static (Transform cosa, GameObject[] forme) Forme(Cibo cibo)
        {
            var mats = SalentoWorld.Instance != null ? SalentoWorld.Instance.Materials : null;
            var lib = mats != null ? OsmTownBuilder.Lib(mats) : null;
            if (lib == null) return (null, null);
            var cosa = new GameObject(cibo.Prop).transform;
            cosa.gameObject.SetActive(false);
            if (cibo.Beve)
            {
                lib.CreaOggetto(cibo.Prop, cosa);
                var ghiaccio = lib.CreaOggetto(cibo.Prop + "_cubetti", cosa)?.oggetto;
                cosa.gameObject.AddComponent<Liquido>().Prepara(mats.Get(cibo.Prop + "_dentro", cibo.Colore, 0.55f), ghiaccio, cibo.Vaso);
                if (cibo.Piattino)
                {
                    var piatto = lib.CreaOggetto(cibo.Prop + "_" + Piatto, cosa)?.oggetto;
                    if (piatto != null) piatto.name = Piatto;
                }
                return (cosa, null);
            }
            var forme = new GameObject[cibo.Bocconi + 2];
            for (int i = 0; i < forme.Length; i++)
            {
                var o = lib.CreaOggetto(cibo.Prop + "_" + i, cosa)?.oggetto;
                if (o == null) continue;
                forme[i] = o.gameObject;
                forme[i].SetActive(i == 0);
            }
            return (cosa, forme);
        }
    }
}
