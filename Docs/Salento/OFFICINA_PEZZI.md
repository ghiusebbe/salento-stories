# Officina: tanti pezzi per tante auto (progetto)

Progetto discusso il 31/12/2026. **Fatto** (da provare in Unity): il garage a tre posti con le serrande (`GarageSerrande.cs`) e la
memoria delle auto (`GarageMemoria.cs`), i pezzi della coda, quelli d'epoca, da fuoristrada, da famiglia, eleganti e per quasi tutte in vendita da Don Mimmo. **Da fare**: Gino che porta l'auto e il
resto del catalogo.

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

Il sarto è `Modelli/tuning.py` (i comandi sono in cima al file). `scegli` misura tutte le auto in pochi secondi e scrive
`Modelli/tuning_scelte.json`: per ognuna i pezzi adatti (il primo è il consigliato) e il motivo. **Le liste non si fanno a mano**: se una
scelta stona si cambia la regola.

- **Forma**, dalle misure: `portellone`, `baule`, `filante`, `famigliare`, `monovolume`, `aperta`; pickup e fuoristrada in `FORMA_A_MANO`.
- **Grinta**, un punteggio: classe, forma, epoca (dalla targa), velocità, altezza e lunghezza. Alta = pezzo esagerato, media = discreto, sotto zero = niente.
- **Pezzi della coda**: `ala_enorme` (mai sul tetto: provata e bocciata dall'utente, sembra un tavolino) e `labbro_baule` su baule e coda filante;
  `spoiler_rally` e `visiera` col portellone. Se l'auto ha già uno spoiler suo non si propone quello discreto. Mezzi di servizio: niente.

Un pezzo nuovo vuole la sua funzione in `CATALOGO`, la sua regola in `Auto.scelta` o `Auto.accessori`, la `zona` (due pezzi della stessa zona si
montano uno al posto dell'altro) e la sua riga in `OfficinaModShop.cs` (prezzo, e l'elenco dei moduli da ricordare).

### Fuoristrada e pickup (in gioco)

| Pezzo | Auto | Regola |
|---|---|---|
| Paracolpi a tubi | 400, 407, 422, 423, 543 | davanti alla mascherina, mai davanti a un faro; se la targa è di lato i piedi stanno sopra |
| Snorkel | 400, 407, 423, 543 | a destra, dal parafango lungo il montante (la 422 non ha il parabrezza separato) |
| Portapacchi a cesto | 400, 407, 423 | tetto lungo almeno 0,8 m; su un tetto bombato si stringe |
| Roll-bar | 422, 543 | sulle sponde, subito dietro la cabina |
| *Cinque fari sul tetto* | tutte e cinque | davanti al cesto: stanno insieme |

La 410 ha già di serie il suo allestimento da rally: niente.

### Familiari e monovolume (in gioco)

| Pezzo | Auto | Regola |
|---|---|---|
| Barre sul tetto (`mancorrenti`) | 412, 424, 425, 429, 479 | dove il tetto comincia a curvare; la 404 le ha di serie. Al posto del portapacchi |
| Portapacchi cromato | tutte e sei | lo stesso delle auto d'epoca |
| Paraspruzzi | 404, 424, 425, 479 | dietro le ruote, se lì sotto c'è lamiera |
| Doppio scarico | 412, 424, 429, 479 | sulla bocca di serie |
| Tendalino | 425 | cassonetto arrotolato sul fianco destro |
| *Trombe sul tetto* | tutte e sei | due altoparlanti da arrotino; stanno insieme al portapacchi |

Niente valigie, surf o bici: appoggiare una cosa sull'auto non è una modifica (deciso dall'utente).

### Eleganti (in gioco)

| Pezzo | Auto | Regola |
|---|---|---|
| Filetti cromati sui passaruota | 405, 421, 426, 445, 580 | seguono il bordo vero della lamiera |
| Minigonne sottili col filo cromato | tutte e cinque | in tinta, sotto le porte: quello che sta sopra una porta resterebbe per aria quando si apre |
| Doppio scarico | 405, 421, 445 | la 426 non ha la bocca di serie, la 580 ne ha già quattro |
| Mascotte ad ala sul cofano | 405, 421, 426, 445 | dove il cofano è quasi in piano; non sulle supercar |
| *Antenna tv a boomerang* | 405, 421, 445, 580 | baule di almeno 30 cm (sulla 426 toccherebbe il tergilunotto) |

