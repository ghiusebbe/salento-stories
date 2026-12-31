// Il disegno delle verniciature dell'officina (Core/Verniciatura.cs), steso sulla lamiera: lo usano l'auto intera
// (Carrozzeria.shader) e quella vista da lontano (VeicoloLontanoDisegno.shader), così il cambio non si nota.
// p = punto dell'auto chiusa e dritta, dal centro delle ruote: x a destra, y in alto, z avanti. n = normale, stesso verso.
#ifndef SALENTO_VERNICIATURA
#define SALENTO_VERNICIATURA

sampler2D _DisegnoLato, _DisegnoAlto;
float4 _DisegnoPosto;       // lungo = x + y * p.z;  alto = z + w * p.y
float4 _DisegnoLargo;       // largo = x + y * p.x;  z = strati del foglio di lato, w = di quello dall'alto (0 = non c'è)
float4 _DisegnoSegni;       // x = di lato solo sui fianchi, y = dall'alto solo dove non è fianco, z = spessore del filetto, w = il foglio di lato gira anche su muso e coda
fixed4 _DisegnoDue, _DisegnoTre;

half Dentro(float d, float bordo, float sfuma) { return saturate((d - bordo) / sfuma + 0.5); }

half3 Disegno(half3 colore, float3 p, float3 n)
{
    float3 m = normalize(n);
    half fianco = step(0.6, abs(m.x)) * step(0.3, abs(p.x));      // in mezzo all'auto una piega ripida è una cresta del cofano, non un fianco
    float lungo = _DisegnoPosto.x + _DisegnoPosto.y * p.z;
    // muso e coda: il fianco sinistro continua oltre lo spigolo (dall'alto il disegno si allungherebbe a strisce)
    half testa = _DisegnoSegni.w * (1 - fianco) * step(abs(m.y), 0.6);
    float girato = lungo - testa * (p.z > 0 ? 1 : -1) * _DisegnoPosto.y * (p.x + 0.5 / abs(_DisegnoLargo.y));

    // fogli a uno strato solo: il secondo vale zero e i due fianchi sono uguali
    float4 l = tex2D(_DisegnoLato, float2(girato, _DisegnoPosto.z + _DisegnoPosto.w * p.y));
    float2 lato = _DisegnoLargo.z < 1.5 ? float2(l.r, 0) : (_DisegnoLargo.z > 2.5 && p.x > 0 && testa < 0.5) ? l.ba : l.rg;
    float4 a = tex2D(_DisegnoAlto, float2(lungo, _DisegnoLargo.x + _DisegnoLargo.y * p.x));
    float2 alto = _DisegnoLargo.w < 1.5 ? float2(a.r, 0) : a.rg;

    // il bordo resta netto da vicino e non sfarfalla da lontano
    float2 sl = clamp(fwidth(lato), 0.02, 0.5), sa = clamp(fwidth(alto), 0.02, 0.5);
    half vl = step(0.5, _DisegnoLargo.z) * lerp(1, max(fianco, testa), _DisegnoSegni.x);
    half va = step(0.5, _DisegnoLargo.w) * lerp(1, 1 - max(fianco, testa), _DisegnoSegni.y);
    half2 dentro = max(vl * half2(Dentro(lato.x, 0.5, sl.x), Dentro(lato.y, 0.5, sl.y)),
                       va * half2(Dentro(alto.x, 0.5, sa.x), Dentro(alto.y, 0.5, sa.y)));
    half conFiletto = max(vl * Dentro(lato.x, 0.5 - _DisegnoSegni.z, sl.x), va * Dentro(alto.x, 0.5 - _DisegnoSegni.z, sa.x));

    colore = lerp(colore, _DisegnoTre.rgb, conFiletto * step(0.001, _DisegnoSegni.z));
    colore = lerp(colore, _DisegnoDue.rgb, dentro.x);
    return lerp(colore, _DisegnoTre.rgb, dentro.y);
}
#endif
