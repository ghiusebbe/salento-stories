# Cappella di San Paolo (Galatina): fonti

La cappella delle tarantate non è una chiesetta isolata, com'era nel primo modello (inventato): è una stanza al piano terra di
**Palazzo Tondi-Vignola** (poi Congedo), corso Garibaldi. Perciò il modello è il palazzo intero, con la cappella, l'androne e la
corte del pozzo in cui si entra. Tutto geometria (`Modelli/galatina_cappella.py`), niente foto incollate: 116.820 triangoli da
vicino, 17.656 da lontano, 580 per le collisioni.

- **Pianta e posto**: ortofoto della Regione Puglia (SIT Puglia). Il palazzo è largo 14,8 m: è la misura che dà la scala. Altezza
  14,4 m dal DBT della Regione. Il punto in `world.json` sta 1 m davanti alla porta della cappella.
- **Facciata**: cinque foto (in bianco e nero) dai siti qui sotto, usate solo come riferimento.
- **Notizie, interno e pozzo**:
  - <https://www.visitgalatina.it/it/scopri-galatina/cosa-vedere-a-galatina/i-palazzi/44-palazzo-tondi-vignola.html> e, sullo
    stesso sito, `/le-chiese/12-chiesa-di-san-paolo.html`;
  - <https://interregaismart.regione.puglia.it/-/palazzo-tondi-vignola> (Regione Puglia; foto `regione` in `misure.json`);
  - <https://fondoambiente.it/luoghi/chiesa-di-san-paolo-galatina> (FAI: una stanza sola, volta a crociera, altare tardo barocco);
  - thesecretexplorer.com (il quadro), Komoot (foto di interno e pozzo);
  - Wikimedia Commons, "Pozzo di San Paolo Galatina.jpg" (autore e licenza non letti).

## Come sono state prese le misure

Cinque foto risolte insieme con `Tools/fotocamera_foto.py`: scarto medio 1,2-3,4 pixel. I punti "gemelli" sono segnati separati a
destra e a sinistra, perché il palazzo non è simmetrico. Poi il modello è stato visto dalle stesse fotocamere: così si è ridotta
la sporgenza dei timpani delle finestre (da 44 a 31 cm).

## Interno (31 dicembre 2026)

Otto foto scattate dall'utente nella cappella (non stanno nel repo). Tre inquadrano lo stesso altare, una anche la porta: risolte insieme
coi giunti del pavimento, scarto quasi sempre sotto i 15 pixel su 2576. **La scala viene dal cotto da 20 cm**; controprova: chi fotografa ha gli
occhi a 1,4-1,6 m e la mensa è alta 1,10. Margine circa ±5%. Numeri e fotocamere in `interno.json`.

- Stanza larga 3,74 m, 5,5 m dal muro dell'altare alla controfacciata; **l'asse dell'altare è 73 cm a destra della porta**.
- Volta a stella con l'imposta a 3,4 m, arco dell'altare largo 2,9 m col nicchione viola dietro, tribuna dei Tondi profonda 1,1 m sopra la porta.
- Con questa scala la porta verrebbe larga 1,26 m, e 1,20 nel prospetto del pannello; nella facciata resta 1,36, come misurato sulle altre foto.
- Il verde di Natale c'è ma è semplificato: ciuffi di foglie e un fiore chiaro sulla lastra, senza pigne.
- La foto del 1954 appesa al muro ritrae persone vere: qui c'è un quadretto con sagome senza volto. Il cartello "vietato danzare" è accorciato
  e senza firma; sul pannello fuori non ci sono i marchi.
- Il quadretto con la leggenda si legge: stessa storia del cartello vero (da Nicola Caputo), raccontata con parole nostre perché la traduzione
  esposta può avere diritti. Il testo è `LEGGENDA` nello script, stampato su una texture 512x512.

## Stimati o plausibili

- **Quale porta è la cappella**: quella di destra (civico 5), confermata dal prospetto disegnato sul pannello accanto all'ingresso. Sull'altra (civico 9) c'è la data A.D. MDCCXCV (1795).
- **Interno**: misurato (vedi sopra). Stimati: tutto quello che sta sopra la tribuna (parapetto, soffitto) e il punto in cui sta il pozzo dietro l'altare.
- **Corte, retro, tetti**: posizione dall'ortofoto, disegno e altezze stimati.
- **Colore della facciata**: controllato sulle foto a colori dell'utente, va bene com'era.
- **Quadro e affresco**: disegnati dallo script guardando soggetto e colori degli originali; non sono copie.
- Vasi, sedie e testo del cartello sono arredo di tipo.

## Le case attorno

Nei dati del paese (`towns/galatina.json`, edifici 644-647) il palazzo era dentro un isolato unico: è stato tolto il suo rettangolo
vero, ruotato con la strada. In coordinate del paese l'angolo sud della facciata è (1,7; -48,1), quello nord verso (-13,9; -14,3); largo
14,8 m, profondo 22,5 m. La striscia di 7,2 m a nord è alta 10 m, come la casa bassa della foto. Il taglio fatto a mano si era
perso il 23/12/2026 (`riempi_isolati.py` aveva riempito il "vuoto" con due case, davanti all'altare): ora la pianta del palazzo è nella `clearArea`
del luogo, in `world.json`, che gli strumenti e il gioco rispettano. Non toglierla.

Il prefab è quello di prima, collegato allo stesso FBX: il modello nuovo non è ancora stato visto in gioco.

- **Porte** (1/1/2027): nel modello non ci sono più le ante. Le mette il gioco, che le apre (`anta_cappella` in `Tools/modelli/ingressi.py`, misure in `World/StanzeVere.cs`). Luci e persone: campo `interno` in `world.json`.
