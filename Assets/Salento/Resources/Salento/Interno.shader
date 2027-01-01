// Gli interni con la luce già cotta nei vertici (Tools/modelli/luce_cotta.py): texture x colore x luce, senza luci vere e senza nebbia.
// La luce nel vertice è (luce ^ (1/2,2)) / 2, perché vicino a una lampada va oltre il bianco. Nello spazio lineare si riconverte.
Shader "Salento/Interno"
{
    Properties { _MainTex ("Immagine", 2D) = "white" {} _Color ("Colore", Color) = (1,1,1,1) }
    SubShader
    {
        Tags { "RenderType"="Opaque" "Queue"="Geometry" }
        Pass
        {
            CGPROGRAM
            #pragma vertex vert
            #pragma fragment frag
            #include "UnityCG.cginc"
            sampler2D _MainTex;
            fixed4 _Color;
            struct dati { float4 vertex : POSITION; float2 uv : TEXCOORD0; fixed4 luce : COLOR; };
            struct v2f { float4 pos : SV_POSITION; float2 uv : TEXCOORD0; half3 luce : TEXCOORD1; };
            v2f vert (dati v)
            {
                v2f o;
                o.pos = UnityObjectToClipPos(v.vertex);
                o.uv = v.uv;
                half3 l = v.luce.rgb * 2;
                #ifndef UNITY_COLORSPACE_GAMMA
                l = pow(l, 2.2);
                #endif
                o.luce = l * _Color.rgb;
                return o;
            }
            fixed4 frag (v2f i) : SV_Target
            {
                return fixed4(tex2D(_MainTex, i.uv).rgb * i.luce, 1);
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
