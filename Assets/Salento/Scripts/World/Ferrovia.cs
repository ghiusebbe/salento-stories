using System.Collections.Generic;
using UnityEngine;
using Salento.Geo;

namespace Salento.World
{
    /// <summary>
    /// Ferrovie del Sud Estremo: binari (dentro i paesi e fra un paese e l'altro), passaggi a livello e stazioni.
    /// Il percorso viene da strade.json (strada "ferrovia") e dalle vie "rail" dei paesi; si prende il treno da
    /// SalentoActivities (attività Train).
    /// </summary>
    public static class Ferrovia
    {
        // basse: le auto poggiano sul terreno, non sull'asfalto, e il passaggio a livello è un dosso di 11 cm
        const float Massicciata = 0.068f, Rotaia = 0.13f, Scartamento = 0.75f, Piano = 0.11f;
        /// <summary>Dalla strada al binario; dalla chiave dell'arco al binario; quanto sale l'arco. Sotto la chiave restano più di 4 metri.</summary>
        const float Alto = 5.1f, Spesso = 0.9f, Monta = 2.4f;
        /// <summary>Metri di salita del binario prima di un ponte.</summary>
        public const float Rampa = 120f;
        // le misure dei disegni e dei pezzi 3D: le stesse di Tools/modelli/binario.py
        const float Larga = 3.2f, Bordo = 0.8f, Disegno = 6f, Modulo = 3f, Testa = 0.035f;
        const int Moduli = 8;
        /// <summary>Oltre questa distanza traversine, sassi ed erba in rilievo non si disegnano: resta la striscia dipinta.</summary>
        const float Vista = 70f;

        // sezioni trasversali: x = di lato, y = altezza, z = coordinata u della texture
        static readonly Vector3[] SopraGhiaia = { new Vector3(-Larga / 2, 0f, 0f), new Vector3(Larga / 2, 0f, 1f) };
        static readonly Vector3[] BordoS = { new Vector3(-Larga / 2 - Bordo, 0.02f - Massicciata, 0.5f), new Vector3(-Larga / 2, 0f, 0.005f) };
        static readonly Vector3[] BordoD = { new Vector3(Larga / 2, 0f, 0.995f), new Vector3(Larga / 2 + Bordo, 0.02f - Massicciata, 0.5f) };
        static readonly Vector3[] RotaiaS = ProfiloRotaia(-Scartamento), RotaiaD = ProfiloRotaia(Scartamento);

        static Vector3[] ProfiloRotaia(float x) => new[]
        {
            new Vector3(x - Testa, 0f, 0f), new Vector3(x - Testa, Rotaia - Massicciata, 0.25f),
            new Vector3(x + Testa, Rotaia - Massicciata, 0.75f), new Vector3(x + Testa, 0f, 1f),
        };

        /// <summary>Stende una sezione fra due punti della linea, con la texture che segue i metri del binario.</summary>
        static void Stendi(MeshBuilder mb, Superstrada.Sezione a, Superstrada.Sezione b, float ya, float yb, Vector3[] profilo)
        {
            float v = Mathf.Floor(a.s / Disegno), v0 = a.s / Disegno - v, v1 = b.s / Disegno - v;
            Vector3 A(Vector3 q) => a.c + a.r * q.x + Vector3.up * (ya + q.y);
            Vector3 B(Vector3 q) => b.c + b.r * q.x + Vector3.up * (yb + q.y);
            for (int i = 0; i + 1 < profilo.Length; i++)
                mb.QuadUV(A(profilo[i]), B(profilo[i]), B(profilo[i + 1]), A(profilo[i + 1]), profilo[i].z, profilo[i + 1].z, v0, v1);
        }

        /// <summary>Binario a terra di un paese (scali e raddoppi): massicciata, bordi, rotaie e pezzi 3D.</summary>
        /// <param name="strato">0 = la linea di corsa; gli altri stanno qualche millimetro sotto, così dove i binari si
        /// uniscono le due massicciate non sfarfallano</param>
        /// <param name="salta">dove non mettere i pezzi 3D (c'è già un altro binario)</param>
        public static void Binario(MeshBatcher b, PropLibrary lib, SalentoMaterials m, List<Vector3> linea, int strato, System.Func<Vector3, bool> salta)
        {
            float tot = Superstrada.Lunga(linea);
            Terra(b, m, Superstrada.Tratto(linea, 0f, tot, 1e6f), strato > 0 ? -0.002f - 0.003f * (strato % 4) : 0f);
            Pezzi(lib, linea, 0f, tot, null, salta, strato);
        }

        /// <param name="alto">quota del binario sul terreno a s metri dall'inizio (tratti rialzati); null = a terra</param>
        /// <param name="posata">'alto' è già la quota sul mare</param>
        static void Terra(MeshBatcher b, SalentoMaterials m, List<Superstrada.Sezione> sez, float giu, System.Func<float, float> alto = null, bool posata = false)
        {
            MeshBuilder Di(Material mat) { if (!posata) return b.Get(mat); var mb = b.Get(m.Posato(mat)); mb.posata = true; return mb; }
            for (int i = 0; i + 1 < sez.Count; i++)
            {
                Superstrada.Sezione p = sez[i], q = sez[i + 1];
                float ya = Massicciata + (alto != null ? alto(p.s) : 0f), yb = Massicciata + (alto != null ? alto(q.s) : 0f);
                Stendi(Di(m.Binario), p, q, ya + giu, yb + giu, SopraGhiaia);
                Stendi(Di(m.BinarioBordo), p, q, ya + giu, yb + giu, BordoS);
                Stendi(Di(m.BinarioBordo), p, q, ya + giu, yb + giu, BordoD);
                Stendi(Di(m.Rotaia), p, q, ya, yb, RotaiaS);
                Stendi(Di(m.Rotaia), p, q, ya, yb, RotaiaD);
            }
        }

