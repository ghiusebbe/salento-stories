# Chiesa di Mater Domini (Squinzano): fonti

Modello tutto di geometria (`Modelli/squinzano_mater_domini.py`), senza foto incollate: 39.036 triangoli da vicino, 15.784 da lontano,
408 per le collisioni (scatole semplici; il sagrato si percorre a piedi). Nella chiesa non si entra: nessuna foto dell'interno trovata.

- **Pianta**: ortofoto 2016, 2019 e 2023 della Regione Puglia (SIT Puglia), Carta Tecnica e OpenStreetMap (© contributori OSM, ODbL).
- **Alzati**, foto usate solo come riferimento, mai come texture né copiate qui (autori e licenze non indicati nelle pagine):
  - `angolo`: Comune di Squinzano, https://comune.squinzano.le.it/vivere-il-comune/luoghi/chiesa-parrocchiale-mater-domini/
  - `fronte`: Portalecce, https://www.portalecce.it/index.php/piazza-duomo-diocesi-di-lecce/dagli-uffici-della-curia-diocesi-di-lecce/visita-pastorale/16791-visita-pastorale-a-squinzano-san-nicola-e-mater-domini-l-intervista-a-don-alessandro-scevola
- **Storia e descrizione**: la pagina del Comune qui sopra; https://www.valledellacupa.it/index.php/architettura-rurale-maggiore-2/2895-chiesa-mater-domini
  (solo il testo: portale, finestra a lobi, quattro campane, abside con mezza cupola e quattro finestre); https://www.confesercentilecce.com/squinzano/
  Cappella dei primi del Cinquecento, ingrandita nel 1727, rifatta nel 1778, parrocchia dal 1921, ampliata negli anni Trenta (riconsacrata nel 1937).
- **Rilievi e planimetrie**: cercati, non trovati.

## Come sono state prese le misure

Due foto risolte insieme (`misure.json`): 1,1 pixel di scarto medio sulla foto del Comune. Le cornici sono tenute in piano, destra e sinistra sono
libere: la facciata non è simmetrica rispetto alla porta (chiesa da 4,94 m a sinistra a 4,64 m a destra; il coronamento è spostato di 14 cm). Il portale invece è simmetrico, attorno a un asse 2 cm a sinistra della mezzeria della porta.
Scala dalla larghezza totale, 13,95 m, letta dalla sagoma di OSM controllata sulle ortofoto. Quote con un margine di 15-25 cm.
z = 0 è il ripiano del sagrato, circa 28 cm sopra la via. Cornicione a 8,9 m, punta della croce a 15 m.
Crociera, abside, corpo basso e giro del sagrato vengono dalle tre ortofoto: confrontandole si toglie l'inclinazione dei tetti.
Il campanile sta sul braccio destro, 21 m dietro la facciata: foto da terra e ortofoto lo mettono nello stesso punto.

## Stimati o plausibili

- Abside, retro, braccio sinistro e fianco nord: visti solo dall'alto. Forma e ingombro veri; materiali, cornici e finestre plausibili.
- Corpo bianco accanto all'abside: altezza del muro letta di scorcio; la porta è supposta dai due scalini che si vedono.
- Vetrata a tessere irregolari coi colori giusti, non il disegno vero. L'iscrizione del 1778 si vede come segni, senza testo.
- Lesene del portale: ordine e disposizione dei pezzi letti sulla foto (ventaglio, pennacchi frangiati, formella, foglie a V, nodo a quattro lobi,
  scudetto, fogliame), forma di ognuno semplificata. Nella realtà una lesena è lo specchio dell'altra, e così nel modello. Intagli dei battenti: appena leggibili. Tolta la stella di Natale appesa il giorno della foto.
