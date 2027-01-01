// Le divise delle due squadre nei filmati di calcio della sala (Missions/RegiaCalcio.cs). Nei filmati le divise sono grigie, con le loro pieghe;
// sotto l'immagine, a metà misura, ci sono due mappe: a sinistra di chi è la stoffa (bianco: chi nella ripresa era in bianco; nero: chi era in blu;
// grigio: nessuno), a destra dove sono i pantaloncini. Li prepara Tools/cameraman.py, che in "vesti" fa gli stessi conti: si cambiano insieme.
Shader "Hidden/Salento/Maglie"
{
    Properties { _MainTex ("", 2D) = "black" {} }
    SubShader
    {
        ZTest Always Cull Off ZWrite Off
        Pass
        {
            CGPROGRAM
            #pragma vertex vert_img
            #pragma fragment frag
            #include "UnityCG.cginc"

            sampler2D _MainTex;
            float4 _MainTex_TexelSize;
            float4 _Bianchi, _BianchiCorti, _Blu, _BluCorti;

            // le mappe stanno in fondo al filmato, una accanto all'altra: ci si ferma mezzo punto prima del bordo, se no entra quella vicina
            float mappa (float2 uv, float lato)
            {
                float2 p = float2(uv.x * 0.5, uv.y / 3), orlo = abs(_MainTex_TexelSize.xy) * 0.5;
                p = clamp(p, orlo, float2(0.5, 1.0 / 3) - orlo);
                return dot(tex2D(_MainTex, p + float2(lato, 0)).rgb, float3(0.299, 0.587, 0.114));
            }

            fixed4 frag (v2f_img i) : SV_Target
            {
                float3 c = tex2D(_MainTex, float2(i.uv.x, (1 + 2 * i.uv.y) / 3)).rgb;
                float segno = (mappa(i.uv, 0) - 0.502) * 2, corti = mappa(i.uv, 0.5);
                float quanto = saturate((abs(segno) - 0.08) / 0.8);
                // un po' più chiari, perché la stoffa grigia li scurisce; e il nero non del tutto nero, se no spariscono le pieghe
                float3 maglia = max((segno > 0 ? _Bianchi : _Blu).rgb * 1.12, 0.13), sotto = max((segno > 0 ? _BianchiCorti : _BluCorti).rgb * 1.12, 0.13);
                return fixed4(saturate(c * lerp(float3(1, 1, 1), lerp(maglia, sotto, corti), quanto)), 1);
            }
            ENDCG
        }
    }
}
