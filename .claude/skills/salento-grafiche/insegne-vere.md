# Insegne che sembrano vere (il metodo, da dicembre 2026)

È il metodo per ogni insegna. Attrezzi in `Tools/insegne_officina.py` (materiali, lettere, luci) e `Tools/insegne_sagome.py` (sagome e montaggi già pronti: con questi una funzione sta in 6-12 righe). `Tools/insegne_rapide.py` li accorcia ancora: `disco`, `uovo`, `asse`, `molle` (forma morbida per punti), `duro` (spigoli arrotondati), `striscia`, `filo`, `viso`, `tazza`, `scritta`; ognuno restituisce la quota della sua faccia e due pezzi accostati non vanno mai alla stessa quota.
Una funzione per insegna in `Tools/insegne_vere.py`, `insegne_vere_giro9.py`, `_giro10`, `_giro11`, `_giro12`, `_giro13`, `_giro14`, `_giro15`, `_giro16`, `_giro17`, `_giro18`, `_giro19`, `_giro20`, `_giro21`, `_giro22`, `_giro23`, `_giro24`, `_giro25`, `_giro26`, `_giro27`, `_giro28`, `_giro29`, `_giro30`, `_giro31`, `_giro32`, `_giro33`, `_giro34`, `_giro35`, `_giro36`, `_giro37`, `_giro38`, `_giro39`, `_giro40`, `_giro41`, `_giro42`, `_giro43`, `_giro44`, `_giro45`, `_giro46`, `_giro47`, `_giro48`, `_giro49`, `_giro50`, `_giro51`, `_giro55`, `_giro56`, `_giro57`, `_giro58`, `_giro59`, `_giro60`, `_giro61`, `_giro62`, `_giro63`, `_giro64`, `_giro65`, `_giro66`, `_giro67`, `_giro68`, `_giro69`, `_giro70`, `_giro71`, `_giro72`, `_giro73`, `_giro74`, `_giro75`, `_giro76`, `_giro77`, `_giro78`, `_giro79`, `_giro80`, `_giro81`, `_giro82`, `_giro83`, `_giro84`, `_giro85`, `_giro86`, `_giro87`, `_giro88`, `_giro89`, `_giro90`, `_giro91`, `_giro92`, `_giro93`, `_giro94`, `_giro95`, `_giro96` (le nuove vanno nell'ultimo, o in un file `insegne_vere_giro<n>.py` se sono tante) e, divise per zona, `insegne_vere_galatina.py`, `_lecce`, `_costa`, `_paesi`: 1788 da guardare e da cui copiare i pezzi.
Nomi, misure, muri e catene restano quelli di `insegne-varieta.md`.

## Che cosa vuole l'utente (dalle sue correzioni, in ordine)

1. «Un aspetto più realistico». Una patina di sporco e graffi sui disegni in rilievo di prima: **bocciata** («non basta aggiungere una filigrana, ripensa come fare le insegne»).
2. Oggetti 3D scaricati e incollati sull'insegna (busto di leone, botte, attrezzi): **bocciati** («vorrei che sembrassero di più insegne vere»). Sembrava un parco giochi.
3. Pannelli sobri, uno per materiale: realistici ma tutti uguali. «Più varietà, molta di più», detto tre volte.
4. Pupazzetto con gli occhi a sinistra e targa rettangolare a destra (`targa`, `scritta` di `insegne_rapide.py`), da Aradeo a Otranto, circa 600 insegne: «sono tutte identiche». **Non usare più quello schema.** Il modello buono sono i giri 9-36 e 55-58 (Otranto rifatta): nome scritto **sull'oggetto**, mai accanto.
   Anello con una barra attraverso = simbolo della metropolitana di Londra, qualunque colore abbia: capitato con «O di Otranto» e «Giro di Boa», cambiate.

La regola che ne esce: **prima si decide come l'avrebbe fatta fare quel negoziante** (dal fabbro, dal tipografo, dal cugino col pennello, comprata a catalogo), poi
si costruisce quel supporto con materiali veri. Il metro sono le cinque di Nano Banana a Galatina (`Insegne/real_*.png`): si mettono nel foglio accanto alle nuove.

- Il disegno sta **nella forma del supporto** (occhiali, etichetta di cuoio, pellicola, capannone, freccia) o in un disegnino piatto. Mai un oggetto in 3D appoggiato sopra.
- Vera vuol dire anche **semplice**: un'idea, due caratteri, due o tre colori, aria attorno al nome.
- Sembra vera per la luce morbida, le ombre di contatto, il materiale fotografato e **un** segno del tempo; non per lo sporco dappertutto.

## La varietà: cinque scelte, mai due volte la stessa combinazione

| Scelta | Possibilità |
|---|---|
| Supporto | tavola, listelli, assi, lamiera, lamiera ondulata, smalto, plexiglas, marmo, pietra incisa, maiolica, ottone, ghisa, corten traforato, lavagna, telone con gli occhielli, tenda, stendardo, cuoio, vetro nero, intonaco dipinto, cassonetto, led, neon, niente (lettere sul muro) |
| Sagoma | rettangolo **al massimo una su tre**; ovale, lunetta, fagiolo, smerlo, freccia, nuvola, etichetta, contorno del nome, moduli affiancati, bordo rotto |
| Impaginazione | a sinistra, su due righe sfalsate, in curva, in salita, nome spezzato, una lettera per cubo, medaglione a lato, nome sopra e tavoletta appesa sotto. «Nome al centro e motto sotto» al massimo una su quattro |
| Luce | spenta (quasi tutte), cassonetto, luce dietro le lettere, lampadine, neon, lampade a collo d'oca |
| Epoca | anni '30 dorato, '60 pastello, '80 plastica, '90 kitsch, oggi minimale |

Prima di disegnare si scrive la tabella id → cinque scelte e si guarda se due righe si somigliano. Poi si guarda il foglio a occhi socchiusi: due sagome uguali vicine, una si rifà.

Già usate per intero (non rifarle uguali): occhiali luminosi, capannone coi denti di sega, pannello morsicato, pellicola, freccia con le lampadine, pali del barbiere, stendardo con la frangia,
etichetta di cuoio, centrino smerlato, pala di fico d'India, nuvola di bolle, cinque cubi, cartellone del cinema con le lettere mobili, tre cassonetti da edicola, tavola di poppa,
lunetta con la mimosa, fagiolo rosa col corsivo cromato, lettere col ghiaccio dietro, maiolica, targa del commercialista, banca di marmo con la scritta a pennello, display a led, lamiera a stampino con la freccia,
scritta sull'intonaco, tondo «1» sulla fascia da supermercato, corsivo tagliato sul contorno, telone arcobaleno, ferro battuto, corten traforato, ghisa ovale, vetro nero dorato, tenda da sole, lavagna, piastrelle, plexiglas sui distanziali.
Dal nono giro: mille lucine contate più una, tubi di rame a lettere, cementine, tavola dei daltonici, farfalla di pasta pizzicata, chiave della porta di città, mano che indica, astuccio con la cerniera, albero coi rami a tetto,
mantovana coi gigli, pacco di giornali di costa, nome tagliato dal bordo, bollino della frutta, tetto a pagoda, riccioli rococò, tessuto scozzese, fondi di bottiglia a piombo, coccio greco, carta da pacchi col cartellino, polistirolo col pennarello,
etichetta della bilancia, stella cometa, insegna doppia, piadina piegata, galletti segnavento, sipario, schedario a cassettini, salsiccia legata, parete di foglie, violino, coda del diavolo al neon, gradoni dell'anfiteatro, cartella della tombola,
pagina strappata, frontale della cucina con le fiammelle, cornice appesa storta, bustina di fiammiferi, tela allacciata alla zappa, fasi della luna, facciata di Miami, siepe di cipressi, tubetto di crema, cassa di birra, microchip, rosone, spicchio di formaggino, berretto da marinaio.
Dal decimo giro: orto visto di taglio, metà scherzo e metà marmo, corsetto allacciato, cartamodello, strofinaccio, polittico a fondo oro col boccale, nuvola nera con le gocce, macchie di vino sulla tovaglia, cima piegata a lettere, bastoncino di zucchero
come cornice, muretto a secco, scatola della pasta con la finestra, guantone da forno, simboli del lavaggio, lastra d'argento bucata, pergamena, unghiate nella lamiera, saetta dietro la fascia, carrozza letto, vasi in fila, ciotole di spezie, monoscopio,
tronco cavo, scala dei grigi, pesce impanato, videogioco dei mattoncini, specchio da camerino, sportello di ghisa, ventaglio, arco di rose, foglia di palma, punto interrogativo d'uva, pettine di tartaruga, pila stilo, tazze in crescendo, grembiule,
capasone smaltato, ante del saloon, stuzzicadenti coi bocconi, spille da zaino, cartuccia della stilografica, tavolo da biliardo, carta bollata, pala del forno, attrezzi appesi alla barra, quadro con la pipa, cucchiaino, viale in prospettiva, macchina dell'espresso, scatola degli acquerelli.
Dall'undicesimo giro: catena di bicicletta, telecomando, tastiera, quattro altoparlanti, barometro, paraurti di fine binario, faro-sigaretta, tabella dei nodi, valvola termoionica, tavola innevata, giacca da karate, tabellone delle partenze, satellite con la pizza,
petardo con la miccia, ipercubo al neon, pianta di casa, fischietto, spina staccata, banana-virgola, graffetta, tre moke, igloo, disco volante, collana sul velluto, torta a strati, tromba col drappo, ombrello, nastro trasportatore, scena del crimine, mezzo pneumatico,
pannello forato con vite e chiodo, manico di chitarra, castelli di sabbia, materassino, strisce pedonali, barchetta di giornale, lamiera piegata a spigolo, centralina con la sirena, cetriolino, compasso su carta millimetrata, rocchetto, divano, aquilone, podio,
riccio di mare, naso di Pinocchio, piatto riparato con l'oro, penna d'oca, cartoncino di bottoni, tavola dell'oculista.
Dal dodicesimo giro: asta che misura l'acqua, tappi a corona, macchia di caffè al posto della O, facciata a scalini di travertino, cartelli attaccati sul cassonetto, carta unta del fritto, sole a strisce sul mare, assi bruciate con la brace dietro,
tavola dei tagli del maiale, gratta e vinci, testa di pantera, numero 91 della tombola, schiuma da barba, francobollo, corsivo con la foglia per accento, pezzo d'ala coi rivetti, civetta al neon, eclissi, tavola a due pizze, graticola di lamiera con la luce dietro, trapezio che si slarga, carta matta con le losanghe, tempietto di marmo, scritta fuori registro, biglietto del turno,
titolo di pietra coi gradini, casetta col comignolo, mannaia, wafer smerlato, finestra col panorama, quattro teste pop, busta della posta aerea, pagnotta di legno, galeone con le lenti per vele.
Dal tredicesimo giro: scatola di latta del tabacco, buco della serratura, cerchi fuori centro, lettere di ferro col fumo acceso, suola col tacco, metro della sarta, conchiglia, musicassetta, pentagramma,
molletta, radiosveglia, semaforo coi tre verdi, tabella della corsa, dita dei piedi, sole dietro la tavola, monocolo con la catenella, parole crociate, caratteri di legno, coccarda, margherita di lamiera.
Dal quattordicesimo e quindicesimo giro: pesce a squame, boccetta con la pompetta, carrello della spesa, ruota della biga, schedina, re degli scacchi, paralume, mazzo di fiori incartato, cartello tagliato a metà, cartone che corre, luna piena, carota,
puntatore sulla mappa, cravatta, trenino, rullo della macchina da scrivere, mattarello, scontrino, zerbino, phon, lampadina, oscilloscopio, capsula, forchetta con le foglie, bistecca, caraffa, pi greco, marca da orecchio, chiave a forchetta, lancetta del pieno,
nome che si specchia nell'acqua, megafono, piccone, panchina, comò, baffi, profumo del pane, sacchetto coi filoni, catasta di legna, lista della spesa, coda di rondine, cippo chilometrico.
Dal sedicesimo giro (Squinzano): bigodino, ciuffo di ricci, ghiacciolo morso, camino acceso, lettere che rimpiccioliscono col cartello, smeraldo, guidone da barca, pista d'atletica, tazza col tetto, lente coi colori, targa romana con le orecchie, letto con l'alba,
pacchetto con sette sigarette, mare piatto con la barca, tavolata dall'alto, onda di tubi, maglioni piegati, cartello da porta, rustico a strati, spighe di ferro.
Dal diciassettesimo al diciannovesimo (Squinzano finita, Salice finita): rossetto, braccialetto coi ciondoli, lettere tutte diverse, spazzola, boccale di scura, madia, pentola, colline coi cipressi, santino di pizzo, paparo, diapason, bocca di forno, tappo col cavatappi, fiammifero, bocca aperta,
borsetta, telaio da ricamo, angolo piegato, cintura, rubinetto che perde, libro di favole, stella del camerino, fiocco, rasoio, molletta clic-clac, salame a fette, calzino, bilanciere di pagnotte, annaffiatoio, cartellino del prezzo, corona d'alloro, pettorale,
pane morso con la macchia di vino, calendario a blocco, forbici, battito al neon, lattuga e carne, ginestra, cono stradale, oblò, torcia col raggio, lente sul gessato, scatola di scarpe, righello, orologio da polso, omini di carta, pacco di sale, lampada di Aladino,
occhi che spuntano, videocassetta, bomboletta, corona fiorita, tagliere, caciocavallo, rete da pesca, tavolo con la lampada; turcinieddhu, microonde, calice coricato, barattolo di lucciole, martello, lettera anonima, fusto, tridente con le corna, dune,
busta della spesa, penna rigata, valle fiorita, occhiali sulla liana, pacco spedito, sciarpa, biglietti del cinema, mascherina da notte, pennello da barba, citofono, braciere, biscotto arrotolato, sottomarino, contagocce, fetta di anguria.

Errori già fatti: due sagome sottili sovrapposte alla **stessa quota** fanno macchie nere (alzarne una di 0,2 mm); `striscia` si assottiglia ai capi, per righe tutte larghe uguali c'è `riga`; dentro Blender non c'è shapely;
scritte piccole senza fondo: `sul_muro`, quasi piatte, se no l'ombra le impasta. Per un oggetto steso per lungo `coricato(profilo)`, per un colore dentro una sagoma `ritaglia`, per allargarla `largo_`: stanno tutti in `insegne_sagome.py`.

## Scrivere una funzione

```python
@insegna("ugento_pelle_d_oca")
def f():
    """Pelletteria: un'etichetta di cuoio vero cucita a mano."""      # che negozio è e chi gliel'ha fatta
    strada((3.2, 1.3))                                               # muro, sole velato, cielo di una piazza vera; alone= per le luci, notte=True per il neon
    cuoio = vero("brown_leather", .75, tinge=(.36, .155, .055))      # materiali
    sagomato([contorno], .028, cuoio, z=.010, smusso=.009)           # pezzi: x destra, y in alto, z verso la strada, il muro è z=0
    scritta_piatta("Pelle d'Oca", PLAYBALL, x, y, z, largo, alto, oro)
```

| Serve | Attrezzo |
|---|---|
| Materiale fotografato (legno, pietra, stoffa, lamiera, cuoio) | `vero(nome, metri, gradi, tinge=, luce=)`; nomi in `Tools/sorgenti/insegne/materiali.json`, si scaricano con `python3 Tools/insegne_materiali.py` |
| Vernice con le scheggiature (`legno=True`: si vede la vena) | `dipinto(colore, sotto, usura=0-.6)` |
| Pittura mezza lavata, gesso, stampino | `sbiadito(colore, fondo, quanto=.2-.5)` |
| Metallo | `metallo("ottone", "cromo", "oro", "ferro", "corten"...)`; `macchie` sotto .25 = lucidato a specchio |
| Plastica, adesivo, smalto; marmo; plexiglas; superfici accese | `liscio`; `marmo`; `plexi`; `acceso` (con `LUCI.append(...)` prende l'alone) |
| Lavorare una sagoma | `fitto(anello, passo)` per piegarla senza spigoli, `dentro(anelli, contorno)` per ritagliarla (al massimo una dozzina di anelli per volta), `goccia(x, y, lungo, largo, gradi)` foglia o petalo, `raccorda(punti, r)` tubo piegato |
| Lastra di qualsiasi forma, col buco | `sagomato([fuori, dentro], spessore, mat, z, smusso)` |
| Lettere tagliate, dipinte, con la luce dietro, incise | `scritta` (con `stacco` e `distanziali`), `scritta_piatta`, `retro`, `inciso` |
| Supporti pronti | `quadro` (cornice a gola), `cassonetto_`, `listelli`, `ondulata`, `tendone`, `persiana`, `led`, `neon` |
| Minuteria | `bullone`, `borchia`, `catena`, `tubo`, `ricciolo`, `lampada`, `cuciti`, `bulbi`, `tornito` |

### Le scorciatoie di `insegne_sagome.py`

Con 351 insegne da rifare insieme queste hanno ridotto il lavoro a un terzo. Restituiscono la quota `z` su cui si scrive.

| Serve | Attrezzo |
|---|---|
| Colori con un nome (`"bordeaux"`, `"salvia"`, `"notte"`...) | `pittura(colore, usura, legno=)`, `plastica`, `luce`, `stoffa(colore, metri)`; elenco in `COLORI` |
| Sagome centrate in zero | `ovale(a, b, esp=)` (sotto 1 si squadra), `arcata`, `lunetta`, `scavata`, `smussata`, `cartiglio`, `scudo`, `nastro`, `etichetta`, `freccia`, `onda`, `rotta`, `scoppio`, `smerlata`, `fusa(...)` per unirne più d'una |
| Pannello montato, con bordo e filetto | `pannello(sagoma, materiale, spessore, z, orlo=, filo=, x=, y=, gradi=)` |
| Pannello acceso | `luminosa(sagoma, colore, telaio, ...)`; rettangolare con la cornice: `cassonetto_` |
| Scritta o figura piatta, a colore pieno | `piatta`, `figura_(nome di un svg in Tools/sorgenti/insegne, x, y, z, largo, materiale)` |
| Lettere a scatola con la faccia accesa, neon | `scatolate`, `scritta_neon`, `neon_figura` |
| A bandiera | `bandiera_(larga, alta)`, prima riga al posto di `strada` |

Il telo largo 3,2 è la tela, non l'insegna: tenersi entro x ±1,48. L'altezza di tela 1,2 lascia y ±0,56.

## Errori già fatti

| Si vede | Rimedio |
|---|---|
| Macchia **nera** dove due parole si accavallano | stessa quota: alla seconda `z + .002` |
| Motto in rilievo impastato | sotto i 12 cm sempre `scritta_piatta`; se le lettere stanno sul muro nudo, il motto va su una targhetta |
| Puntino dentro la O, o puntine che schizzano | li corregge da sé `scritta` e `sagomato`; lo conferma `insegne_prove.py schegge` |
| Scheggia di vernice proprio su una lettera del nome | `usura` più bassa sul colore delle lettere (.1-.25) che sul fondo |
| Cromo che sembra cemento | `metallo("cromo", macchie=.1)` |
| Una scritta scura su cuoio o legno scuro sparisce | oro o crema |
| Display con le lettere rotte | `led` usa un carattere a puntini 5×7: testo tutto maiuscolo, senza accenti |
| Legno con la vena in piedi | `gradi=90` |
| `piatta(...)` con larghezza **e** altezza: le lettere si schiacciano | è voluto fino al 15%; oltre, togliere una delle due (`None`) |
| Una lettera ornata e il resto della parola con un buco in mezzo (F avola) | la maiuscola a parte va avvicinata a occhio, misurando sulla prova |
| Scritta verde o rossa scura su legno rossiccio | crema, sempre |
| Fiori, lettere o cerchi tagliati di netto in alto | escono dalla tela: `disegna` lo dice da sé («TAGLIATA»); abbassare tutto o allargare la tela |
| Due figure alla stessa quota che si accavallano: buchi neri | distanziarle, o `z + .002` alla seconda |
| Il nome storpiato va bene, ma colori e figura sono quelli della marca vera (supermercato in rosso, bersaglio) | cambiare colori e figura: niente loghi quasi veri |
| Neon rosa su fondo rosa, bronzo su pietra chiara, verde su legno coi nodi: il nome sparisce | il fondo dietro al nome sempre di un altro tono: scuro sotto il neon, lettere scure sulla pietra, legno verniciato sotto il verde |
| Una parola che deve venire larga (o alta) e resta normale | `lettere` tiene le proporzioni: la si stira con `piega=lambda x, y: (x * 2, y)` |
| La sagoma dell'oggetto ne ricorda un altro (la stanghetta degli occhiali sembrava un coltello) | cambiare idea, non ritoccarla: se a 250 px non si capisce subito, non si capirà |
| Nome marchiato a fuoco (o dipinto) su un legno con vena forte e nodi: non si legge | `oak_veneer_01` schiarito, o vernice crema `legno=True` sotto le lettere; `rough_wood`, `coated_pine_02` e `smoked_walnut_veneer` solo dove non si scrive |
| Pezzetti sparsi (pasta, foglie, briciole) che spuntano fuori dalla scatola | si sorteggiano dentro la finestra meno metà della loro lunghezza |
| Un rasoio aperto grande quanto l'insegna sembra una mannaia | un attrezzo che ne ricorda un altro si cambia: per il barbiere la schiuma |
| Fra due lettere del corsivo si vede il muro, e pare una macchia nera | contorno largo e poi stretto: `margine(margine(b, .13), -.07)` |
| `Argument list too long` | troppi punti nelle forme fuse insieme: `ovale(a, b, 24)` |
| Alone grigio attorno a un cassonetto di giorno | `alone` .03-.05; solo neon, led e luce dietro vanno oltre .5 |

## Il giro

```bash
python3 Tools/insegne_materiali.py                                      # la prima volta in una sessione cloud: 25 MB, restano fuori dal repository
python3 Tools/insegne_prove.py muri <id...>
python3 Tools/insegne_prove.py disegna <scratchpad>/prova --prova <id...>    # una trentina alla volta: 2-3 minuti, in sottofondo
python3 Tools/insegne_prove.py schegge <id...>                               # mezzo minuto
python3 Tools/insegne_prove.py disegna <scratchpad>/finali <id...>           # in sottofondo: 20-25 s l'una
python3 Tools/insegne_installa.py <scratchpad>/finali <id...>
```

All'utente si manda un foglio **a ogni gruppo**, non alla fine: tutte le correzioni sopra sono arrivate guardando le prove.