        /// <summary>Traversine, piastre, sassi e ciuffi d'erba in rilievo, un modulo ogni 3 m di linea, a caso fra otto e girati a
        /// caso: cadono sopra le traversine dipinte e si vedono solo da vicino.</summary>
        /// <param name="alto">quota del binario sul terreno a s metri dall'inizio (tratti rialzati); null = a terra</param>
        static void Pezzi(PropLibrary lib, List<Vector3> linea, float da, float a, System.Func<float, float> alto, System.Func<Vector3, bool> salta, int seme)
        {
            var rng = new System.Random(seme * 7919 + Mathf.RoundToInt(linea[0].x) * 31 + Mathf.RoundToInt(linea[0].z));
            int tratto = 0, ultimo = -1;
            float inizio = 0f, L = Vector3.Distance(linea[0], linea[1]);
            Vector3 Al(float s)     // il punto a s metri: s cresce sempre, quindi non si riparte ogni volta dall'inizio
            {
                while (s > inizio + L && tratto < linea.Count - 2)
                {
                    inizio += L;
                    tratto++;
                    L = Vector3.Distance(linea[tratto], linea[tratto + 1]);
                }
                return Vector3.LerpUnclamped(linea[tratto], linea[tratto + 1], (s - inizio) / Mathf.Max(L, 0.001f));
            }
            int k = Mathf.CeilToInt(da / Modulo);
            for (Vector3 p = Al(k * Modulo); (k + 1) * Modulo <= a; k++)
            {
                float s = (k + 0.5f) * Modulo;
                Vector3 mezzo = Al(s), q = Al(s + Modulo * 0.5f), c = (p + q) * 0.25f + mezzo * 0.5f, dir = (q - p).normalized;
                p = q;
                int n = rng.Next(alto != null ? 1 : Moduli);         // sui rialzi quello senza erba
                if (n == ultimo && alto == null) n = (n + 1) % Moduli;
                ultimo = n;
                bool giro = rng.Next(2) == 0;
                if (salta != null && salta(c)) continue;
                if (giro) dir = -dir;
                var t = Matrix4x4.TRS(c, Quaternion.Euler(0f, Mathf.Atan2(dir.x, dir.z) * Mathf.Rad2Deg, 0f), Vector3.one);
                // il pezzo è rigido: si inclina come il terreno per il lungo e di traverso; dove il terreno piega troppo si salta
                Vector3 z = dir * 1.2f, x = Vector3.Cross(Vector3.up, z);
                float q0 = Rilievo.Quota(c), z1 = Rilievo.Quota(c + z), z0 = Rilievo.Quota(c - z), x1 = Rilievo.Quota(c + x), x0 = Rilievo.Quota(c - x);
                if (Mathf.Abs(z1 + z0 - 2f * q0) > 0.03f || Mathf.Abs(x1 + x0 - 2f * q0) > 0.03f) continue;
                t.m12 = (z1 - z0) / 2.4f;
                t.m10 = (x1 - x0) / 2.4f;
                if (alto != null)
                {
                    t.m13 = alto(s);
                    t.m12 += (alto(s + 1f) - alto(s - 1f)) * (giro ? -0.5f : 0.5f);
                }
                lib.AddInstanced("binario_" + (alto != null ? Moduli : n + 1), t, Vista, false);
            }
        }

        /// <summary>Una linea intera di strade.json: binario a terra, rialzi dove le strade passano sotto, passaggi a livello.</summary>
        /// <param name="posto">metri liberi attorno a un punto, per le scarpate dei rialzi (Viadotti.Fianco)</param>
        public static void Linea(MeshBatcher piano, MeshBatcher solido, PropLibrary lib, SalentoMaterials m, List<Vector3> linea, List<float> incroci, List<float> archi,
            System.Func<Vector3, float> posto)
        {
            var trincee = Trincee(linea);
            void ATerra(float p, float q)
            {
                foreach (var (da1, a1, t) in trincee)          // dove il binario è in trincea sta sul fondo, anche sotto i ponti delle strade
                {
                    if (da1 < p + 1f || a1 > q - 1f) continue;
                    ATerra(p, da1);
                    float Fondo(float s) { Vector3 c = Superstrada.Tratto(linea, s, s, 100f)[0].c; return t.Quota(c.x, c.z); }
                    float Sopra(float s) { Vector3 c = Superstrada.Tratto(linea, s, s, 100f)[0].c; return t.Quota(c.x, c.z) - Rilievo.Quota(c.x, c.z); }
                    Terra(piano, m, Superstrada.Tratto(linea, da1, a1, 2f), 0f, Fondo, true);
                    Pezzi(lib, linea, da1, a1, Sopra, null, 0);
                    ATerra(a1, q);
                    return;
                }
                Terra(piano, m, Superstrada.Tratto(linea, p, q, 1e6f), 0f);
                Pezzi(lib, linea, p, q, null, c => SuPassaggio(incroci, c), 0);
            }
            float tot = Superstrada.Lunga(linea), da = 0f;
            var ponti = new List<PonteArchi>();
            for (int i = 0; i + 2 < archi.Count; i += 3)
            {
                var arco = new Vector3(archi[i], archi[i + 1], archi[i + 2]);
                float capo = arco.y + Mathf.Abs(arco.z) * 2.6f + 1f;       // un metro di spalla oltre la luce, contando lo sbieco
                var ultimo = ponti.Count > 0 ? ponti[ponti.Count - 1] : null;
                if (ultimo == null || arco.x - capo - ultimo.a > 5f) ponti.Add(ultimo = new PonteArchi { da = arco.x - capo });      // due strade vicinissime: un ponte solo, a due archi
                ultimo.a = arco.x + capo;
                ultimo.archi.Add(arco);
            }
            for (int i = 0; i < ponti.Count;)
            {
                int n = i + 1;                      // ponti vicini: il binario resta alto dall'uno all'altro
                while (n < ponti.Count && ponti[n].da - ponti[n - 1].a < Rampa * 2f) n++;
                float a = Mathf.Max(da, ponti[i].da - Rampa), z = Mathf.Min(tot, ponti[n - 1].a + Rampa);
                if (a - da > 1f) ATerra(da, a);
                Rialzo(piano, solido, lib, m, linea, a, z, ponti.GetRange(i, n - i), posto);
                da = z;
                i = n;
            }
            if (tot - da > 1f) ATerra(da, tot);
            for (int i = 0; i + 6 < incroci.Count; i += 7)
            {
                Vector3 p = new Vector3(incroci[i], 0f, incroci[i + 1]), u = new Vector3(incroci[i + 2], 0f, incroci[i + 3]);
                Passaggio(piano, solido, m, p, u, incroci[i + 4], incroci[i + 5], Obliquo(linea, p, u), (int)incroci[i + 6]);
            }
        }

