# Fare insegne tutte diverse (nomi, idee, misure)

> Da dicembre 2026 le insegne nuove si costruiscono come dice **`insegne-vere.md`**. Di questa pagina valgono sempre nomi (0), catene e misure (2); le sezioni 3 e 4
> parlano dei disegni di prima, tolti a dicembre 2026 (`git log -- Tools/insegne_paesi.py` per ritrovarli): valgono le idee, gli attrezzi di adesso sono in `insegne-vere.md`.

Nato quando l'utente, davanti a 54 insegne pulite e leggibili, ha detto due volte «ci vorrebbe più varietà di stile». Erano tutte lo stesso
disegno: rettangolo con cornice, figura a sinistra, nome a destra, motto sotto. Cambiare colori, legno e caratteri **non conta**: da lontano si
vede la sagoma. La varietà si decide prima di disegnare, scegliendo **che cosa è** l'insegna.

## 0. Prima il nome: semplice, e deve voler dire qualcosa

Regole dell'utente, dalle sue correzioni:

- **Cognomi, nomi di persona e marche si storpiano** di una lettera: Moscara → Moscarda, Nils → Nirs, Leonardo → Leonaldo.
- **Il dialetto va bene**: Maggio → Maggiu, Salento → Salentu, da Mimmo → da Mimmu.
- **Le parole comuni si scrivono giuste**: «La Penisora», «Il Gerato», «Della Sdazione» sembrano errori. Se il nome ce l'hanno in tanti si tiene com'è (Bar della Stazione, La Lampara,
  Caffè della Libertà). Se invece è particolare, e quindi riconoscibile, si cambia una parola con un'altra vera e vicina: La Tipografia → La Stamperia, Fontana Greca → Pozzo Greco, Take Off → Decollo.
- **Niente battute al posto del nome.** Provate (Pescheria Aprile, Scarpe Diem, Bar del Treno Perso, Gozzoviglia) e bocciate. La fantasia va nel disegno, non nel nome.
- Una parola rara ma vera non è un errore: «porticciuolo» esiste. Nel dubbio si cerca sul vocabolario prima di cambiarla.

- I nomi con `ispirato_a` ma **senza** `"fonte": "overture"` in `Tools/negozi_<paese>.json` li ha fatti un programma (`negozi_auto.py`). Quelli dei paesi che ci sono già sono stati riletti tutti;
  in un paese nuovo vanno riletti subito, uno per uno: lettere scambiate nelle parole, e articoli sbagliati («Il Scoglio», «La Zuccherino Vita»).
- Si cambia in due file: `titolo`, `nome`, `motto` in `Tools/negozi_<paese>.json` e `name`, `signNome`, `signTitolo`, `signMotto` in `Resources/Salento/negozi.json`.
  **L'`id` non si tocca**: è il nome del file dell'insegna, e nessuno lo legge.
- Tanti nomi da cambiare insieme: prima se ne mostrano all'utente cinque o sei, poi si fa il resto.

## 1. Scegliere l'idea: una riga per negozio, prima di scrivere codice

Scrivi l'elenco dei negozi del giro e accanto a ognuno una riga: «che oggetto è» oppure «con che tecnica è fatta». Poi rileggi l'elenco in colonna:

- prima di scegliere un negozio guarda che non abbia già l'insegna, anche a bandiera (`<id>_bandiera.png`): `insegne_elenco.py <paese>` le conta tutte e due;
- la stessa idea compare **una volta sola** in tutto il gioco (guarda `Docs/Salento/anteprime/insegne.jpg` e la tabella sotto; le idee già pensate sono dopo la tabella);
- al massimo **un terzo** può essere una targa rettangolare, e sono quelle dove è giusto: lapide di marmo, targa di via, maiolica;
- due insegne dello stesso paese, o dello stesso mestiere, non hanno la stessa sagoma: se il primo panificio è un filone, il secondo è la pala del forno;
- «una lettera per oggetto» (panni, palle di Natale, casette) funziona solo con nomi corti, e non più di uno su otto.

Da dove viene l'idea, in quest'ordine:

1. **Il nome preso alla lettera.** Lungimirante è un cannocchiale, Positano il bucato sul filo, Dafni senza Cloe due cornici di cui una vuota, Natare le palle di Natale.
   Se il nome ha una battuta, la battuta è il disegno (Pesce Fresco da Amletu: è rimasta la lisca, con la corona).
