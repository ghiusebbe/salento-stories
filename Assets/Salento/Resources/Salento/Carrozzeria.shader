// La carrozzeria con una verniciatura dell'officina (Core/Verniciatura.cs): la vernice di sempre, coi riflessi che le dà
// Looks.PolishVehicle, più un disegno. Il disegno si calcola sull'auto chiusa e dritta (_ARiposo: dal pezzo all'auto), così resta
// attaccato alla lamiera quando uno sportello si apre o un paraurti si storce.
Shader "Salento/Carrozzeria"
{
    Properties
    {
        _Color ("Vernice", Color) = (1,1,1,1)
        _MainTex ("Texture del modello", 2D) = "white" {}
        _DisegnoLato ("Disegno di lato", 2D) = "black" {}
        _DisegnoAlto ("Disegno dall'alto", 2D) = "black" {}
    }
    SubShader
    {
        // unendo i pezzi piccoli Unity perderebbe le coordinate del pezzo
        Tags { "RenderType" = "Opaque" "DisableBatching" = "True" }
        LOD 200

        CGPROGRAM
        #pragma surface surf Standard fullforwardshadows vertex:vert nolightmap nodynlightmap nodirlightmap
        #pragma target 3.0
        #include "Verniciatura.cginc"

        sampler2D _MainTex;
        fixed4 _Color;
        float4x4 _ARiposo;

        struct Input
        {
            float2 uv_MainTex;
            float3 punto;
            float3 verso;
        };

        void vert (inout appdata_full v, out Input o)
        {
            UNITY_INITIALIZE_OUTPUT(Input, o);
            o.punto = mul(_ARiposo, float4(v.vertex.xyz, 1)).xyz;
            o.verso = mul((float3x3)_ARiposo, v.normal);
        }

        void surf (Input IN, inout SurfaceOutputStandard o)
        {
            o.Albedo = Disegno(_Color.rgb, IN.punto, IN.verso) * tex2D(_MainTex, IN.uv_MainTex).rgb;
            o.Metallic = 0.28;
            o.Smoothness = 0.72;
        }
        ENDCG
    }
    FallBack "Diffuse"
}
