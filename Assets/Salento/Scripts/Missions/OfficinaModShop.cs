using System.Collections.Generic;
using Salento.Core;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Officina "alla GTA": ci entri al volante, la telecamera gira attorno alla macchina e a sinistra c'è il menu
    /// a categorie (verniciatura, disegni, cerchi, alettoni, fari, parafanghi, scarico, tetto, prestazioni...). Ogni auto vede solo i pezzi che ha.
    /// Scorrendo le voci il pezzo o il colore si vede subito sull'auto; si paga solo quando si conferma.
    /// La apre e la disegna SalentoActivities (tasto E in officina mentre si è in macchina).
    /// </summary>
    public sealed class OfficinaModShop
    {
        enum Kind { Repair, Paint, Disegni, Secondo, Wheels, Parts, Performance, Doors, Exit }

        sealed class Category
        {
            public string title;
            public Kind kind;
            public (string id, string label, int price)[] parts;
            public float yaw, pitch, dist;      // telecamera: yaw 0 = dietro l'auto, 180 = davanti
            public Vector3 look;                // punto guardato, in frazioni di larghezza, altezza e lunghezza
        }

        const int RepairCost = 40, PaintCost = 35, WheelCost = 25;
        static readonly int[] s_turboCost = { 250, 550, 950 };
        const int HandlingCost = 300, ArmorCost = 400;

        static readonly Category[] s_all =
        {
            new Category { title = "Riparazione", kind = Kind.Repair },
            new Category { title = "Verniciatura", kind = Kind.Paint, yaw = 215f, pitch = 15f, dist = 1.25f, look = new Vector3(0f, 0.45f, 0f) },
            new Category
            {
                title = "Due colori e strisce", kind = Kind.Disegni, yaw = 215f, pitch = 17f, dist = 1.25f, look = new Vector3(0f, 0.45f, 0f),
                parts = new[] { ("filetto", "Filetto sottile", 50), ("banda", "Banda bassa sulla fiancata", 60), ("cofano", "Cofano scuro da rally", 70),
                    ("striscia_storta", "Striscia laterale sul cofano", 80), ("strisce", "Strisce da corsa", 90), ("tetto", "Tetto a contrasto", 100),
                    ("fascia_bassa", "Fascia bassa", 100), ("due_toni", "Due toni", 150) }
            },
            new Category
            {
                title = "Grafiche", kind = Kind.Disegni, yaw = 215f, pitch = 17f, dist = 1.25f, look = new Vector3(0f, 0.45f, 0f),
                parts = new[] { ("numero", "Numero di gara", 80), ("stella", "Stella", 80), ("scacchi", "Scacchi", 90), ("graffi", "Graffi", 90),
                    ("settanta", "Righe anni '70", 100), ("saetta", "Saetta", 110), ("ragnatela", "Ragnatela", 110), ("sole", "Sole", 120), ("geco", "Geco", 120),
                    ("onde", "Onde", 130), ("polpo", "Polpo", 130), ("taranta", "Taranta sul cofano", 140), ("ulivo", "Ramo d'ulivo", 140), ("tribale", "Tribale", 140),
                    ("rosone", "Rosone barocco", 150), ("luminarie", "Luminarie della festa", 160), ("fichi", "Fichi d'India", 160), ("fiamme", "Fiamme", 200),
                    ("mimetico", "Mimetico", 200) }
            },
            new Category { title = "Cerchi", kind = Kind.Wheels, yaw = 105f, pitch = 5f, dist = 0.62f, look = new Vector3(-0.5f, 0.22f, 0.30f) },
            new Category
            {
                title = "Alettoni", kind = Kind.Parts, yaw = 28f, pitch = 17f, dist = 1.0f, look = new Vector3(0f, 0.6f, -0.3f),
                parts = new[] { (VehicleCustomizer.StockSpoiler, "Spoiler Lip", 60), (VehicleCustomizer.OptSpoiler, "Alettone GT", 180),
                    ("Mod_Opt_LabbroBaule", "Labbro sul baule", 90), ("Mod_Opt_Visiera", "Visiera sul lunotto", 90),
                    ("Mod_Opt_SpoilerRally", "Spoiler da rally", 220), ("Mod_Opt_AlaEnorme", "Ala enorme", 350) }
            },
            new Category
            {
                title = "Fari", kind = Kind.Parts, yaw = 205f, pitch = 8f, dist = 0.7f, look = new Vector3(0f, 0.32f, 0.4f),
                parts = new[] { ("Mod_Opt_FariTondi", "Due fari tondi", 70), ("Mod_Opt_QuattroFari", "Quattro fari da rally", 160), ("Mod_Opt_Fendinebbia", "Fendinebbia tondi", 70) }
            },
            new Category
            {
                title = "Fiancate", kind = Kind.Parts, yaw = 135f, pitch = 12f, dist = 0.95f, look = new Vector3(-0.2f, 0.35f, 0.1f),
                parts = new[] { ("Mod_Opt_Parafanghi", "Parafanghi larghi", 280), ("Mod_Opt_Specchietti", "Specchietti cromati", 40),
                    ("Mod_Opt_Paraspruzzi", "Paraspruzzi", 40), ("Mod_Opt_ArchiCromati", "Filetti cromati", 90) }
            },
            new Category
            {
                title = "Lunotto e baule", kind = Kind.Parts, yaw = 28f, pitch = 20f, dist = 0.85f, look = new Vector3(0f, 0.7f, -0.25f),
                parts = new[] { ("Mod_Opt_Lamelle", "Lamelle nere", 110), ("Mod_Opt_Boomerang", "Antenna TV a boomerang", 120) }
            },
            new Category
            {
                title = "Scarico", kind = Kind.Parts, yaw = 24f, pitch = 5f, dist = 0.55f, look = new Vector3(0f, 0.18f, -0.42f),
                parts = new[] { ("Mod_Opt_DoppioScarico", "Doppio scarico cromato", 130), ("Mod_Opt_TubiAlti", "Tubi alti fin sopra il tetto", 180) }
            },
            new Category
            {
                title = "Portapacchi", kind = Kind.Parts, yaw = 40f, pitch = 28f, dist = 1.0f, look = new Vector3(0f, 0.65f, -0.2f),
                parts = new[] { ("Mod_Opt_Portapacchi", "Portapacchi cromato", 80), ("Mod_Opt_Cesto", "Portapacchi a cesto", 120) }
            },
            new Category
            {
                title = "Minigonne", kind = Kind.Parts, yaw = 100f, pitch = 4f, dist = 0.95f, look = new Vector3(-0.5f, 0.2f, 0f),
                parts = new[] { (VehicleCustomizer.OptSkirts, "Minigonne sportive", 120), ("Mod_Opt_MinigonneCromo", "Minigonne col filo cromato", 200) }
            },
            new Category
            {
                title = "Cofano", kind = Kind.Parts, yaw = 200f, pitch = 28f, dist = 0.95f, look = new Vector3(0f, 0.5f, 0.3f),
                parts = new[] { (VehicleCustomizer.OptScoop, "Presa d'aria", 150), ("Mod_Opt_Mascotte", "Ala cromata sul cofano", 60) }
            },
            new Category
            {
                title = "Tetto", kind = Kind.Parts, yaw = 215f, pitch = 32f, dist = 1.2f, look = new Vector3(0f, 0.7f, 0f),
                parts = new[] { ("Mod_BarreTetto", "Barre portatutto", 40), ("Mod_Bagagli", "Valigie per il mare", 60), ("Mod_Opt_Aletta", "Aletta parasole", 60),
                    ("Mod_Opt_Mancorrenti", "Barre lunghe cromate", 90), ("Mod_Opt_Tendalino", "Tendalino", 200),
                    ("Mod_Opt_Trombe", "Trombe da arrotino", 150) }
            },
            new Category
            {
                title = "Fuoristrada", kind = Kind.Parts, yaw = 215f, pitch = 12f, dist = 1.25f, look = new Vector3(0f, 0.4f, 0f),
                parts = new[]
                {
                    ("Mod_Fascia", "Fasce paracolpi", 50), ("Mod_Bullbar", "Paracolpi davanti", 90),
                    ("Mod_RuotaScorta", "Ruota di scorta", 45), ("Mod_Modanatura", "Modanature", 20),
                    ("Mod_Opt_Paracolpi", "Paracolpi a tubi", 180), ("Mod_Opt_Snorkel", "Snorkel da guado", 150),
                    ("Mod_Opt_RollBar", "Roll-bar sul cassone", 220), ("Mod_Opt_FariTetto", "Cinque fari sul tetto", 260)
                }
            },
            new Category { title = "Prestazioni", kind = Kind.Performance, yaw = 180f, pitch = 13f, dist = 1.2f, look = new Vector3(0f, 0.45f, 0.2f) },
            new Category { title = "Sportelli", kind = Kind.Doors },
            new Category { title = "Esci dall'officina", kind = Kind.Exit },
        };

        /// <summary>Si apre scegliendo un disegno: le tinte per il secondo colore. Non sta nell'elenco delle categorie.</summary>
        static readonly Category s_secondo = new Category { title = "Secondo colore", kind = Kind.Secondo, yaw = 215f, pitch = 17f, dist = 1.25f, look = new Vector3(0f, 0.45f, 0f) };

        // i pezzi della coda prima del lip di serie: SetModule li rende esclusivi, e nel ripristino conta l'ordine
        internal static IReadOnlyList<string> ModuleIds => s_moduleIds;
        static readonly string[] s_moduleIds =
        {
            VehicleCustomizer.OptSpoiler, "Mod_Opt_LabbroBaule", "Mod_Opt_Visiera", "Mod_Opt_SpoilerRally", "Mod_Opt_AlaEnorme", "Mod_Opt_Portapacchi",
            VehicleCustomizer.StockSpoiler, VehicleCustomizer.OptSkirts, VehicleCustomizer.OptScoop,
            "Mod_BarreTetto", "Mod_Bagagli", "Mod_Fascia", "Mod_Bullbar", "Mod_RuotaScorta", "Mod_Modanatura",
            "Mod_Opt_FariTondi", "Mod_Opt_QuattroFari", "Mod_Opt_Parafanghi", "Mod_Opt_Specchietti", "Mod_Opt_Lamelle", "Mod_Opt_DoppioScarico", "Mod_Opt_Aletta",
            "Mod_Opt_Paracolpi", "Mod_Opt_Snorkel", "Mod_Opt_Cesto", "Mod_Opt_RollBar", "Mod_Opt_FariTetto",
            "Mod_Opt_Mancorrenti", "Mod_Opt_Tendalino", "Mod_Opt_Trombe", "Mod_Opt_Paraspruzzi",
            "Mod_Opt_ArchiCromati", "Mod_Opt_MinigonneCromo", "Mod_Opt_Mascotte", "Mod_Opt_Boomerang",
            "Mod_Opt_TubiAlti", "Mod_Opt_Fendinebbia"
        };

        readonly List<Category> m_cats = new List<Category>();
        readonly bool[] m_moduleOn = new bool[s_moduleIds.Length];
        Car m_car;
        SalentoSave m_save;
        string m_title = "";
        int m_cat = -1, m_rootSel, m_sel;
        Color m_paint, m_wheel, m_secondo;
        string m_disegno = "";              // quello pagato; "" = tinta unita
        int m_scelto = -1;                  // il disegno di cui si sta scegliendo il secondo colore, -1 = nessuno
        bool m_doorsOpen;
        float m_openedAt, m_orbit, m_userYaw;
        Rect m_fuori;                       // lo schermo accanto al pannello: col tocco, lì un dito gira la telecamera
        float m_ditoFino;                   // fino a quando il giro lento aspetta il dito
        string m_msg;
        float m_msgUntil;

        public bool Active => m_car != null;

        Category Aperta => m_scelto >= 0 ? s_secondo : m_cats[m_cat];

        public void Open(string shopTitle, Car car, SalentoSave save)
        {
            if (car == null || save == null || car.IsWrecked) return;
            m_car = car;
            m_save = save;
            m_title = shopTitle ?? "Officina";
            m_cat = -1;
            m_rootSel = 0;
            m_sel = 0;
            m_doorsOpen = false;
            m_openedAt = Time.unscaledTime;
            m_orbit = 205f;
            m_userYaw = 0f;
            m_fuori = default;
            m_ditoFino = 0f;
            m_msg = null;

            // le elaborazioni già comprate valgono per ogni mezzo che porti in officina
            if (car.TurboLevel < save.carTurboLevel || car.ArmorLevel < save.carArmorLevel || car.HandlingLevel < save.carHandlingLevel)
            {
                ApplyTuning();
                Say("Don Mimmo: «Te l'aggiu rimontate tutte, le elaborazioni toe!»");
            }
            m_paint = car.CurrentPaint;
            m_wheel = car.CurrentWheelPaint;
            m_disegno = car.Disegno;
            m_secondo = car.SecondoColore;
            m_scelto = -1;
            car.PreparaPezzi();
            SnapshotModules();

            m_cats.Clear();
            foreach (var c in s_all)
            {
                if (c.kind == Kind.Doors && !car.HasDoors) continue;
                if (c.kind != Kind.Parts && c.kind != Kind.Disegni) { m_cats.Add(c); continue; }
                bool disegni = c.kind == Kind.Disegni;
                var suoi = System.Array.FindAll(c.parts, p => disegni ? car.HaDisegno(p.id) : car.HasVisualModule(p.id));
                if (suoi.Length > 0)
                    m_cats.Add(new Category { title = c.title, kind = c.kind, parts = suoi, yaw = c.yaw, pitch = c.pitch, dist = c.dist, look = c.look });
            }
            car.accelerator = car.steering = 0f;
            car.handBrake = true;
            SalentoAudio.PlayUi("ui_ok");
        }

        public void Close()
        {
            if (m_car != null)
            {
                RevertPreview();
                if (m_doorsOpen) m_car.SetDoorsOpen(false);
            }
            m_car = null;
            m_save = null;
            FollowCamera.ShowroomTarget = null;
        }

        void SnapshotModules()
        {
            for (int i = 0; i < s_moduleIds.Length; i++) m_moduleOn[i] = m_car.IsVisualModuleActive(s_moduleIds[i]);
        }

        void RestoreModules()
        {
            for (int i = 0; i < s_moduleIds.Length; i++)
                if (m_car.HasVisualModule(s_moduleIds[i])) m_car.SetVisualModule(s_moduleIds[i], m_moduleOn[i]);
        }

        void RevertPreview()
        {
            m_car.Paint(m_paint);
            m_car.PaintWheels(m_wheel);
            m_car.Decora(m_disegno, m_secondo);
            RestoreModules();
        }

        void ApplyTuning()
        {
            float ratio = Mathf.Clamp01(m_car.Health / Mathf.Max(1f, m_car.MaxHealth));
            m_car.ApplyTuning(m_save.carTurboLevel, m_save.carArmorLevel, m_save.carHandlingLevel);
            m_car.Health = Mathf.Clamp(m_car.MaxHealth * ratio, 1f, m_car.MaxHealth);   // niente riparazione gratis
        }

        void Say(string msg)
        {
            m_msg = msg;
            m_msgUntil = Time.unscaledTime + 3.5f;
        }

        // ------------------------------------------------------------------ voci

        int RowCount()
        {
            if (m_cat < 0) return m_cats.Count;
            var c = Aperta;
            switch (c.kind)
            {
                case Kind.Paint:
                case Kind.Secondo: return SalentoActivities.s_paints.Length;
                case Kind.Disegni: return c.parts.Length + 1;      // l'ultima voce è la tinta unita
                case Kind.Wheels: return SalentoActivities.s_wheelPaints.Length;
                case Kind.Parts: return c.parts.Length;
                case Kind.Performance: return 5;
                default: return 0;
            }
        }

        bool Damaged => m_car.Health < m_car.MaxHealth - 5f;

        void RowText(int i, out string label, out string right, out bool enabled)
        {
            enabled = true;
            right = "";
            if (m_cat < 0)
            {
                var c = m_cats[i];
                label = c.title;
                switch (c.kind)
                {
                    case Kind.Repair:
                        right = Damaged ? Hud.Euro(RepairCost) : "a posto";
                        enabled = Damaged;
                        break;
                    case Kind.Performance: right = $"motore {m_save.carTurboLevel}/3"; break;
                    case Kind.Doors: label = m_doorsOpen ? "Chiudi gli sportelli" : "Apri gli sportelli"; break;
                    case Kind.Exit: break;
                }
                return;
            }
            var cat = Aperta;
            switch (cat.kind)
            {
                case Kind.Paint:
                    label = SalentoActivities.s_paints[i].name;
                    right = m_paint == SalentoActivities.s_paints[i].color ? "tua" : Hud.Euro(PaintCost);
                    break;
                case Kind.Secondo:
                    label = SalentoActivities.s_paints[i].name;
                    if (SalentoActivities.s_paints[i].color == m_paint) { right = "è il primo colore"; enabled = false; }
                    else if (Confuso(i)) { right = "non si distingue"; enabled = false; }
                    else right = Addosso(i) ? "tuo" : Hud.Euro(PrezzoDisegno);
                    break;
                case Kind.Disegni:
                    if (i == cat.parts.Length)
                    {
                        label = "Tinta unita";
                        right = m_disegno == "" ? "tua" : "togli il disegno";
                        break;
                    }
                    label = cat.parts[i].label;
                    right = cat.parts[i].id == m_disegno ? "tuo · cambia colore" : Hud.Euro(cat.parts[i].price);
                    break;
                case Kind.Wheels:
                    label = SalentoActivities.s_wheelPaints[i].name;
                    right = m_wheel == SalentoActivities.s_wheelPaints[i].color ? "tuoi" : Hud.Euro(WheelCost);
                    break;
                case Kind.Parts:
                {
                    var p = cat.parts[i];
                    label = p.label;
                    if (!m_car.HasVisualModule(p.id)) { right = "non per questo mezzo"; enabled = false; }
                    else right = ModuleOn(p.id) ? "montato · togli" : Hud.Euro(p.price);
                    break;
                }
                default:
                    if (i < 3)
                    {
                        label = $"Motore, livello {i + 1}";
                        if (m_save.carTurboLevel > i) { right = "montato"; enabled = false; }
                        else if (m_save.carTurboLevel == i) right = Hud.Euro(s_turboCost[i]);
                        else { right = $"prima il livello {i}"; enabled = false; }
                    }
                    else if (i == 3)
                    {
                        label = "Assetto e freni sportivi";
                        if (m_save.carHandlingLevel > 0) { right = "montato"; enabled = false; }
                        else right = Hud.Euro(HandlingCost);
                    }
                    else
                    {
                        label = "Carrozzeria rinforzata";
                        if (m_save.carArmorLevel > 0) { right = "montata"; enabled = false; }
                        else right = Hud.Euro(ArmorCost);
                    }
                    break;
            }
        }

        (string id, string label, int price) DisegnoScelto => m_cats[m_cat].parts[m_scelto];

        /// <summary>Il disegno intero, o solo una mano di vernice se c'è già e cambia il colore.</summary>
        int PrezzoDisegno => DisegnoScelto.id == m_disegno ? PaintCost : DisegnoScelto.price;

        bool Confuso(int tinta) => Verniciatura.Confuso(m_car.Model, DisegnoScelto.id, SalentoActivities.s_paints[tinta].color);

        bool Addosso(int tinta) => DisegnoScelto.id == m_disegno && SalentoActivities.s_paints[tinta].color == m_secondo;

        /// <summary>La tinta che si stacca di più da quella dell'auto: con questa si prova un disegno prima di scegliere.</summary>
        int Contrasto(Color base_, string disegno)
        {
            int quale = 0;
            float piu = -1f;
            for (int i = 0; i < SalentoActivities.s_paints.Length; i++)
            {
                if (Verniciatura.Confuso(m_car.Model, disegno, SalentoActivities.s_paints[i].color)) continue;
                float d = Mathf.Abs(SalentoActivities.s_paints[i].color.grayscale - base_.grayscale);
                if (d > piu) { piu = d; quale = i; }
            }
            return quale;
        }

        bool ModuleOn(string id)
        {
            for (int i = 0; i < s_moduleIds.Length; i++)
                if (s_moduleIds[i] == id) return m_moduleOn[i];
            return false;
        }

        string Description()
        {
            if (m_cat < 0)
            {
                switch (m_cats[m_rootSel].kind)
                {
                    case Kind.Repair: return "Vetri nuovi, fari, paraurti e motore: come uscita dalla fabbrica.";
                    case Kind.Paint: return "Otto tinte salentine. La vedi addosso prima di pagare.";
                    case Kind.Disegni: return "Fatti sulle linee della tua auto. Il secondo colore lo scegli tu.";
                    case Kind.Wheels: return "La finitura dei cerchioni.";
                    case Kind.Performance: return "Motore, assetto e carrozzeria: valgono per tutti i mezzi che porti qui.";
                    case Kind.Doors: return "Per guardare gli interni.";
                    case Kind.Exit: return "Torni in strada con le modifiche pagate.";
                    default: return "Scorri i pezzi: quello evidenziato si vede subito sull'auto.";
                }
            }
            if (Aperta.kind == Kind.Disegni) return m_sel < Aperta.parts.Length ? "Conferma per scegliere il secondo colore: paghi solo dopo." : "Via il disegno, resta il colore dell'auto.";
            if (Aperta.kind != Kind.Performance) return "Lo vedi già addosso: paghi solo se confermi.";
            if (m_sel < 3) return "+18% di coppia e +16% di velocità massima a ogni livello.";
            return m_sel == 3 ? "+25% di tenuta in curva, baricentro basso, +30% di frenata." : "Regge quasi il doppio e sente il 35% in meno gli urti.";
        }

        // ------------------------------------------------------------------ comandi

        /// <summary>Da chiamare in Update finché Active: tastiera e telecamera. Si chiude da sola se l'auto non c'è più.</summary>
        public void Tick()
        {
            var ped = Ped.Instance;
            if (m_car == null || m_car.IsWrecked || ped == null || ped.IsDead || ped.CurrentVehicle != m_car)
            {
                Close();
                return;
            }
            int n = RowCount();
            int sel = m_cat < 0 ? m_rootSel : m_sel;
            int old = sel;
            if (Salento.Core.Comandi.Giu(KeyCode.UpArrow) || Salento.Core.Comandi.Giu(KeyCode.W)) sel = (sel + n - 1) % n;
            if (Salento.Core.Comandi.Giu(KeyCode.DownArrow) || Salento.Core.Comandi.Giu(KeyCode.S)) sel = (sel + 1) % n;
            if (sel != old) Highlight(sel);

            bool ready = Time.unscaledTime > m_openedAt + 0.25f;   // il tasto che ha aperto il menu non deve anche comprare
            if (ready && (Salento.Core.Comandi.Giu(KeyCode.Return) || Salento.Core.Comandi.Giu(KeyCode.KeypadEnter) || Salento.Core.Comandi.Giu(KeyCode.Space)))
                Confirm();
            else if (ready && (Salento.Core.Comandi.Giu(KeyCode.Escape) || Salento.Core.Comandi.Giu(KeyCode.Backspace)))
                Back();
            if (m_car == null) return;

            // non sul telefono: lì due dita giù valgono per Unity come il tasto destro, e questo giro si sommerebbe a quello del dito
            if (!Application.isMobilePlatform && Input.GetMouseButton(1)) m_userYaw += Input.GetAxis("Mouse X") * 4f;
            // col tocco: un dito trascinato accanto al pannello gira attorno all'auto, un giro intero da un bordo all'altro dello schermo
            float dito = Tocco.Trascinato(m_fuori).x;
            if (dito != 0f)
            {
                m_userYaw += dito * 360f / Mathf.Max(1, Screen.width);
                m_ditoFino = Time.unscaledTime + 1.5f;
            }
            UpdateCamera();
        }

        void Highlight(int sel)
        {
            if (m_cat < 0) m_rootSel = sel;
            else
            {
                m_sel = sel;
                Preview();
            }
            m_userYaw = 0f;
            SalentoAudio.PlayUi("hit");
        }

        void Preview()
        {
            var c = Aperta;
            switch (c.kind)
            {
                case Kind.Paint: m_car.Paint(SalentoActivities.s_paints[m_sel].color); break;
                case Kind.Disegni:
                    if (m_sel == c.parts.Length) m_car.Decora("", m_secondo);
                    else m_car.Decora(c.parts[m_sel].id, c.parts[m_sel].id == m_disegno ? m_secondo : SalentoActivities.s_paints[Contrasto(m_paint, c.parts[m_sel].id)].color);
                    break;
                case Kind.Secondo: m_car.Decora(DisegnoScelto.id, SalentoActivities.s_paints[m_sel].color); break;
                case Kind.Wheels: m_car.PaintWheels(SalentoActivities.s_wheelPaints[m_sel].color); break;
                case Kind.Parts:
                    RestoreModules();
                    var p = c.parts[m_sel];
                    if (m_car.HasVisualModule(p.id) && !ModuleOn(p.id)) m_car.SetVisualModule(p.id, true);
                    break;
            }
        }

        void Back()
        {
            if (m_cat < 0) { Close(); return; }
            if (m_scelto >= 0) TornaAiDisegni();
            else
            {
                RevertPreview();
                m_cat = -1;
            }
            m_userYaw = 0f;
            SalentoAudio.PlayUi("hit");
        }

        void TornaAiDisegni()
        {
            m_sel = m_scelto;
            m_scelto = -1;
            Preview();
        }

        void Confirm()
        {
            if (m_cat < 0)
            {
                var c = m_cats[m_rootSel];
                switch (c.kind)
                {
                    case Kind.Exit: Close(); break;
                    case Kind.Repair:
                        if (!Damaged) Say("È già a posto.");
                        else if (!m_save.TrySpend(RepairCost)) Say($"Servono {Hud.Euro(RepairCost)}!");
                        else
                        {
                            m_car.Repair();
                            m_doorsOpen = false;
                            SalentoAudio.PlayUi("ui_ok");
                            Say("Come nuova! Don Mimmo ha fatto il miracolo.");
                        }
                        break;
                    case Kind.Doors:
                        m_doorsOpen = !m_doorsOpen;
                        m_car.SetDoorsOpen(m_doorsOpen);
                        SalentoAudio.PlayDoor(m_car.transform.position);
                        break;
                    default:
                        m_cat = m_rootSel;
                        m_sel = 0;
                        m_userYaw = 0f;
                        Preview();
                        SalentoAudio.PlayUi("hit");
                        break;
                }
                return;
            }

            var cat = Aperta;
            switch (cat.kind)
            {
                case Kind.Paint:
                {
                    var (name, color) = SalentoActivities.s_paints[m_sel];
                    bool mine = m_paint == color;       // la tinta che ha già si ridà gratis
                    if (!mine && !m_save.TrySpend(PaintCost)) { Say($"Servono {Hud.Euro(PaintCost)} per la verniciatura!"); return; }
                    m_paint = color;
                    m_car.Paint(color);
                    m_save.Store();
                    bool persi = !mine && Salento.Core.WantedSystem.Riverniciata();
                    Bought(mine ? $"Tinta {name} ridata." : persi ? $"Riverniciata in {name}: i Carabinieri non ti riconoscono più."
                                : $"Riverniciata in {name}! Sembra uscita dalla fabbrica.");
                    break;
                }
                case Kind.Disegni:
                {
                    if (m_sel == cat.parts.Length)
                    {
                        if (m_disegno == "") { Say("È già a tinta unita."); return; }
                        m_disegno = "";
                        m_car.Decora("", m_secondo);
                        Bought("Via il disegno: è tornata a tinta unita.");
                        break;
                    }
                    bool suo = cat.parts[m_sel].id == m_disegno;
                    m_scelto = m_sel;
                    m_sel = suo ? Mathf.Max(0, System.Array.FindIndex(SalentoActivities.s_paints, p => p.color == m_secondo)) : Contrasto(m_paint, cat.parts[m_scelto].id);
                    m_userYaw = 0f;
                    Preview();
                    SalentoAudio.PlayUi("hit");
                    break;
                }
                case Kind.Secondo:
                {
                    var (name, color) = SalentoActivities.s_paints[m_sel];
                    if (color == m_paint) { Say("È il colore dell'auto: il disegno non si vedrebbe."); return; }
                    if (Confuso(m_sel)) { Say("Con questo colore il disegno non si distingue: scegline un altro."); return; }
                    var p = DisegnoScelto;
                    if (!Addosso(m_sel))
                    {
                        int prezzo = PrezzoDisegno;
                        if (!m_save.TrySpend(prezzo)) { Say($"Servono {Hud.Euro(prezzo)}!"); return; }
                        m_disegno = p.id;
                        m_secondo = color;
                        m_car.Decora(m_disegno, m_secondo);
                        m_save.Store();
                    }
                    Bought($"{p.label} in {name}: fatto a mano, tutto nastro e pazienza!");
                    TornaAiDisegni();
                    break;
                }
                case Kind.Wheels:
                {
                    var (name, color) = SalentoActivities.s_wheelPaints[m_sel];
                    bool mine = m_wheel == color;
                    if (!mine && !m_save.TrySpend(WheelCost)) { Say($"Servono {Hud.Euro(WheelCost)} per i cerchioni!"); return; }
                    m_wheel = color;
                    m_car.PaintWheels(color);
                    m_save.Store();
                    Bought($"Cerchioni {name} montati!");
                    break;
                }
                case Kind.Parts:
                {
                    var p = cat.parts[m_sel];
                    if (!m_car.HasVisualModule(p.id)) return;
                    bool on = ModuleOn(p.id);
                    if (!on && !m_save.TrySpend(p.price)) { Say($"Servono {Hud.Euro(p.price)}!"); return; }
                    RestoreModules();
                    m_car.SetVisualModule(p.id, !on);
                    SnapshotModules();
                    Bought(on ? $"{p.label}: smontato." : $"{p.label}: montato!");
                    break;
                }
                case Kind.Performance:
                    BuyPerformance();
                    break;
            }
        }

        void BuyPerformance()
        {
            if (m_sel < 3)
            {
                if (m_save.carTurboLevel != m_sel) return;
                if (!m_save.TrySpend(s_turboCost[m_sel])) { Say("Non hai abbastanza soldi!"); return; }
                m_save.carTurboLevel = m_sel + 1;
                Bought($"Don Mimmo: «Motore a Livello {m_sel + 1}! Sienti comu canta!»");
            }
            else if (m_sel == 3)
            {
                if (m_save.carHandlingLevel > 0) return;
                if (!m_save.TrySpend(HandlingCost)) { Say($"Servono {Hud.Euro(HandlingCost)}!"); return; }
                m_save.carHandlingLevel = 1;
                Bought("Assetto sportivo montato! In curva resta incollata all'asfalto.");
            }
            else
            {
                if (m_save.carArmorLevel > 0) return;
                if (!m_save.TrySpend(ArmorCost)) { Say($"Servono {Hud.Euro(ArmorCost)}!"); return; }
                m_save.carArmorLevel = 1;
                Bought("Carrozzeria rinforzata montata! Ora regge anche gli urti più duri.");
            }
            m_save.Store();
            ApplyTuning();
            SnapshotModules();
        }

        void Bought(string msg)
        {
            SalentoAudio.PlayUi("ui_ok");
            Say(msg);
        }

        void UpdateCamera()
        {
            Vector3 size = m_car.BodySize;
            float len = Mathf.Max(2f, size.z);
            FollowCamera.ShowroomTarget = m_car.transform;
            if (m_cat < 0 || Aperta.dist <= 0f)
            {
                if (!Input.GetMouseButton(1) && Time.unscaledTime >= m_ditoFino) m_orbit += Time.unscaledDeltaTime * 9f;   // giro lento attorno all'auto
                FollowCamera.ShowroomYaw = m_orbit + m_userYaw;
                FollowCamera.ShowroomPitch = 14f;
                FollowCamera.ShowroomDist = len * 1.25f + 1.6f;
                FollowCamera.ShowroomLook = new Vector3(0f, size.y * 0.45f, 0f);
                return;
            }
            var c = Aperta;
            FollowCamera.ShowroomYaw = c.yaw + m_userYaw;
            FollowCamera.ShowroomPitch = c.pitch;
            FollowCamera.ShowroomDist = len * c.dist + 1.4f;
            FollowCamera.ShowroomLook = new Vector3(c.look.x * size.x, c.look.y * size.y, c.look.z * size.z);
        }

        // ------------------------------------------------------------------ disegno

        int m_prima;      // la prima voce in vista, quando l'elenco scorre

        /// <summary>Da chiamare in OnGUI finché Active.</summary>
        public void Draw()
        {
            if (m_car == null) return;
            float u = Hud.U;
            int n = RowCount(), sel = m_cat < 0 ? m_rootSel : m_sel;
            const float sotto = 120f;       // spazio per la spiegazione, che va a capo
            string auto = VehicleCatalog.GetName(m_car.Model) ?? "Il tuo mezzo";
            // sopra dove sei, sotto cosa guardi: l'auto, o la categoria aperta
            var r = Menu.ApriFianco(m_cat < 0 ? auto : Aperta.title, m_cat < 0 ? m_title : auto, 540f, 310f + n * 54f + sotto);
            // un elenco lungo su uno schermo basso non si schiaccia: scorre, tenendo in vista la voce scelta e la sua vicina
            int stanno = Mathf.Clamp(Mathf.FloorToInt((r.height - sotto * u) / (38f * u)), 1, n);
            int vicina = stanno > 2 ? 1 : 0;
            m_prima = Mathf.Clamp(Mathf.Clamp(m_prima, sel + vicina - stanno + 1, sel - vicina), 0, n - stanno);
            float riga = Mathf.Min(54f * u, (r.height - sotto * u) / stanno);
            m_fuori = Rect.MinMaxRect(r.xMax + 88f * u, 0f, Screen.width, Screen.height);      // oltre il bordo del legno
            bool tocco = Tocco.Attivo;
            var colori = m_cat < 0 ? null : Aperta.kind is Kind.Paint or Kind.Secondo ? SalentoActivities.s_paints : Aperta.kind == Kind.Wheels ? SalentoActivities.s_wheelPaints : null;
            int cliccata = -1;
            for (int i = m_prima; i < m_prima + stanno; i++)
            {
                var q = new Rect(r.x, r.y + (i - m_prima) * riga, r.width, riga - 5f * u);
                RowText(i, out string label, out string right, out bool enabled);
                Menu.DisegnaVoce(q, i == sel, label, null, right, Hud.Tufo, enabled, colori != null ? 26f : 0f);
                if (colori != null) Menu.Pallino(colori[i].color);
                if (tocco)
                {
                    // col dito vale anche lo spazio fra una voce e l'altra. Si chiede a Tocco e non al clic, che è solo del primo dito:
                    // l'altro pollice può stare sull'auto a girarla. Non nel fotogramma in cui l'officina si apre: quel dito ha toccato l'invito
                    if (Event.current.type == EventType.Repaint && Time.unscaledTime > m_openedAt && Tocco.Toccato(new Rect(q.x, q.y - 2.5f * u, q.width, riga))) cliccata = i;
                }
                else if (Event.current.type == EventType.MouseDown && Event.current.button == 0 && q.Contains(Event.current.mousePosition)) cliccata = i;
            }
            bool detto = !string.IsNullOrEmpty(m_msg) && Time.unscaledTime < m_msgUntil;
            Hud.Testo(detto ? m_msg : Description(), new Rect(r.x + 4f * u, r.yMax - (sotto - 12f) * u, r.width - 8f * u, 66f * u), 25f * u, detto ? Hud.Tufo : Menu.Tenue, TextAnchor.UpperLeft, Hud.Mano.Corsivo, true);
            if (stanno < n) Hud.Testo($"{sel + 1} di {n}: l'elenco continua", new Rect(r.x + 4f * u, r.yMax - 38f * u, r.width - 8f * u, 32f * u), 22f * u, Menu.Ferma);
            else if (!Salento.Core.Comandi.UsaPad) Hud.Testo(tocco ? "Col dito sull'auto giri la telecamera" : "Il tasto destro del mouse gira la telecamera", new Rect(r.x + 4f * u, r.yMax - 38f * u, r.width - 8f * u, 32f * u), 22f * u, Menu.Ferma);

            // il pannello è stretto: prima i due tasti che servono, le frecce solo se c'è posto
            bool conferma = Menu.Comando(KeyCode.Return, m_cat < 0 || Aperta.kind == Kind.Disegni ? "Apri" : "Monta"), indietro = Menu.Comando(KeyCode.Escape, m_cat < 0 ? "Esci" : "Indietro");
            Menu.ComandoScegli();
            // anche col mouse: un clic sceglie, il secondo conferma. In fondo, perché l'elenco può cambiare o l'officina chiudersi
            if (cliccata >= 0)
            {
                if (Event.current.type == EventType.MouseDown) Event.current.Use();
                if (cliccata != sel) Highlight(cliccata);
                else Confirm();
            }
            else if (indietro) Back();
            else if (conferma) Confirm();
        }
    }
}
