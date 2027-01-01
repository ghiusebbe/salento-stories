# Ferramenta Mesciu Cosimo, interno (`ferramenta_interno`)

Ferramenta di paese inventata, sotto la stessa volta di pietra leccese del bar tabacchi. Nessun marchio vero; i fucili alla parete sono generici.

- Script: `Tools/modelli/ferramenta.py` (Blender 4.4). Esporta `Assets/Salento/Resources/Salento/Props/ferramenta_interno.json` con la luce già
  cotta (`luce_cotta.py`) e le texture `Textures/props/off_*.png` degli attrezzi; anteprime in `Docs/Salento/modelli/ferramenta_interno_*.png`.
- Etichette dei barattoli, cartelli, chiodi, rete e corda: `Tools/modelli/ferramenta_texture.py` (Pillow), da lanciare prima; scrive `Textures/props/fer_*.png`.
- Guscio, volta, cementine, cassa e cartelli: `negozio.py` e `tabacchi.py`. Porta e vetrina: `ingresso_ferramenta` e `anta_ferramenta` in `ingressi.py`.
- Attrezzi, morsa, cassetta e scala: Poly Haven, CC0 (`Tools/ref_models/polyhaven/`). Pannello forato: Sketchfab, CC-BY 4.0, autore e link in
  `Tools/sorgenti/officina_interno/LEGGIMI.md`. Il resto è modellato nello script; le scritte usano i caratteri di `Tools/caratteri` (OFL).
- In gioco: `World/StanzaFerma.cs` (ingombri dei mobili: si cambiano insieme allo script), `interno` di `galatina_ferramenta` in `world.json`.
- Misure stimate, non da un negozio vero: stanza 5,6 x 6,6 m, bancone alto 1,02 m a 1,15 m dal centro verso il fondo.
