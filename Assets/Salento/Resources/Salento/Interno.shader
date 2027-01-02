// Gli interni con la luce già cotta: texture x colore x luce, senza luci vere e senza nebbia. La luce sta nei vertici (Tools/modelli/luce_cotta.py,
// alfa 1) o, per i pezzi grandi delle stanze rifatte, nell'immagine _Luce (luce_mappa.py, alfa 0). È (luce ^ (1/2,2)) / 2, perché vicino a una lampada va
// oltre il bianco. _LUCIDO: rilievo dei materiali e riflesso della stanza, da una foto tonda presa al centro; gli stessi conti, per le anteprime, sono in
// Tools/modelli/interno.osl: si cambiano insieme.
Shader "Salento/Interno"
{
    Properties
    {
        _MainTex ("Immagine", 2D) = "white" {}
        _Color ("Colore", Color) = (1,1,1,1)
        _Luce ("Luce", 2D) = "gray" {}
        _Riflessi ("Riflessi", 2D) = "black" {}
        _Rilievo ("Rilievo", 2D) = "gray" {}
        _Lucido ("Di fronte, ruvido, metallo, rilievo", Vector) = (0,1,0,0)
        _Stanza ("Mezza larghezza, altezza, mezza profondità, centro", Vector) = (3,3,3,1.5)
    }
    SubShader
    {
        Tags { "RenderType"="Opaque" "Queue"="Geometry" }
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #pragma target 3.0
            #pragma multi_compile_local _ _LUCIDO
            #include "UnityCG.cginc"
            sampler2D _MainTex, _Luce;
            fixed4 _Color;
            struct dati { float4 vertex : POSITION; float3 normal : NORMAL; float2 uv : TEXCOORD0; float2 uv2 : TEXCOORD1; fixed4 luce : COLOR; };
            struct v2f
            {
                float4 pos : SV_POSITION;
                float4 uv : TEXCOORD0;
                half4 luce : TEXCOORD1;
                #ifdef _LUCIDO
                float3 p : TEXCOORD2;
                half3 n : TEXCOORD3;
                #endif
            };
            #ifdef UNITY_COLORSPACE_GAMMA
            #define VERA(c) pow(max(c, 0), 2.2)
            #define MOSTRA(c) pow(max(c, 0), 1 / 2.2)
            #else
            #define VERA(c) (c)
            #define MOSTRA(c) (c)
            #endif
            v2f vert (dati v)
            {
                v2f o;
                o.pos = UnityObjectToClipPos(v.vertex);
                o.uv = float4(v.uv, v.uv2);
                o.luce = v.luce;
                #ifdef _LUCIDO
                o.p = v.vertex.xyz;
                o.n = v.normal;
                #endif
                return o;
            }
            #ifdef _LUCIDO
            sampler2D _Riflessi, _Rilievo;
            float4 _Lucido, _Stanza;
            float Parete(float p, float r, float a, float b) { return r > 1e-5 ? (b - p) / r : r < -1e-5 ? (a - p) / r : 1e6; }
            #endif
            fixed4 frag (v2f i) : SV_Target
            {
                half3 base = tex2D(_MainTex, i.uv.xy).rgb * _Color.rgb;
                half3 l = lerp(tex2D(_Luce, i.uv.zw).rgb, i.luce.rgb, i.luce.a) * 2;
                #ifndef UNITY_COLORSPACE_GAMMA
                l = pow(l, 2.2);                       // _Luce va letta senza conversione (sRGB spento nel .meta)
                #endif
                #ifdef _LUCIDO
                float3 n = normalize(i.n), m = n;
                if (_Lucido.w > 0)
                {
                    // assi della texture dalle derivate: il modello non porta le tangenti
                    float3 a = ddx(i.p), b = ddy(i.p);
                    float2 s = ddx(i.uv.xy), t = ddy(i.uv.xy);
                    float verso = s.x * t.y - t.x * s.y < 0 ? -1 : 1;
                    float3 u = (a * t.y - b * s.y) * verso, v = (b * s.x - a * t.x) * verso;
                    float3 r = tex2D(_Rilievo, i.uv.xy).xyz * 2 - 1;
                    m = normalize(n * r.z + (u * rsqrt(max(dot(u, u), 1e-20)) * r.x + v * rsqrt(max(dot(v, v), 1e-20)) * r.y) * _Lucido.w);
                    float3 su = normalize(float3(0, _Stanza.y + 0.6, 0) - i.p);
                    half k = max(0.2, 1 + 0.9 * (dot(m, su) - dot(n, su)));
                    #ifndef UNITY_COLORSPACE_GAMMA
                    k = pow(k, 2.2);
                    #endif
                    l *= k;
                }
                half3 c = base * l;
                if (_Lucido.x > 0)
                {
                    float3 guarda = normalize(i.p - mul(unity_WorldToObject, float4(_WorldSpaceCameraPos, 1)).xyz);
                    float3 r = reflect(guarda, m);
                    float t = max(0, min(Parete(i.p.x, r.x, -_Stanza.x, _Stanza.x), min(Parete(i.p.z, r.z, -_Stanza.z, _Stanza.z), Parete(i.p.y, r.y, 0, _Stanza.y))));
                    float3 d = normalize(i.p + r * t - float3(0, _Stanza.w, 0));
                    float2 q = float2(0.5 + atan2(d.x, d.z) / UNITY_TWO_PI, 0.5 + asin(clamp(d.y, -1, 1)) / UNITY_PI);
                    half3 s = tex2Dlod(_Riflessi, float4(q, 0, 1 + _Lucido.y * 7 * saturate(0.35 + t * 0.3))).rgb * 2;
                    half f = _Lucido.x + (1 - _Lucido.x) * pow(1 - saturate(-dot(guarda, m)), 5) * (1 - _Lucido.y) * (1 - _Lucido.y);
                    #ifdef UNITY_COLORSPACE_GAMMA
                    half buio = saturate(1.5 * max(l.r, max(l.g, l.b)));          // dove non arriva luce non arriva riflesso
                    #else
                    s = pow(s, 2.2);
                    half buio = saturate(1.5 * pow(max(l.r, max(l.g, l.b)), 1 / 2.2));
                    #endif
                    c = MOSTRA(VERA(c) * (1 - f) + VERA(s) * lerp(half3(1, 1, 1), VERA(base), _Lucido.z) * f * buio);
                }
                return fixed4(c, 1);
                #else
                return fixed4(base * l, 1);
                #endif
            }
            ENDCG
        }
        Pass      // la profondità: serve a chi la legge (effetti sullo schermo)
        {
            Tags { "LightMode"="ShadowCaster" }
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #pragma multi_compile_shadowcaster
            #include "UnityCG.cginc"
            struct v2f { V2F_SHADOW_CASTER; };
            v2f vert (appdata_base v) { v2f o; TRANSFER_SHADOW_CASTER_NORMALOFFSET(o) return o; }
            float4 frag (v2f i) : SV_Target { SHADOW_CASTER_FRAGMENT(i) }
            ENDCG
        }
    }
}
