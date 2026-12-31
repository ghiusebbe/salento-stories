// Come Salento/Mondo (stessa luce, stessi lampioni), piu' le finestre accese: "_Luci" dice dove c'e' vetro, e di notte ogni
// riquadro della facciata (_Celle dice quanti ce ne sono in una texture; le u e le v intere lo numerano) decide da se' se la luce e' accesa.
Shader "Salento/Palazzo"
{
    Properties
    {
        _Color ("Colore", Color) = (1, 1, 1, 1)
        _MainTex ("Texture", 2D) = "white" {}
        [Normal] _BumpMap ("Rilievo", 2D) = "bump" {}
        _BumpScale ("Forza rilievo", Float) = 1
        _EmissionColor ("Emissione", Color) = (0, 0, 0, 1)
        _Luci ("Dove c'e' vetro", 2D) = "black" {}
        _Accese ("Quante accese", Range(0, 1)) = 0.35
        _Celle ("Riquadri per texture", Vector) = (4, 4, 0, 0)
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
        fixed4 _Color;
        fixed4 _EmissionColor;
        sampler2D _Luci;
        float _Accese;
        float4 _Celle;

        #include "Lampioni.cginc"

        struct Input { float2 uv_MainTex; float3 worldPos; float3 worldNormal; INTERNAL_DATA };

        void surf (Input IN, inout SurfaceOutput o)
        {
            fixed4 c = tex2D(_MainTex, IN.uv_MainTex) * _Color;
            o.Albedo = c.rgb;
            o.Alpha = c.a;
            #if _NORMALMAP
            o.Normal = UnpackScaleNormal(tex2D(_BumpMap, IN.uv_MainTex), _BumpScale);
            #endif

            float luce = SalentoLampione(IN.worldPos, WorldNormalVector(IN, o.Normal));
            float3 finestra = 0;
            if (_SalentoLampade > 0.001)
            {
                // finestre: chi accende prima, chi dopo, chi non c'e'; una su otto ha la luce fredda (il televisore)
                float2 stanza = floor(IN.uv_MainTex * _Celle.xy);
                float3 a = frac(float3(stanza.x, stanza.y, stanza.x) * float3(0.1031, 0.1030, 0.0973));
                a += dot(a, a.yzx + 33.33);
                a = frac((a.xxy + a.yzz) * a.zyx);
                float accesa = step(a.x, _Accese) * saturate((_SalentoLampade - 0.6 * a.y) * 5);
                float3 colore = a.z > 0.88 ? float3(0.62, 0.72, 0.84) : float3(1.0, 0.74, 0.40) * (0.75 + 0.5 * a.y);
                finestra = tex2D(_Luci, IN.uv_MainTex).r * accesa * colore * (0.45 + c.rgb);
            }
            o.Emission = o.Albedo * _SalentoLuceColore.rgb * luce + _EmissionColor.rgb + finestra;
        }

        ENDCG
    }
    FallBack "Legacy Shaders/Diffuse"
}
