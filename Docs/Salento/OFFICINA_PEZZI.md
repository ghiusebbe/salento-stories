# Officina: tanti pezzi per tante auto (progetto)

Progetto discusso il 31/12/2026. **Fatto** (da provare in Unity): il garage a tre posti con le serrande (`GarageSerrande.cs`) e la
memoria delle auto (`GarageMemoria.cs`). **Da fare**: Gino che porta l'auto e tutto il catalogo dei pezzi.

## Cosa si vuole

- Tanti pezzi per tante auto, **senza modellarli auto per auto**.
- Pezzi discreti fatti bene, più qualcuno esagerato (ispirazione: tuning giapponese e coreano).
- Le modifiche valgono **solo per l'auto su cui le monti**: non per le altre, nemmeno dello stesso modello.
- Vale anche per le **verniciature** (carrozzeria e cerchi): ogni auto tiene il suo colore.
- **Non** tutte le auto possono avere tutto.
- Per ora si monta tutto da Don Mimmo. Un'officina speciale è un'idea per il futuro.

## Il garage

- Il giocatore ha **un garage suo**, dove restano le auto modificate, ognuna con i suoi pezzi.
- Sta **dentro Galatina**: una stanza vera con **la serranda che si apre** e l'auto visibile dentro.
- **Gino porta l'auto**: la si chiede (proposta: dal telefono) e arriva Gino al volante.
- Da chiarire quando si gioca con Gino (missioni secondarie) chi porta l'auto.

## Quali mezzi

Nel gioco ci sono 75 mezzi. Si parte dalle 48 auto: 11 utilitarie, 23 berline, 10 sportive, 4 supercar.
Furgoni, camion, bus, moto, Ape, trattore e limousine per ora restano fuori.

## Il "sarto automatico"

| Parte | Che cos'è |
|---|---|
| Scheda dell'auto | Un programma Blender misura ruote, porte, paraurti, cofano, tetto e portellone, e dice quali pezzi l'auto accetta. Si controlla su un'immagine |
| Catalogo | Ogni pezzo è una ricetta scritta una volta, con due o tre varianti |
| Montaggio | Unisce scheda e ricetta e salva i pezzi **in un file a parte per auto**, prima di giocare. Il modello originale non si tocca |

Le correzioni per le auto strane stanno nella scheda (una riga), non nel modello.

Il sarto è `Modelli/tuning.py` (i comandi sono in cima al file). `prova <pezzo> <id...>` costruisce un pezzo su tante auto e stampa le misure.
Un pezzo si vende solo alle auto a cui sta bene, non a tutte quelle su cui si riesce a montarlo (deciso dall'utente): l'elenco è `ADATTE`
in quel file. Ala enorme, 6 auto (proposta): 413, 451, 541, 551, 546, 516.
Mai sul tetto delle auto col portellone: provata e bocciata dall'utente, sembra un tavolino appoggiato.
Per quelle c'è lo spoiler da rally (`spoiler_rally`): prolunga il tetto sopra il lunotto e lascia scoperto il terzo stop. Per ora provato solo sulla 428.

## Catalogo di partenza (proposta, da approvare)

| Pezzo | Varianti | Come si fa |
|---|---|---|
| Scarico | doppio, grosso, *alto da matti* | uguale per tutte, ridimensionato |
| Cerchi | dalla raccolta che usiamo già | uguali per tutte; serve codice nel gioco |
| Minigonne | sottili, sportive | seguono il fondo della carrozzeria |
| Labbro davanti | discreto, *lungo* | segue il paraurti |
| Alettone | labbro, sportivo, *ala enorme* (forma pronta, non ancora in gioco) | si appoggia a tetto o baule |
| Cofano | presa d'aria, sfoghi | copia la lamiera del cofano |
| Parafanghi | *allargati e imbullonati* | copiano la lamiera attorno alle ruote |
| Assetto | ribassato, *raso terra* | serve codice nel gioco |

In *corsivo* quelli esagerati.

## Verniciature

Si fanno in officina e, come i pezzi, **si adattano da sole al modello**: una grafica si disegna una volta e il sarto
la stende su ogni auto con le misure della scheda (fiancata, cofano, tetto, ruote, porte).

| Verniciatura | Esempi |
|---|---|
| Tinta unita | c'è già: 8 colori |
| Due colori | tetto o cofano diversi, fascia bassa |
| Strisce | da corsa sul cofano e sul tetto, filetti sul fianco |
| Grafiche | fiamme, onde, adesivi inventati (niente marchi veri) |

Le grafiche si interrompono bene su vetri, fari e ruote e seguono le porte quando si aprono.

## Regole di qualità

1. Un pezzo che passa su una porta si divide, e la sua parte si apre con la porta.
2. La ruota che sterza non deve entrare nei parafanghi.
3. Un pezzo su un paraurti si storce e cade insieme al paraurti.
4. Segue la lamiera, prende il colore dell'auto, ha il suo stesso stile (PS2, misure credibili).
5. Le auto del traffico restano di serie.

## Ordine dei lavori

Ogni passo si mostra e si approva prima del successivo. Ogni novità si prova prima su **tre auto molto diverse**
(Chia Riu, una berlina squadrata, una sportiva), poi su tutte con un foglio unico di immagini.

0. Il garage: il gioco ricorda ogni auto modificata con i suoi pezzi, e Gino la porta.
1. Schede delle auto, senza pezzi.
2. Pezzi "uguali per tutte": scarichi, poi cerchi.
3. Pezzi che seguono la carrozzeria: minigonne, labbro, alettoni.
4. Cofani e parafanghi larghi.
5. Assetto.
6. Verniciature: prima due colori e strisce, poi le grafiche.

## Com'è oggi il gioco (da cambiare)

- I pezzi (`Mod_Opt_*`: alettone, minigonne, presa d'aria) li hanno solo i mezzi di `Modelli/veicoli.py`.
  La Chia Riu (428) non li ha.
- `Modelli/veicoli_esterni.py` non ha una regola per i `Mod_Opt_*`: un oggetto con "spoiler" nel nome diventa
  lo spoiler di serie (`Mod_Spoiler`).
- Gli acquisti sono **uno solo per tutta la partita** (`SalentoSave.carModules`, colore, cerchi e prestazioni):
  si riapplicano a ogni mezzo portato in officina o noleggiato. Va fatto un elenco per auto.
- Motore e assetto accendono da soli alettone, minigonne e presa d'aria (`VehicleCustomizer.ApplyTuningVisuals`):
  va tolto, altrimenti compaiono pezzi non comprati.
- Il menu di Don Mimmo mostra le categorie solo se l'auto ha il pezzo: va bene così.

## Da decidere

- In quale punto di Galatina va il garage, e quante auto ci stanno?
- Se l'auto modificata esplode, si perde per sempre o Don Mimmo la rimette a posto pagando?
- Motore, assetto e rinforzo restano validi per tutte le auto o diventano anche loro per auto?
- Il catalogo qui sopra va bene, o c'è da aggiungere o togliere qualcosa?

## Idee guardate

- [carKit](https://github.com/octopodas/carKit) (MIT): profilo che scorre lungo una linea sulla carrozzeria,
  lamiera copiata con spessore, contorni proiettati di fianco o di fronte. Nessun codice copiato.
- [Wheel_generator](https://github.com/A-D-H-I/Wheel_generator) (MIT): ruote troppo semplici, non serve.