        /// <summary>I tratti di linea in fondo a una trincea (Rilievo.Terrapieno.Sottopasso): metri d'inizio e di fine. Una trincea che il
        /// binario taglia di traverso (la strada che gli passa sotto, a Maglie) non conta: lì c'è il ponte ad archi.</summary>
        static List<(float da, float a, Rilievo.Terrapieno t)> Trincee(List<Vector3> linea)
        {
            var esito = new List<(float da, float a, Rilievo.Terrapieno t)>();
            foreach (var t in Rilievo.Terrapieni)
            {
                if (t.genere != Rilievo.Terrapieno.Sottopasso) continue;
                float s = 0f, da = -1f, a = 0f;
                for (int i = 0; i + 1 < linea.Count; i++)
                {
                    float lungo = Vector3.Distance(linea[i], linea[i + 1]);
                    if (t.riquadro.Overlaps(Rect.MinMaxRect(Mathf.Min(linea[i].x, linea[i + 1].x) - 0.1f, Mathf.Min(linea[i].z, linea[i + 1].z) - 0.1f,
                        Mathf.Max(linea[i].x, linea[i + 1].x) + 0.1f, Mathf.Max(linea[i].z, linea[i + 1].z) + 0.1f)))
                        for (float u = 0f; u < lungo; u += 0.25f)
                        {
                            Vector3 p = Vector3.Lerp(linea[i], linea[i + 1], u / lungo);
                            if (!t.Dentro(p.x, p.z)) continue;
                            if (da < 0f) da = s + u;
                            a = s + u;
                        }
                    s += lungo;
                }
                if (a - da > 40f) esito.Add((da, a, t));
            }
            return esito;
        }

        /// <summary>Di quanti metri si sposta il binario lungo la strada (u) per ogni metro verso la sua destra: 0 = la taglia dritta.</summary>
        static float Obliquo(List<Vector3> linea, Vector3 p, Vector3 u)
        {
            float vicino = float.MaxValue;
            Vector3 t = Vector3.Cross(Vector3.up, u);
            for (int i = 0; i + 1 < linea.Count; i++)
            {
                Vector3 ab = linea[i + 1] - linea[i];
                float q = (linea[i] + ab * Mathf.Clamp01(Vector3.Dot(p - linea[i], ab) / Mathf.Max(ab.sqrMagnitude, 0.001f)) - p).sqrMagnitude;
                if (q < vicino) { vicino = q; t = ab; }
            }
            float lato = Vector3.Dot(t, Vector3.Cross(Vector3.up, u));
            return Mathf.Abs(lato) < 0.001f ? 0f : Mathf.Clamp(Vector3.Dot(t, u) / lato, -3f, 3f);
        }

        /// <summary>Il pezzo di binario centrato in c finirebbe (anche in parte) sull'asfalto di un passaggio a livello?</summary>
        static bool SuPassaggio(List<float> incroci, Vector3 c)
        {
            for (int i = 0; i + 6 < incroci.Count; i += 7)
            {
                float dx = c.x - incroci[i], dz = c.z - incroci[i + 1], ux = incroci[i + 2], uz = incroci[i + 3];
                float lato = Mathf.Abs(dx * uz - dz * ux), sen = incroci[i + 5], cos = Mathf.Sqrt(Mathf.Max(0f, 1f - sen * sen));
                // mezza strada più mezzo ingombro del pezzo (3 m per il lungo, 4,8 di traverso) visto di sbieco
                if (dx * dx + dz * dz < 900f && lato < incroci[i + 4] * 0.5f + 0.2f + 1.5f * sen + 2.4f * cos) return true;
            }
            return false;
        }

