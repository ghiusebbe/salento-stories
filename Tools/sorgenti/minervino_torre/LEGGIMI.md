# Torre Minervino (`minervino_torre`)

Torre tonda del Cinquecento sull'orlo della scogliera, crollata da un lato e rimessa in piedi nel 2009-10. **Il modello è la torre com'è oggi**:
le foto del 2008 (rotta) e quelle con l'intonaco liscio del primo restauro non valgono.

## Posizione
- Vera: `40.066087, 18.479850`, dalle ortofoto 2016, 2019 e 2023 della Regione Puglia (fra loro si spostano di 1-3 m) e da OSM (way 338036962).
- `heading` 175: la porta guarda a nord. Direzione ricavata dalle foto e controllata sul promontorio a sud (costa di OSM), scarto circa 3 gradi.
- `offset` di 55,5 m verso terra: la mappa accorciata metterebbe la torre a metà del pendio. Per rifare il controllo con la foto aerea va tolto un momento.
- `spianata` a 52 m con `giro`: il ripiano (vero: circa 60 m sul mare). In `rilievo.bytes` sono stati scritti **solo i suoi 6 nodi**: rilanciando
  `genera_rilievo.py` per intero cambiavano altri 1.180 nodi lontani da qui (31/12/2026), da guardare a parte.
- Strada: `st_torre_minervino` (1,1 km), si stacca dalla sterrata di Torre Sant'Emiliano e va lungo la costa, fra 26 e 52 m di quota. Dalla litoranea, che passa
  sull'altopiano a 105 m, la discesa sarebbe stata del 23%. Anche qui in `rilievo.bytes` ci sono solo i nodi accanto alla strada.

## Fonti (foto tenute fuori dal repo, solo riferimento)
Rilievi e piante con misure non trovati (cercati il 31/12/2026). Descrizione e storia: [Torri Costiere del Salento](https://torricostieredelsalento.com/torre-minervino/)
(circa 9 m di diametro alla base), [Wikipedia](https://it.wikipedia.org/wiki/Torre_Minervino).
Foto di Wikimedia Commons, CC BY-SA 4.0; la lettera è il nome in `camere.json`:

| | File | Autore | Vista da |
|---|---|---|---|
| `7` | `10. 4. 2023 Am Torre de Minervino. 03.jpg` | Holger Uwe Schmitt | nord-est |
| `1` | `Torre Minervino 01.jpg` | Patrice78500 | nord |
| `13` | `Torre Minervino n. 4.jpg` | Olga Ritucci | nord |
| `23` | `L08 002 Torre Minervino.jpg` | Falk2 | nord-ovest |
| `alto` | `Torre minervino oggi.jpg` (da Torri Costiere, 2048 px) | FPioFersini | ponente |
| `4` | `Torre Minervino 02.jpg` | Patrice78500 | ponente |

`10. 4. 2023 Am Torre de Minervino. 04.jpg` (libeccio) serve solo per le pietre: è ritagliata e raddrizzata, la camera non torna.

## Misure
Sei camere risolte insieme (scarto 1-3 pixel); la scala viene dal diametro in cima nelle ortofoto, 6,6 m. Raggio 4,47 m a terra, 3,25 sotto il cordone (9 m);
orlo da 9,0 m (sopra la porta, a ponente dello strappo) a circa 10,7 m (mezzogiorno); porta larga circa 1,8 m e alta 2.

## Stimato
- Il lato verso il mare: nessuna foto lo mostra da vicino (orlo, cordone, intonaco e piante fra levante e mezzogiorno).
- Quanto entra la porta (circa 1,5 m) e il massetto in cima; pietre e scogli sono messi a caso, con forma e misura delle foto.
