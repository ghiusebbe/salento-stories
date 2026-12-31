using System;
using System.Collections.Generic;
using System.IO;
using Salento.World;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Salento.EditorTools
{
    /// <summary>
    /// Prima di ogni costruzione del gioco scrive l'elenco dei modelli dei monumenti con la loro pianta
    /// (Resources/Salento/ingombri_modelli.json): il gioco costruito lo legge al posto di caricare tutti i modelli
    /// all'avvio (World/IngombriModelli.cs). Il file si rifà ogni volta e non sta in git.
    /// Se qualcosa va storto il file si toglie, e il gioco misura i modelli dal vero come ha sempre fatto.
    /// </summary>
    public class IngombriModelliEditor : IPreprocessBuildWithReport
    {
        const string Cartella = "Assets/Salento/Resources/Salento/Landmarks";
        const string File = "Assets/Salento/Resources/" + IngombriModelli.Risorsa + ".json";

        public int callbackOrder => -10;

        public void OnPreprocessBuild(BuildReport report) => Scrivi();

        [MenuItem("Salento/Avanzate/Scrivi l'elenco dei modelli dei monumenti")]
        public static void Scrivi()
        {
            try
            {
                var elenco = new IngombriModelli.Elenco();
                var visti = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
                var percorsi = new List<string>();
                foreach (string guid in AssetDatabase.FindAssets("t:GameObject", new[] { Cartella }))
                    percorsi.Add(AssetDatabase.GUIDToAssetPath(guid));
                // prima i prefab: se c'è anche un modello con lo stesso nome, il gioco prende il prefab
                percorsi.Sort((a, b) =>
                {
                    int pa = a.EndsWith(".prefab", StringComparison.OrdinalIgnoreCase) ? 0 : 1, pb = b.EndsWith(".prefab", StringComparison.OrdinalIgnoreCase) ? 0 : 1;
                    return pa != pb ? pa.CompareTo(pb) : string.CompareOrdinal(a, b);
                });
                foreach (string percorso in percorsi)
                {
                    string nome = percorso.Substring(Cartella.Length + 1);
                    int punto = nome.LastIndexOf('.');
                    if (punto > 0) nome = nome.Substring(0, punto);
                    if (!visti.Add(nome)) continue;
                    var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(percorso);
                    if (prefab == null) continue;
                    var voce = new IngombriModelli.Voce { nome = nome };
                    if (IngombriModelli.Misura(prefab, out var b)) { voce.misura = true; voce.min = b.min; voce.max = b.max; }
                    elenco.modelli.Add(voce);
                }
                if (elenco.modelli.Count == 0) throw new Exception("nessun modello trovato in " + Cartella);
                System.IO.File.WriteAllText(File, JsonUtility.ToJson(elenco, true));
                AssetDatabase.ImportAsset(File, ImportAssetOptions.ForceUpdate);
                Debug.Log($"[Costruzione] elenco dei modelli dei monumenti: {elenco.modelli.Count} in {File}");
            }
            catch (Exception e)
            {
                Debug.LogWarning("[Costruzione] elenco dei modelli non scritto, il gioco li misurerà all'avvio: " + e.Message);
                if (System.IO.File.Exists(File)) AssetDatabase.DeleteAsset(File);
            }
        }
    }
}