        /// <summary>Il binario sale su un terrapieno, passa sopra le strade su un ponte ad archi e riscende. Nei
        /// paesi, dove la scarpata non ci sta, sale fra due muri di tufo con la ringhiera.</summary>
        static void Rialzo(MeshBatcher piano, MeshBatcher solido, PropLibrary lib, SalentoMaterials m, List<Vector3> linea, float da, float a, List<PonteArchi> ponti,
            System.Func<Vector3, float> posto)
        {
            const float ciglio = 2.6f, dentro = 2.1f;
            float Suolo(float s) { Vector3 c = Superstrada.Tratto(linea, s, s, 100f)[0].c; return Rilievo.Quota(c.x, c.z); }
            // il treno tira dritto: dove la strada di sotto scende (nel terreno, o in una trincea scavata: Rilievo.Terrapieno.Sottopasso) il binario
            // resta alla quota che ha prima e dopo, e sale solo di quello che manca per farci passare i camion
            float inizio = Suolo(da), fine = Suolo(a);
            var capi = new List<Vector2> { new Vector2(da, inizio) };       // metri lungo la linea, quota sul mare
            foreach (var l in ponti)
            {
                float mezzo = l.archi[0].x, largo = l.archi[0].y, sotto = float.MinValue;
                for (int i = -1; i <= 1; i++) sotto = Mathf.Max(sotto, Suolo(mezzo + i * Mathf.Min(1.5f, largo * 0.5f)));
                foreach (var arco in l.archi) sotto = Mathf.Max(sotto, Suolo(arco.x));
                float q = Mathf.Max(sotto + Alto, Mathf.Lerp(inizio, fine, (mezzo - da) / (a - da)));
                capi.Add(new Vector2(l.da, q)); capi.Add(new Vector2(l.a, q));
            }
            // due ponti vicini (le due carreggiate di Via Rudiae a Lecce) stanno quasi alla stessa quota: fra l'uno e l'altro al massimo il 4%
            for (int i = 1; i < capi.Count; i += 2)
                for (int j = 1; j < capi.Count; j += 2)
                {
                    float q = capi[j].y - 0.04f * Mathf.Max(0f, i < j ? capi[j].x - capi[i + 1].x : capi[i].x - capi[j + 1].x);
                    if (i != j && q > capi[i].y) { capi[i] = new Vector2(capi[i].x, q); capi[i + 1] = new Vector2(capi[i + 1].x, q); }
                }
            capi.Add(new Vector2(a, fine));
            float Livello(float s)
            {
                int i = 0;
                while (i + 2 < capi.Count && s > capi[i + 1].x) i++;
                float k = Mathf.Clamp01((s - capi[i].x) / Mathf.Max(capi[i + 1].x - capi[i].x, 0.01f));
                return Mathf.Lerp(capi[i].y, capi[i + 1].y, k * k * (3f - 2f * k));
            }
            float Quota(float s) => Mathf.Max(0f, Livello(s) - Suolo(s));
            var tufo = solido.Get(m.Tufo);
            var terra = solido.Get(m.Scarpata);
            var rng = new System.Random(Mathf.RoundToInt(linea[0].x + da));

            void Terrapieno(float p, float q, bool spallaA, bool spallaB)
            {
                var sez = Superstrada.Tratto(linea, p, q, 4f);
                var alto = sez.ConvertAll(z => Quota(z.s)).ToArray();
                Terra(piano, m, sez, 0f, Quota);
                for (int i = 0; i + 1 < sez.Count; i++)
                {
                    Vector3 A(float l) => sez[i].c + sez[i].r * l + Vector3.up * alto[i];
                    Vector3 B(float l) => sez[i + 1].c + sez[i + 1].r * l + Vector3.up * alto[i + 1];
                    Vector2 ta = new Vector2(alto[i], 0f), tb = new Vector2(alto[i + 1], 0f);
                    Viadotti.Faccia(terra, A(-ciglio), B(-ciglio), B(ciglio), A(ciglio), ta, tb, tb, ta, Vector3.up);
                }
                for (int l = -1; l <= 1; l += 2)
                {
                    var cima = Viadotti.Fianco(terra, tufo, Viadotti.GranaTufo, sez, alto, ciglio * l, posto, spallaA, spallaB);
                    Viadotti.Cespugli(lib, sez, cima, ciglio * l, rng);
                    bool Muro(int i) => i >= 0 && i + 1 < sez.Count && (alto[i] - cima[i] > 0.05f || alto[i + 1] - cima[i + 1] > 0.05f);
                    for (int i = 0; i + 1 < sez.Count; i++)
                    {
                        if (!Muro(i)) continue;
                        Superstrada.Sezione u = sez[i], v = sez[i + 1];
                        Viadotti.Cordolo(solido.Get(m.Cordolo), u, v, alto[i], alto[i + 1], dentro * l, ciglio * l, 0.2f, 0.12f, !Muro(i - 1), !Muro(i + 1));
                        if (Mathf.Min(alto[i], alto[i + 1]) < 1f) continue;
                        Vector3 g = u.c + u.r * (ciglio * l) + Vector3.up * (alto[i] + 0.2f), h = v.c + v.r * (ciglio * l) + Vector3.up * (alto[i + 1] + 0.2f);
                        Ringhiera(piano.Get(m.PonteFerro), g, h);
                        // lesene di rinforzo sul muro, una ogni quattro sezioni
                        if (i % 4 == 2 && alto[i] - cima[i] > 1.2f)
                            tufo.AddBox(u.c + u.r * ((ciglio + 0.02f) * l) + Vector3.down * 0.3f, new Vector3(0.34f, alto[i] + 0.18f, 0.7f), Mathf.Atan2(u.avanti.x, u.avanti.z) * Mathf.Rad2Deg);
                    }
                }
            }

            float s1 = da;
            bool dopoPonte = false;
            foreach (var l in ponti)
            {
                if (l.da - s1 > 0.1f) Terrapieno(s1, l.da, dopoPonte, true);
                Arcate(piano, solido, m, linea, l, Livello);
                dopoPonte = true;
                s1 = l.a;
            }
            if (a - s1 > 0.1f) Terrapieno(s1, a, dopoPonte, false);
            Pezzi(lib, linea, da, a, Quota, null, 1);
        }

