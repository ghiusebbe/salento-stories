# Stadio Giovanni Paolo II (Nardò): fonti

Com'è dopo i lavori del 2021-2024 (seggiolini bianchi e granata, panchine nuove, campo 100 x 64).
Ricetta: `Modelli/nardo_stadio.py`, coi pezzi comuni di `Modelli/stadio_pezzi.py`; fogli disegnati: `Tools/modelli/nardo_stadio_fogli.py`.

## Posizione
- `misure.json`: metri dal punto del luogo, u lungo il campo verso la curva, v verso la gradinata scoperta. Nella ricetta x = u e y = v: il giro di 31,1 gradi lo fa `heading`.
  La `clearArea` e l'`ingombro` in `world.json` invece non girano: sono già in est e nord. Gli `arredi` girano col modello.
- Il terreno lì è quasi piatto (34,5-35,3 m): il ripiano lo fa il gioco da solo (`Rilievo.Spiana`), niente `spianata`.

## Da dove vengono le misure
Solo riferimento: nessuna immagine è nel progetto o sul modello.

| Cosa | Fonte |
|---|---|
| Pianta, muri, edifici d'angolo, quote | Carta Tecnica Regionale, foglio 526014, Regione Puglia - SIT Puglia (CC BY 4.0) |
| Posizione vera di tetto, gradinate, torri e portale (due foto inclinate in versi opposti) | Ortofoto 2010-2023, Regione Puglia - SIT Puglia |
| Posizione, strade | © OpenStreetMap contributors (ODbL) |
| Sezione della tribuna: undici file, telai, boccaporti (fotocamera risolta, errore medio 2,7 pixel) | foto di leccezionale.it (2023) |
| Testata, struttura sotto, tralicci sul tetto, torri | foto di calciofoggia.it |
| Veduta dall'alto (fotocamera risolta, errore medio 4 pixel): portale, curva, muri | foto di acnardo.com |
| Seggiolini di oggi, settori | nardogranata.wordpress.com (Massimo Coribello, 2025), salentoflash.it, brindisimagazine.it |
| Campo 100 x 64, 1.897 posti in tribuna e 516 nei distinti | Wikipedia |

Le foto hanno licenze chiuse o non dichiarate: solo guardate.

## Misurato
Campo, recinto, muro di cinta, tribuna (file, telai, tetto), gradinata, torri, posizione e larghezza del portale, pianta degli edifici.

## Stimato, da correggere se arrivano foto
- Il portale di pietra da vicino: si vede solo da lontano, quindi bugne, cornici e scritta sono ricavate dalla sagoma. Anche i due ingressi piccoli ai lati.
- Scale dietro i boccaporti, porte e finestre degli edifici bassi, cancelli sulle strade, altezza precisa della curva.

## Inventato
"Granata Nardò", lo scudetto GN, i cartelloni, la scritta FORZA NARDÒ coi seggiolini, l'insegna sulla tribuna: squadra, stemma e sponsor veri non ci sono.
