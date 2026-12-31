// La luce dei lampioni di notte, uguale per tutti gli shader del mondo (Mondo, Facciata, Palazzo, Asfalto, Terreno,
// Monumento): si cambia qui e cambia dappertutto. La "mappa di luce" vista dall'alto la disegna World/Lampioni.cs:
// ogni cella sa qual e' il lampione piu' vicino (R = c'e', G = quota della lanterna, BA = dove sta rispetto alla cella).
#ifndef SALENTO_LAMPIONI
#define SALENTO_LAMPIONI

sampler2D _SalentoLuce;       // mappa di luce dei lampioni (vista dall'alto)
float4 _SalentoLuceRect;      // xy = angolo in basso (x, z), zw = 1 / lato in metri
float4 _SalentoLuceTerra;     // x = quota base, y = escursione (G 0..1 -> quota), z = raggio della luce, w = celle per lato
float4 _SalentoLuceColore;    // colore e forza della luce al sodio
float _SalentoLampade;        // 0 giorno .. 1 notte

// Quanta luce del lampione piu' vicino arriva in questo punto (0 = buio), su una superficie girata come n.
// Resta piena per meta' del raggio e poi cala dolce fino a spegnersi: le pozze di due lampioni vicini si toccano,
// senza il buio in mezzo. Sopra la lanterna si spegne in 7 metri: un lampione illumina in giu', non i tetti.
float SalentoLampione(float3 worldPos, float3 n)
{
    float2 uv = (worldPos.xz - _SalentoLuceRect.xy) * _SalentoLuceRect.zw;
    float4 L = tex2Dlod(_SalentoLuce, float4(uv, 0, 0));
    float dentro = step(0, uv.x) * step(uv.x, 1) * step(0, uv.y) * step(uv.y, 1);
    float raggio = _SalentoLuceTerra.z;
    float2 cella = (floor(uv * _SalentoLuceTerra.w) + 0.5) / _SalentoLuceTerra.w;
    float2 xz = _SalentoLuceRect.xy + cella / _SalentoLuceRect.zw + (L.ba * 2 - 1) * raggio;
    float3 lanterna = float3(xz.x, _SalentoLuceTerra.x + L.g * _SalentoLuceTerra.y, xz.y);
    float3 d = lanterna - worldPos;
    float dist = length(d) + 1e-3;
    float att = saturate(1 - (dist * dist) / (raggio * raggio)); att *= att;
    float ndl = saturate((dot(n, d / dist) + 0.3) / 1.3);   // un filo di luce anche di sbieco
    float sopra = saturate(1 + d.y / 7.0);
    return L.r * att * ndl * sopra * dentro * _SalentoLampade * 1.5;
}

#endif
