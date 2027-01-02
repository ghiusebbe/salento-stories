# Uvs, catena di vestiti, interno (`uvs_interno`, `uvs_kids_interno`)

Sette negozi (nome storpiato, nessun marchio vero): `real_uvs`, `maglie_uvs`, `nardo_uvs`, `casarano_uvs`; `copertino_uvs_kids`, `galatone_uvs_kids`, `tricase_uvs_kids`.

Deciso dall'utente (2/1/2027): vende **solo vestiti**; logo e colori sono quelli dell'insegna; scritte da negozio normale, senza battute; **i vestiti non ci sono apposta**, li vuole fare in una sessione a parte.

- Script: `Tools/modelli/uvs.py` (Blender 4.4), anteprime in `Docs/Salento/modelli/uvs_interno_*.png`. Disegni: `uvs_texture.py` (`Textures/props/uvs_*.png`), poi `finiture_texture.py` per i rilievi.
- Uvs Kids: stesse forme e stessa luce, cambiano colori e foglio dei cartelli (`Tools/modelli/varianti.py`, da rilanciare dopo `uvs.py`).
- Tende dei camerini: `tenda_aperta.json` e `tenda_chiusa.json`, calcolate da `stoffa.py`; per rifarle si cancellano.
- Pianta: Poly Haven, CC0 (`potted_plant_02`). Il resto è modellato nello script.
- Stanza, lampade e chi serve: `stanza` e `interno` delle voci in `Tools/negozi_<paese>.json`, che passano in `negozi.json` con `genera_negozi.py --senza-insegne --fermi`.
- Porte: `ingresso_uvs`, `anta_uvs` e quelle `_kids` in `ingressi.py`. In gioco la monta `World/StanzaFerma.cs`: gli ingombri dei mobili stanno lì e si cambiano insieme allo script.
- Misure stimate: stanza 7,2 x 6,6 m, alta 3,2; aste a 1,72-1,78 m; banco alto 0,98 m.
