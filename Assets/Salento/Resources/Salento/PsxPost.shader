// Look PS2: colori ridotti con dithering Bayer 4x4 leggero, calcolato sui pixel dell immagine piccola.
Shader "Hidden/Salento/PsxPost"
{
    Properties { _MainTex ("", 2D) = "white" {} }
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
            float4 _LowRes;   // larghezza, altezza dell'immagine piccola
            float _Levels;    // livelli per canale (63 = 16 bit della PS2, 127 = appena visibile)
            float _Sbornia;   // quanto ha bevuto chi gioca, da 0 a 1 (Core/Sbornia.cs)
            float _Bloom;     // forza dell'alone sulle luci forti (sole, fari, lampioni): 0 = spento (Core/PsxLook.cs)
            // correzione colore impostata da SalentoAtmosphere (x curva a esse, y saturazione, z freno sui colori già accesi, w vignetta)
            float4 _SalentoGrade;
            float4 _SalentoTint;     // luce e bilanciamento del bianco: quanto si schiariscono gli scuri, canale per canale
            float4 _SalentoOmbre;    // colore che si aggiunge alle ombre (di notte blu); w = il nero più nero che si vede
            float4 _SalentoLuci;     // colore che si aggiunge alle luci (sole e lampioni, arancio); w = il bianco più bianco

            static const float bayer[16] = { 0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5 };

            fixed4 frag (v2f_img i) : SV_Target
            {
                float3 c;
                if (_Sbornia > 0.001)
                {
                    // il mondo ondeggia come visto dall'acqua e si sdoppia; ai bordi si stringe un poco, se no entrerebbe il fuori
                    float t = _Time.y;
                    float2 uv = (i.uv - 0.5) * (1 - 0.035 * _Sbornia) + 0.5;
                    uv += float2(sin(uv.y * 6.0 + t * 1.3), cos(uv.x * 5.0 + t * 1.1)) * 0.005 * _Sbornia;
                    float2 doppio = float2(cos(t * 0.45), 0.35 * sin(t * 0.61)) * 0.011 * _Sbornia;
                    float3 a = tex2D(_MainTex, uv + doppio).rgb, b = tex2D(_MainTex, uv - doppio).rgb;
                    c = lerp(a, b, 0.42);
                }
                else c = tex2D(_MainTex, i.uv).rgb;
                if (_Bloom > 0.001)
                {
                    // alone leggero: 8 campioni attorno al pixel, contano solo le luci sopra 0.75
                    float2 r = 3.0 / _LowRes.xy;
                    float3 b = 0;
                    for (int k = 0; k < 8; k++)
                    {
                        float a = k * 0.7853982;
                        b += max(tex2D(_MainTex, i.uv + float2(cos(a), sin(a)) * r * (1 + (k & 1))).rgb - 0.75, 0);
                    }
                    c += b * (_Bloom / 8.0);
                }
                if (_SalentoLuci.w > 0)
                {
                    c = saturate(c);
                    c = c * _SalentoTint.rgb / (1 + c * (_SalentoTint.rgb - 1));   // schiarisce scuri e mezzi toni, il bianco resta dov'è: di notte le vetrine non si bruciano
                    c = lerp(c, c * c * (3 - 2 * c), _SalentoGrade.x);       // neri e bianchi arrivano piano, in mezzo c'è più stacco
                    float l = dot(c, float3(0.299, 0.587, 0.114));
                    float acceso = max(c.r, max(c.g, c.b)) - min(c.r, min(c.g, c.b));
                    c = lerp(l.xxx, c, _SalentoGrade.y * (1 - _SalentoGrade.z * acceso));
                    c += _SalentoOmbre.rgb * ((1 - l) * (1 - l)) + _SalentoLuci.rgb * (l * l);      // ombre e luci di due colori diversi
                    c = lerp(_SalentoOmbre.www, _SalentoLuci.www, c);        // mai nero pieno né bianco bruciato, come su pellicola
                    float2 v = i.uv - 0.5;
                    c = saturate(c * (1 - dot(v, v) * _SalentoGrade.w * 1.6));
                }
                uint2 p = (uint2)(i.uv * _LowRes.xy);
                float d = (bayer[(p.y % 4) * 4 + (p.x % 4)] / 16.0 - 0.5) / _Levels;
                c = floor(saturate(c + d) * _Levels + 0.5) / _Levels;
                return fixed4(c, 1);
            }
            ENDCG
        }
    }
}