2. **L'attrezzo del mestiere**, enorme: mannaia, pala del forno, gruccia, padella, brugola.
3. **Quello che vende**: pasticciotto, cono, sigaro, scarpa, pinsa.
4. **Un posto**: castello, tempio, portico, bocca del forno, dune.
5. **Una tecnica**, se il nome non dice niente: vedi la tabella.

| Famiglia | Già fatte (non rifarle uguali) |
|---|---|
| L'insegna è l'oggetto | pesce spada, sgombro, lisca, gozzo, filone, pinsa, pasticciotto, ghiacciolo, cono, formaggio-casa, occhiali, cannocchiale, bottiglia col messaggio, botte, mannaia, padella, pala del forno, calderone, sigaro, scarpa, gruccia, testiera del letto, sottomarino, musicassetta, tavola da surf, smeraldo, cappello, fioriera, matita, morsetto, libro aperto, tartaruga-valigia, tappeto volante, mattarello, tovaglia col piatto, pezzo di strada, balla di paglia, graticola, chiave di casa, macchina fotografica, rullino, foglia, osso, panzerotto, cialda con la crema, cannolo, tappo col cavatappi, cartellino del prezzo, carrello, bilanciere, vasca da bagno, torta a piani, cassetta di frutta, campana del cameriere, molletta da bucato, cofanetto con l'anello, tarallo, scatola di fiammiferi, rocchetto di filo, stadera, conchiglia, boccetta di profumo, coppa di gelato, cappello coi baffi del cuoco, televisore, cornetto, macinapepe, spazzola, annaffiatoio, tazza da cappuccino, segnavento, pennello con la pennellata, hamburger, salvadanaio, lampada magica, pipa col fumo, cartella della tombola, divano, maglia a righe, scatoletta di sardine, peperoncino, treccia, vaschetta di fritto, biglietto del treno, phon, ventaglio, ombrellone, tavolozza, stilografica, bicicletta, borsetta, bustina di camomilla, mezza roulette, cornice dorata, mensola della dispensa, orologio a cucù, tronco col cuore inciso, megafono, pettine, caramella incartata, carota, torta con la tasca da pasticciere, calzino steso, rubinetto, foglio timbrato, motorino col cassone, interruttore, lampadario, fetta d'anguria, coltellino multiuso, sacco di caffè, lente d'ingrandimento, stereo portatile, freccia nel bersaglio, tastiera del computer, fisarmonica, cartolina, cuscino, scontrino, lampadina, urna con la scheda, spina e presa, pallottoliere, bistecca, àncora col nastro, microfono, tamburo, skateboard, giornale arrotolato, scatola delle uova, sportello del frigo con le calamite, cartone del latte, corona, cravatta, limone, telaio, tagliere, mascara, contachilometri, racchetta, ananas, chiave inglese con gli ingranaggi, scarpetta da ballo, paravento, cappello da giullare, armadio aperto, panettone con la sciarpa, elmo col pennacchio, forziere, diploma col tocco, cattedra, mappa piegata (la O è il segnaposto), valigia con gli adesivi, puntaspilli a pomodoro, lucchetto a combinazione, bussola, tasca dei jeans, orologio da polso, calendario a strappo, bomba con la miccia di salsicce, fornello a gas, sassi impilati, rossetto con la strisciata, cassa stampigliata, disco che esce dalla copertina, boccia dei pesci |
| Un animale (o un tipo) lungo quanto l'insegna | tigre, panda, granchio, formiche con la fetta di pizza, giraffa sotto l'acacia, delfino, coccodrillo, gallina coi baffi, lucertola sul muretto, polpo, balena, bassotto col gatto sopra, gatto dietro il bordo, toro con la maschera da sub, riccio di mare, testa di robot, Medusa coi bigodini, pappagallo al telefono, dinosauro, lupo che ulula alla luna, carlino con l'aureola, lepre, farfalla, ragno sulla tela, sarcofago coricato, naso coi baffi, maiale tirato dai due lati, ranocchio coronato, gambero col boccale |
| Una scena | treno e vagone, cammello sulle dune, onde di legno, sole a raggiera, vite con le radici, rete da pesca, bandiera al vento, vela sul pennone, nuvola col sole, Vesuvio al pomodoro, manica a vento, orsi dietro la focaccia, spiedo sul fuoco, sbarra di frontiera col cartello, girandola, fumetto con le orecchie, ghirlanda di bacche, filobus, pontile, porta di calcio, legni portati dal mare, angolo del ring, spartito con le note, tavola appesa a una catena sola, canna da pesca con lo scarpone, bolide con la caffettiera alla guida, semaforo, spaccato della terra, catasta di legna, linea dell'autobus, bocca coi denti, pecora con la cannuccia, muso d'auto coi fanali, fiamme dell'inferno col forcone, telefoni sempre più vecchi, nave romana, dirigibile fra le nuvole, bancarella senza tenda, città fatta di barattoli e bottiglie, pianeta con l'anello, razzo in partenza, Italia coricata, macchina degli sposi, palla da discoteca, cometa, scacchiera apparecchiata, monte col sole rosso, laghi dentro gli occhiali, macchina volante di Leonardo, sette cappelli e la mela, nave carica di un panino, airone fra le canne |
| Un edificio | castello, tempio, portico, bocca del forno, casette giocattolo, chalet coi gerani, sipario di teatro, balaustra coi vasi, guglie barocche, tendone del circo, chiosco, scalone, ingresso liberty della metropolitana, arco di pietra coi grappoli, saracinesca alzata a metà, castello di sabbia, Colosseo con la mozzarella, casa col tetto di taralli |
| Una lettera per oggetto | dadi esagonali, piatti di ceramica, panni stesi, palle di Natale, ciondoli, casette, blocchetti da stampa, cocci di vaso, barattoli, dorsi di libri, buste della spesa, lingotti, gradini, luci del semaforo, foglietti attaccati (una sillaba l'uno), biscotti morsicati, cubi di legno, anelli del bruco, batuffoli di cotone |
| Lettere sole sul muro | Kòriandolo, Vossignoria, Petalo (la O è il fiore), Saromi (la O è un occhio), Molo63 (le O sono salvagenti), Palmieli, Magrio col metro da sarta, UVS (la V è una cerniera), Pilastri (le I sono colonne), Orobella (palloncini), Familia (le lettere hanno occhi e cappelli), Tuttocento (le O sono monete), Fabio Er (tagliato a metà dalle forbici), Acca Muta (la H ha il cerotto), Rooftop (in piedi sul tetto, col gatto) |
| Una tecnica | luminarie, neon tagliato attorno al nome, mosaico, led a punti, palette delle partenze, lavagna, etichetta di stoffa, giornale, carta nautica, manifesto scrostato, lamiera traforata, freccia con le lampadine, stuoia di canne, vetrata a piombo, scoppio da volantino, quattro contorni anni Settanta uno dentro l'altro, scarabocchio a pastello, lettere ritagliate dai giornali, omini di carta tagliati con le forbici, tabella dell'oculista, icona a quadretti in una finestra da computer, nome scritto con una stringa da scarpe |
| A bandiera (sporge dal muro) | barba, accendino, paletta del capostazione, scudo coi leoni, lampara, stemma, padella, pacco regalo, albero, cartellone del cantastorie, boccale, campana, portone, orologio della stazione, fiasco impagliato, volpe |
| Otranto, giri 55-58 (il modello da seguire) | tasca dei jeans, maglia a righe, corona larga, arcobaleno anni 70, bandiera pirata, strisce dell'alba, foglia di fico, baffi, asfalto col parcheggio, forme anni 80, cassetta dell'orto, lapide di via storta, borsa di paglia, lente di plexi, architrave, piumino, scatola del fritto, sveglia a palette, cialda che cola, cuoio a festoni, gran pavese, balaustra, pacco col fiocco, mascherina da sole, pignata, mezza arancia, coppi, grotta, istantanee sul filo, cammeo, palettina del gelato, carta piegata, mensole di lettere, equalizzatore, tubi dell'acqua, cintura con fibbia, sole di stecche, ghiaccioli, pianta della fortezza, vetrata, camicia hawaiana, luminarie, carta ritagliata, trave col minio, costa dall'aereo, campo di calcio, cartone della pizza, graticcio, lettere viste doppie, mappamondo, fico tagliato, tavoletta di cioccolato, tappeto, menù aperto, tridente, tentacolo, filone, salvagente a mollo, lettere merlate, container, oblò, vassoio smaltato, terra col tartufo, cartolina, pietra runica, sacchetto della baguette, servizio da bambini, cubi accesi, vela normanna, canovaccio a punto croce, avviso di taglia, bianco su bianco, occhio egizio, farina sulla madia, scatole di scarpe, codice a barre, obiettivo, banco col ghiaccio, trenino, tendina di perline, mezza anguria, bocca coi denti |
| Casarano, giri 59-61 | cartellino della maniglia, carta da gioco, cintura del pugile, canne di bambù, ceppo di pino, ponte levatoio, lettere che escono dalla cornice, divanetto impero, acini d'uva, sette gigante, renna, nastro tricolore, etichetta della valigia, grembiule, scritta disturbata, conchiglia, manico di chitarra, tamburello, caldaia coi manometri, pelle di vacca, golf a rombi, pista d'atletica, tonno, cerniera, serratura, compito in classe, centrino di carta e all'uncinetto, pagina girata, toppe, cubetti di ghiaccio, scheda del computer, cerotto, camicia piegata, maki, pois al contrario, tovaglietta a quadri, corallo, collanina, portafiltro, lenzuolo steso, soffitta allagata, shaker, amaca, lettera H, guinzaglio, cassettone, costellazioni, ago della bussola, carta da parati, chioma, fascetta del sigaro, cruscotto della lavatrice, mura di Babilonia, nome riflesso, mucchio di fogli, fiammiferi, teiera, morsa, pezza di stoffa, torta da sopra, torrone, specchio appannato, tagliere, telo da mare, torta a strati morsa, arco con le spighe, tonaca, fiocco, ombre lunghe, maglia ai ferri, righello, gagliardetto, kebab nella stagnola, lettera mancante, ventaglio déco, pizzo, fustino, phon, nome dietro l'asse, spada, cassa di birre, latta di pelati, pennello, forno a legna, bacchette, ragno, lillà, termometro, divano, pellicola, muso d'auto, farfalla, tavola storta, punto e virgola, diaframma, luminarie a stella, pettine, charlotte, cappello, sacchetto di confetti, prosciutto, lumaca al neon, spine della birra, vassoio, messaggini, orologio-pizza, vaporetto, forcina, camicia rossa, vasi in fila, dune, surf, sole che spacca il muro, macchie di caffè, trenino, tabellone delle partenze, palma, ala di pappagallo, penna-spiga, chiave inglese, padella, bustina di zucchero |
| Maglie, giri 62-64 | paglia di Vienna, calzino, capitello ionico, gomma per cancellare, rotolo di nastro da pacchi, gomitolo col filo, bavaglino, pettorale di gara, strappi di velcro, tavola dei daltonici, portafoglio aperto, sac-à-poche, asta del limbo, cassetto coi calzini, muro sfondato, foglio d'erbario, focaccia coi fiori, raggiera d'altare, bottoni, cassetta degli attrezzi, spalliera capitonné, due piatti, cd al posto degli zeri, nuvola del sogno, braccialetto con la piastrina, grattugia, pezzuola delle lenti, carretto siciliano, scrigno, ali egizie, smoking, rastrelliera di pipe, spina elettrica, calzascarpe, rotolo antico, occhio con le ciglia, teglia a quadrati, stampante, manto di leopardo, impronta di piede, boccettone di brillantina, baccello di piselli, gonfalone, etichetta del lavaggio, tazzine in fila, portone del fienile, corsie della piscina, cassetta dello sciuscià, campanaccio, treccia, spiedino, spillatrice, campana d'argento, budino, pacco del macellaio, gratta e vinci, tubetto di crema, caramella incartata, busta con ceralacca, apribottiglie, salvadanaio, valigetta delle lenti, mascara, nigiri, buco del topo, nove di pasta frolla, cestino della spesa, taschino, ingranaggi, vino rovesciato, tapas sul tagliere, asciugamani piegati, cornice dorata, éclair, scontrino, lacca spray, tavola del progetto, cappello da cuoco, coccinella, stetoscopio, bacheca a lettere, pretzel, mutandoni, lanterna traforata, chicchi di caffè, colonne del grafico |
| Gallipoli, giri 65-67 | luna e marea, ostrica, mulino a vento, arco fra due case, binario, olio versato, ramo di cotone, gavetta, mastello, tramezzino a strati, cigno, pirofila, lampara, lettere censurate coi fiori, rosa nera, scritta sulla sabbia, tendina a quadretti, forchettone, lenza sul sughero, banana, pochette, coramella e rasoio, bombe, scatola di scarpe, agata, facciata barocca, fette che filano, orecchini, fazzoletto garibaldino, tavolo apparecchiato, registratore di cassa, ali, canne d'organo, cassettiera dello speziale, balcone panciuto, orologio d'arancia, adesivo «mi chiamo», mano aperta, vasca coi piedi, innaffiatoio, pinna, rubino, corona di fette, tentacolo, fascina, collo con la ceralacca, muro con la schiuma, astuccio delle posate, gettone, tempietto di bottiglie, barattoli di latta, carta da pacchi, spugna, spigolo di palazzo, bandiere nautiche, borsellino, insalatiera, tatuaggio, pila di piatti, padella di pettole, poncho, zollette, manifesto della taglia, saponetta con la schiuma, pesce nel giornale, esca finta, frigorifero bombato |
| Copertino, giri 68-70 | mazza ferrata, corna di cervo, borsa dell'acqua calda, orologio da taschino, telaietto del modellino, campanella a mano, mirino della macchina fotografica, cotton fioc, tavoletta di cera, marsupio, pepita, margherita spogliata, ferro di cavallo, stagno con ninfee, sole di ciocche, cornice mezza restaurata, vaschetta del ghiaccio, copie sbiadite, materassi, erba alta, bustina della tisana, diadema, sessola, ombrello rovesciato, piuma, tram, salvavita, molla a sorpresa, macchie di mucca, calcolatrice, cuccumella, cono-lancia, gru di carta, smalto per unghie, cestino calato, cucù, coda di balena, messaggio in bottiglia, ruota della fortuna, foglie allo spiedo, spruzzatore, corona a led, sci, candelabro, coperta all'uncinetto, flauto di Pan, cappello da brigante, otre con le frecce, letto d'ottone, lettere che stingono, xilofono, scarpette da ballo, arricciacapelli, papillon, bastone, criniera con gli occhiali, strati di parmigiana, gruccia in movimento, babbuccia, sgabello d'arancia, raviolo col manico, rubinetto |
| Galatone, giri 71-73 | ex voto col cuore, elefante con la gualdrappa, mappa del tesoro, prato sintetico arrotolato, thermos coricato, audiocassetta, bicchieri col filo, freccette fuori dal bersaglio, oliva trafitta, ciabatta lanciata, giacca divisa a metà, tre tazzine capovolte, specchiera a tre ante, flacone coricato, effe fatte a pettine, guantiera spiluccata, pinzetta, prisma, pala da forno, campana col gesso, braccialetto coi ciondoli, goniometro, dosamiele, finestra d'errore, scolapasta con gli spaghetti, elastico con le palline, sim, palla al piede, maglione con le tarme, macchina della verità, paletta da giardino, pizza con la bandierina, accendino, affettatrice, pennello e cipria, livella, cerchietto delle bolle, alberi pettinati, nido, corno d'unicorno, soffietto, castello a otto torri, bidone del latte, siepe di azalee, montagna, panzerotto con le orecchie, mezzo sole e mezza luna, tazza con la messa in piega, megafono, casco d'astronauta, ciak, metro piegato a emme, pantofole, macinapepe, fulmine coi capelli dritti |
| Cutrofiano, giri 74-75 | foglia e vaso con la e commerciale, scatolina dell'anello, portatovaglioli, biscotto gelato, letto di chiodi, fototessere a fisarmonica, telefono a mattone, cannone, labirinto, collare della regina, tappo a corona, due palloncini, uovo di drago, caselle del modulo, tapis roulant, sportello della cucina a legna, pallina da tennis, cappello da somaro, fotocopiatrice, matita tiragraffi, libretta dei debiti, cannuccia matta, ammonite, parrucca di mozzarelline, cornetto di marmo, soppressata con la ragnatela, biliardino, gettoniera, rotolo di monete, cartuccia del videogioco, pila del corredo, scritta che si specchia, tubo annodato, mèche nella stagnola, cordone di velluto, borsa del tabacco, walkie-talkie, zucchino in incognito, cuore di filo e chiodini, ditale |
| Aradeo, giri 76-77 | conchiglia con la perla, piramide di coppe col brillante, berretto da notte, staccionata con l'erba alta di là, bacinella del cercatore d'oro, bottone e mezzo, fazzoletto col nodo, carillon a manovella, scudo e lancia con le bombette infilzate, gioco dell'oca, dieci mezzi cocchi, bustina di fiammiferi, citofono, stampo di rame, saliera rovesciata, torsolo, croce del burattinaio, barattolo di lucciole, panino fra due pizze, tempietto col forno, banco infarinato scritto col dito, gorgonia con gli occhiali, toga appesa, tiro alla fune, frizzuli arricciati, canapé dorato, ponte dei sospiri che si scioglie |
| Tricase, giri 78-85 | elmo con le ali, treccia d'aglio, dischetto, mouillette, melagrana, pacco di farina, scopa di saggina, istruzioni con la vite che avanza, striscione del corteo, muleta, stivale di gomma, ghianda, frecce al bivio, acconciatura con la nave, rosa dei venti, foto nella bacinella, microchip, cesta dei panni, leva del cambio, cruciverba, temperamatite, tralcio, cassa di sarde, tazzina sul filo, prato tosato, pallottoliere, mandolino, palla di neve, pinza per capelli, comanda, frutta nel ghiaccio, tessera dei bollini, vetrinetta, vaso greco, pizza sul dito, turbante di frutta, perforatrice, cresta, guanto di raso, stendino, ruota del pavone, torre degli scacchi, cabina telefonica, caleidoscopio, limetta, scarpa con la porta, cappellino, setaccio, taccuino, pane in cassetta, spaventapasseri, posacenere, lavagnetta del mister, casette per uccelli, segnalibro, collirio, diffusore coi bastoncini, lampada da disegno, cerchietto, interruttore, segnaposto, pentola a pressione, goccia kashmir, bandiera a scacchi, periscopio, tocco di laurea, ciabatta elettrica, bottoni di scorta, aeroplanino, tassello, vassoio a scomparti, pompon, giardino in bottiglia, confetto, pezze rammendate, albero di caramelle, pattino del bagnino, pattino a rotelle, dondolo, tre bicchieri, carrello da cinema, sciacquone, collana di fiori, punto esclamativo, campionario, arrosto legato, calza della Befana, macchia d'oro, tamburo, letto coi piedi, altalena, pistola dei prezzi, tromba da stadio, antenna, canoa, scacciapensieri, tritacarne, pastelli, aloe, ditale, occhiali 3D, peineta, alamaro, campanello, secchiello, manichino con la fascia, paracadute, isola nera, ciambella, calderone, croce con la tazzina, bastoncino di pesce, castello di tappi, tazzine in pila, contaminuti, numerini, vaniglia, galloni, crespella, cavolo, bordone, mela, parrucca, lampada da notaio, rullino, pistone, carote abbracciate, brocca, imbuto, scaffale di barattoli, gin con le cozze, trottola, giglio, flacone, asciugamani piegati, vaschetta, lanterna di carta, scatolone, coltello doppio, tinozza di zinco, cappello di Napoleone, due onde |

**Prima di inventare un soggetto cercalo fra tutti i paesi, e anche nello stesso giro**: a Tricase erano usciti due guanti, due ceste di panni e due tessere dei bollini.

Ancora libere, senza un negozio: chitarra, cassetta della posta, cassapanca, dado da gioco, ruota del mulino, targa smaltata bombata, insegna di latta pubblicitaria,
etichetta di vino, bilancia a due piatti, gabbietta, rastrelliera, aquilone, mongolfiera, carta da gioco, macchina da cucire, puntina e bacheca,
stendipanni, ferro di cavallo, zucca, melone, medaglia.

### Catene: prima loro

Un marchio con più sedi si disegna **una volta sola** e `insegne_installa.py` copia l'insegna in tutte le altre: è il lavoro che rende di più. Quante sedi ha ognuno,
dove sono e quali mancano sta in `Docs/Salento/INSEGNE.md` («Catene e negozi con più sedi»), che si rifà da solo.

- L'elenco dei marchi è `Tools/sorgenti/insegne/catene.json`: `catene` (nome, titolo ed eventuali `mestieri`) e `omonimi` (stesso nome ma negozi diversi: Bar Centrale). Se
  `insegne_elenco.py` avvisa di un nome ripetuto che non è in nessuno dei due, mettilo in quello giusto.
- **Tutte le sedi hanno lo stesso `titolo`**, storpiato allo stesso modo: si cambia sia in `negozi_<paese>.json` sia in `negozi.json`.
- L'altezza della tela la decide il **muro più basso** fra tutte le sedi (`insegne_prove.py muri` con gli id di tutte).
- L'idea viene dal nome storpiato, non dal marchio: niente colori, caratteri o simbolo dell'insegna vera.

### Idee già pensate per i prossimi giri

Trovate leggendo i nomi, ancora da disegnare: si parte da qui. Chi ne disegna una la toglie da questo elenco e la mette nella tabella.

| Paese | Negozio → idea |
|---|---|
| Marchi con una sede sola | McRonald's → fattoria; Vecchio West → cactus col cappello; Foot Docker → piede sul molo; Sephola → seppia; Thon → tonno; Penna Market → penna d'oca nel carrello; La Feltrinello → pennarello; Goldenboint → cane golden; Geix → geco; Napabijri → pinguino; Timbelland → boscaiolo; Súper Omega → mantello; Kika Milano → Duomo col rossetto; Euronix → banconota; Giocoleria → clave in aria; Todos → toro da rodeo |
| Lecce | Yuma Izakaya → tenda di stoffa e lanterne |
| Tricase, Corsano | Biuti & Stail → boccetta di smalto |
| Castro | La Chianchetta → lastricato di chianche |
| Cutrofiano | Divini Vini → ali e aureola |
| Gallipoli, Santa Maria | Marea → legno di molo con la riga dell'acqua, le alghe e le cozze; Pinsa Cri → pinsa ovale |
| Lecce, Tuglie | Della Lupa → moneta antica; Fate e Malefatte → un'ala bianca e una nera; Luxi → asciugacapelli |
| Galatone, Torre Colimena | Tulipano → piastrelle di Delft; Principe Sole → carta da gioco |
| Paesi (controllare l'id in `INSEGNE.md`) | Malerba → erbario; Guerra e Pace → tela mimetica e margherita; Punto e Virgola → segno gigante; 41° Parallelo → spicchio di globo; La Relatività → griglia che s'incurva; Il Meteorite → sasso piantato nella lamiera; Spoiler → testo coperto da strisce nere; Ghirigoro 7.0 → un solo filo di ferro; Mirino → inquadratura della macchina fotografica; Il Quadrato → quadrati optical |

## 2. Le misure del gioco

- Larghezza fissa **3,2 m**, centro a 3,1 m da terra; l'altezza segue l'immagine. `scena(tela=(3.2, h))`: h da 1,0 a 1,5.
- Sotto **-0,55** c'è la tenda: resta vuoto. In alto fino a +0,72.
- Muro sotto i 4 m: h al massimo 1,1. A bandiera: 0,9 × 1,0 m al massimo, muro libero 3,1 m a sinistra e alto 4 m. Lo dice
  `python3 Tools/insegne_prove.py muri <id...>`.
- **Il nome è la cosa più grossa**: lettere alte almeno 0,25 m (0,20 se sono due righe). L'oggetto deve essere lungo e basso apposta per farcelo stare:
  si corica (cono, bottiglia, cannocchiale, sigaro) invece di rimpicciolire la scritta.
- **Il motto è quello di `negozi_<paese>.json`**, alto 0,08-0,11 m. Se sull'oggetto non c'è posto va su una tavoletta o una pillola sotto (`rett(w, .17, .085)`).
- Lettere senza fondo: il muro può essere bianco, giallo o rosa. Colore scuro o molto pieno, stile `"scatola"`, oppure `contorno` crema di 26-34 mm.

## 3. Costruire la sagoma

| Che cosa serve | Attrezzo |
|---|---|
| Forma morbida (scarpa, pala, sigaro, testa di pesce) | `curva([punti])`: passa per tutti i punti, ne bastano 8-18. Aperta con `curva(p, False)` (rami, lische) |
| Forma con una formula (vela, botte, bandiera) | bordo di sopra e di sotto con la stessa funzione: `[(x, f(x)) ...] + [(x, g(x)) ...][::-1]` |
| Pannello di qualsiasi forma con cornice e filetto | `sagoma(anelli, colore, bordo, filo)`, che dà anche la quota `z` per le scritte |
| Unire, allargare, stringere, mordere | `margine(anelli, metri, tondo, unione=True, meno=[...])`; `tondo` 0,01-0,03 toglie le punte |
| Lampadine, perle, borchie, acini | `lampadine(punti, materiale, z, raggio)`; punti a passo costante con `lungo(sagoma, passo)` |
| Tubi, corde, manici, neon | `tubi([linee], materiale, z, raggio)`; code, tentacoli, corna e rami che si assottigliano: `fine=.2` |
| Scritta che segue un'onda o un arco | `testo(..., piega=lambda x, y: (x, y + onda(x)))`, `arco(r)`, `pancia(mezza, k)` |
| Una lettera per oggetto | `lettera(c, font, x, y, z, alt, mat, stile, contorno=...)`, dentro un `for` |
| Nome a lettere staccate, storte o con un oggetto al posto di una lettera | `in_fila(parola, font, larg, alt, vuoto, {"O": mezza larghezza})` dà posto e misura di ognuna; mai calcolarlo a mano |
| Vasi, campane, colonne | `specchia(metà destra)`; `sposta` e `gira` per metterli a posto; `cuciture(sagoma, ...)` per stoffa e pelle |
| Mosaico, fiori, onde | `mosaico`, `fiore`, `onde` |
| Caso ripetibile (codette, crepe, mattoni) | `random.Random(numero)`, mai `random` da solo: l'insegna deve venire uguale ogni volta |

- Una costa o un confine si fanno dalle coordinate vere (longitudine × 0,737), non a occhio: la «penisola» a occhio sembrava un fagiolo.
- Le figure di game-icons vanno bene come **particolare** (il cammello, la corona), non come soggetto accanto al nome: è lì che si torna alla targa.
  Se dentro la figura si vede il muro, dare `fondo`.
- Tre piani di profondità bastano: dietro (z negativa o zero), corpo, scritte. L'ombra portata fa il resto.

## 4. Gli errori che ricapitano

| Si vede | Perché | Rimedio |
|---|---|---|
| Chiazze **nere** dove due pezzi si toccano | due forme alla stessa quota si sovrappongono | una quota diversa per ognuna: `z + .0025 * i` |
| Un pezzo o una scritta **non c'è** | sta dentro il corpo | la cima di `forma` è `z + alto + 2 * smusso`: la scritta parte 0,5-1 mm sopra |
| Spigoli che **schizzano** | smusso più largo della punta | `margine(sagoma, 0, tondo)` prima, o smusso più piccolo; lo trova `schegge` |
| Macchie nere fra una lettera e l'altra | i contorni si toccano | `in_fila` con `vuoto` almeno doppio del contorno |
| Pezzo tagliato al bordo | `curva` esce dai punti dati, fino al 10% | tenersi a ±1,45, o aggiungere un punto sul lato dritto |
| Metallo **nero** in un punto piccolo | riflette il vuoto | metallo 0,2-0,3 invece di 1 |
| Scritta mangiata dalla vernice scrostata | `scrosta` sulle lettere | `scrosta` solo sul fondo |
| Solchi fra due pezzi (doghe, denti, tasti) che **non si vedono** | lo smusso allarga il pezzo: due strisce accostate si coprono | farle più strette di due smussi più il solco |
| Una linea chiusa di `tubi` con un taglietto, o una toppa nera | i capi non coincidono, o si sovrappongono | il primo e l'ultimo punto devono essere **uguali**: allora `tubi` chiude l'anello da solo |
| Un corpo che finisce **davanti** al nome o al motto | il corpo bombato è più alto della targhetta | la targhetta parte sopra la cima del corpo, non dalla parete |
| Il disegno **sembra un'altra cosa** (vapore = coscia di pollo, macchina volante = insetto) | manca il pezzo che lo spiega | guardare la prova come se non si sapesse cos'è; aggiungere il dettaglio che toglie il dubbio (gli sbuffi tondi, l'omino che pedala) |
| Parole attaccate | una lettera per oggetto senza stacco | 8-10 cm fra una parola e l'altra, con dentro qualcosa (alberelli, stelle) |

## 5. Il giro completo

```bash
python3 Tools/insegne_elenco.py <paese> 6                                   # che cosa conviene fare
python3 Tools/insegne_prove.py muri <id...>                                 # quanto può essere alta, se può sporgere
#   scrivi le funzioni in Tools/insegne_vere.py, una trentina alla volta
python3 Tools/insegne_prove.py disegna <scratchpad>/prova --prova <id...>   # 10 s l'una: guarda foglio.png TUTTO INSIEME
#   correggi, e rifai solo quelle corrette, finché il foglio non ha difetti
python3 Tools/insegne_prove.py schegge <id...>                              # deve dire "nessuna scheggia"
python3 Tools/insegne_prove.py disegna <scratchpad>/finali <id...>          # in sottofondo: 15-30 s l'una con quattro gruppi
python3 Tools/insegne_prove.py foglio <scratchpad>/finali <file.png> --piccole <id...>   # il nome si legge a 250 px?
python3 Tools/insegne_installa.py <scratchpad>/finali <id...>               # con gli id sostituisce anche quelle che ci sono già
```

- Il foglio si guarda **due volte**: una per i difetti, una a occhi socchiusi per la varietà. Se due vicine hanno la stessa sagoma, una si rifà.
- Un'insegna che diventa a bandiera cambia nome (`<id>_bandiera`): il vecchio `<id>.png` lo toglie da solo `insegne_installa.py`.
- Una figura nuova va in `Tools/sorgenti/insegne/LEGGIMI.md`; una che nessuno usa più si toglie.
- Alla fine aggiorna la tabella delle idee già usate qui sopra.
- All'utente si manda il foglio **senza gli id**, prima e dopo se sono rifatte, e si dice che nel gioco non si sono ancora viste.
