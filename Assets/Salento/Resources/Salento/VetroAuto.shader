// I vetri delle auto che hanno un abitacolo vero ("abitacolo" in Modelli/veicoli_esterni.json, materiali vetro_auto_chiaro*):
// di fronte si vede dentro, di taglio coprono di più e specchiano il cielo. La texture ce l'ha solo il lunotto: le righe del termico.
// Niente ombra (FallBack Off): il sole deve entrare, se no dai finestrini si vede nero. Lo mette Core/Looks.PolishVehicle.
Shader "Salento/VetroAuto"
{
    Properties
    {
        _Color ("Tinta", Color) = (0.04, 0.07, 0.10, 1)
        _MainTex ("Righe del lunotto termico", 2D) = "black" {}
        _Copre ("Quanto copre di fronte", Range(0, 1)) = 0.30
        _DiTaglio ("Quanto copre di taglio", Range(0, 1)) = 0.78
    }
    SubShader
    {
        Tags { "RenderType" = "Transparent" "Queue" = "Transparent" "IgnoreProjector" = "True" }
        LOD 200

        CGPROGRAM
        #pragma surface surf Standard alpha:premul nolightmap nodynlightmap nodirlightmap
        #pragma target 3.0

        sampler2D _MainTex;
        fixed4 _Color;
        half _Copre, _DiTaglio;

        struct Input
        {
            float2 uv_MainTex;
            float3 viewDir;
        };

        void surf (Input IN, inout SurfaceOutputStandard o)
        {
            half righe = smoothstep(0.10, 0.35, Luminance(tex2D(_MainTex, IN.uv_MainTex).rgb));
            half taglio = pow(1 - saturate(dot(normalize(IN.viewDir), o.Normal)), 3);
            o.Albedo = lerp(_Color.rgb, half3(0.34, 0.31, 0.28), righe);
            o.Metallic = 0;
            o.Smoothness = lerp(0.93, 0.4, righe);
            o.Alpha = max(lerp(_Copre, _DiTaglio, taglio), righe * 0.7);
        }
        ENDCG
    }
    FallBack Off
}
