// Il viso di Uccio dal barbiere: la pelle, sopra il velo dei capelli e poi quello della barba. Lo usa Core/Taglio.cs una volta a ogni cambio, non in scena.
Shader "Salento/Taglio"
{
    Properties
    {
        _MainTex ("Viso", 2D) = "white" {}
        _Capelli ("Velo dei capelli", 2D) = "black" {}
        _Barba ("Velo della barba", 2D) = "black" {}
        _CapelliSi ("Ci sono i capelli", Float) = 0
        _BarbaSi ("C'è la barba", Float) = 0
    }
    SubShader
    {
        Cull Off ZWrite Off ZTest Always
        Pass
        {
            CGPROGRAM
            #pragma vertex vert_img
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex, _Capelli, _Barba;
            float _CapelliSi, _BarbaSi;
            fixed4 frag (v2f_img i) : SV_Target
            {
                fixed3 c = tex2D(_MainTex, i.uv).rgb;
                fixed4 h = tex2D(_Capelli, i.uv), b = tex2D(_Barba, i.uv);
                c = lerp(c, h.rgb, h.a * _CapelliSi);
                c = lerp(c, b.rgb, b.a * _BarbaSi);
                return fixed4(c, 1);
            }
            ENDCG
        }
    }
}
