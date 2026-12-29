// Vernice sull'asfalto (segnali_terra.png): STOP, frecce, triangoli. Le parti trasparenti dell'immagine si sfumano sulla strada.
// Prima si usava lo Standard di Unity ritagliato (_ALPHATEST_ON): se nel gioco costruito quella versione manca, ogni scritta
// diventa un riquadro bianco pieno. Questo non ha versioni da accendere e sta in Resources: c'è sempre.
// Sta nella coda degli opachi ritagliati, così prende le ombre. Stessa luce di Salento/Mondo, lampioni compresi.
Shader "Salento/Vernice"
{
    Properties
    {
        _Color ("Colore", Color) = (1, 1, 1, 1)
        _MainTex ("Disegni", 2D) = "black" {}
    }
    SubShader
    {
        Tags { "Queue" = "AlphaTest" "RenderType" = "Transparent" "IgnoreProjector" = "True" "ForceNoShadowCasting" = "True" }
        LOD 200
        ZWrite Off
        Offset -1, -1

        CGPROGRAM
        #pragma surface surf Lambert decal:blend
        #pragma target 3.0

        sampler2D _MainTex;
        fixed4 _Color;

        sampler2D _SalentoLuce;       // mappa di luce dei lampioni (vista dall'alto)
        float4 _SalentoLuceRect;      // xy = angolo in basso (x, z), zw = 1 / lato in metri
        float4 _SalentoLuceTerra;     // x = quota base, y = escursione (G 0..1 -> quota), z = raggio della luce, w = celle per lato
        float4 _SalentoLuceColore;    // colore e forza della luce al sodio
        float _SalentoLampade;        // 0 giorno .. 1 notte

        struct Input { float2 uv_MainTex; float3 worldPos; float3 worldNormal; };

        // La strada si guarda di sbieco: sei letture lungo il verso schiacciato, se no da lontano le lettere si impastano
        // (sul telefono il filtro anisotropo è spento).
        half4 disegno(float2 uv)
        {
            float2 dx = ddx(uv), dy = ddy(uv);
            bool orizz = dot(dx, dx) > dot(dy, dy);
            float2 lungo = (orizz ? dx : dy) / 6, corto = orizz ? dy : dx;
            half4 c = 0;
            for (int i = 0; i < 6; i++) c += tex2Dgrad(_MainTex, uv + lungo * (i - 2.5), lungo, corto);
            return c / 6;
        }

        void surf (Input IN, inout SurfaceOutput o)
        {
            fixed4 c = disegno(IN.uv_MainTex) * _Color;
            o.Albedo = c.rgb;
            o.Alpha = c.a;

            float luce = 0;
            if (_SalentoLampade > 0.001)
            {
                float2 uv = (IN.worldPos.xz - _SalentoLuceRect.xy) * _SalentoLuceRect.zw;
                float4 L = tex2D(_SalentoLuce, uv);
                float dentro = step(0, uv.x) * step(uv.x, 1) * step(0, uv.y) * step(uv.y, 1);
                float raggio = _SalentoLuceTerra.z;
                float2 cella = (floor(uv * _SalentoLuceTerra.w) + 0.5) / _SalentoLuceTerra.w;
                float2 xz = _SalentoLuceRect.xy + cella / _SalentoLuceRect.zw + (L.ba * 2 - 1) * raggio;
                float3 lanterna = float3(xz.x, _SalentoLuceTerra.x + L.g * _SalentoLuceTerra.y, xz.y);
                float3 d = lanterna - IN.worldPos;
                float dist = length(d) + 1e-3;
                float att = saturate(1 - dist / raggio); att *= att;
                float3 n = normalize(IN.worldNormal);
                float ndl = saturate((dot(n, d / dist) + 0.3) / 1.3);   // un filo di luce anche di sbieco
                luce = L.r * att * ndl * dentro * _SalentoLampade * 1.6;
            }
            o.Emission = o.Albedo * _SalentoLuceColore.rgb * luce;
        }

        ENDCG
    }
}
