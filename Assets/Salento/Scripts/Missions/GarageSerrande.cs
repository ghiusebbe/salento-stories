using System.Globalization;
using Salento.Core;
using Salento.Geo;
using Salento.World;
using UnityEngine;

namespace Salento.Missions
{
    /// <summary>
    /// Le serrande del garage del giocatore: le stesse dell'officina (serranda_1), una per posto. Ognuna si alza quando
    /// il giocatore, a piedi o in auto, è davanti o dentro a quel posto, e da chiusa fa da muro. La crea LandmarkBuilder
    /// per i luoghi con "serrande" in world.json: "x,z,larga,alta;..." nelle coordinate del modello (x a destra guardando
    /// dal retro verso la strada come nel prefab, z dalla facciata verso dentro).
    /// </summary>
    public class GarageSerrande : MonoBehaviour
    {
        struct Porta
        {
            public Transform telo;
            public BoxCollider muro;
            public float x, z, larga, alta, aperta;
        }

        Porta[] m_porte;
        Case.Scheda m_casa;      // il garage di una casa da comprare: finché non è di chi gioca resta chiuso
        readonly Collider[] m_sotto = new Collider[16];

        public static void Crea(SalentoWorld world, PoiData poi, Vector3 p, Quaternion r, SalentoMaterials mats)
        {
            var go = new GameObject("Serrande " + poi.name);
            go.transform.SetParent(world.BuildParent, false);
            go.transform.SetPositionAndRotation(Rilievo.A(p), r);
            var g = go.AddComponent<GarageSerrande>();
            g.m_casa = Case.Tutte.Find(c => c.poi == poi.id);
            var lib = OsmTownBuilder.Lib(mats);
            string[] voci = poi.serrande.Split(';');
            g.m_porte = new Porta[voci.Length];
            var serrande = new Vector3[voci.Length];
            for (int i = 0; i < voci.Length; i++)
            {
                string[] n = voci[i].Split(',');
                var porta = new Porta
                {
                    x = float.Parse(n[0], CultureInfo.InvariantCulture),
                    z = float.Parse(n[1], CultureInfo.InvariantCulture),
                    larga = float.Parse(n[2], CultureInfo.InvariantCulture),
                    alta = float.Parse(n[3], CultureInfo.InvariantCulture),
                };

                var muro = new GameObject("Muro serranda").AddComponent<BoxCollider>();
                muro.transform.SetParent(go.transform, false);
                muro.transform.localPosition = new Vector3(porta.x, porta.alta / 2f, porta.z);
                muro.size = new Vector3(porta.larga, porta.alta, 0.08f);
                porta.muro = muro;

                // appesa in alto e girata verso la strada (-z del prefab); si "avvolge" schiacciandosi verso l'architrave
                porta.telo = new GameObject("Serranda").transform;
                porta.telo.SetParent(go.transform, false);
                porta.telo.localPosition = new Vector3(porta.x, porta.alta, porta.z);
                porta.telo.localRotation = Quaternion.Euler(0f, 180f, 0f);
                var tela = lib.CreaOggetto("serranda_1", porta.telo);
                if (tela != null)
                {
                    var b = tela.Value.bounds;
                    var t = tela.Value.oggetto;
                    t.localScale = new Vector3(porta.larga / b.size.x, porta.alta / b.size.y, 1f);
                    t.localPosition = new Vector3(-b.center.x * porta.larga / b.size.x, -porta.alta - b.min.y * porta.alta / b.size.y, -b.center.z);
                }
                g.m_porte[i] = porta;
                serrande[i] = new Vector3(porta.x, 0f, porta.z);
            }
            go.AddComponent<GarageMemoria>().Posti(serrande, g.m_casa);
        }

        void Update()
        {
            var ped = Ped.Instance;
            if (ped == null) return;
            var car = ped.CurrentVehicle;
            // il giocatore visto dal garage: x lungo la facciata, z negativa in strada
            Vector3 q = transform.InverseTransformPoint(car != null ? car.transform.position : ped.transform.position);
            bool chiuso = m_casa != null && (MissionManager.Instance == null || !Case.Mia(MissionManager.Instance.Save, m_casa));
            float fuori = car != null ? 9f : 3.5f;          // in auto la serranda parte prima
            for (int i = 0; i < m_porte.Length; i++)
            {
                var porta = m_porte[i];
                bool vicino = !chiuso && Mathf.Abs(q.x - porta.x) < porta.larga / 2f + 0.4f && q.z > porta.z - fuori && q.z < porta.z + 6f && Mathf.Abs(q.y) < 3f;
                float verso = vicino ? 1f : 0f;
                if (!vicino && porta.aperta > 0f && AutoSotto(porta)) verso = porta.aperta;   // non si chiude addosso a un'auto
                porta.aperta = Mathf.MoveTowards(porta.aperta, verso, Time.deltaTime / 1.1f);
                porta.telo.localScale = new Vector3(1f, 1f - 0.94f * porta.aperta, 1f);
                porta.muro.enabled = porta.aperta < 0.9f;
                m_porte[i] = porta;
            }
        }

        bool AutoSotto(in Porta porta)
        {
            Vector3 centro = transform.TransformPoint(new Vector3(porta.x, porta.alta / 2f, porta.z));
            var mezzo = new Vector3(porta.larga / 2f - 0.1f, porta.alta / 2f - 0.2f, 0.25f);
            int n = Physics.OverlapBoxNonAlloc(centro, mezzo, m_sotto, transform.rotation, ~0, QueryTriggerInteraction.Ignore);
            for (int i = 0; i < n; i++)
                if (m_sotto[i].GetComponentInParent<Car>() != null) return true;
            return false;
        }
    }
}
