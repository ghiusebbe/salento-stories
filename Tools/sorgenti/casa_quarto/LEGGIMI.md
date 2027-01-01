# Casa da comprare di Via Quarto, Galatina (`casa_quarto`, `casa_quarto_interno`, `casa_vendesi`)

Palazzetto a due piani di fronte allo sbocco di Via Marsala. La facciata e l'interno sono inventati; posto, pianta e altezza (9,3 m)
sono quelli della casa vera della mappa (edificio di OpenStreetMap e DBT), confermati sulla foto aerea.

- Fuori: `Tools/modelli/casa_quarto.py` (Blender 4.4). Esporta `casa_quarto` e il cartello `casa_vendesi` in
  `Assets/Salento/Resources/Salento/Props/`. Garage cavo di 3,3 x 6,7 m con l'apertura di 2,9 x 2,55: la serranda la mette il gioco.
- Dentro: `Tools/modelli/casa_interno.py`, stanza di 5,4 x 10 m in due campate con la volta a crociera, divise da un arco. I muri che fermano
  chi cammina e i posti di letto, armadio, moka e tavolo sono ripetuti in `Missions/Casa.cs`: si cambiano insieme.
- Luci e ombre sono **cotte nei vertici** da `Tools/modelli/luce_cotta.py` (elenco `LUCI` in `casa_interno.py`) e in gioco le mostra lo shader
  `Salento/Interno`: le anteprime usano la stessa formula, quindi la stanza in gioco è come nelle immagini. Le luci vere di `Casa.cs` servono solo a chi ci entra.
- Texture: `Tools/modelli/casa_texture.py` (cementine, maioliche, tappeto, portoncino, persiane) e `casa_fogli.py` (quadri, calendario,
  etichette, cartello), disegnate da noi; intonaco, conci, noce e marmo da `tabacchi_texture.py`. `casa_riflesso.png` è la camera vista
  dallo specchio dell'armadio (`casa_interno.py -- --specchio`).
- Anteprime: `Docs/Salento/modelli/casa_quarto_*.png` e `casa_quarto_interno_*.png`.

## Arredi CC-BY (Sketchfab, licenza Creative Commons Attribution 4.0)

Scaricati in `Tools/ref_models/sketchfab/<nome>/model.glb`; lo script li alleggerisce e riduce le texture a 128-256 px.
Cuscini e coperta del letto sono ricolorati.

| Nome | Modello | Autore | Link |
|---|---|---|---|
| `letto_ferro` | Provence Style Bed | Ren Viro Store | https://sketchfab.com/3d-models/provence-style-bed-1269f9fd63cb49d9b1eb96004cdf7fde |
| `cucina_gas` | Old Gas Stove and Oven | Glowbox 3D | https://sketchfab.com/3d-models/old-gas-stove-and-oven-d98dd28d47424d7aaedfd33685af0427 |
| `frigo_fiori` | Damaged retro refrigerator low poly | V.Wios | https://sketchfab.com/3d-models/damaged-retro-refrigerator-low-poly-48c2a8bfe5cf43178e91f791bce4fb89 |
| `radio_vecchia` | Old Radio asset | Whostea | https://sketchfab.com/3d-models/1964f665e352451484eab70ecffb87d4 |

## Arredi CC0 (Poly Haven, https://polyhaven.com, pubblico dominio)

`painted_wooden_cabinet`, `painted_wooden_nightstand`, `painted_wooden_chair_02`, `Sofa_01`, `Television_01`, `ornate_mirror_01`,
`vintage_suitcase`, `potted_plant_01`, `potted_plant_04`, `Rockingchair_01`, `vintage_grandfather_clock_01`, `painted_wooden_cabinet_02`,
`CoffeeTable_01`, `throw_pillows_01`, `jug_01`, `brass_pan_01`, `brass_pot_02`, in `Tools/ref_models/polyhaven/<id>/`.
