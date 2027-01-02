# Stadio Via del Mare (Lecce): fonti

Lo stadio com'era fino al 2025, prima dei lavori per la copertura di tutti i settori: due anelli, tetto solo sulla tribuna centrale, pista azzurra, quattro torri faro.
Ricetta: `Modelli/lecce_stadio.py`; fogli disegnati (seggiolini, cartelloni, schermo, insegne): `Tools/modelli/lecce_stadio_fogli.py`.

## Posizione
- `misure.json`: pianta in (u, v) metri dal centro del campo, v lungo il campo verso la curva nord, girata di `giro_gradi` rispetto al nord. `anello` = bordo fra pista e spalti,
  `cinta` = muro di cinta, in senso antiorario. Nella ricetta ogni punto è (s, o): metri lungo l'anello e metri in fuori.
- Il punto del luogo è il centro vero del campo; l'`offset` lo porta accanto alla strada di San Cataldo, alla distanza vera (173 m), perché fuori dal paese la mappa è accorciata.
  Per questo `controlla_aerea.py` lo mostra spostato: senza `offset` il contorno combacia con l'ortofoto.
- Campo e pista stanno 2,5 m sotto il piazzale: `scavo` (l'anello a 4,6 m in fuori, 6 sotto la tribuna est, con la lingua della rampa) va cambiato insieme alla ricetta.
- La strada davanti (`STRADA` nella ricetta) è copiata da `strade.json`: se si sposta, il parcheggio va rifatto.

## Da dove vengono le misure
Solo riferimento: nessuna immagine è nel progetto o sul modello.

| Cosa | Fonte |
|---|---|
| Pianta, muro di cinta, ingressi, quote (campo 32,5 m, piazzale 35, tettoia 55,3) | Carta Tecnica Regionale, fogli 512032 e 512033, Regione Puglia - SIT Puglia (CC BY 4.0) |
| Colori dei settori, scale, boccaporti, torri, altezza degli anelli (dalla pendenza degli oggetti fra un anno e l'altro) | Ortofoto 2016, 2019 e 2023, Regione Puglia - SIT Puglia |
| Posizione | © OpenStreetMap contributors (ODbL) |
| Gradinate, telai di cemento, tettoia, panchine, schermo | foto di stadiumguide.com, footballgroundguide.com, calcioefinanza.it, destinationcalcio.com: licenza non dichiarata, solo guardate |
| Campo 105 x 68, storia | Wikipedia |

## Misurato
Anello e muro di cinta (scarto massimo 1 e 2 m), campo, file e inclinazione delle gradinate, tettoia, torri, settori, boccaporti, varco carrabile.

## Stimato, da correggere se arrivano foto
- **Tutto l'esterno**: non ho trovato nessuna foto da fuori. Palazzina degli uffici, ingressi coi tornelli, casotti, cancello grande e colori dei parapetti sono ricavati dalla pianta.
- Scale che salgono ai boccaporti, palchi a vetri della tribuna centrale.
- Insegna sulla tettoia: di fantasia.

## Adattato al gioco
- Niente nomi e stemmi veri: sui seggiolini c'è scritto LUPI LECCE, sullo schermo Lupi Lecce - Granata Nardò, e gli sponsor sono quelli della radio.
- Cancello grande e qualche tornello sono aperti: si entra a piedi e in macchina, si scende in campo dalla rampa, si sale su tutti gli spalti.