Niente tendine al lunotto: i vetri del gioco non sono trasparenti, non si vedrebbero.

### Per quasi tutte (in gioco)

| Pezzo | Auto | Regola |
|---|---|---|
| Paraspruzzi | 402, 404, 408, 419, 424, 425, 427, 436, 467, 479, 492, 507, 540, 549, 566, 585 | non sulle supercar, né dove dietro la ruota non c'è lamiera; sulla 401 bucherebbero i parafanghi larghi |
| Doppio scarico | 401, 402, 403, 405, 408, 412, 419, 421, 424, 429, 445, 467, 474, 479, 492, 529, 546, 547, 549, 550, 585 | sulla bocca di serie; non su sportive e supercar |
| Lamelle | 402, 451, 546, 550, 551, 566 | lunotto lungo e poco curvo; sulla 466 toccherebbero lo spoiler |
| Fendinebbia | 406, 425, 550 | solo dove il paraurti è liscio e libero: altrove cadono sulle prese d'aria |
| *Tubi alti* | 402, 403, 408, 419, 492, 516, 529, 540, 546, 550, 551 | al posto del doppio scarico; delle auto d'epoca solo 402 e 546, sulle altre stonano |

Restano senza pezzi la 410 (allestita di serie) e i quattro mezzi di servizio.

### Come arrivano nel gioco

1. `scegli`, poi `esporta`: un file per auto in `Resources/Salento/VeicoliPezzi/<id>.bytes` (formato in `Tools/pezzi_officina.py`) e il vetro dei fari.
   Si rifanno quando cambia una ricetta o il modello di un'auto: del secondo caso avvisa il validatore.
2. `Core/PezziOfficina.cs` li costruisce **solo** sull'auto che entra in officina o esce dal garage: il traffico resta di serie.
3. Prendono la vernice dell'auto; i fari stanno attaccati al paraurti e si storcono con lui; oltre i 40 m non si vedono.
4. Il menu di Don Mimmo mostra solo i pezzi che quell'auto ha.

## Catalogo di partenza (proposta, da approvare)

| Pezzo | Varianti | Come si fa |
|---|---|---|
| Scarico | doppio, grosso, *alto da matti* | uguale per tutte, ridimensionato |
| Cerchi | dalla raccolta che usiamo già | uguali per tutte; serve codice nel gioco |
| Minigonne | sottili, sportive | seguono il fondo della carrozzeria |
| Labbro davanti | discreto, *lungo* | segue il paraurti |
| Alettone | labbro, sportivo, da rally, *ala enorme* (in gioco) | si appoggia a tetto o baule |
| Cofano | presa d'aria, sfoghi | copia la lamiera del cofano |
| Parafanghi | *allargati e imbullonati* | copiano la lamiera attorno alle ruote |
| Assetto | ribassato, *raso terra* | serve codice nel gioco |

In *corsivo* quelli esagerati.

### Altri pezzi, un tema per tipo di auto

Con questi hanno qualcosa anche le 20 auto a cui il sarto oggi non dà niente (i 4 mezzi di servizio restano di serie).

| Tema | Auto | Pezzi |
|---|---|---|
| D'epoca | 401, 474, 547, 467, 549, 585, 507 (e 402, 411, 541, 546, 566) | portapacchi cromato sul baule, fari tondi supplementari, aletta sopra il parabrezza, *batteria di quattro fari da rally* |
| Fuoristrada e pickup | 400, 423, 422, 543, 407, 410 | paracolpi a tubi, snorkel, portapacchi a cesto, roll-bar sul cassone, *barra di fari sul tetto* |
| Familiari e monovolume | 404, 479, 424, 412, 429, 425 | barre e baule da tetto, tavola da surf o bici, deflettori ai finestrini, *altoparlanti sul tetto* |
| Eleganti | 421, 426, 445, 580, 405 | cromature, tendine al lunotto, doppio scarico cromato, *ribassata larga alla giapponese* |
| Per quasi tutte | tutte | scarico, paraspruzzi, fendinebbia, lamelle sul lunotto, *tubi alti da matti* |

**Il tema d'epoca è in gioco**, scelto da `Auto.accessori`; il tema viene dalla targa nera. Ogni pezzo ha una funzione
`posto_*` che cerca dove montarlo: se non trova il posto, il pezzo non si propone.

