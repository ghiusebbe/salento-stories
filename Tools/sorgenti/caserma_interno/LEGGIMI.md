# Caserma dei Carabinieri di Galatina, interno (`caserma_interno`)

La stanza dietro il portone di `caserma_cc_galatina`. L'edificio fuori viene dalle fonti di `caserme.json`; **l'interno è inventato**: nessuna foto o pianta di una caserma vera.

- Script: `Tools/modelli/caserma.py` (Blender 4.4), anteprime in `Docs/Salento/modelli/caserma_interno_*.png`. Disegni: `caserma_texture.py` (`Textures/props/cas_*.png`).
- Estintore: Poly Haven, CC0 (`korean_fire_extinguisher_01`). Il resto è modellato nello script.
- Persone, lampade, bacheca (`banco`) e punto in cui ci si sveglia dopo un arresto (`cella`): campo `interno` in `Tools/sorgenti/caserme.json`, che passa in `world.json` con `caserme.py caserma_cc_galatina`.
- Misure stimate: stanza 7,2 x 6,6 m, pavimento 35 cm sopra la strada, sui gradini del modello.
- Luce, rilievo e riflessi: `luce_mappa.py` (`Textures/props/caserma_luce.jpg` e `caserma_riflessi.jpg`, scritti dallo script della stanza).
- Bandiere: `drappo_italia.json` e `drappo_europa.json` sono i teli già caduti (`stoffa.py`); si cancellano per rifarli. Disegno: `cas_bandiere.png`.
- Foto del Presidente della Repubblica, Sergio Mattarella: chiesta dall'utente il 2/1/2027, **unica eccezione** alla regola "niente persone reali". Sta solo appesa al muro, come negli uffici veri: niente battute, niente missioni, niente caricature. È la fotografia di un personaggio 3D (`presidente.py`, modelli e autore in `CREDITI.md`), 32 x 40 cm; un disegno a campiture era stato bocciato.
- Pezzi che tornano in tutti gli interni (grane, prese, interruttori, cavi, maniglie, orologi): `Tools/modelli/finiture.py` e `finiture_texture.py`.
- Guscio, lampade e materiali di base: `negozio.py` e `tabacchi.py`. Porta: `ingresso_caserma` e `anta_caserma` in `ingressi.py`.
- In gioco la monta `World/StanzaFerma.cs`: gli ingombri dei mobili stanno lì e si cambiano insieme allo script.
