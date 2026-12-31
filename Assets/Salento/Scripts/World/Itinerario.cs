using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// La strada che un'auto del traffico ha davanti: i prossimi incroci e curve sulla rete, dove deve puntare per stare nella sua corsia,
    /// a che velocità può andare adesso per arrivare bene a quello che viene dopo, se deve dare la precedenza e che freccia mettere.
    /// Niente fisica e niente scena: VehicleAI ci mette occhi, sterzo e pedali, Tools/prova_traffico.py la fa girare fuori dal gioco.
    /// </summary>
    public class Itinerario
    {
        /// <summary>Quello che l'auto sa in questo momento. Le distanze sono dal muso.</summary>
        public struct Vista
        {
            public float ora, velocita, mezza;          // orologio, m/s, mezza lunghezza dell'auto
            public float fattore;                       // quanto corre chi guida (1 = al limite)
            public float rosso;                         // linea del semaforo rosso; infinito se non c'è
            public float linea; public bool stop;       // linea di stop o di precedenza; infinito se non c'è
            public float spazio, davanti;               // l'auto davanti: quanto è lontana (infinito se non c'è) e a quanto va
            public bool estraneo;                       // sta passando qualcuno che non segue la rete (chi gioca, una pattuglia)
        }

        const float Orizzonte = 110f;

        readonly RoadNetwork m_net;
        readonly int m_id;
        readonly System.Random m_rng;
        readonly List<int> m_nodi = new List<int>(24);                              // 0 = da dove viene, 1 = dove sta andando...
        readonly List<RoadNetwork.Edge> m_vie = new List<RoadNetwork.Edge>(24);     // m_vie[i] va da m_nodi[i] a m_nodi[i + 1]
        readonly List<(int nodo, float metri)> m_tiene = new List<(int, float)>(4); // incroci impegnati, e a che punto li ha passati (-1 = non ancora)
        int m_prima = -1;               // il nodo prima di m_nodi[0]
        float m_percorsi, m_lungo;      // metri fatti prima di questo tratto, e dentro questo tratto
        int m_cede = -1, m_fermati = -1;// incrocio dove ha il triangolo o lo stop; e quello dove deve ancora fermarsi del tutto
        float m_fuori, m_curva;         // metri dalla sua corsia; e a che punto era l'ultima svolta stretta
        bool m_storta;                  // appena uscita da una svolta stretta
        int m_attende = -1; float m_attesaDa = -1f, m_ora;
        readonly List<int> m_rotta = new List<int>();   // di corsa a un intervento: i nodi obbligati che non sono ancora in m_nodi
        float m_arrivo;                                 // e a che punto fermarsi, contato come m_percorsi

        public Itinerario(RoadNetwork net, int id, System.Random rng) { m_net = net; m_id = id; m_rng = rng; }

        public bool Valido => m_nodi.Count > 1;
        public int Da => m_nodi[0];
        public int A => m_nodi[1];
        /// <summary>La via dove sta adesso.</summary>
        public RoadNetwork.Edge Via => m_vie[0];
        /// <summary>Fermo a un incrocio, o quasi: sta dando la precedenza.</summary>
        public bool Aspetta { get; private set; }

        public void Parti(int da, int a)
        {
            Lascia();
            m_nodi.Clear(); m_vie.Clear(); m_rotta.Clear();
            m_prima = m_cede = m_fermati = m_attende = -1;
            m_percorsi = m_lungo = 0f;
            m_storta = false;
            if (!m_net.TryGetEdge(da, a, out var e)) return;
            m_nodi.Add(da); m_nodi.Add(a); m_vie.Add(e);
            Riempi();
        }

        /// <summary>Dopo il prossimo nodo si passa da questi, in ordine; ci si ferma tanti metri prima dell'ultimo. Falso se fra due non c'è una via.</summary>
        public bool Segui(List<int> rotta, float primaDellUltimo)
        {
            Lascia();
            m_nodi.RemoveRange(2, m_nodi.Count - 2); m_vie.RemoveRange(1, m_vie.Count - 1);
            m_cede = m_fermati = m_attende = -1;
            m_rotta.Clear();
            m_arrivo = m_percorsi + Lunga(0) - primaDellUltimo;
            for (int i = 0, da = A; i < rotta.Count; da = rotta[i++])
            {
                if (!m_net.TryGetEdge(da, rotta[i], out _)) { m_rotta.Clear(); Riempi(); return false; }
                m_rotta.Add(rotta[i]);
                m_arrivo += (Piano(m_net.nodes[rotta[i]].pos) - Piano(m_net.nodes[da].pos)).magnitude;
            }
            Riempi();
            return true;
        }

        /// <summary>Metri di strada a dove deve fermarsi (<see cref="Segui"/>).</summary>
        public float Mancano => m_arrivo - m_percorsi - m_lungo;

        public override string ToString() => !Valido ? "-" : $"{Da}>{A}>{(m_nodi.Count > 2 ? m_nodi[2] : -1)} larga {Via.width:0.0} unico {Via.unico} anello {Via.rotatoria} a {m_lungo:0.0} di {Lunga(0):0.0}, tiene {m_tiene.Count}";

        /// <summary>Lascia liberi tutti gli incroci che teneva.</summary>
        public void Lascia()
        {
            for (int i = 0; i < m_tiene.Count; i++) m_net.Lascia(m_tiene[i].nodo, m_id);
            m_tiene.Clear();
            for (int i = 0; i < m_nodi.Count; i++) m_net.Lascia(m_nodi[i], m_id);   // anche quelli solo annunciati
        }

        void Riempi()
        {
            float metri = 0f;
            for (int i = 0; i < m_vie.Count; i++) metri += Lunga(i);
            while (m_nodi.Count < 24 && (m_nodi.Count < 4 || metri < Orizzonte + 40f))
            {
                bool obbligato = m_rotta.Count > 0;
                int k = m_nodi.Count - 1, n = obbligato ? m_rotta[0] : m_net.PickNextNode(m_nodi[k - 1], m_nodi[k], m_rng);
                if (obbligato) m_rotta.RemoveAt(0);
                for (int prova = 0; prova < 5 && !obbligato && TornaIndietro(k, n); prova++) n = m_net.PickNextNode(m_nodi[k - 1], m_nodi[k], m_rng);
                if (n == m_nodi[k] || !m_net.TryGetEdge(m_nodi[k], n, out var e)) break;
                m_nodi.Add(n); m_vie.Add(e);
                metri += Lunga(m_vie.Count - 1);
            }
        }

        /// <summary>Andando dall'ultimo nodo a 'n' farebbe un'inversione in pochi metri (entra in una rotatoria ed esce dal ramo accanto)?
        /// Conta anche la via dopo, se da 'n' si può uscire da una parte sola.</summary>
        bool TornaIndietro(int ultimo, int n)
        {
            Vector3 qui = Piano(m_net.nodes[n].pos), via = qui - P(ultimo);
            if (Inverte(ultimo, via.normalized, 0f)) return true;
            int poi = m_net.UnicaUscita(m_nodi[ultimo], n);
            return poi >= 0 && Inverte(ultimo, (Piano(m_net.nodes[poi].pos) - qui).normalized, via.magnitude);
        }

        bool Inverte(int ultimo, Vector3 via, float metri)
        {
            for (int i = ultimo - 1; i >= 0 && metri < 14f; metri += Lunga(i), i--)
                if (Vector3.Dot(Verso(i), via) < -0.7f) return true;
            return false;
        }

        // ---- la forma della strada

        static Vector3 Piano(Vector3 v) { v.y = 0f; return v; }
        Vector3 P(int i) => Piano(m_net.nodes[m_nodi[i]].pos);
        float Lunga(int i) => (P(i + 1) - P(i)).magnitude;
        Vector3 Verso(int i) { Vector3 d = P(i + 1) - P(i); return d.sqrMagnitude > 0.0025f ? d.normalized : Vector3.forward; }
        static Vector3 Destra(Vector3 d) => new Vector3(d.z, 0f, -d.x);

        /// <summary>Quanto sta a destra dell'asse: nelle vie a senso unico in mezzo, fra le auto parcheggiate.</summary>
        public static float Corsia(in RoadNetwork.Edge e) => e.unico ? 0f : Mathf.Clamp(e.width * 0.25f, e.width < 4.4f ? 1.2f : 1.35f, 3f);

        /// <summary>La velocità della via; dove in due ci si passa appena si va piano.</summary>
        static float Limite(in RoadNetwork.Edge e) => !e.unico && e.width < 5f ? Mathf.Min(e.speed, e.width < 4.2f ? 5f : 6.5f) : e.speed;

        /// <summary>Lo spigolo della corsia al nodo i; 'dopo' = il secondo, dove si torna indietro (i due versi non hanno uno spigolo solo).</summary>
        Vector3 Spigolo(int i, bool dopo = false)
        {
            bool c1 = i > 0 || m_prima >= 0, c2 = i < m_vie.Count;
            Vector3 q = P(i);
            Vector3 d2 = c2 ? Verso(i) : Verso(i - 1);
            Vector3 d1 = i > 0 ? Verso(i - 1) : c1 ? (q - Piano(m_net.nodes[m_prima].pos)).normalized : d2;
            float l2 = Corsia(m_vie[c2 ? i : i - 1]), l1 = i > 0 ? Corsia(m_vie[i - 1]) : l2;
            Vector3 r1 = Destra(d1), r2 = Destra(d2);
            if (Vector3.Dot(d1, d2) < -0.5f) return dopo ? q + r2 * l2 : q + r1 * l1;
            Vector3 b = (r1 + r2).normalized;
            float l = (l1 + l2) * 0.5f;
            // dove il doppio senso diventa senso unico si resta sulla destra fino in fondo: di là arrivano ancora
            if (i > 0 && c2 && m_vie[i - 1].unico != m_vie[i].unico)
                l = Mathf.Max(l, Mathf.Min(Mathf.Max(l1, l2), (m_vie[i - 1].unico ? m_vie[i - 1] : m_vie[i]).width * 0.5f - 0.8f));
            return q + b * (l / Mathf.Max(0.7f, Vector3.Dot(b, r1)));
        }

        /// <summary>Quanto è lontano un punto dalla corsia del tratto i.</summary>
        float Distanza(int i, Vector3 pos)
        {
            Vector3 a = Spigolo(i, true), v = Spigolo(i + 1) - a;
            return (a + v * Mathf.Clamp01(Vector3.Dot(pos - a, v) / Mathf.Max(0.01f, v.sqrMagnitude)) - pos).magnitude;
        }

        void Scorri()
        {
            m_percorsi += Lunga(0);
            for (int i = 0; i < m_tiene.Count; i++)
                if (m_tiene[i].nodo == m_nodi[1] && m_tiene[i].metri < 0f) m_tiene[i] = (m_nodi[1], m_percorsi);
            if (!m_vie[1].unico && (m_net.nodes[m_nodi[1]].strettoia || Gradi(1) > (m_vie[1].width < 5.7f ? 20f : 60f))) { m_storta = true; m_curva = m_percorsi; }
            m_prima = m_nodi[0];
            m_nodi.RemoveAt(0); m_vie.RemoveAt(0);
        }

        /// <summary>Quanti metri avanti si guarda per sterzare.</summary>
        public float Sguardo(float velocita) => m_storta ? Mathf.Clamp(2f + Mathf.Max(0f, velocita) * 0.55f, 3.2f, 8f)     // appena girato: si raddrizza subito
            : Mathf.Clamp(4f + Mathf.Max(0f, velocita) * 0.55f, 4.5f, 18f);

        /// <summary>Aggiorna a che punto è l'auto (il centro) e lascia gli incroci che ha alle spalle.</summary>
        public void Avanza(Vector3 pos, Vector3 muso, float mezza)
        {
            pos = Piano(pos);
            // finito lontano dalla sua corsia (una curva troppo stretta, un ostacolo aggirato): riprende dal tratto più vicino fra i prossimi
            float fuori = Distanza(0, pos);
            if (fuori > 2.5f)
                for (int k = 1, salta = 0; k <= 4 && k + 1 < m_vie.Count; k++)
                {
                    float f = Distanza(k, pos);
                    if (f < fuori - 1.5f) { for (; salta < k; salta++) Scorri(); fuori = f; }
                }
            for (int giro = 0; giro < 6; giro++)
            {
                float lunga = Lunga(0);
                m_lungo = Vector3.Dot(pos - P(0), Verso(0));
                if (m_nodi.Count < 3) { Riempi(); if (m_nodi.Count < 3) return; }
                float resta = lunga - m_lungo;
                bool passa = resta < 0.6f;
                if (!passa && resta < 12f)
                {
                    // in curva si taglia: è già sul tratto dopo se gli sta più vicino
                    Vector3 v = Verso(1), q = pos - Spigolo(1, true);
                    float s = Vector3.Dot(q, v);
                    if (s > 0f && s < Lunga(1) + 4f && Vector3.Dot(v, Verso(0)) > -0.5f)
                        passa = Mathf.Abs(Vector3.Dot(q, Destra(v))) < Mathf.Abs(Vector3.Dot(pos - Spigolo(1), Destra(Verso(0))));
                }
                if (!passa) break;
                Scorri();
                Riempi();
            }
            // dopo una svolta stretta si finisce larghi: piano, e l'incrocio resta suo, finché non è tornata nella sua corsia
            m_fuori = Distanza(0, pos);
            bool dritta = m_fuori < 0.4f && Vector3.Dot(Piano(muso).normalized, Verso(0)) > 0.985f;
            if (m_storta && (dritta && m_percorsi + m_lungo - m_curva > 2f || m_percorsi + m_lungo - m_curva > 18f)) m_storta = false;
            float qui = m_percorsi + Mathf.Max(0f, m_lungo);
            for (int i = m_tiene.Count - 1; i >= 0; i--)
                if (m_tiene[i].metri >= 0f && qui - m_tiene[i].metri > mezza + (m_storta && !m_vie[0].unico ? 14f : 2f)) { m_net.Lascia(m_tiene[i].nodo, m_id); m_tiene.RemoveAt(i); }
        }

        /// <summary>Il punto della sua corsia fra tanti metri; 'scarto' = quanto ne sta fuori, a destra (sorpassi, ostacoli).</summary>
        public Vector3 Punto(Vector3 pos, float metri, float scarto = 0f, float mezzaLarga = 0.9f)
        {
            pos = Piano(pos);
            Vector3 a = Spigolo(0, true);
            for (int i = 0; i < m_vie.Count; i++)
            {
                Vector3 b = Spigolo(i + 1), v = b - a;
                float l = v.magnitude;
                if (l > 0.05f)
                {
                    v /= l;
                    float da = i == 0 ? Mathf.Clamp(Vector3.Dot(pos - a, v), 0f, l) : 0f;
                    if (da + metri <= l || i == m_vie.Count - 1)
                    {
                        // lo scarto non porta mai fuori dalla carreggiata
                        float corsia = Corsia(m_vie[i]), max = Mathf.Max(0.3f, m_vie[i].width * 0.5f - mezzaLarga - 0.3f);
                        return a + v * Mathf.Min(da + metri, l) + Destra(v) * (scarto == 0f ? 0f : Mathf.Clamp(corsia + scarto, -max, max) - corsia);
                    }
                    metri -= l - da;
                }
                a = Spigolo(i + 1, true);
            }
            return a;
        }

        // ---- quanto si può andare

        /// <summary>Metri dal centro di un incrocio a dove ci si ferma: il bordo della via più larga che si incrocia, più uno.</summary>
        float Bordo(int i)
        {
            float largo = m_vie[i - 1].unico || m_vie[i - 1].width >= 5.7f ? 2f : 3f;       // nei vicoli chi svolta passa rasente
            if (m_net.nodes[m_nodi[i]].strettoia && m_vie[i - 1].width >= 5.7f) largo = 8f;      // da un gomito si esce larghi
            Vector3 v = Verso(i - 1);
            foreach (var e in m_net.nodes[m_nodi[i]].edges)
            {
                if (e.to == m_nodi[i - 1]) continue;
                float lungo = Vector3.Dot(v, (Piano(m_net.nodes[e.to].pos) - P(i)).normalized);
                if (Mathf.Abs(lungo) < 0.8f) largo = Mathf.Max(largo, e.width * 0.5f);
                // chi arriva di lì e gira nella mia via fa più di un angolo retto: esce dalla curva ancora di traverso
                if (lungo < -0.2f && m_vie[i - 1].width >= 5.7f && m_net.TryGetEdge(e.to, m_nodi[i], out var arriva) && !arriva.contromano) largo = Mathf.Max(largo, 7f);
                // un braccio che arriva quasi dalla mia stessa parte: ci si ferma dove le due corsie sono ancora staccate
                if (lungo < 0f) largo = Mathf.Max(largo, Mathf.Min(11f, 1.5f / Mathf.Sqrt(Mathf.Max(0.001f, (1f + lungo) * 0.5f))));
                if (lungo < -0.5f)       // e il muso non deve sporgere nella corsia di là: 0,9 m è mezza auto
                {
                    Vector3 b = (Piano(m_net.nodes[e.to].pos) - P(i)).normalized;
                    float mio = Vector3.Dot(b, Destra(v)) > 0f ? Corsia(m_vie[i - 1]) + 0.9f : 0.9f - Corsia(m_vie[i - 1]);
                    largo = Mathf.Max(largo, Mathf.Min(9f, (Corsia(e) + 0.9f - mio * lungo) / Mathf.Sqrt(Mathf.Max(0.01f, 1f - lungo * lungo))));
                }
            }
            return largo + 1f;
        }

        float Gradi(int i) => Vector3.Angle(Verso(i - 1), Verso(i));

        /// <summary>Una curva stretta disegnata a pezzetti: ogni punto piega poco, ma tutti insieme (in una decina di metri) fanno un giro.</summary>
        float InTondo(int i)
        {
            float giro = 0f, lungo = 0f;
            int k = i;
            bool dentro = i == 1 && m_prima >= 0 && Lunga(0) < 7f;      // è già nel giro: conta anche il punto appena passato
            if (dentro) { giro = Vector3.SignedAngle(P(0) - Piano(m_net.nodes[m_prima].pos), Verso(0), Vector3.up); lungo = Lunga(0); }
            for (; k < m_vie.Count; k++)
            {
                giro += Vector3.SignedAngle(Verso(k - 1), Verso(k), Vector3.up);
                if (k + 1 >= m_vie.Count || lungo + Lunga(k) > 10f) break;
                lungo += Lunga(k);
            }
            if (k == i && !dentro || Mathf.Abs(giro) < 50f || k >= m_vie.Count) return float.PositiveInfinity;
            lungo += (dentro ? 2f : Mathf.Min(5f, Lunga(i - 1)) * 0.5f) + Mathf.Min(5f, Lunga(k)) * 0.5f;
            float raggio = lungo / (Mathf.Abs(giro) * Mathf.Deg2Rad) + (giro > 0f ? -1f : 1f) * Corsia(m_vie[i]);     // a destra si gira più stretti
            return Mathf.Max(3.2f, Mathf.Sqrt(Precedenze.DiLato * Mathf.Max(1f, raggio)));
        }

        /// <summary>La velocità giusta adesso, contando limiti, curve, semafori e precedenze (non chi sta davanti: quello lo vede chi guida).</summary>
        public float Velocita(in Vista o)
        {
            Aspetta = false;
            m_ora = o.ora;
            for (int i = 0; i < m_tiene.Count; i++) if (m_tiene[i].metri >= 0f) m_net.Tieni(m_tiene[i].nodo, m_id, o.ora);
            float vmax = Limite(m_vie[0]) * o.fattore;
            if (m_prima >= 0 && (m_storta || m_lungo < 4f))       // la curva appena fatta: si riprende quando l'auto è dritta
                vmax = Mathf.Min(vmax, Precedenze.InCurva(Vector3.Angle(P(0) - Piano(m_net.nodes[m_prima].pos), Verso(0)), Lunga(0), Lunga(0), m_net.nodes[Da].IsIntersection));
            if (m_storta && !m_vie[0].unico) vmax = Mathf.Min(vmax, m_vie[0].width < 5.7f ? 3f : 4.5f);     // è ancora di traverso, e di là può arrivare qualcuno
            if (o.rosso < float.PositiveInfinity)
            {
                vmax = o.rosso < 1.3f ? 0f : Mathf.Min(vmax, Precedenze.Verso(0f, o.rosso - 1f));
                Aspetta = true;
            }

            bool fermo = false;
            float d = Lunga(0) - m_lungo, prima = -1000f;       // dal centro dell'auto al nodo i, e a quello prima
            for (int i = 1; i < m_vie.Count && d < Orizzonte; i++)
            {
                float l1 = Lunga(i - 1), l2 = Lunga(i);
                bool incrocio = m_net.nodes[m_nodi[i]].IsIntersection;
                vmax = Mathf.Min(vmax, Precedenze.Verso(Precedenze.InCurva(Gradi(i), l1, l2, incrocio), d - 4f));
                vmax = Mathf.Min(vmax, Precedenze.Verso(InTondo(i), d - 2f));
                vmax = Mathf.Min(vmax, Precedenze.Verso(Limite(m_vie[i]) * o.fattore, d));
                float muso = d - o.mezza;
                if (o.linea < muso + 1f && o.linea > prima - o.mezza)       // il cartello sta prima di questo incrocio
                {
                    if (o.stop && m_cede != m_nodi[i]) m_fermati = m_nodi[i];
                    m_cede = m_nodi[i];
                }
                if (m_net.nodes[m_nodi[i]].ATurno && !fermo)
                {
                    if (o.rosso < muso) { Molla(m_nodi[i]); fermo = true; }     // ha il rosso: l'incrocio resta a chi ha il verde
                    else if (!Impegna(i, d, o, ref vmax)) fermo = true;
                }
                prima = d;
                d += l2;
            }
            return vmax;
        }

        /// <summary>Chi scappa: una volta e mezza più forte, conta solo di non finire fuori in curva.</summary>
        public float Fuga()
        {
            float vmax = m_vie[0].speed * 1.55f, d = Lunga(0) - m_lungo;
            for (int i = 1; i < m_vie.Count && d < 60f; d += Lunga(i), i++)
                vmax = Mathf.Min(vmax, Precedenze.Verso(Precedenze.InCurva(Gradi(i), Lunga(i - 1), Lunga(i), m_net.nodes[m_nodi[i]].IsIntersection) * 1.35f, d - 4f, 4f));
            return vmax;
        }

        /// <summary>Di corsa a un intervento (<see cref="Segui"/>): niente semafori né precedenze, ma agli incroci guarda, e quelli che ha davanti
        /// se li prende: il traffico che sente la sirena aspetta.</summary>
        public float Corsa(float ora)
        {
            Aspetta = false;
            m_ora = ora;
            for (int i = 0; i < m_tiene.Count; i++) if (m_tiene[i].metri >= 0f) m_net.Tieni(m_tiene[i].nodo, m_id, ora);
            float vmax = Mathf.Min(Svelta(0), Precedenze.Verso(0f, Mancano - 0.8f, 2f)), d = Lunga(0) - m_lungo;
            for (int i = 1; i < m_vie.Count && d < 90f; d += Lunga(i), i++)
            {
                var nodo = m_net.nodes[m_nodi[i]];
                float v = Mathf.Min(Precedenze.InCurva(Gradi(i), Lunga(i - 1), Lunga(i), nodo.IsIntersection), InTondo(i)) * 1.15f;
                if (nodo.IsIntersection) v = Mathf.Min(v, 9f);
                vmax = Mathf.Min(vmax, Precedenze.Verso(v, d - 4f, 3f));
                vmax = Mathf.Min(vmax, Precedenze.Verso(Svelta(i), d, 3f));
                if (!nodo.ATurno || d > 45f || d > Mancano + 8f) continue;
                bool suo = Tiene(m_nodi[i]);
                m_net.Occupa(m_nodi[i], m_id, m_nodi[i - 1], m_nodi[i + 1], 99, ora);
                if (!suo) m_tiene.Add((m_nodi[i], -1f));
            }
            return vmax;
        }

        /// <summary>A sirena accesa si corre anche dove il limite è basso; nelle strettoie no.</summary>
        float Svelta(int i) => m_vie[i].width < 4.5f && !m_vie[i].unico ? 7f : Mathf.Clamp(m_vie[i].speed * 1.35f, 11f, 21f);

        bool Tiene(int nodo) { for (int i = 0; i < m_tiene.Count; i++) if (m_tiene[i].nodo == nodo) return true; return false; }

        void Molla(int nodo)
        {
            m_net.Lascia(nodo, m_id);
            for (int i = m_tiene.Count - 1; i >= 0; i--) if (m_tiene[i].nodo == nodo) m_tiene.RemoveAt(i);
        }

        /// <summary>L'incrocio i, col centro a d metri: vero se è libero o ancora lontano; se deve aspettare abbassa la velocità e dà falso.</summary>
        bool Impegna(int i, float d, in Vista o, ref float vmax)
        {
            int nodo = m_nodi[i];
            float bordo = Bordo(i), linea = d - o.mezza - bordo;         // dal muso a dove ci si ferma
            bool suo = Tiene(nodo);
            if (!suo && o.linea < float.PositiveInfinity && m_cede == nodo) linea = Mathf.Min(linea, o.linea - 0.4f);

            float v = Mathf.Max(0f, o.velocita);
            if (!suo && linea > v * v / (2f * Precedenze.Frenata) + v * 0.4f + 4f)
            {
                float fra = d / Mathf.Max(v, 3f);
                if (fra < 6f) Annuncia(i, o.ora + fra);
                return true;
            }

            bool nellAnello = m_vie[i - 1].rotatoria;
            if (!suo)
            {
                if (linea < -2f)                                         // il muso è già dentro: fermarsi lì è peggio
                {
                    m_net.Occupa(nodo, m_id, m_nodi[i - 1], m_nodi[i + 1], Rango(i), o.ora);
                    m_tiene.Add((nodo, -1f));
                    return true;
                }
                if (m_fermati == nodo && linea < 2f && v < 0.4f) m_fermati = -1;
                // di là c'è una coda ferma: non ci si pianta in mezzo all'incrocio
                bool pieno = !nellAnello && o.davanti < 1.5f && o.spazio > linea + 1f && o.spazio < d + bordo + o.mezza + 1f;
                float aspetta = m_attende == nodo && m_attesaDa >= 0f ? o.ora - m_attesaDa : 0f;
                if (pieno) m_net.Lascia(nodo, m_id);
                else Annuncia(i, o.ora + Mathf.Max(d / Mathf.Max(v, 3f), v < 0.5f ? 1.5f : 0f));
                if (m_fermati == nodo || pieno && aspetta < 20f || o.estraneo && aspetta < 9f) return Ferma(nodo, linea, o, ref vmax);
            }

            // due incroci attaccati (una strada a due carreggiate) si passano in un colpo solo, o si aspetta prima del primo
            int fine = i;
            float oltre = 0f;
            if (!nellAnello)
                while (fine + 1 < m_vie.Count && !m_vie[fine].rotatoria && (oltre = m_net.nodes[m_nodi[fine]].strettoia && m_net.nodes[m_nodi[fine + 1]].strettoia || Vicoletto(fine) ? Lunga(fine) : oltre + Lunga(fine)) < (Vicoletto(fine) ? 14f : o.mezza * 2f + 2f))
                {
                    if (!m_net.nodes[m_nodi[fine + 1]].ATurno) { if (fine + 2 >= m_vie.Count) break; fine++; continue; }
                    fine++;
                }
            for (int k = i; k <= fine; k++)
            {
                int n = m_nodi[k];
                if (k > i && !m_net.nodes[n].ATurno) continue;
                if (m_net.Passa(n, m_id, m_nodi[k - 1], m_nodi[k + 1], Rango(k), o.ora, m_attende == nodo ? m_attesaDa : -1f))
                {
                    if (!Tiene(n)) m_tiene.Add((n, -1f));
                    continue;
                }
                if (suo) return true;       // era già partito: finisce
                for (int j = i; j < k; j++) Molla(m_nodi[j]);
                if (n != nodo) Annuncia(i, o.ora + Mathf.Max(d / Mathf.Max(v, 3f), 1.5f));
                return Ferma(nodo, Indietro(k, linea, d, o.mezza), o, ref vmax);
            }
            if (m_attende == nodo) { m_attende = -1; m_attesaDa = -1f; }
            return true;
        }

        /// <summary>Un pezzo di vicolo corto dove si entra svoltando: se due ci entrano dai due capi non si incrociano, quindi si prende tutto o niente.</summary>
        bool Vicoletto(int i) => i > 0 && !m_vie[i].unico && m_vie[i].width < 4.4f && Lunga(i) < 14f && Gradi(i) > 40f;

        bool Ferma(int nodo, float linea, in Vista o, ref float vmax)
        {
            if (m_attende != nodo) { m_attende = nodo; m_attesaDa = -1f; }
            if (o.velocita < 0.5f && m_attesaDa < 0f) m_attesaDa = o.ora;
            vmax = linea < 1f ? 0f : Mathf.Min(vmax, Precedenze.Verso(0f, linea - 0.8f));      // i freni arrivano un attimo dopo: si punta un po' prima
            Aspetta = true;
            return false;
        }

        /// <summary>In una via stretta, se uno ci sta entrando di traverso, si aspetta più indietro: gli serve tutta la larghezza.</summary>
        float Indietro(int i, float linea, float d, float mezza) =>
            m_net.EntraDiTraverso(m_nodi[i], m_nodi[i - 1], m_id, m_nodi[i + 1]) ? Mathf.Min(linea, d - mezza - 10f) : linea;

        int Rango(int i) => m_net.Rango(m_nodi[i - 1], m_nodi[i], m_cede == m_nodi[i]);

        void Annuncia(int i, float arrivo) => m_net.Annuncia(m_nodi[i], m_id, m_nodi[i - 1], m_nodi[i + 1], Rango(i), arrivo, m_ora);

        /// <summary>Il centro del prossimo incrocio che non ha ancora impegnato, se è entro tanti metri.</summary>
        public bool Incrocio(float entro, out Vector3 centro)
        {
            centro = default;
            float d = Lunga(0) - m_lungo;
            for (int i = 1; i < m_vie.Count && d < entro; d += Lunga(i), i++)
                if (m_net.nodes[m_nodi[i]].IsIntersection)
                {
                    centro = P(i);
                    return !Tiene(m_nodi[i]);
                }
            return false;
        }

        // ---- frecce

        /// <summary>-1 a sinistra, 1 a destra, 0 spenta. In rotatoria si mette solo per uscire.</summary>
        public int Freccia(float metri)
        {
            if (m_prima >= 0 && m_lungo < 5f && m_net.TryGetEdge(m_prima, Da, out var e))
            {
                int f = Svolta(e, m_vie[0], m_net.nodes[Da], P(0) - Piano(m_net.nodes[m_prima].pos), Verso(0));
                if (f != 0 && f != 2) return f;
            }
            float d = Lunga(0) - m_lungo;
            for (int i = 1; i < m_vie.Count && d < metri; i++)
            {
                int f = Svolta(m_vie[i - 1], m_vie[i], m_net.nodes[m_nodi[i]], Verso(i - 1), Verso(i));
                if (f != 0) return f == 2 ? 0 : f;
                d += Lunga(i);
            }
            return 0;
        }

        /// <summary>2 = entra in rotatoria: niente freccia, e non si guarda oltre.</summary>
        static int Svolta(in RoadNetwork.Edge da, in RoadNetwork.Edge a, RoadNetwork.Node nodo, Vector3 v1, Vector3 v2)
        {
            if (da.rotatoria) return a.rotatoria ? 0 : 1;
            if (a.rotatoria) return 2;
            if (!nodo.IsIntersection) return 0;
            float g = Vector3.SignedAngle(v1, v2, Vector3.up);
            return Mathf.Abs(g) < 32f ? 0 : g > 0f ? 1 : -1;
        }
    }
}
