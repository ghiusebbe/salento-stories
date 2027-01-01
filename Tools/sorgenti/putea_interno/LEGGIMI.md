# Alimentari Il Ripiano del Gusto, interno (`putea_interno`)

Alimentari di paese inventato, a Nardò in Piazza San Domenico, sotto la stessa volta di pietra leccese del bar tabacchi. Nessun marchio vero.

- Script: `Tools/modelli/putea.py` (Blender 4.4). Esporta `Assets/Salento/Resources/Salento/Props/putea_interno.json` con la luce già cotta
  (`luce_cotta.py`); anteprime in `Docs/Salento/modelli/putea_interno_*.png`.
- Etichette, cartellini, cibi, rovere, iuta, vimini e pavimento: `Tools/modelli/putea_texture.py` (Pillow), da lanciare prima; scrive `Textures/props/put_*.png`.
- Guscio, volta, cassa e frigo: `negozio.py` e `tabacchi.py`. Porta e vetrina: `ingresso_putea` e `anta_putea` in `ingressi.py`.
- Brocca: Poly Haven, CC0 (`Tools/ref_models/polyhaven/jug_01`). Tutto il resto è modellato nello script; le scritte usano i caratteri di `Tools/caratteri` (OFL).
- In gioco: `Missions/Tabacchi.cs` (ingombri dei mobili: si cambiano insieme allo script) e la voce `ripiano` di `rapine.json`.
- Misure stimate, non da un negozio vero: stanza 5,6 x 6,6 m; bancone, cassa e porta stanno dove li ha il tabacchi.
