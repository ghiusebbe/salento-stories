using System.Collections.Generic;
using UnityEngine;

namespace Salento.World
{
    /// <summary>Qualcosa che brucia e che i Vigili del Fuoco possono spegnere: il relitto di un'auto, un albero di un incendio.</summary>
    public interface IFuoco
    {
        /// <summary>Dove si punta la lancia.</summary>
        Vector3 Punto { get; }
        /// <summary>Quanto è largo: la distanza si conta dal bordo.</summary>
        float Raggio { get; }
        /// <summary>Ci sono ancora fiamme.</summary>
        bool Arde { get; }
        /// <summary>I pompieri stanno arrivando: le fiamme li aspettano, invece di finire da sole dopo pochi secondi.</summary>
        bool Atteso { set; }
        /// <summary>Acqua addosso, per tanti secondi.</summary>
        void Bagna(float secondi);
    }

    /// <summary>I fuochi accesi adesso: ognuno ci si mette quando si accende e si toglie quando è spento. Li guarda Pompieri.</summary>
    public static class Fuochi
    {
        public static readonly List<IFuoco> Accesi = new List<IFuoco>();

        public static void Aggiungi(IFuoco f) { if (!Accesi.Contains(f)) Accesi.Add(f); }
        public static void Togli(IFuoco f) => Accesi.Remove(f);

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.SubsystemRegistration)]
        static void Azzera() => Accesi.Clear();     // nell'editor le statiche sopravvivono da una prova all'altra
    }
}
