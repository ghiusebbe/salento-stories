using UnityEditor;
using UnityEngine;

namespace Salento.EditorTools
{
    /// <summary>
    /// Immagini più piccole solo su telefono (Android e iPhone): sul PC non cambia niente, e i PNG restano come sono.
    /// Su uno schermo da sei pollici, col mondo disegnato a 480 righe (Core/Cellulare.cs), la differenza non si vede; in
    /// memoria e nel pacchetto un'immagine dimezzata pesa un quarto.
    /// Gira dopo LandmarkImport e PersonaAnimator e parte dal limite che hanno deciso loro: può solo abbassarlo.
    /// Le insegne restano grandi uguali ma si comprimono: con misure qualsiasi (512 x 317) e le mipmap Unity non lo fa, e le teneva a
    /// 32 bit per pixel, 676 MB nel pacchetto dell'1/1/2027. A potenza di due sì; le proporzioni vere le dà World/MisureInsegne.cs.
    /// Le cartelle che qui non compaiono (personaggi, HUD, modelli) restano come sul PC: sono già piccole o si leggono.
    /// </summary>
    public class ImmaginiCellulare : AssetPostprocessor
    {
        const string R = "Assets/Salento/Resources/Salento/";
        static readonly string[] Telefoni = { "Android", "iPhone" };

        public override int GetPostprocessOrder() => 100;

        /// <summary>Da alzare quando cambiano le regole qui sotto: senza, Unity tiene le immagini già importate con quelle vecchie.</summary>
        public override uint GetVersion() => 3;

        void OnPreprocessTexture()
        {
            bool insegna = assetPath.StartsWith(R + "Insegne/");
            int lato = insegna ? Salento.World.MisureInsegne.Lato : Lato(assetPath);
            if (lato <= 0) return;
            var tx = (TextureImporter)assetImporter;
            // questa regola Unity non la tiene separata per piattaforma: si cambia solo quando si sta preparando il telefono.
            // In su e non alla più vicina: 512 x 180 a 128 righe perderebbe le scritte piccole
            var per = context.selectedBuildTarget;
            if (insegna && (per == BuildTarget.Android || per == BuildTarget.iOS)) tx.npotScale = TextureImporterNPOTScale.ToLarger;
            lato = Mathf.Min(lato, tx.maxTextureSize);
            foreach (var nome in Telefoni)
            {
                var ps = tx.GetPlatformTextureSettings(nome);
                ps.name = nome;
                ps.overridden = true;
                ps.maxTextureSize = lato;
                ps.format = insegna ? TextureImporterFormat.ASTC_6x6 : TextureImporterFormat.Automatic;
                ps.textureCompression = tx.textureCompression;
                tx.SetPlatformTextureSettings(ps);
            }
        }

        /// <summary>Lato massimo sul telefono; 0 = come sul PC.</summary>
        static int Lato(string path)
        {
            // le carte dei paesi per la minimappa: 2048 sul PC; nel riquadro della minimappa di un telefono ne bastano la metà
            if (path.StartsWith(R + "Minimappa/")) return 1024;
            // cartelli, targhe e scritte sull'asfalto: fogli pieni di caselle, a 512 una lettera resterebbe di 16 pixel
            if (path.StartsWith(R + "Textures/segnali")) return 0;
            // i fogli con cartelli, schermi e manifesti degli interni: si leggono a un metro dal naso
            if (path.StartsWith(R + "Textures/props/") && path.EndsWith("_fogli.png")) return 0;
            // la luce delle stanze (Tools/modelli/luce_mappa.py): ombre, non scritte
            if (path.StartsWith(R + "Textures/props/") && path.EndsWith("_luce.jpg")) return 1024;
            // muri, tetti, strade, facciate: 512 (le facciate alte 1024 diventano 256 x 512, come su PS2)
            if (path.StartsWith(R + "Textures/")) return 512;
            return 0;
        }
    }
}
