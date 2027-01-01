# Bar tabacchi, interno (`tabacchi_interno`)

Bar tabacchi di paese inventato: volta a crociera di pietra leccese, cementine, bancone di noce e marmo. Nessun marchio vero.

- Script: `Tools/modelli/tabacchi.py` (Blender 4.4). Esporta `tabacchi_interno`, `tabacchi_cassetto` e `tabacchi_mazzetta` in
  `Assets/Salento/Resources/Salento/Props/`; anteprime in `Docs/Salento/modelli/tabacchi_interno_*.png`.
- Riviste, frigo, cassa, cartelli e fogli dei pacchetti vengono da `Tools/modelli/negozio.py` e `negozio_texture.py`, cominciati da
  un'altra sessione sul ramo `claude/vigilant-brown-6ofn38` (commit `5a620fe4`), dove c'è anche l'alimentari non ancora finito.
- Noce, intonaco, conci e marmo: `Tools/modelli/tabacchi_texture.py`. La via dietro la vetrina, di giorno e di notte: `tabacchi_strada.py`.
- Misure: stanza 5,6 x 6,6 m, imposta della volta a 3 m, colmo a 3,95; bancone profondo 62 cm e alto 1,02 m. Misure di fantasia.

## Arredi CC-BY (Sketchfab, licenza Creative Commons Attribution 4.0)

Scaricati in `Tools/ref_models/sketchfab/<nome>/model.glb`; lo script li alleggerisce e riduce le texture a 128-256 px.
La macchina del caffè è ricolorata di rosso.

| Nome | Modello | Autore | Link |
|---|---|---|---|
| `macchina_caffe` | Canarian Cafe - Coffee Machine | Lanzaman | https://sketchfab.com/3d-models/17042d9af8c5461e98876064fd80385d |
| `macinacaffe` | Canarian Cafe - Coffee Grinder | Lanzaman | https://sketchfab.com/3d-models/78d7e61da65c4b368074c978e742bdfc |
| `radio_vecchia` | Old Radio asset | Whostea | https://sketchfab.com/3d-models/1964f665e352451484eab70ecffb87d4 |
| `sgabello_rosso` | Bar Stool | CommonSpence | https://sketchfab.com/3d-models/518fe01989904bf48a4a04980bc578af |

## Texture CC0 (Poly Haven, https://polyhaven.com, pubblico dominio)

`wood_cabinet_worn_long` (la vena del noce) e `plastered_wall` (la grana di intonaco e pietra), in `Tools/ref_models/polyhaven/<id>/`.