        /// <summary>Ringhiera di ferro: paletti ogni 2 m e due correnti.</summary>
        static void Ringhiera(MeshBuilder ferro, Vector3 p, Vector3 q)
        {
            Vector3 su = Vector3.up * 0.95f, mezzo = (p + q) * 0.5f;
            Viadotti.Asta(ferro, p, p + su, 0.06f);
            Viadotti.Asta(ferro, mezzo, mezzo + su, 0.06f);
            Viadotti.Asta(ferro, p + su, q + su, 0.06f);
            Viadotti.Asta(ferro, p + su * 0.55f, q + su * 0.55f, 0.04f);
        }

        /// <summary>Un ponte in muratura: da un capo all'altro, con un arco per ogni strada che ci passa sotto.</summary>
        class PonteArchi
        {
            public float da, a;
            /// <summary>Centro, metà luce, e di quanto l'arco avanza lungo il binario per ogni metro verso destra.</summary>
            public readonly List<Vector3> archi = new List<Vector3>();
        }

        /// <summary>Ponte di tufo: archi ribassati coi conci di pietra chiara, spalle e pile fino a terra, cornice e parapetto pieno.
        /// Gli archi seguono la strada anche quando passa di sbieco.</summary>
        /// <param name="quota">sul mare, non sul terreno: sotto può esserci una trincea coi muri a picco</param>
        static void Arcate(MeshBatcher piano, MeshBatcher solido, SalentoMaterials m, List<Vector3> linea, PonteArchi ponte, System.Func<float, float> quota)
        {
            const float mezza = 2.6f, dentro = 2.15f, parapetto = 0.95f, conci = 0.55f, fuori = 0.06f;
            const int Pezzi = 20;
            MeshBuilder Vero(MeshBatcher b, Material mat) { var mb = b.Get(m.Posato(mat)); mb.posata = true; return mb; }
            var tufo = Vero(solido, m.Tufo);
            var pietra = Vero(solido, m.Cordolo);
            Superstrada.Sezione In(float s) => Superstrada.Tratto(linea, s, s, 100f)[0];
            Vector3 P(float s, float l, float y) { var z = In(s); return z.c + z.r * l + Vector3.up * y; }
            float Cima(float s) => quota(s) + Massicciata;
            float Terreno(float s, float l) { Vector3 p = P(s, l, 0f); return Rilievo.Quota(p.x, p.z); }

            // sopra: ghiaia fino ai parapetti e rotaie
            var sez = Superstrada.Tratto(linea, ponte.da, ponte.a, 1.5f);
            var sopra = new[] { new Vector3(-dentro, 0f, 0.5f - dentro / Larga), new Vector3(dentro, 0f, 0.5f + dentro / Larga) };   // il disegno della ghiaia continua oltre i lati
            for (int i = 0; i + 1 < sez.Count; i++)
            {
                Superstrada.Sezione a = sez[i], b = sez[i + 1];
                float ya = Cima(a.s), yb = Cima(b.s);
                Stendi(Vero(solido, m.Binario), a, b, ya, yb, sopra);
                Stendi(Vero(piano, m.Rotaia), a, b, ya, yb, RotaiaS);
                Stendi(Vero(piano, m.Rotaia), a, b, ya, yb, RotaiaD);
                for (int l = -1; l <= 1; l += 2)
                {
                    Vector3 A(float x, float y) => a.c + a.r * (x * l) + Vector3.up * (ya + y);
                    Vector3 B(float x, float y) => b.c + b.r * (x * l) + Vector3.up * (yb + y);
                    // parapetto, dentro, e la sua copertina; fuori la cornice all'altezza del binario
                    Viadotti.Muro(tufo, A(dentro, 0f), B(dentro, 0f), new Vector2(-0.1f, -0.1f), new Vector2(parapetto, parapetto), a.s, b.s, Viadotti.GranaTufo, a.r * -l);
                    void Lista(float x0, float x1, float y0, float y1)
                    {
                        Superstrada.Faccia(pietra, A(x0, y1), A(x1, y1), B(x1, y1), B(x0, y1), Vector3.up);
                        Superstrada.Faccia(pietra, A(x0, y0), A(x1, y0), B(x1, y0), B(x0, y0), Vector3.down);
                        Superstrada.Faccia(pietra, A(x1, y0), A(x1, y1), B(x1, y1), B(x1, y0), a.r * l);
                        Superstrada.Faccia(pietra, A(x0, y0), A(x0, y1), B(x0, y1), B(x0, y0), a.r * -l);
                        if (i == 0) Superstrada.Faccia(pietra, A(x0, y0), A(x0, y1), A(x1, y1), A(x1, y0), -a.avanti);
                        if (i == sez.Count - 2) Superstrada.Faccia(pietra, B(x0, y0), B(x0, y1), B(x1, y1), B(x1, y0), b.avanti);
                    }
                    Lista(dentro - 0.07f, mezza + 0.07f, parapetto, parapetto + 0.14f);
                    Lista(mezza - 0.05f, mezza + 0.13f, -0.2f, 0.05f);
                    if (i == 0) Superstrada.Faccia(tufo, A(dentro, -0.1f), A(dentro, parapetto), A(mezza, parapetto), A(mezza, -0.1f), -a.avanti);
                    if (i == sez.Count - 2) Superstrada.Faccia(tufo, B(dentro, -0.1f), B(dentro, parapetto), B(mezza, parapetto), B(mezza, -0.1f), b.avanti);
                }
            }

            // le due facce, da un capo all'altro: muro pieno fino a terra, e sopra ogni arco solo il timpano
            for (int l = -1; l <= 1; l += 2)
            {
                float x = mezza * l;
                void Parete(float s0, float s1, System.Func<float, float> giu)
                {
                    if (s1 - s0 < 0.01f) return;
                    Viadotti.Muro(tufo, P(s0, x, 0f), P(s1, x, 0f), new Vector2(giu(s0), giu(s1)), new Vector2(Cima(s0) + parapetto, Cima(s1) + parapetto),
                        s0, s1, Viadotti.GranaTufo, In((s0 + s1) * 0.5f).r * l);
                }
                void Pieno(float s0, float s1)
                {
                    int n = Mathf.Max(1, Mathf.CeilToInt((s1 - s0) / 1.5f));
                    for (int i = 0; i < n; i++)
                        Parete(Mathf.Lerp(s0, s1, i / (float)n), Mathf.Lerp(s0, s1, (i + 1) / (float)n), s => Mathf.Min(Terreno(s, x), Terreno(s, x * 0.9f)) - 0.6f);
                }
                float fatto = ponte.da;
                foreach (var arco in ponte.archi)
                {
                    float c = arco.x + arco.z * x;
                    var (imposta, monta) = Sesto(arco);
                    Pieno(fatto, c - arco.y);
                    fatto = c + arco.y;
                    // un punto dell'arco: a = angolo dal capo di partenza, f = metri in fuori dalla volta
                    (float s, float y) Su(float a, float f) => (c - Mathf.Cos(a) * (arco.y + f), imposta + Mathf.Sin(a) * (monta + f));
                    for (int j = 0; j < Pezzi; j++)
                    {
                        var (s0, y0) = Su(Mathf.PI * j / Pezzi, 0f); var (s1, y1) = Su(Mathf.PI * (j + 1) / Pezzi, 0f);
                        Parete(s0, s1, s => Mathf.Abs(s - s0) < Mathf.Abs(s - s1) ? y0 : y1);
                    }
                    // i conci: sporgono sei centimetri, con un filo di malta fra l'uno e l'altro; quello di chiave è più alto
                    int quanti = Mathf.RoundToInt((arco.y + monta) * 1.6f / 0.5f) | 1;
                    for (int j = 0; j < quanti; j++)
                    {
                        bool chiave = j == quanti / 2;
                        float a0 = Mathf.PI * (j + 0.03f) / quanti, a1 = Mathf.PI * (j + 0.97f) / quanti, alto = chiave ? conci + 0.16f : conci, e = (mezza + fuori + (chiave ? 0.05f : 0f)) * l;
                        Vector3 Q(float a, float f, float lato) { var (s, y) = Su(a, f); return P(s, lato, y); }
                        Vector3 verso = In(c).r * l, su = Q((a0 + a1) * 0.5f, 1f, x) - Q((a0 + a1) * 0.5f, 0f, x);
                        Superstrada.Faccia(pietra, Q(a0, 0f, e), Q(a0, alto, e), Q(a1, alto, e), Q(a1, 0f, e), verso);
                        Superstrada.Faccia(pietra, Q(a0, alto, x), Q(a0, alto, e), Q(a1, alto, e), Q(a1, alto, x), su);
                        Superstrada.Faccia(pietra, Q(a0, 0f, x), Q(a0, 0f, e), Q(a1, 0f, e), Q(a1, 0f, x), -su);
                        Vector3 lungo = Q(a1, 0f, x) - Q(a0, 0f, x);
                        Superstrada.Faccia(pietra, Q(a0, 0f, x), Q(a0, 0f, e), Q(a0, alto, e), Q(a0, alto, x), -lungo);
                        Superstrada.Faccia(pietra, Q(a1, 0f, x), Q(a1, 0f, e), Q(a1, alto, e), Q(a1, alto, x), lungo);
                    }
                }
                Pieno(fatto, ponte.a);
            }

            // sotto: la volta e i fianchi delle spalle, da una faccia all'altra
            foreach (var arco in ponte.archi)
            {
                var (imposta, monta) = Sesto(arco);
                Vector3 V(float a, float l) => P(arco.x + arco.z * l - Mathf.Cos(a) * arco.y, l, imposta + Mathf.Sin(a) * monta);
                Vector3 centro = P(arco.x, 0f, imposta);
                float s = 0f;
                for (int j = 0; j < Pezzi; j++)
                {
                    float a0 = Mathf.PI * j / Pezzi, a1 = Mathf.PI * (j + 1) / Pezzi, n = Vector3.Distance(V(a0, 0f), V(a1, 0f));
                    Vector2 T(float l, float lungo) => new Vector2((l + mezza) / Viadotti.GranaTufo.x, lungo / Viadotti.GranaTufo.y);
                    Viadotti.Faccia(tufo, V(a0, -mezza), V(a1, -mezza), V(a1, mezza), V(a0, mezza), T(-mezza, s), T(-mezza, s + n), T(mezza, s + n), T(mezza, s),
                        centro - V((a0 + a1) * 0.5f, 0f));
                    s += n;
                }
                for (int v = -1; v <= 1; v += 2)
                {
                    Vector3 a = V(v < 0 ? 0f : Mathf.PI, -mezza), b = V(v < 0 ? 0f : Mathf.PI, mezza);
                    float piede = Mathf.Min(Rilievo.Quota(a.x, a.z), Rilievo.Quota(b.x, b.z), Terreno(arco.x, 0f)) - 0.6f;
                    a.y = b.y = 0f;
                    Viadotti.Muro(tufo, a, b, new Vector2(piede, piede), new Vector2(imposta, imposta), 0f, mezza * 2f, Viadotti.GranaTufo, In(arco.x).avanti * -v);
                }
            }

            // quota da cui parte la curva, e quanto sale: la chiave sta sempre alla stessa distanza dal binario
            (float imposta, float monta) Sesto(Vector3 arco)
            {
                float monta = Mathf.Min(arco.y / Mathf.Sqrt(1f + arco.z * arco.z), Monta);
                return (Cima(arco.x) - Spesso - monta, monta);
            }
        }

