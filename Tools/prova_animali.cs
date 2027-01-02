// Banco di prova degli animali (Tools/prova_animali.py): gira fuori da Unity. Scrive i fotogrammi in un file di float.
using System;
using System.IO;
using Salento.Core;
using UnityEngine;

static class Prova
{
    const float FPS = 30f;

    static void Main(string[] a)
    {
        if (a[0] == "suoni")
        {
            foreach (var (n, s) in new[] { ("tuba", VersiAnimali.Tuba(22050)), ("ali", VersiAnimali.Ali(22050)), ("miao", VersiAnimali.Miao(22050)), ("abbaia", VersiAnimali.Abbaia(22050)) })
            {
                using var w = new BinaryWriter(File.Create(Path.Combine(a[1], n + ".raw")));
                foreach (float x in s) w.Write(x);
            }
            return;
        }
        if (a[0] == "stormo") Stormo(a[1]);
        if (a[0] == "cane") Cane(a[1], a[2]);
        if (a[0] == "bestia") Mosse(a[1], a[2], a[3].Split(','));
    }

    /// <summary>Una piazza di 40 m: un passante che attraversa, poi uno che corre in mezzo, poi un botto.</summary>
    static void Stormo(string fuori)
    {
        var nuovi = new System.Random(4);
        var s = new StormoConti(12, 7) { Raggio = 3.4f };
        s.Terra = p => Mathf.Abs(p.x) < 25f && Mathf.Abs(p.z) < 25f ? new Vector3(p.x, 0f, p.z) : (Vector3?)null;
        s.Passa = (p, q) => true;
        s.Nuovo = () => new Vector3((float)nuovi.NextDouble() * 20f - 10f, 0f, (float)nuovi.NextDouble() * 20f - 10f);
        s.ATerra();
        var paure = new StormoConti.Paura[2];
        using var w = new BinaryWriter(File.Create(fuori));
        for (int f = 0; f < 75 * FPS; f++)
        {
            float t = f / FPS;
            int n = 0;
            Vector3 passa = new Vector3(-14f + 1.2f * t, 0f, 1.2f), corre = new Vector3(0.5f, 0f, 22f - 5.5f * (t - 24f));
            if (t < 24f) paure[n++] = new StormoConti.Paura { pos = passa, vel = new Vector3(1.2f, 0f, 0f), persona = true };
            if (t > 24f && t < 31f) paure[n++] = new StormoConti.Paura { pos = corre, vel = new Vector3(0f, 0f, -5.5f) };
            if (f == (int)(62 * FPS)) s.Via();
            s.Avanza(1f / FPS, paure, n);
            w.Write(t < 24f ? passa.x : corre.x); w.Write(t < 24f ? passa.z : t < 31f ? corre.z : 99f); w.Write((float)s.Partiti);
            foreach (var u in s.Chi)
            {
                w.Write(u.pos.x); w.Write(u.pos.y); w.Write(u.pos.z); w.Write(u.verso); w.Write(u.rollio); w.Write(u.vel.y);
                w.Write((float)(int)u.fa); w.Write(u.t); w.Write(u.plana ? 1f : 0f); w.Write(u.beccate < 0 ? 1f : 0f); w.Write(u.seme);
            }
        }
    }

