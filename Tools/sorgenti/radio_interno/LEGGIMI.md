# Radio Grecìa, interno (`radio_interno`)

La radio di paese inventata della storia, a Corigliano d'Otranto in Piazza Castello. Nessuna radio vera, nessun marchio.

- Script: `Tools/modelli/radio.py` (Blender 4.4), anteprime in `Docs/Salento/modelli/radio_interno_*.png`. Disegni: `radio_texture.py` (`Textures/props/rad_*.png`); lo stemma è quello della ruota della radio (`Hud/radio_grecia.png`).
- Divano, radiolone e piante: Poly Haven, CC0 (`Sofa_01`, `boombox`, `potted_plant_02`, `potted_plant_04`). Il resto è modellato nello script.
- Luogo `corigliano_radio` in `world.json`; Ninetta e il tecnico sono nel suo campo `interno`.
- Misure stimate, non da uno studio vero: stanza 5,6 x 6,6 m, mixer 1,16 x 0,5 m, tavolo dei microfoni alto 76 cm.
- Pezzi che tornano in tutti gli interni (grane, prese, interruttori, cavi, maniglie, orologi): `Tools/modelli/finiture.py` e `finiture_texture.py`.
- Guscio, lampade e materiali di base: `negozio.py` e `tabacchi.py`. Porta: `ingresso_radio` e `anta_radio` in `ingressi.py`.
- In gioco la monta `World/StanzaFerma.cs`: gli ingombri dei mobili stanno lì e si cambiano insieme allo script.
