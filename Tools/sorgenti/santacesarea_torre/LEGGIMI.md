# Torre Santa Cesarea, o Torre Monte Saracino (`santacesarea_torre`)

Piccola torre tonda del Cinquecento, sullo sperone nella pineta sopra Santa Cesarea Terme. **Il modello è com'è oggi**, dopo il restauro finito nel 2013
(rifatti una parte del piano di sopra e il parapetto verso il mare). È proprietà privata, usata per ricevimenti: tavoli, ombrelloni e nome dell'attività restano fuori.

## Posizione
- Vera: `40.037344, 18.457415`, dalle ortofoto 2019 e 2023 della Regione Puglia. Quella del 2016 è spostata di circa 6 m tutta intera, casette comprese.
- `heading` 45: d positivo guarda libeccio, il prato. La porta sopraelevata è a 323 gradi, verso monte.
- `offset` (-31, 44): la mappa accorciata metterebbe la torre in mezzo a un pendio ripidissimo, a 50 m di quota. Così sta su un ripiano a 76 m (nel vero circa 70).
  Per rifare il controllo con la foto aerea va tolto un momento.
- `spianata` con `giro`: in `rilievo.bytes` sono stati scritti **solo** i suoi nodi e quelli accanto alla strada (vedi `minervino_torre`).
- Strada: `st_torre_santacesarea` (circa 600 m), dalla strada di Santa Cesarea. Tracciato di gioco, non rilevato.
- Pineta: `PINETE` in `genera_suolo.py`, 170 m.

## Fonti (foto tenute fuori dal repo, solo riferimento)
Rilievi e piante non trovati (cercati il 31/12/2026). Notizie e foto: [Torri Costiere del Salento](https://torricostieredelsalento.com/torre-santa-cesarea/),
[pagina dei proprietari](https://www.caladeibalcani.it/la-torre.html).

## Misure
Sette foto risolte insieme (`camere.json`: `b`, `t10`, `t14`, `t15`, `t17`, `t04`, `f`), scarto 1-2 pixel su 1280, con la scala presa dalle ortofoto: raggio 3,88 m a terra, 3,0 a 6 m,
2,95 in cima. Non i 9 m di diametro delle schede: a terra sono 7,8. Orlo da 8,9 m (porta) a 11,4 (mare), letto su sei foto con 10 cm di scarto.
Una torre tonda da sola non dice dov'è il nord: le foto lasciano libera la rotazione. L'hanno data la stanza tonda e la casetta, che si vedono anche
dall'alto (`GIRO` = 13 gradi, le stesse da tre foto).

## Stimato
- Il lato di levante, coperto dai pini: muro del terrapieno, ringhiera e pietre continuano quelli accanto.
- Dentro la cima: larghezza e numero dei gradini, forma della porticina del nocciolo. La stanza dentro non c'è, si vede solo il buio.
- Porta e finestre della casetta sul prato, coperte dai tendoni; altezza del muro del terrapieno (segue il terreno del gioco: 1-3 m).
- Alberi, cespugli, scogli.
