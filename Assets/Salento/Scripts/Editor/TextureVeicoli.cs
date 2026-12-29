using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEditor.Build;
using UnityEditor.Build.Reporting;
using UnityEngine;

namespace Salento.EditorTools
{
    /// <summary>
    /// Le immagini chiuse dentro gli FBX dei veicoli (Modelli/veicoli_esterni.py) Unity non le usa finché non vengono
    /// estratte: senza, in gioco spariscono gomme, paraurti, livree, fari e cerchi (restano tutti bianchi, specie nelle
    /// build nel cloud dove erano state estratte solo 6 auto su 75). Gira anche da solo prima di ogni costruzione.
    /// </summary>
    public static class TextureVeicoli
    {
        const string Veicoli = "Assets/Salento/Resources/Salento/Veicoli", Uscita = "Assets/Salento/Modelli/TextureVeicoli";

        [MenuItem("Salento/Veicoli: estrai le texture dai modelli")]
        public static void Estrai() => Esegui(false);

        public static void EstraiMancanti() => Esegui(true);

        static void Esegui(bool soloMancanti)
        {
            var estratti = new List<(string fbx, string cartella)>();
            foreach (var guid in AssetDatabase.FindAssets("t:Model", new[] { Veicoli }))
            {
                string fbx = AssetDatabase.GUIDToAssetPath(guid);
                string cartella = Uscita + "/" + Path.GetFileNameWithoutExtension(fbx);
                var imp = AssetImporter.GetAtPath(fbx) as ModelImporter;
                if (imp == null) continue;
                if (soloMancanti && Directory.Exists(cartella) && imp.GetExternalObjectMap().Count > 0) continue;
                if (imp.ExtractTextures(cartella))
                    estratti.Add((fbx, cartella));
                else if (soloMancanti && Directory.Exists(cartella) && imp.GetExternalObjectMap().Count == 0)
                    estratti.Add((fbx, cartella));   // PNG già presenti nella cartella ma non ancora ricollegati nel .meta
            }
            if (estratti.Count == 0) return;

            AssetDatabase.Refresh();
            int totale = 0;
            AssetDatabase.StartAssetEditing();
            try
            {
                foreach (var (fbx, cartella) in estratti)
                {
                    var imp = AssetImporter.GetAtPath(fbx) as ModelImporter;
                    if (imp == null) continue;
                    int n = 0;
                    foreach (var t in AssetDatabase.FindAssets("t:Texture2D", new[] { cartella }))
                    {
                        var tex = AssetDatabase.LoadAssetAtPath<Texture2D>(AssetDatabase.GUIDToAssetPath(t));
                        if (tex == null) continue;
                        imp.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Texture2D), tex.name), tex);
                        n++;
                    }
                    if (n > 0)
                    {
                        imp.SaveAndReimport();
                        totale += n;
                    }
                }
            }
            finally
            {
                AssetDatabase.StopAssetEditing();
            }
            AssetDatabase.Refresh();
            Debug.Log($"[Salento] Texture veicoli: estratti/ricollegati {estratti.Count} modelli ({totale} immagini)");
        }
    }

    /// <summary>Prima di costruire l'eseguibile o l'APK (anche nel cloud), estrae le texture dei veicoli che ancora mancano.</summary>
    public class TextureVeicoliPreBuild : IPreprocessBuildWithReport
    {
        public int callbackOrder => -10;   // prima di VariantiShader (0), così i materiali hanno già le texture collegate

        public void OnPreprocessBuild(BuildReport report) => TextureVeicoli.EstraiMancanti();
    }
}