        /// <summary>Passaggio a livello: dosso d'asfalto a filo delle rotaie e, sulle vie vere, croce, luci e sbarre (alzate).</summary>
        static void Passaggio(MeshBatcher piano, MeshBatcher solido, SalentoMaterials m, Vector3 p, Vector3 u, float larga, float sen, float obliquo, int tipo)
        {
            Vector3 r = Vector3.Cross(Vector3.up, u);
            float h = larga * 0.5f, mezzo = 1.9f / sen;
            Vector3 P(float s, float l, float y) => p + u * s + r * l + Vector3.up * y;
            Vector3 D(float s, float l, float y) => P(s + l * obliquo, l, y);       // il dosso segue il binario anche di sbieco
            var asfalto = solido.Get(m.Asfalto);
            foreach (var (a, ya, b, yb) in new[] { (-mezzo - 1.2f, 0.03f, -mezzo, Piano), (-mezzo, Piano, mezzo, Piano), (mezzo, Piano, mezzo + 1.2f, 0.03f) })
                Superstrada.Faccia(asfalto, D(a, -h, ya), D(b, -h, yb), D(b, h, yb), D(a, h, ya), Vector3.up);
            if (tipo == 0) return;
            float ferma = mezzo + 2.2f + Mathf.Clamp(-(h + 0.8f) * obliquo, 0f, 14f);     // ci si ferma prima, se il binario arriva di sbieco verso di noi
            for (int s = -1; s <= 1; s += 2)
            {
                Superstrada.Faccia(piano.Get(m.Faro), P(-s * (ferma + 0.4f), s > 0 ? 0f : -h + 0.2f, 0.06f), P(-s * ferma, s > 0 ? 0f : -h + 0.2f, 0.06f),
                    P(-s * ferma, s > 0 ? h - 0.2f : 0f, 0.06f), P(-s * (ferma + 0.4f), s > 0 ? h - 0.2f : 0f, 0.06f), Vector3.up);     // linea d'arresto
                Vector3 c = P(-s * ferma, s * (h + 0.8f), 0f);
                float yaw = Mathf.Atan2(u.x * s, u.z * s) * Mathf.Rad2Deg;
                Croce(piano, m, c, yaw);
                if (tipo < 2) continue;
                Quaternion q = Quaternion.Euler(0f, yaw, 0f);
                for (int l = -1; l <= 1; l += 2) piano.Get(m.Tenda).AddBox(c + q * new Vector3(0.2f * l, 1.75f, -0.1f), new Vector3(0.22f, 0.22f, 0.12f), yaw);
                Vector3 g = c + q * new Vector3(0f, 0f, 0.7f);
                solido.Get(m.Cordolo).AddBox(g, new Vector3(0.45f, 1.1f, 0.45f), yaw);
                int fasce = Mathf.CeilToInt(Mathf.Min(larga, 7f) / 0.8f);
                for (int k = 0; k < fasce; k++)      // la sbarra dritta in aria, a fasce
                    piano.Get(k % 2 == 0 ? m.Tenda : m.Calce).AddCylinder(g + Vector3.up * (1f + k * 0.8f), 0.05f, 0.8f, 5);
            }
        }

