# Cielo, negozio di vestiti, interno (`boutique_interno`)

Il negozio `real_cielo` di Galatina (nome storpiato, nessun marchio vero). **I vestiti non ci sono apposta**: l'utente li vuole fare in una sessione a parte (2/1/2027).

- Script: `Tools/modelli/boutique.py` (Blender 4.4), anteprime in `Docs/Salento/modelli/boutique_interno_*.png`. Disegni: `boutique_texture.py` (`Textures/props/bou_*.png`).
- Luce: `luce_mappa.py` (`Textures/props/boutique_luce.jpg`, `boutique_riflessi.jpg`); rilievi del parquet, dei conci e dell'intonaco da `finiture_texture.py`.
- Tenda del camerino: `tenda_aperta.json`, calcolata da `stoffa.py`; per rifarla si cancella.
- Poltrona e pianta: Poly Haven, CC0 (`modern_arm_chair_01`, `potted_plant_02`). Il resto è modellato nello script.
- Stanza e commessa: `stanza` e `interno` della voce in `Tools/negozi_galatina.json`, che passano in `negozi.json` con `genera_negozi.py --senza-insegne --fermi`.
- Misure stimate: stanza 5,6 x 6,6 m, aste a 1,72 m, banco alto 1 m.
- Pezzi che tornano in tutti gli interni (grane, prese, interruttori, cavi, maniglie, orologi): `Tools/modelli/finiture.py` e `finiture_texture.py`.
- Guscio, lampade e materiali di base: `negozio.py` e `tabacchi.py`. Porta: `ingresso_boutique` e `anta_boutique` in `ingressi.py`.
- In gioco la monta `World/StanzaFerma.cs`: gli ingombri dei mobili stanno lì e si cambiano insieme allo script.
