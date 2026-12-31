// VeicoloLontano.shader con sopra una verniciatura dell'officina (Core/Verniciatura.cs): solo per le auto dipinte, che sono poche.
// La mesh da lontano è già nelle coordinate del disegno. Le tinte dei vertici si leggono come là: se cambia uno, cambia l'altro.
Shader "Salento/VeicoloLontanoDisegno"
{
    Properties
    {
        _Color ("Vernice", Color) = (1,1,1,1)
        _Stop ("Luci di stop", Range(0,1)) = 0
        _DisegnoLato ("Disegno di lato", 2D) = "black" {}
        _DisegnoAlto ("Disegno dall'alto", 2D) = "black" {}
    }
    SubShader
    {
        Tags { "RenderType" = "Opaque" "DisableBatching" = "True" }
        LOD 150

        CGPROGRAM
        #pragma surface surf Standard vertex:vert nolightmap nodynlightmap nodirlightmap
        #pragma target 3.0
        #include "Verniciatura.cginc"

        fixed4 _Color;
        half _Stop;

        struct Input
        {
            fixed4 color : COLOR;
            float3 punto;
            float3 verso;
        };

        void vert (inout appdata_full v, out Input o)
        {
            UNITY_INITIALIZE_OUTPUT(Input, o);
            o.punto = v.vertex.xyz;
            o.verso = v.normal;
        }

        void surf (Input IN, inout SurfaceOutputStandard o)
        {
            half k = IN.color.a;
            half vernice = step(0.875, k);
            half vetro = step(0.625, k) * (1 - vernice);
            half rosso = step(0.375, k) * (1 - vernice) * (1 - vetro);
            half luce = step(0.125, k) * (1 - vernice) * (1 - vetro) * (1 - rosso);
            half stop = rosso * _Stop;

            half3 c = IN.color.rgb;
            c = lerp(c, c * Disegno(_Color.rgb, IN.punto, IN.verso), vernice);
            o.Albedo = lerp(c, half3(1.0, 0.14, 0.08), stop);
            o.Emission = rosso * lerp(half3(0.18, 0.02, 0.01), half3(1.4, 0.12, 0.05), stop) + luce * half3(0.35, 0.32, 0.22);
            o.Metallic = vernice * 0.28 + vetro * 0.16;
            o.Smoothness = 0.2 + vernice * 0.52 + vetro * 0.7;
        }
        ENDCG
    }
    FallBack "Diffuse"
}
