using System;
using System.Collections.Generic;
using System.IO;
using Salento.Core;
using UnityEngine;

namespace Salento.EditorTools
{
    /// <summary>
    /// La testa di Uccio ha il volume dei suoi capelli dentro il modello. Qui, quando Unity importa i suoi vestiti, si aggiunge la forma
    /// "Corpo_Cranio" (la testa senza capelli, da cranio_uccio.json che scrive Tools/tagli_in_gioco.py) e, sotto l'osso della testa, il punto
    /// "Taglio" dove Core/Taglio.cs appende ciocche e barbe: le loro misure sono quelle di uccio.fbx a riposo, e il punto le porta al posto giusto
    /// in ogni vestito. I punti si riconoscono da dove stanno: se il modello cambia e non si ritrovano, lo dice la Console e Uccio resta coi suoi capelli.
    /// Cambiato il cranio, si alza il numero in "userData: cranio N" nei .meta di uccio*.fbx: così si reimportano solo quelli.
    /// </summary>
    static class CranioUccio
    {
        const string Dati = "Assets/Salento/Scripts/Editor/cranio_uccio.json";
        const float Vicino = 0.0003f;

        [Serializable] class Vestito { public string id; public float x, y, z; }
        [Serializable] class Cranio { public Vestito[] vestiti; public float[] punti; }

        public static bool Suo(string file)
        {
            string n = Path.GetFileNameWithoutExtension(file);
            return n == "uccio" || n.StartsWith("uccio_", StringComparison.Ordinal);
        }

        public static void Aggiungi(GameObject modello, string file)
        {
            if (!File.Exists(Dati)) return;
            var c = JsonUtility.FromJson<Cranio>(File.ReadAllText(Dati));
            int quanti = c.punti.Length / 6;
            // prima lo scarto del suo vestito, poi gli altri: un vestito nuovo può tenere la testa come uno di quelli che ci sono già
            string nome = Path.GetFileNameWithoutExtension(file);
            Array.Sort(c.vestiti, (a, b) => (b.id == nome).CompareTo(a.id == nome));
            foreach (var r in modello.GetComponentsInChildren<SkinnedMeshRenderer>(true))
            {
                int osso = Array.FindIndex(r.bones, b => b != null && b.name == "DEF-head");
                if (osso < 0 || r.sharedMesh == null) continue;
                var mesh = r.sharedMesh;
                var v = mesh.vertices;
                int trovati = Cerca(c, v, out var porta, out var chi);
                if (trovati < quanti * 9 / 10) continue;
                if (trovati < quanti) Debug.LogWarning($"[Salento] {file}: del cranio di Uccio mancano {quanti - trovati} punti su {quanti}");

                var sposta = new Vector3[v.Length];
                for (int i = 0; i < v.Length; i++)
                    if (chi[i] >= 0) { int k = chi[i] * 6 + 3; sposta[i] = porta.MultiplyVector(new Vector3(c.punti[k], c.punti[k + 1], c.punti[k + 2])); }
                mesh.AddBlendShapeFrame(Taglio.Cranio, 100f, sposta, null, null);

                var punto = new GameObject(Taglio.Punto).transform;
                punto.SetParent(r.bones[osso], false);
                Matrix4x4 m = mesh.bindposes[osso] * porta;
                punto.localPosition = m.GetColumn(3);
                punto.localRotation = m.rotation;
                punto.localScale = m.lossyScale;
                return;
            }
            Debug.LogWarning($"[Salento] {file}: la testa non è quella di uccio.fbx, tagli e barbe qui non si vedranno (Tools/barbe_capelli.py --solo base, poi Tools/tagli_in_gioco.py)");
        }

        /// <summary>Come si passa dalle misure del cranio ai punti del modello (verso degli assi, scala, scarto del vestito): vale la prova che ne ritrova di più.</summary>
        static int Cerca(Cranio c, Vector3[] v, out Matrix4x4 porta, out int[] chi)
        {
            porta = Matrix4x4.identity;
            chi = null;
            int meglio = 0, quanti = c.punti.Length / 6;
            foreach (float scala in new[] { 1f, 100f, 0.01f })
            {
                float lato = scala * 0.002f;
                Vector3Int Casella(Vector3 p) => new Vector3Int(Mathf.FloorToInt(p.x / lato), Mathf.FloorToInt(p.y / lato), Mathf.FloorToInt(p.z / lato));
                var caselle = new Dictionary<Vector3Int, List<int>>();
                for (int i = 0; i < v.Length; i++)
                {
                    var q = Casella(v[i]);
                    if (!caselle.TryGetValue(q, out var l)) caselle[q] = l = new List<int>();
                    l.Add(i);
                }
                foreach (var giro in Giri())
                    foreach (var s in c.vestiti)
                    {
                        var m = Matrix4x4.TRS(Vector3.zero, giro, Vector3.one * scala) * Matrix4x4.Translate(new Vector3(s.x, s.y, s.z));
                        var suoi = new int[v.Length];
                        for (int i = 0; i < suoi.Length; i++) suoi[i] = -1;
                        int trovati = 0;
                        for (int k = 0; k < quanti; k++)
                        {
                            if (k == 40 && trovati < 20) break;         // verso sbagliato: inutile provarli tutti
                            Vector3 p = m.MultiplyPoint3x4(new Vector3(c.punti[k * 6], c.punti[k * 6 + 1], c.punti[k * 6 + 2]));
                            var q = Casella(p);
                            bool visto = false;
                            for (int x = -1; x <= 1; x++) for (int y = -1; y <= 1; y++) for (int z = -1; z <= 1; z++)
                                if (caselle.TryGetValue(q + new Vector3Int(x, y, z), out var l))
                                    foreach (int i in l)                // dove finisce una texture i punti sono doppi: si muovono tutti
                                        if ((v[i] - p).sqrMagnitude < Vicino * Vicino * scala * scala) { suoi[i] = k; visto = true; }
                            if (visto) trovati++;
                        }
                        if (trovati > meglio) { meglio = trovati; porta = m; chi = suoi; }
                        if (meglio == quanti) return meglio;
                    }
            }
            return meglio;
        }

        static IEnumerable<Quaternion> Giri()
        {
            yield return Quaternion.identity;
            var assi = new[] { Vector3.right, Vector3.left, Vector3.up, Vector3.down, Vector3.forward, Vector3.back };
            foreach (var z in assi) foreach (var y in assi)
                if (Mathf.Abs(Vector3.Dot(z, y)) < 0.5f && !(z == Vector3.forward && y == Vector3.up)) yield return Quaternion.LookRotation(z, y);
        }
    }
}
