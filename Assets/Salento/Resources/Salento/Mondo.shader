// Shader leggero per case, strade e arredi (al posto dello Standard di Unity, pesante sui telefoni):
// diffuso semplice stile PS2 (niente riflessi), ombre del sole, nebbia, rilievo opzionale.
// Di notte somma la luce dei lampioni letta dalla "mappa di luce" vista dall'alto che disegna Lampioni.cs:
// ogni cella sa qual è il lampione più vicino (R = c'è, G = quota della lanterna, BA = dove sta rispetto alla cella),
// e qui si calcola la luce come una lampada vera: distanza e superficie girata verso la lanterna (muri compresi).
Shader "Salento/Mondo"
{
    Properties
    {
        _Color ("Colore", Color) = (1, 1, 1, 1)
        _MainTex ("Texture", 2D) = "white" {}
        [Normal] _BumpMap ("Rilievo", 2D) = "bump" {}
        _BumpScale ("Forza rilievo", Float) = 1
        _Grana ("Rilievo ricavato dalla texture (0 = usa la mappa Rilievo)", Float) = 0
        _EmissionColor ("Emissione", Color) = (0, 0, 0, 1)
    }
    SubShader
    {
        Tags { "RenderType" = "Opaque" }
        LOD 200

        CGPROGRAM
        #pragma surface surf Lambert fullforwardshadows
        // non shader_feature: i materiali nascono dal codice, e nel gioco costruito Unity scarterebbe il rilievo
        #pragma multi_compile_local _ _NORMALMAP
        #pragma target 3.0

        sampler2D _MainTex;
        sampler2D _BumpMap;
        float _BumpScale;
        float _Grana;
        float4 _MainTex_TexelSize;
        fixed4 _Color;
        fixed4 _EmissionColor;

        #include "Lampioni.cginc"

        struct Input { float2 uv_MainTex; float3 worldPos; float3 worldNormal; INTERNAL_DATA };

        void surf (Input IN, inout SurfaceOutput o)
        {
            fixed4 c = tex2D(_MainTex, IN.uv_MainTex) * _Color;
            o.Albedo = c.rgb;
            o.Alpha = c.a;
            #if _NORMALMAP
            if (_Grana > 0)
            {
                // senza mappa: l'altezza è la luminosità della texture (fughe scure incavate, pietre chiare in fuori)
                const fixed3 lum = fixed3(0.3, 0.59, 0.11);
                float2 passo = _MainTex_TexelSize.xy;
                float h = dot(tex2D(_MainTex, IN.uv_MainTex).rgb, lum);
                float hx = dot(tex2D(_MainTex, IN.uv_MainTex + float2(passo.x, 0)).rgb, lum);
                float hy = dot(tex2D(_MainTex, IN.uv_MainTex + float2(0, passo.y)).rgb, lum);
                o.Normal = normalize(float3((h - hx) * _Grana, (h - hy) * _Grana, 1));
            }
            else o.Normal = UnpackScaleNormal(tex2D(_BumpMap, IN.uv_MainTex), _BumpScale);
            #endif

            float luce = SalentoLampione(IN.worldPos, WorldNormalVector(IN, o.Normal));
            o.Emission = o.Albedo * _SalentoLuceColore.rgb * luce + _EmissionColor.rgb;
        }

        ENDCG
    }
    FallBack "Legacy Shaders/Diffuse"
}
