// I modelli dei monumenti (chiese, piazze, torri): la stessa luce dello Standard di Unity, piu' la luce dei lampioni di
// notte, che lo Standard non conosce (di notte chiese e piazze restavano buie in mezzo alle case illuminate).
// Lo mette LandmarkBuilder al posto dello Standard sui materiali opachi; quelli trasparenti restano come sono.
Shader "Salento/Monumento"
{
    Properties
    {
        _Color ("Colore", Color) = (1, 1, 1, 1)
        _MainTex ("Texture", 2D) = "white" {}
        _Glossiness ("Lucidita'", Range(0, 1)) = 0.5
        [Gamma] _Metallic ("Metallo", Range(0, 1)) = 0
        [Normal] _BumpMap ("Rilievo", 2D) = "bump" {}
        _BumpScale ("Forza rilievo", Float) = 1
        _EmissionColor ("Emissione", Color) = (0, 0, 0, 1)
        _EmissionMap ("Mappa dell'emissione", 2D) = "white" {}
    }
    SubShader
    {
        Tags { "RenderType" = "Opaque" }
        LOD 200

        CGPROGRAM
        #pragma surface surf Standard fullforwardshadows
        // non shader_feature: lo shader si mette dal codice, e nel gioco costruito Unity scarterebbe rilievo ed emissione
        #pragma multi_compile_local _ _NORMALMAP
        #pragma multi_compile_local _ _EMISSION
        #pragma target 3.0

        #include "Lampioni.cginc"

        sampler2D _MainTex;
        sampler2D _BumpMap;
        sampler2D _EmissionMap;
        float _BumpScale;
        half _Glossiness;
        half _Metallic;
        fixed4 _Color;
        half4 _EmissionColor;

        struct Input { float2 uv_MainTex; float3 worldPos; float3 worldNormal; INTERNAL_DATA };

        void surf (Input IN, inout SurfaceOutputStandard o)
        {
            fixed4 c = tex2D(_MainTex, IN.uv_MainTex) * _Color;
            o.Albedo = c.rgb;
            o.Metallic = _Metallic;
            o.Smoothness = _Glossiness;
            o.Alpha = c.a;
            #if _NORMALMAP
            o.Normal = UnpackScaleNormal(tex2D(_BumpMap, IN.uv_MainTex), _BumpScale);
            #endif

            float luce = SalentoLampione(IN.worldPos, WorldNormalVector(IN, o.Normal));
            half3 e = o.Albedo * _SalentoLuceColore.rgb * luce;
            #if _EMISSION
            e += tex2D(_EmissionMap, IN.uv_MainTex).rgb * _EmissionColor.rgb;
            #endif
            o.Emission = e;
        }

        ENDCG
    }
    FallBack "Standard"
}
