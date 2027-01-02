// Banco di prova del gregge (Tools/prova_gregge.py): gira fuori da Unity.
using System;
using System.IO;
using Salento.Core;
using UnityEngine;

static class Prova
{
    const float FPS = 30f;

    /// <summary>Un campo di 60 x 40 m con quattro ulivi: un minuto tranquille, uno che ci cammina in mezzo, uno che corre, un'auto, un botto; poi si calmano.</summary>
    static void Main(string[] a)
    {
        int n = int.Parse(a[1]);
        var g = new GreggeConti(n, new Vector3(-8f, 0f, 2f), 11) { Dentro = p => Mathf.Abs(p.x) < 30f && Mathf.Abs(p.z) < 20f };
        g.Ostacoli = new[] { new Vector3(-10f, 0.6f, 6f), new Vector3(4f, 0.6f, -5f), new Vector3(12f, 0.6f, 8f), new Vector3(-20f, 0.6f, -8f) };
        g.Pastore = new Vector3(-15f, 0f, 2f);
        g.Sparse();
        var cane = new CaneConti(g.Pastore + Vector3.right, 0f, 3);
        var paure = new GreggeConti.Paura[2];
        using var w = new BinaryWriter(File.Create(a[0]));
        for (int f = 0; f < 240 * FPS; f++)
        {
            float t = f / FPS;
            int q = 0;
            Vector3 chi = new Vector3(99f, 0f, 99f), vel = Vector3.zero;
            if (t > 60f && t < 84f) { vel = new Vector3(1.4f, 0f, 0f); chi = new Vector3(-24f + 1.4f * (t - 60f), 0f, 2f); }
            if (t > 100f && t < 109f) { vel = new Vector3(0f, 0f, -5.5f); chi = new Vector3(g.Centro.x + 0.4f, 0f, 24f - 5.5f * (t - 100f)); }
            if (t > 130f && t < 136f) { vel = new Vector3(14f, 0f, 0f); chi = new Vector3(-45f + 14f * (t - 130f), 0f, g.Centro.z); }
            if (chi.x < 90f) paure[q++] = new GreggeConti.Paura { pos = chi, vel = vel };
            if (f == (int)(150 * FPS)) g.Spavento(g.Centro + new Vector3(8f, 0f, 3f));
            if (f == (int)(30 * FPS)) g.Porta(new Vector3(6f, 0f, 4f));
            g.Cane = cane.Pos;
            g.Avanza(1f / FPS, paure, q);
            cane.Vai(1f / FPS, g.CaneVa, g.CaneCorre);
            foreach (float x in new[] { chi.x, chi.z, cane.Pos.x, cane.Pos.z, cane.Verso, cane.Va, g.Partite }) w.Write(x);
            foreach (var u in g.Chi) foreach (float x in new[] { u.pos.x, u.pos.z, u.verso, u.va, u.t, (float)u.fa, u.giu ? 1f : 0f }) w.Write(x);
        }
    }
}