| Pezzo | Dove va | Quando no |
|---|---|---|
| `fari_tondi` | due fari cromati sul paraurti | muso liscio (paraurti che sporge meno di 5 cm), targa coperta, Primula (ne ha già quattro) |
| `quattro_fari` *(esagerato)* | barra davanti alla mascherina | come sopra, fari di serie troppo vicini, auto scoperte |
| `aletta` | sopra il parabrezza, col filetto cromato | auto scoperte, tetto senza un bordo pulito |
| `lamelle` | sul lunotto | lunotto piccolo, dritto o curvo come su Flavio e Duettino (sembrano graffi), Stratosfera (di serie) |
| `specchietti` | cromati, sui parafanghi | auto che ha già i suoi, anche uno solo (sarebbero doppi): oggi va solo sulla Cinquino |
| `parafanghi` *(esagerato)* | allargati e imbullonati, sulle quattro ruote | passaruota coperto |
| `doppio_scarico` | due tubi sottili tagliati in obliquo, infilati sulla bocca dello scarico di serie (mai un blocco nuovo al centro: bocciato) | sportive e supercar (di serie) |
| `portapacchi` | sul baule lungo e in piano, se no sul tetto | scoperte senza baule adatto, supercar |

La valigia è stata tolta: **un oggetto appoggiato non è una modifica** (deciso dall'utente). Si montano uno al posto dell'altro: fari tondi e
quattro fari; portapacchi sul baule e pezzo della coda. Il vetro dei fari ha una sua texture (`immagine_lente`): in tinta unita sembravano dischi di plastica.
Gli altri temi sono proposte da approvare.

## Verniciature

Si fanno in officina e, come i pezzi, **si adattano da sole al modello**: una grafica si disegna una volta e il sarto
la stende su ogni auto con le misure della scheda (fiancata, cofano, tetto, ruote, porte).

| Verniciatura | Esempi |
|---|---|
| Tinta unita | c'è già: 8 colori |
| Due colori | in gioco: tetto o cofano diversi, fascia bassa, due toni |
| Strisce | in gioco: da corsa sul cofano e sul tetto, filetti sul fianco |
| Grafiche | in gioco: fiamme, onde, adesivi inventati (niente marchi veri) |

Le grafiche si interrompono bene su vetri, fari e ruote e seguono le porte quando si aprono.

### Due colori e strisce (in gioco)

`Modelli/verniciature.py`. Per ogni auto legge linea dei finestrini, spalla, base del parabrezza, inizio del baule, ruote e porte, e fa una
sagoma di lato o dall'alto che si proietta sulla sola lamiera verniciata. Le regole sono in `scelti`: 45 auto, esclusi i mezzi di servizio.

| Disegno | Quante auto | Quali |
|---|---|---|
| Tetto a contrasto | 36 | quasi tutte; non su supercar ed eleganti, né sulla 541 (motore dietro) |
| Fascia bassa | 27 | d'epoca, fuoristrada, famiglia, eleganti; non sulla 405, dove sotto è tutta plastica nera |
| Strisce da corsa | 26 | moderne, supercar e le d'epoca sportive |
| Cofano nero da rally | 19 | moderne e fuoristrada; non sulla 403, che quasi non ha cofano |
| Due toni | 17 | d'epoca ed eleganti, con la riga chiara sul confine |
| Striscia laterale sul cofano | 17 | moderne e supercar |
| Banda bassa sulla fiancata | 17 | moderne e supercar |
| Filetto sottile | 10 | famiglia ed eleganti; non sul furgone 425 |

Come arrivano nel gioco:

1. `verniciature.py -- esporta [id...]` scrive `Resources/Salento/VeicoliVernici/<id>.bytes` (formato in `Tools/vernici_officina.py`): va rilanciato quando
   cambia il modello di un'auto; il validatore avvisa.
2. `Core/Verniciatura.cs` stende il disegno **solo** sull'auto dipinta: un materiale solo per tutte (`Carrozzeria.shader`), con colori e fogli nel blocco di
   ogni pezzo. Il disegno si calcola sull'auto chiusa e dritta, quindi segue sportelli e paraurti; prende anche i pezzi montati.
   Oltre i 40 metri lo disegna `VeicoloLontanoDisegno.shader`, con la stessa funzione (`Verniciatura.cginc`).
3. Prezzi e nomi sono in `OfficinaModShop.cs`. Un disegno per volta; il secondo colore si sceglie fra le otto tinte, cambiarlo dopo costa una mano di vernice.
4. Garage e "Riprova" ricordano disegno e secondo colore.

### Grafiche, primo gruppo (in gioco)

Stesso file, tabella `GRAFICHE`; le regole sono in `grafiche`. Hanno due strati: il secondo colore scelto da chi gioca e un terzo fisso (oro, bianco calce).

| Grafica | Quante auto | Quali |
|---|---|---|
| Fiamme | 29 | moderne, supercar, d'epoca |
| Numero di gara | 29 | come le fiamme; sul cofano solo dove la lamiera è libera (`lamiera_libera`), se no solo sulle porte |
| Onde | 26 | moderne, fuoristrada, famiglia; il mare è calmo sui paraurti |
| Luminarie | 23 | d'epoca, famiglia, eleganti (alle eleganti solo questa); fra una ruota e l'altra |
| Saetta | 22 | moderne, supercar, fuoristrada |
| Taranta sul cofano | 19 | moderne, supercar, fuoristrada con un cofano lungo e senza prese d'aria |
| Scacchi | 17 | moderne e supercar |

Una grafica nuova si vende così: `IN_VENDITA` in `verniciature.py`, `esporta`, e la riga col prezzo sotto "Grafiche" in `OfficinaModShop.cs`. Le tinte che si confondono col terzo colore il menu le esclude da solo (`Verniciatura.Confuso`).

### Grafiche, secondo gruppo (disegni pronti, in attesa dell'ok: non ancora in vendita)

| Grafica | Quante auto | Prezzo proposto | Quali |
|---|---|---|---|
| Stella | 5 | 80 | fuoristrada |
| Graffi | 17 | 90 | moderne e supercar |
| Righe anni '70 | 33 | 100 | d'epoca, famiglia, moderne; più alte dove c'è una modanatura nera (`SOPRA_MODANATURA`) |
| Ragnatela | 13 | 110 | moderne e supercar, sul cofano |
| Sole | 22 | 120 | d'epoca, famiglia, moderne, sul cofano |
| Geco | 20 | 120 | moderne, famiglia, fuoristrada; non dove una modanatura nera lo taglierebbe |
| Polpo | 17 | 130 | moderne e fuoristrada, sul cofano |
| Ramo d'ulivo | 23 | 140 | d'epoca, famiglia, eleganti |
| Tribale | 17 | 140 | moderne e supercar |
| Rosone barocco | 12 | 150 | d'epoca ed eleganti, sul cofano |
| Fichi d'India | 23 | 160 | d'epoca, famiglia, fuoristrada |
| Mimetico | 5 | 200 | fuoristrada, su tutta l'auto; su muso e coda il foglio di lato gira lo spigolo (`GIRA`), se no il disegno dall'alto farebbe le strisce |

Le figure sul cofano (`SUL_COFANO`) vanno solo dove il cofano è lungo e senza prese d'aria. Provati e scartati: gli schizzi di vernice (sembravano un errore).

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

- Minigonne e presa d'aria (`Mod_Opt_*` dentro il modello) li hanno solo i mezzi di `Modelli/veicoli.py`.
- `Modelli/veicoli_esterni.py` non ha una regola per i `Mod_Opt_*`: un oggetto con "spoiler" nel nome diventa
  lo spoiler di serie (`Mod_Spoiler`).
- Pezzi e colori valgono solo per l'auto su cui si montano, e si ritrovano se la si lascia in garage. Motore, assetto e rinforzo valgono ancora per tutte.

## Da decidere

- In quale punto di Galatina va il garage, e quante auto ci stanno?
- Se l'auto modificata esplode, si perde per sempre o Don Mimmo la rimette a posto pagando?
- Motore, assetto e rinforzo restano validi per tutte le auto o diventano anche loro per auto?
- Il catalogo qui sopra va bene, o c'è da aggiungere o togliere qualcosa?

## Idee guardate

- [carKit](https://github.com/octopodas/carKit) (MIT): profilo che scorre lungo una linea sulla carrozzeria,
  lamiera copiata con spessore, contorni proiettati di fianco o di fronte. Nessun codice copiato.
- [Wheel_generator](https://github.com/A-D-H-I/Wheel_generator) (MIT): ruote troppo semplici, non serve.
