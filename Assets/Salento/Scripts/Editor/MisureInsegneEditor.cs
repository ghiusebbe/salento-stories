using System;
using System.IO;
using Salento.World;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Salento.EditorTools
{
    /// <summary>
    /// Prima di ogni costruzione del gioco scrive quanto sono larghe e alte le insegne (Resources/Salento/misure_insegne.json):
    /// sul telefono le loro immagini sono a potenza di due e il gioco non può più leggerlo da lì (World/MisureInsegne.cs).
    /// Il file si rifà ogni volta e non sta in git. Se non si riesce a scriverlo la costruzione si ferma: un pacchetto con
    /// tutte le insegne schiacciate non serve.
    /// </summary>
    public class MisureInsegneEditor : IPreprocessBuildWithReport
    {
        const string Cartella = "Assets/Salento/Resources/Salento/Insegne";
        const string Uscita = "Assets/Salento/Resources/" + MisureInsegne.Risorsa + ".json";

        public int callbackOrder => -10;

        public void OnPreprocessBuild(BuildReport report)
        {
            var elenco = new MisureInsegne.Elenco();
            foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Cartella }))
            {
                string percorso = AssetDatabase.GUIDToAssetPath(guid);
                if (!(AssetImporter.GetAtPath(percorso) is TextureImporter imp)) continue;
                imp.GetSourceTextureWidthAndHeight(out int w, out int h);
                if (w <= 0 || h <= 0) throw new BuildFailedException("Insegna senza misure: " + percorso);
                var m = MisureInsegne.Ridotta(w, h);
                elenco.insegne.Add(new MisureInsegne.Voce { nome = Path.GetFileNameWithoutExtension(percorso), larga = m.x, alta = m.y });
            }
            if (elenco.insegne.Count == 0) throw new BuildFailedException("Nessuna insegna trovata in " + Cartella);
            elenco.insegne.Sort((a, b) => string.CompareOrdinal(a.nome, b.nome));
            File.WriteAllText(Uscita, JsonUtility.ToJson(elenco));
            AssetDatabase.ImportAsset(Uscita, ImportAssetOptions.ForceUpdate);
            Debug.Log($"[Costruzione] misure delle insegne: {elenco.insegne.Count} in {Uscita}");
        }
    }
}
