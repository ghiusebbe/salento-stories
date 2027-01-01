using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>
    /// Che cosa sta nell'inquadratura, per chi disegna tante copie in instancing (arredi, campi, erba, pietre dei muretti): Unity
    /// scarta una chiamata intera, mai una copia, e una zona in cui si sta dentro si disegnava tutta, anche alle spalle.
    /// I disegni si chiamano da qui, dopo tutti i LateUpdate: a quel punto la telecamera è già dove sarà il fotogramma. Deciso in
    /// Update, con l'inquadratura del fotogramma prima, girandosi in fretta mancherebbe qualcosa ai bordi.
    /// </summary>
    [DefaultExecutionOrder(1000)]
    public class Inquadratura : MonoBehaviour
    {
        public enum Parte { Niente, Una, Tutta }

        const float Margine = 1f;      // metri in più attorno a ogni copia
        static readonly List<System.Action<Vector3>> s_disegni = new List<System.Action<Vector3>>();
        static readonly Plane[] s_piani = new Plane[6];
        static readonly Vector4[] s_p = new Vector4[6];      // verso dentro (xyz) e distanza (w)
        static Inquadratura s_inst;

        /// <summary>Da OnEnable: il disegno da fare a ogni fotogramma, con la posizione della telecamera. In OnDisable si chiama <see cref="Togli"/>.</summary>
        public static void Disegna(System.Action<Vector3> disegno)
        {
            if (!Application.isPlaying) return;
            if (!s_disegni.Contains(disegno)) s_disegni.Add(disegno);
            if (s_inst != null) return;
            s_inst = new GameObject("Inquadratura").AddComponent<Inquadratura>();
            DontDestroyOnLoad(s_inst.gameObject);
        }

        public static void Togli(System.Action<Vector3> disegno) => s_disegni.Remove(disegno);

        void LateUpdate()
        {
            var cam = Camera.main;
            if (cam == null) return;
            GeometryUtility.CalculateFrustumPlanes(cam, s_piani);
            Punta(s_piani);
            Vector3 cp = cam.transform.position;
            for (int i = 0; i < s_disegni.Count; i++) s_disegni[i](cp);
        }

        internal static void Punta(Plane[] piani)
        {
            for (int i = 0; i < 6; i++) { Vector3 n = piani[i].normal; s_p[i] = new Vector4(n.x, n.y, n.z, piani[i].distance); }
        }

        /// <summary>Quanto di una zona si vede: se tutta, le sue copie non vanno guardate una per una.</summary>
        public static Parte Zona(Bounds b)
        {
            Vector3 c = b.center, e = b.extents;
            bool tutta = true;
            for (int i = 0; i < 6; i++)
            {
                Vector4 p = s_p[i];
                float d = p.x * c.x + p.y * c.y + p.z * c.z + p.w;
                float r = Mathf.Abs(p.x) * e.x + Mathf.Abs(p.y) * e.y + Mathf.Abs(p.z) * e.z;
                if (d < -r) return Parte.Niente;
                if (d < r) tutta = false;
            }
            return tutta ? Parte.Tutta : Parte.Una;
        }

        /// <summary>Vero se una copia, larga al massimo <paramref name="raggio"/> attorno al suo punto, può vedersi.</summary>
        public static bool Vede(in Matrix4x4 m, float raggio)
        {
            raggio = -raggio - Margine;
            for (int i = 0; i < 6; i++)
            {
                ref Vector4 p = ref s_p[i];
                if (p.x * m.m03 + p.y * m.m13 + p.z * m.m23 + p.w < raggio) return false;
            }
            return true;
        }

        /// <summary>Quanto si allontana al massimo una copia dal suo punto: la misura per <see cref="Vede"/>.</summary>
        public static float Raggio(Mesh mesh, in Matrix4x4 m)
        {
            float s = Mathf.Max(m.GetColumn(0).sqrMagnitude, Mathf.Max(m.GetColumn(1).sqrMagnitude, m.GetColumn(2).sqrMagnitude));
            var b = mesh.bounds;
            return (b.extents.magnitude + b.center.magnitude) * Mathf.Sqrt(s);
        }

        /// <summary>Le copie che si vedono, da una lista all'altra.</summary>
        public static void Scegli(List<Matrix4x4> da, List<Matrix4x4> a, float raggio)
        {
            for (int i = 0; i < da.Count; i++) { var m = da[i]; if (Vede(m, raggio)) a.Add(m); }
        }
    }
}