        /// <summary>Croce di Sant'Andrea, rivolta verso chi arriva.</summary>
        static void Croce(MeshBatcher b, SalentoMaterials m, Vector3 p, float yaw)
        {
            b.Get(m.Ferro).AddCylinder(p, 0.05f, 2.9f, 6);
            Quaternion r = Quaternion.Euler(0f, yaw, 0f);
            foreach (float g in new[] { -32f, 32f })
            {
                Quaternion q = r * Quaternion.Euler(0f, 0f, g);
                for (int k = -2; k < 2; k++)      // braccia a fasce: rosse in punta, bianche al centro
                {
                    float x0 = k * 0.3f, x1 = x0 + 0.3f;
                    var mb = b.Get(k == -2 || k == 1 ? m.Tenda : m.Calce);
                    Vector3 c = p + Vector3.up * 2.55f - r * Vector3.forward * 0.07f;
                    Vector3 A = c + q * new Vector3(x0, -0.07f, 0f), B = c + q * new Vector3(x0, 0.07f, 0f), C = c + q * new Vector3(x1, 0.07f, 0f), D = c + q * new Vector3(x1, -0.07f, 0f);
                    mb.AddQuad(A, B, C, D);
                    b.Get(m.Ferro).AddQuad(D, C, B, A);
                }
            }
        }

        // ---- scali e stazioni ----

