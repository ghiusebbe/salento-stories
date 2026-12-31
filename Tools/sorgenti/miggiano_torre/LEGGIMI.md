# Torre Miggiano (`miggiano_torre`)

Grossa torre tonda dei primi del Cinquecento sugli scogli di Porto Miggiano, sotto Santa Cesarea Terme. **Il modello è com'è oggi**: nel Novecento era un rudere sventrato
verso terra; il restauro dei primi anni Novanta ha rifatto mezza torre verso il mare e ha lasciato aperta la breccia.

## Posizione
- Vera: `40.030444, 18.450065` (centro della base nell'ortofoto 2016 della Regione Puglia, quasi a piombo). Stesso posto nel gioco, senza `offset`.
- `heading` 45: d positivo guarda libeccio. Gli azimut nello script sono quelli veri.
- Costa: è una punta a misura reale (`Tools/sorgenti/punte.json`, con `parete`): la cala che arriva a 17 m dal piede, la costa delle cave a levante, i banchi bassi a libeccio.
  Il canale del porticciolo, largo 12 m, non c'è: la griglia del terreno è di 25 m.
- Quota 13 m: la parete della cala, misurata sulla foto del canale agganciata, è di 12-13 m. `spianata` netta di 55 m (nel vero lì c'è il parcheggio, in piano).
- In `rilievo.bytes` sono stati scritti **solo** i nodi attorno alla torre e lungo la strada (vedi `minervino_torre`).
- Strada: `st_torre_miggiano`, dalla strada della Zinzulusa. Tracciato di gioco, non rilevato: la mappa accorciata mette 100 m di dislivello in 400 m.

## Fonti (foto tenute fuori dal repo, solo riferimento)
Rilievi e piante non trovati (cercati il 31/12/2026). Notizie: [Torri Costiere del Salento](https://torricostieredelsalento.com/torre-miggiano/). Foto: la stessa pagina,
[Wikimedia Commons](https://commons.wikimedia.org/wiki/Category:Torre_Miggiano), [Austria-Forum](https://austria-forum.org/af/Geography/Europe/Italy/Pictures/Otranto/Santa_Cesarea_Terme_-_Torre_di_Miggiano)
e le riprese da drone, interno compreso, di [Sentieri nel Parco](https://www.sentierinelparco.it/sentieri/m08sentiero-torre-miggiano/).

## Misure
Dieci foto da ogni lato risolte insieme (`camere.json`), scarto 1,5-5 pixel su 1280, con la scala presa dal raggio a terra nell'ortofoto (5,75 m): 4,8 m al cordone (quota 6,1), 4,9 in cima;
toro del parapetto a 10,3-10,4 m. Bocche a 93, 180 e 266 gradi, quota 5,2-6; nicchie a 144 e 203; cinque feritoie. Lo stesso punto letto da foto diverse cade entro 1-2 gradi e 10-20 cm.
Rotazione: presa dalla breccia vista nell'ortofoto; controprova la testa della cala e i due sentieri, che cadono al loro posto entro un metro e mezzo.

## Stimato
- Dentro (una sola foto, più quello che si vede dall'alto): pianta della sala, pavimento a 4 m, scala a levante, spessore dei muri, terrazza a 9,2 m.
- Catene di conci a 212, 180 e 114 gradi, poco leggibili; quali conci sono rifatti.
- Scogli, cespugli, lastra di cemento e muretto a tramontana: posto giusto entro un metro, forma a occhio.
