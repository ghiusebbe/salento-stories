using System;
using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Quanto è larga e alta davvero un'insegna. Sul telefono le immagini delle insegne sono portate a potenza di due, se no Unity
    /// non le comprime (Editor/ImmaginiCellulare.cs), e le misure della texture non sono più quelle del disegno: 512 x 317 diventa
    /// 512 x 512. Quelle vere stanno in un elenco scritto a ogni costruzione del gioco (Editor/MisureInsegneEditor.cs).
    /// Chi ha bisogno delle proporzioni di un'insegna le chiede qui, non a tex.width e tex.height.
    /// </summary>
    public static class MisureInsegne
    {
        public const string Risorsa = "Salento/misure_insegne";
        /// <summary>Lato massimo di un'insegna nel gioco: si guarda da lontano, più grande non serve.</summary>
        public const int Lato = 512;

        [Serializable] public class Voce { public string nome; public int larga, alta; }
        [Serializable] public class Elenco { public List<Voce> insegne = new List<Voce>(); }

        static Dictionary<string, Voce> s_voci;

        /// <summary>Le misure, in pixel, che l'insegna ha sul PC: il disegno, ridotto se passa <see cref="Lato"/>.</summary>
        public static Vector2Int Di(string nome, Texture2D tex)
        {
#if UNITY_EDITOR
            // nell'editor le insegne cambiano di continuo: si guarda il disegno, qualunque sia la piattaforma scelta
            var imp = UnityEditor.AssetImporter.GetAtPath(UnityEditor.AssetDatabase.GetAssetPath(tex)) as UnityEditor.TextureImporter;
            if (imp != null)
            {
                imp.GetSourceTextureWidthAndHeight(out int w, out int h);
                if (w > 0 && h > 0) return Ridotta(w, h);
            }
#else
            if (s_voci == null) Leggi();
            if (s_voci.TryGetValue(nome, out var v)) return new Vector2Int(v.larga, v.alta);
#endif
            return new Vector2Int(Mathf.Max(1, tex.width), Mathf.Max(1, tex.height));
        }

        public static Vector2Int Ridotta(int w, int h)
        {
            float k = Mathf.Min(1f, Lato / (float)Mathf.Max(w, h));
            return new Vector2Int(Mathf.Max(1, Mathf.RoundToInt(w * k)), Mathf.Max(1, Mathf.RoundToInt(h * k)));
        }

        static void Leggi()
        {
            s_voci = new Dictionary<string, Voce>(StringComparer.OrdinalIgnoreCase);
            var ta = Resources.Load<TextAsset>(Risorsa);
            if (ta == null) { Debug.LogWarning("[Salento] Manca l'elenco delle misure delle insegne: sul telefono possono uscire schiacciate"); return; }
            try
            {
                foreach (var v in JsonUtility.FromJson<Elenco>(ta.text).insegne)
                    if (v != null && !string.IsNullOrEmpty(v.nome) && v.larga > 0 && v.alta > 0) s_voci[v.nome] = v;
            }
            catch (Exception e) { Debug.LogWarning("[Salento] Misure delle insegne illeggibili: " + e.Message); }
            Resources.UnloadAsset(ta);
        }
    }
}