        /// <summary>Tronchino in fondo a un binario di servizio: due montanti fatti con pezzi di rotaia, i puntoni dietro e la traversa
        /// a fasce coi due respingenti.</summary>
        /// <param name="p">dove finiscono le rotaie</param>
        /// <param name="verso">da che parte finisce il binario, in gradi</param>
        public static void Paraurti(MeshBatcher b, SalentoMaterials m, Vector3 p, float verso)
        {
            const float z = -1.5f, larga = 2.52f;
            const int fasce = 6;
            Quaternion q = Quaternion.Euler(0f, verso, 0f);
            Vector3 P(float x, float y, float l) => p + q * new Vector3(x, y, l);
            var ferro = b.Get(m.Ferro);
            for (int s = -1; s <= 1; s += 2)
            {
                float x = Scartamento * s;
                Viadotti.Asta(ferro, P(x, -0.1f, z), P(x, 1.32f, z), 0.15f);
                Viadotti.Asta(ferro, P(x, 1.15f, z), P(x, Rotaia, -0.15f), 0.12f);
                ferro.AddBox(P(0.875f * s, 0.95f, z - 0.3f), new Vector3(0.36f, 0.34f, 0.18f), verso, true);
            }
            for (int k = 0; k < fasce; k++)
                b.Get(k % 2 == 0 ? m.Tenda : m.Calce).AddBox(P(larga * ((k + 0.5f) / fasce - 0.5f), 0.95f, z - 0.14f), new Vector3(larga / fasce, 0.34f, 0.14f), verso, true);
        }

        /// <summary>Altezza delle banchine: la stessa del modello della stazione (Modelli/stazione.py).</summary>
        public const float AltoMarciapiede = 0.28f;

        /// <summary>Banchina rialzata fra due binari, dal suo contorno: lastre, ciglio di pietra chiara e riga gialla sui lati lunghi.</summary>
        public static void Marciapiede(MeshBatcher b, SalentoMaterials m, List<Vector3> bordo)
        {
            var pts = new List<Vector3>(bordo);
            if (pts.Count > 3 && (pts[0] - pts[pts.Count - 1]).sqrMagnitude < 0.01f) pts.RemoveAt(pts.Count - 1);
            float area = 0f;
            for (int i = 0; i < pts.Count; i++)
            {
                Vector3 p = pts[i], q = pts[(i + 1) % pts.Count];
                area += p.x * q.z - q.x * p.z;
            }
            OsmTownBuilder.Flat(b.Get(m.Lastrico), pts, AltoMarciapiede);
            for (int i = 0; i < pts.Count; i++)
            {
                Vector3 p = pts[i], q = pts[(i + 1) % pts.Count], d = (q - p).normalized;
                Vector3 fuori = new Vector3(d.z, 0f, -d.x) * Mathf.Sign(area), su = Vector3.up * AltoMarciapiede;
                Superstrada.Faccia(b.Get(m.Cordolo), p + Vector3.down * 0.3f, p + su, q + su, q + Vector3.down * 0.3f, fuori);
                if ((q - p).sqrMagnitude < 64f) continue;
                void Riga(Material mat, float da, float a, float y) =>
                    Superstrada.Faccia(b.Get(mat), p - fuori * da + Vector3.up * y, p - fuori * a + Vector3.up * y, q - fuori * a + Vector3.up * y, q - fuori * da + Vector3.up * y, Vector3.up);
                Riga(m.Cordolo, 0f, 0.45f, AltoMarciapiede + 0.01f);
                Riga(m.RigaGialla, 0.6f, 0.75f, AltoMarciapiede + 0.01f);
            }
        }

        public static bool EStazione(PoiData poi) => poi.landmark == "stazione";

        /// <summary>Punto sulla banchina (coordinate del luogo: x = destra, z = dietro la facciata) dove si prende il treno.</summary>
        public static Vector3 Banchina(PoiData poi) => new Vector3(0f, 0f, string.IsNullOrEmpty(poi.modello) ? 17f : poi.modello == "stazione" ? 6.6f : 8.2f);

        /// <summary>Nome del paese sui cartelli (solo la stazione uguale per tutti) e automotrice ferma al binario.</summary>
        public static void Stazione(SalentoWorld world, PoiData poi, Vector3 p, Quaternion r)
        {
            bool comune = !string.IsNullOrEmpty(poi.modello);
            var treno = Resources.Load<GameObject>("Salento/Landmarks/treno");
            if (treno != null)      // a Galatina il binario del modello è storto di 10,5 gradi rispetto al piazzale
                Object.Instantiate(treno, Rilievo.A(p + r * (comune ? new Vector3(-3f, 0f, 12f) : new Vector3(-4.65f, 0f, 20.02f))) + Vector3.up * Rotaia,
                    r * Quaternion.Euler(0f, comune ? 0f : -10.48f, 0f), world.BuildParent).name = "Automotrice";
            if (poi.modello != "stazione") return;      // Galatina e Lecce hanno i cartelli nel modello
            var nome = world.Data.towns.Find(t => t.id == poi.town)?.name ?? poi.name;
            var root = new GameObject("Cartelli " + poi.name).transform;
            root.SetParent(world.BuildParent, false);
            root.SetPositionAndRotation(Rilievo.A(p), r);
            // scritta leggibile da chi sta dalla parte di -z; 'giro' la volta verso i binari
            void Scritta(float x, float y, float z, bool giro, float alta)
            {
                var t = LandmarkBuilder.Text(root, nome.ToUpperInvariant(), new Vector3(x, y, z), alta * Mathf.Min(1f, 13f / nome.Length), Color.white);
                if (t != null && giro) t.localRotation = Quaternion.Euler(0f, 180f, 0f);
            }
            Scritta(0f, 4.88f, -4.17f, false, 0.05f);
            Scritta(0f, 4.88f, 4.17f, true, 0.05f);
            for (int s = -1; s <= 1; s += 2)
            {
                Scritta(s * 17f, 2.52f, 5.55f, false, 0.033f);
                Scritta(s * 17f, 2.52f, 5.69f, true, 0.033f);
            }
        }
    }
}