    /// <summary>Il padrone cammina, gira, si ferma a parlare, riparte, corre. Il cane con le sue ossa.</summary>
    static void Cane(string dati, string fuori)
    {
        var d = BestiaDati.Leggi(File.ReadAllBytes(dati));
        var m = new BestiaMosse(d);
        var c = new CaneConti(new Vector3(0.6f, 0f, 0f), 0f, 12);
        Vector3 io = Vector3.zero;
        float verso = 0f, va = 0f;
        using var w = new BinaryWriter(File.Create(fuori));
        for (int f = 0; f < 60 * FPS; f++)
        {
            float t = f / FPS, dt = 1f / FPS;
            float vuole = t < 1f ? 0f : t < 22f ? 1.25f : t < 32f ? 0f : t < 44f ? 1.25f : t < 52f ? 4.6f : 0f;
            float gira = t > 8f && t < 9.5f ? 60f : t > 34f && t < 36f ? -75f : 0f;
            if (c.Aspetta) vuole = 0f;
            va += Mathf.Clamp(vuole - va, -4f * dt, 3f * dt);
            verso += gira * dt;
            Vector3 dir = new Vector3(Mathf.Sin(verso * Mathf.Deg2Rad), 0f, Mathf.Cos(verso * Mathf.Deg2Rad)), destra = new Vector3(dir.z, 0f, -dir.x);
            io += dir * (va * dt);
            c.Segui(dt, io, dir, dir * va, va < 2f);
            Vector3 mano = io + destra * 0.25f + dir * 0.2f + Vector3.up * 0.95f;
            m.Fai(c.Mossa, c.Mossa == "seduto" || m.Che == "seduto" ? 0.55f : 0.28f);
            m.Avanza(dt, c.Ritmo);
            Vector3 collare = Collare(d, m, c.Pos, c.Verso);
            c.Tira(mano, collare);
            collare = Collare(d, m, c.Pos, c.Verso);
            foreach (float x in new[] { io.x, io.z, verso, va, c.Pos.x, c.Pos.z, c.Verso, c.Va, mano.x, mano.y, mano.z, collare.x, collare.y, collare.z, (float)Array.IndexOf(new[] { "fermo", "passo", "trotto", "corsa", "annusa", "seduto" }, c.Mossa), c.Ritmo }) w.Write(x);
            var curva = new Vector3[12];
            CaneConti.Curva(mano, collare, CaneConti.Corda, 0f, curva);
            foreach (var p in curva) { w.Write(p.x); w.Write(p.y); w.Write(p.z); }
            Scrivi(w, d, m);
        }
    }

    static Vector3 Collare(BestiaDati d, BestiaMosse m, Vector3 pos, float verso)
    {
        Vector3 p = d.collareDove;
        for (int i = d.collare; i >= 0; i = d.padri[i]) p = Gira(m.Q[i], p) + m.P[i];
        float s = Mathf.Sin(verso * Mathf.Deg2Rad), k = Mathf.Cos(verso * Mathf.Deg2Rad);
        return new Vector3(p.x * k + p.z * s, p.y, p.z * k - p.x * s) + pos;
    }

    static Vector3 Gira(Quaternion q, Vector3 v)
    {
        Vector3 u = new Vector3(q.x, q.y, q.z), t = 2f * Vector3.Cross(u, v);
        return v + q.w * t + Vector3.Cross(u, t);
    }

    /// <summary>I punti della pelle, come li mette la scheda grafica.</summary>
    static void Scrivi(BinaryWriter w, BestiaDati d, BestiaMosse m)
    {
        int n = d.nomi.Length;
        var q = new Quaternion[n]; var p = new Vector3[n]; var q0 = new Quaternion[n]; var p0 = new Vector3[n];
        for (int i = 0; i < n; i++)
        {
            int k = d.padri[i];
            q[i] = k < 0 ? m.Q[i] : Per(q[k], m.Q[i]); p[i] = k < 0 ? m.P[i] : Gira(q[k], m.P[i]) + p[k];
            q0[i] = k < 0 ? d.q0[i] : Per(q0[k], d.q0[i]); p0[i] = k < 0 ? d.p0[i] : Gira(q0[k], d.p0[i]) + p0[k];
        }
        for (int i = 0; i < d.punti.Length; i++)
        {
            Vector3 v = Vector3.zero;
            for (int k = 0; k < 4; k++)
            {
                float g = d.pesi[i * 4 + k] / 255f;
                if (g <= 0f) continue;
                int o = d.ossa[i * 4 + k];
                Vector3 l = Gira(new Quaternion(-q0[o].x, -q0[o].y, -q0[o].z, q0[o].w), d.punti[i] - p0[o]);
                v += (Gira(q[o], l) + p[o]) * g;
            }
            w.Write(v.x); w.Write(v.y); w.Write(v.z);
        }
    }

    static Quaternion Per(Quaternion a, Quaternion b) => new Quaternion(
        a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y, a.w * b.y + a.y * b.w + a.z * b.x - a.x * b.z,
        a.w * b.z + a.z * b.w + a.x * b.y - a.y * b.x, a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z);

    /// <summary>Una fila di mosse "nome:secondi:ritmo", con i passaggi del gioco.</summary>
    static void Mosse(string dati, string fuori, string[] fila)
    {
        var d = BestiaDati.Leggi(File.ReadAllBytes(dati));
        var m = new BestiaMosse(d);
        using var w = new BinaryWriter(File.Create(fuori));
        foreach (var x in fila)
        {
            var c = x.Split(':');
            m.Fai(c[0], 0.3f);
            for (int f = 0; f < float.Parse(c[1]) * FPS; f++) { m.Avanza(1f / FPS, float.Parse(c[2])); Scrivi(w, d, m); }
        }
    }
}
