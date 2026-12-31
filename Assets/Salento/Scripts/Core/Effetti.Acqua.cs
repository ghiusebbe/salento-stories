using UnityEngine;

namespace Salento.Core
{
    /// <summary>L'acqua della lancia dei pompieri: le gocce attorno al getto, gli spruzzi dove batte e il vapore bianco di quello che si spegne.</summary>
    public static partial class Effetti
    {
        static ParticleSystem s_getto;

        /// <summary>Quanto è chiara l'acqua adesso: il particellare non sente le luci della scena, e di notte brillerebbe.</summary>
        public static Color LuceAcqua => Color.Lerp(new Color(0.95f, 0.98f, 1f), new Color(0.36f, 0.42f, 0.50f), Mathf.Clamp01(Shader.GetGlobalFloat("_SalentoLampade")));

        /// <summary>Le gocce che si staccano da un getto lanciato da "da" con velocità v0, finché tocca dopo "volo" secondi.</summary>
        public static void Getto(Vector3 da, Vector3 v0, float volo, ref float acc)
        {
            int n = Quanti(ref acc, 110f);
            if (n == 0 || !Vicino(da, 120f)) return;
            PreparaGetto();
            Color luce = LuceAcqua;
            for (int i = 0; i < n; i++)
            {
                float t = volo * 0.6f * Random.value;
                s_getto.Emit(new ParticleSystem.EmitParams
                {
                    position = da + v0 * t + Physics.gravity * (0.5f * t * t) + Random.insideUnitSphere * (0.03f + 0.18f * t),
                    velocity = v0 + Physics.gravity * t + Random.insideUnitSphere * 1.3f,
                    startSize = Random.Range(0.03f, 0.07f),
                    startLifetime = Mathf.Max(0.05f, volo - t),
                    startColor = new Color(luce.r, luce.g, luce.b, Random.Range(0.45f, 0.8f)),
                }, 1);
            }
        }

        /// <summary>Dove il getto batte: schizzi che rimbalzano e una nuvola d'acqua fine; se lì brucia, anche vapore che sale.</summary>
        public static void Battuta(Vector3 p, Vector3 verso, bool brucia, ref float acc)
        {
            int n = Quanti(ref acc, 45f);
            if (n == 0 || !Vicino(p, 120f)) return;
            PreparaGetto();
            Color luce = LuceAcqua;
            for (int i = 0; i < n; i++)
            {
                Vector3 via = Random.insideUnitSphere * 2.6f - verso * 0.6f;
                via.y = Random.Range(0.8f, 3.6f);
                s_getto.Emit(new ParticleSystem.EmitParams
                {
                    position = p + Random.insideUnitSphere * 0.35f,
                    velocity = via,
                    startSize = Random.Range(0.03f, 0.06f),
                    startLifetime = Random.Range(0.3f, 0.6f),
                    startColor = new Color(luce.r, luce.g, luce.b, 0.7f),
                }, 1);
                float caso = Random.value;
                if (caso < 0.22f)
                    Fumo(p + Random.insideUnitSphere * 0.5f, verso * 0.8f + Vector3.up * Random.Range(0.4f, 1.2f), Random.Range(1.1f, 1.7f), Random.Range(0.5f, 0.9f),
                         new Color(luce.r, luce.g, luce.b, 0.34f));
                else if (brucia && caso < 0.42f)
                    Fumo(p + Random.insideUnitSphere * 0.6f, Vector3.up * Random.Range(1.6f, 2.6f), Random.Range(2.4f, 3.6f), Random.Range(2.2f, 3.4f),
                         new Color(luce.r * 0.96f, luce.g * 0.95f, luce.b * 0.94f, 0.6f));
            }
        }

        /// <summary>Il vapore di quello che è stato bagnato: bianco, rado, sempre meno. forza da 0 a 1.</summary>
        public static void Vapore(Vector3 pos, float forza, ref float acc)
        {
            forza = Mathf.Clamp01(forza);
            int n = Quanti(ref acc, Mathf.Lerp(1f, 6f, forza));
            if (n == 0 || !Vicino(pos)) return;
            Prepara();
            Color luce = LuceAcqua;
            for (int i = 0; i < n; i++)
            {
                float g = Random.Range(0.78f, 0.90f);
                Fumo(pos + Random.insideUnitSphere * 0.5f, Vector3.up * Random.Range(0.9f, 1.6f), Random.Range(1.8f, 3f) * Mathf.Lerp(0.6f, 1f, forza), Random.Range(2.4f, 3.6f),
                     new Color(luce.r * g, luce.g * g, luce.b * g, Mathf.Lerp(0.15f, 0.5f, forza)));
            }
        }

        static void PreparaGetto()
        {
            Prepara();
            if (s_getto != null) return;
            s_getto = Crea("Getto", "goccia", false, 500, false);
            var main = s_getto.main;
            main.gravityModifier = 1f;
            var r = s_getto.GetComponent<ParticleSystemRenderer>();
            r.renderMode = ParticleSystemRenderMode.Stretch;
            r.velocityScale = 0.03f;
            r.lengthScale = 1.4f;
            r.sharedMaterial.renderQueue = 3007;
        }
    }
}
