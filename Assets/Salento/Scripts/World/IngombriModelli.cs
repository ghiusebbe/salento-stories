using System;
using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Quali monumenti hanno un modello 3D e quanto è grande la loro pianta, letti da un elenco scritto quando si
    /// costruisce il gioco (Editor/IngombriModelliEditor.cs). Senza l'elenco, per saperlo si caricavano all'avvio i
    /// modelli di tutti i monumenti del Salento (200 MB) e poi si buttavano via.
    /// Nell'editor l'elenco non si usa mai: lì i modelli cambiano di continuo e si misurano dal vero, come prima.
    /// </summary>
    public static class IngombriModelli
    {
        public const string Risorsa = "Salento/ingombri_modelli";

        [Serializable] public class Voce { public string nome; public bool misura; public Vector3 min, max; }
        [Serializable] public class Elenco { public List<Voce> modelli = new List<Voce>(); }

        static Dictionary<string, Voce> s_voci;
        static bool s_letto;

        static Dictionary<string, Voce> Voci
        {
            get
            {
                if (s_letto) return s_voci;
                s_letto = true;
                s_voci = null;
                if (Application.isEditor) return null;
                var ta = Resources.Load<TextAsset>(Risorsa);
                if (ta == null) return null;
                try
                {
                    var elenco = JsonUtility.FromJson<Elenco>(ta.text);
                    if (elenco == null || elenco.modelli == null || elenco.modelli.Count == 0) return null;
                    var voci = new Dictionary<string, Voce>(StringComparer.OrdinalIgnoreCase);
                    foreach (var v in elenco.modelli)
                        if (v != null && !string.IsNullOrEmpty(v.nome)) voci[v.nome] = v;
                    s_voci = voci;
                }
                catch (Exception e) { Debug.LogWarning("[Salento] Elenco dei modelli illeggibile, si misurano dal vero: " + e.Message); }
                return s_voci;
            }
        }

        /// <summary>C'è l'elenco: si può rispondere senza caricare nessun modello.</summary>
        public static bool Pronto => Voci != null;

        /// <summary>Il modello con questo nome esiste (solo se <see cref="Pronto"/>).</summary>
        public static bool Esiste(string nome) => Voci != null && !string.IsNullOrEmpty(nome) && Voci.ContainsKey(nome);

        /// <summary>La pianta del modello, dall'elenco. Falso se il modello non c'è o non ha pezzi da misurare.</summary>
        public static bool Trova(string nome, out Vector3 min, out Vector3 max)
        {
            min = max = Vector3.zero;
            if (Voci == null || string.IsNullOrEmpty(nome) || !Voci.TryGetValue(nome, out var v) || !v.misura) return false;
            min = v.min; max = v.max;
            return true;
        }

        /// <summary>Misura la scatola del modello nelle sue coordinate: il pezzo _LOD0 dei modelli esportati,
        /// tutti i pezzi (meno quello di collisione) dei prefab fatti a mano. La usano il gioco e l'elenco: una formula sola.</summary>
        public static bool Misura(GameObject prefab, out Bounds b)
        {
            b = new Bounds();
            if (prefab == null) return false;
            bool trovato = false, haLod = false;
            var pezzi = prefab.GetComponentsInChildren<MeshFilter>();
            foreach (var mf in pezzi) haLod |= mf.name.EndsWith("_LOD0");
            foreach (var mf in pezzi)
            {
                if (mf.sharedMesh == null || (haLod ? !mf.name.EndsWith("_LOD0") : mf.name.EndsWith("_collider"))) continue;
                var mb = mf.sharedMesh.bounds;
                var tr = prefab.transform.worldToLocalMatrix * mf.transform.localToWorldMatrix;
                for (int i = 0; i < 8; i++)
                {
                    var q = tr.MultiplyPoint3x4(mb.center + Vector3.Scale(mb.extents,
                        new Vector3((i & 1) == 0 ? -1 : 1, (i & 2) == 0 ? -1 : 1, (i & 4) == 0 ? -1 : 1)));
                    if (trovato) b.Encapsulate(q); else { b = new Bounds(q, Vector3.zero); trovato = true; }
                }
            }
            return trovato;
        }
    }
}
