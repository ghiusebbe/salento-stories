// Le ciocche di capelli e barba (Core/Taglio.cs): strisce piatte col disegno dei peli, ritagliate sul trasparente e viste da tutte e due le parti.
// La luce è quella dello Standard, come la testa che hanno sotto. Da lontano il ritaglio mangerebbe i peli sottili: li tiene il conto sulle mipmap.
Shader "Salento/Ciocche"
{
    Properties
    {
        _MainTex ("Ciocche", 2D) = "white" {}
        _Cutoff ("Ritaglio", Range(0, 1)) = 0.4
        _Glossiness ("Lucidità", Range(0, 1)) = 0.18
    }
    SubShader
    {
        Tags { "RenderType" = "TransparentCutout" "Queue" = "AlphaTest" }
        Cull Off
        CGPROGRAM
        #pragma surface surf Standard fullforwardshadows addshadow
        #pragma target 3.0
        sampler2D _MainTex;
        float4 _MainTex_TexelSize;
        half _Cutoff, _Glossiness;
        struct Input { float2 uv_MainTex; };
        void surf (Input IN, inout SurfaceOutputStandard o)
        {
            fixed4 c = tex2D(_MainTex, IN.uv_MainTex);
            float2 dx = ddx(IN.uv_MainTex * _MainTex_TexelSize.zw), dy = ddy(IN.uv_MainTex * _MainTex_TexelSize.zw);
            float livello = max(0, 0.5 * log2(max(dot(dx, dx), dot(dy, dy)) + 1e-6));
            clip(c.a * (1 + livello * 0.25) - _Cutoff);
            o.Albedo = c.rgb;
            o.Smoothness = _Glossiness;
            o.Alpha = 1;
        }
        ENDCG
    }
    FallBack "Diffuse"
}
