# Lecce, Fontana di Piazza Mazzini: fonti

Modello `lecce_fontana_mazzini` (`Modelli/lecce_fontana_mazzini.py`). Tutto modellato, texture dipinte dallo script, nessuna foto nel modello.

## Che cos'è
Una fontana monumentale di marmo in mezzo a Piazza Giuseppe Mazzini, inaugurata nel 1975 e detta "Fontana della Vita". Vasca incassata a quadrato con un lobo tondo per lato; in ogni lobo una coppa a fungo
con una boccia in cima; al centro due coppe una sull'altra fra quattro alette a volute, ognuna con un riccio di marmo rosa da cui passano due fili d'acqua. Attorno un prato con lo stesso disegno.

Fonti, lette il 31/12/2026: https://www.visitlecce.eu/luoghi/351858-piazza-mazzini e https://www.livetheworld.com/activities/italy/piazza-mazzini-lecce

## Posto
Centro 40,3532445 N, 18,1790985 E, dalle foto aeree della Regione Puglia (SIT) del 2016, 2019 e 2023: circa 80 cm dal punto di OpenStreetMap. Il quadrato è girato di 5,2 gradi in senso antiorario (`heading` 354,8).

## Foto
Solo guardate e misurate: non sono nel progetto. Da Wikimedia Commons:
- `sera_spigolo`: `Fontana_Piazza_Mazzini.jpg`, Saggittarius A, CC BY-SA 4.0
- `giorno`: `Lecce_Piazza_Mazzini.jpg`, Paride81, CC BY-SA 3.0
- `sera_lobo`: `Puglia_Lecce7_tango7174.jpg`, Tango7174, CC BY-SA 4.0

## Misure
**Nessun rilievo in scala trovato**: le misure vengono dalle tre foto, risolte insieme alla pianta letta sulla foto aerea; errore medio circa 2 pixel (`misure.json`: le camere, i punti e le quote). La foto da telefono ha
la lente un po' curva ai bordi, che le camere di `misure.json` non descrivono: lì, sul bordo dei lobi, restano una decina di pixel di scarto su 960.
Vasca 29,2 m da un lobo all'altro; muretto alto 52 cm dal prato e largo 85; coppe esterne 3,2 m, a 2,5 m da terra; coppe di mezzo 7,2 e 3,7 m, orli a 2,5 e 4,5 m; alette alte 5,66 m; getto centrale fino a 10 m.

## Stimato
- **Il fondo della vasca** (32 cm sotto il pelo dell'acqua) e il livello preciso dell'acqua, 42 cm sotto la piazza.
- **Il lato nord-est**: nessuna foto lo mostra da vicino. I quattro lati sono fatti uguali, come dice la foto aerea; i ricci rosa veri sono scolpiti a mano e un po' diversi fra loro.
- La testa e la coda dei ricci: nelle foto sono alte una quarantina di pixel. Si legge un corpo liscio ad anello con una foglia dentro.
- Quanta acqua scende dagli orli e quanti fili ha ogni ciuffo; i fari sono messi dove si vede il chiarore azzurro nella foto di sera.
- Le palme giovani attorno (posizioni dalla foto aerea del 2023) sono alte circa 3 m a giudicare dall'ombra.
- Non fatte: le aiuole di viole della foto di giorno, che nel 2023 non ci sono più.

## Acqua
Il campo `fontana` di `world.json` lo scrive la ricetta: `blender -b --python Modelli/lecce_fontana_mazzini.py -- luogo` stampa i campi del luogo (acqua, scavo, contorni, palme) da copiare.
