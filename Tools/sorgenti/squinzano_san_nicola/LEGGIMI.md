# Chiesa madre di San Nicola (Squinzano): fonti

Modello tutto di geometria (`Modelli/squinzano_san_nicola.py`), senza foto incollate: 157.110 triangoli da vicino, 24.998 da lontano,
316 per le collisioni (scatole semplici: facciata, navate, transetto, coro, campanile, sagrato).

- **Pianta**: OpenStreetMap (© contributori OSM, ODbL) e ortofoto 2016, 2019 e 2023 della Regione Puglia (SIT Puglia): navata, transetto, cupola, abside, sagrestia, tetti.
- **Altezze**: Carta Tecnica della Regione Puglia (fianchi 8,9 m, navata 13,7, campanile 31,2 al piano della terrazza, letto così perché due foto lo confermano) e foto risolte.
- **Alzati**, foto usate solo come riferimento, mai come texture:
  - categoria "Chiesa di San Nicola (Squinzano)" di Wikimedia Commons: `f1.jpg` (`fronte`), `v1.jpg` (`lato`), `f4.jpg` (`piazza`); autori e licenze non letti
    (il sito rispondeva "troppe richieste");
  - sito della parrocchia (sannicolasquinzano.it, "Visita la chiesa"): portale, lapidi, campanile dal drone e la sua iscrizione, stampa del Settecento col retro.
- **Storia**: Wikipedia e sito della parrocchia: chiesa 1590-1612, campanile di Saverio Tommasi finito nel 1668, cupola 1801, facciata allargata nel primo
  Ottocento, sagrato 1968-69, statua del 1969.
- **Rilievi e planimetrie**: cercati, non trovati.

## Come sono state prese le misure

Punti segnati su tre foto risolte insieme con `Tools/fotocamera_foto.py` (`misure.json`): scarto medio 4-6 pixel. La larghezza della facciata è tenuta a
quella della pianta (20,8 m). z = 0 è il ripiano del sagrato, 0,78 m sopra la piazza. Transetto e campanile servono ad ancorare le fotocamere lontane.

Pilastri della facciata: pilastro quadrato con dentro una colonna tonda, che spunta da sei ovali (tre nell'ordine alto), a filo al centro e
profonda ai lati. Lo ha fatto notare l'utente: la prima versione aveva gli ovali col fondo piatto.

## Stimati o plausibili

- Fianco nord, retro, abside e sagrestia: visti solo dall'alto; porte e finestre lì sono plausibili.
- Finestre della navata sopra i tetti laterali: contate dall'ortofoto, forma stimata.
- Busti e ornati minuti di portale e campanile semplificati; delle lapidi c'è la sagoma, senza testo.
