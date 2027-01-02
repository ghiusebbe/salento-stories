using System.Collections.Generic;
using System.IO;
using System.Text;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Gli animali che si disegnano a decine (piccioni, pecore): ogni fotogramma di ogni mossa è una mesh già pronta, da disegnare in instancing. Le scrivono
    /// Tools/modelli/animali.py e Tools/modelli/gregge.py, in Resources/Salento/animali.
    /// </summary>
    internal static class FormePronte
    {
        public class Mossa
        {
            public Mesh[] forme;
            public bool gira;
            public float alSecondo, velocita;

            public Mesh A(float t)
            {
                int k = (int)(Mathf.Max(0f, t) * alSecondo);
                return forme[gira ? k % forme.Length : Mathf.Min(k, forme.Length - 1)];
            }
        }

        /// <summary>I corpi del file (il piccione ne ha due: a terra e in volo), ognuno con le sue mosse. Vuoto se il file non c'è.</summary>
        public static List<Dictionary<string, Mossa>> Leggi(string animale)
        {
            var tutti = new List<Dictionary<string, Mossa>>();
            var f = Resources.Load<TextAsset>("Salento/animali/" + animale);
            if (f == null) return tutti;
            using var r = new BinaryReader(new MemoryStream(f.bytes));
            if (Encoding.ASCII.GetString(r.ReadBytes(4)) != "PICC") return tutti;
            int corpi = r.ReadByte();
            for (int c = 0; c < corpi; c++)
            {
                var corpo = new Dictionary<string, Mossa>();
                tutti.Add(corpo);
                int nv = r.ReadUInt16(), nt = r.ReadUInt16();
                var uv = new Vector2[nv];
                for (int i = 0; i < nv; i++) uv[i] = new Vector2(r.ReadSingle(), r.ReadSingle());
                var t = new int[nt * 3];
                for (int i = 0; i < t.Length; i++) t[i] = r.ReadUInt16();
                int mosse = r.ReadByte();
                for (int m = 0; m < mosse; m++)
                {
                    string nome = Encoding.UTF8.GetString(r.ReadBytes(r.ReadByte()));
                    var x = new Mossa { gira = r.ReadByte() != 0, alSecondo = r.ReadSingle(), velocita = r.ReadSingle() };
                    x.forme = new Mesh[r.ReadUInt16()];
                    for (int k = 0; k < x.forme.Length; k++)
                    {
                        var p = new Vector3[nv];
                        var n = new Vector3[nv];
                        for (int i = 0; i < nv; i++) p[i] = new Vector3(r.ReadInt16(), r.ReadInt16(), r.ReadInt16()) * 0.0001f;
                        for (int i = 0; i < nv; i++) n[i] = new Vector3(r.ReadSByte(), r.ReadSByte(), r.ReadSByte()).normalized;
                        x.forme[k] = new Mesh { name = animale + "_" + nome + k, vertices = p, normals = n, uv = uv, triangles = t };
                        x.forme[k].UploadMeshData(true);
                    }
                    corpo[nome] = x;
                }
            }
            return tutti;
        }
    }
}
