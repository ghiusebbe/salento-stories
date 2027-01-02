---
name: salento-unity
description: Scrivere o correggere codice C# e configurazione Unity di Salento Stories (mondo del Salento e nucleo di gioco in Core/), e tenere il gioco fluido. Usala quando l'utente chiede una funzione di gioco, una correzione nel codice, strumenti per l'editor, o quando parla di prestazioni, lag, FPS, draw call, LOD, collisioni.
---

# Codice Unity e prestazioni

Progetto: **Unity 6** (6000.6.3f1, in `C:/Program Files/Unity/Hub/Editor/`). SanAndreasUnity è stato tolto: tutto il codice è
in `Assets/Salento/Scripts/` (namespace `Salento.*`). Il nucleo di gioco è in `Core/`: `Ped` (personaggio), `Car` (veicolo
con WheelCollider), `PedAI`, `PlayerController` + `FollowCamera`, `Weapons`, `Looks` (aspetto: prefab da
`Resources/Salento/Persone|Veicoli`, altrimenti primitive). API Unity 6: `linearVelocity`, `FindAnyObjectByType`.

Compila in batch sul PC dell'utente (serve la licenza attiva in Unity Hub):
`"/c/Program Files/Unity/Hub/Editor/6000.6.3f1/Editor/Unity.exe" -batchmode -nographics -projectPath <progetto> -quit -logFile <log>`
poi cerca `error CS` nel log.

Nelle sessioni cloud Unity non c'è, ma il C# si compila lo stesso contro le sue librerie:
`bash Tools/librerie_unity.sh` (una volta per sessione, qualche minuto: scarica librerie e compilatore in `~/.cache/salento-unity`), poi
`python3 Tools/compila_csharp.py` (mezzo minuto; deve finire con `C#: 0 errori`). Compila gli script del gioco come nel gioco costruito
(senza `UNITY_EDITOR`), come li vede l'editor, e quelli di `Scripts/Editor` con le prove automatiche. Dice gli stessi errori della Console;
non prova niente: quello che hai scritto resta **da provare in Unity**, e va detto. Lo stesso controllo gira su GitHub a ogni push (`controlli.yml`).

## Mappa del codice

| Cartella | Cosa fa |
|---|---|
| `World/SalentoWorld.cs` | Costruisce tutto da `world.json`: costa, paesi, strade, luoghi; posizioni dei POI |
| `World/OsmTownBuilder.cs`, `TownGenerator.cs` | Paesi da OSM o procedurali |
| `World/OsmTownBuilder.Palazzi.cs`, `.Capanni.cs` | Condomini; capanni, garage e stanzini a un piano (tipi piccoli di OSM senza altezza nei dati) |
| `World/LandmarkBuilder.cs` | Monumenti: prefab da `Resources/Salento/Landmarks/<id>`, altrimenti forma generata |
| `World/CountrysideGenerator.cs` | Campagna: muretti lungo le strade, alberi campo per campo |
| `World/Campi.cs` | Forma dei campi (contrade, strisce, campi). Le stesse formule sono in `Resources/Salento/Terreno.shader`, funzione `campi`: vanno cambiate insieme |
| `World/Colture.cs` | Che cosa c'è in ogni campo (vigne, orti, serre, casolari, fichi d'India, pali della luce): solo attorno alla camera, tutto dal caso fisso di `Campi.Campo.Caso`. Gli alberi di `CountrysideGenerator` ci girano attorno (`Punto`, `UsoDi`) |
| `World/MurettiCampi.cs` | Muretti veri sui confini dei campi, creati solo attorno alla camera |
| `World/SalentoWorld.Arrivo.cs` | Spostare il giocatore lontano (taxi, treno, "Riprova"): schermo nero, `PreparaArrivo`, si aspetta `ArrivoPronto`, si sposta, `Arrivato`, si aspetta `TuttoPronto`, `FineBuio`. Mai `LoadTownsAround` e poi aspettare col giocatore ancora lontano: il paese nuovo viene tolto. Chi costruisce un pezzo per fotogramma attorno alla camera lo segna con `FattoUnPezzo` |
| `World/MurettiStrade.cs` | Muretti lungo le strade: all'avvio `CountrysideGenerator` ne prende solo nota, qui nascono a zone da 200 m fin dove arriva la nebbia. Le torri fuori dai paesi fanno lo stesso in `SalentoWorld` (`SoloModello`, `SeguiLuoghi`): un luogo con arredi, acqua, faro o cambi resta costruito all'avvio |
| `World/Confine.cs`, `Core/FuoriMappa.cs` | Dove finisce la mappa sulla terra: reti, muri e canali lungo la linea `confine` di `world.json`, cantiere dove una strada la passa, ritorno di chi la supera. Chi posa cose nei campi chiede `Confine.Occupato`; niente montagne finte (deciso dall'utente) |
| `World/Abbattibili.cs`, `Core/Spinte.cs` | Pali e arredi che un'auto butta giù: chi ne posa uno nuovo lo segna con `Abbattibili.Add` e mette la sua geometria in `props.Arredi` (o in instancing), se no non c'è niente da far cadere. Quanto regge e quanto pesa sta nella tabella `s_dati`. I collider dei pali stanno sul livello 8 (`Abbattibili.TuttoMenoPali` per chi non deve badarci: telecamera, traffico). `Spinte`: le persone fermano un'auto ma non la spingono |
| `World/Muretto.cs`, `World/NucleiMuretti.cs` | Muretto a secco a pezzi: nucleo con collisione + pietre in instancing entro 80 m. I nuclei non stanno nelle mesh unite del `MeshBatcher` ma in `MeshBatcher.Muri`: dei moduli si tiene la ricetta e le mesh, a riquadri di 200 m, si rifanno da lì |
| `World/CrolloMuretti.cs`, `World/PietreMuretto.cs` | Il muretto sfondato da un'auto: `PietreMuretto` sono i conti senza oggetti di Unity (soglie, breccia, velocità delle pietre), `CrolloMuretti` il resto. Le pietre si riconoscono dal campo `pietre` dei pezzi `Props/muretto_*.json` (lo scrive `Tools/modelli/muretto_secco.py`: rifacendo i pezzi non va perso). Le pietre cadute stanno sul livello 20 e per l'auto non pesano (`Spinte.Sasso`) |
| `World/Viadotti.cs` | Ponti e terrapieni di strade e ferrovia (i punti da `strade.json`: `ponti`, `rialzi`); `Impalcato` = i viadotti alti dentro i paesi (strati `Rilievo.Terrapieno.Viadotto`, li chiama `Mura.cs`). Un materiale per geometria già alla quota vera si chiede con `SalentoMaterials.Posato` |
| `World/Rotatorie.cs` | Rotatorie sulle strade fra i paesi, da `rotatorie.json` (`Tools/rotatorie.py`): asfalto, isole, e il taglio delle strade che ci entrano (`Spezza`) per traffico e mappa. Chi disegna sulle strade fra i paesi salta quello che è `Dentro` |
| `World/Affluenza.cs` | Quanta gente e quante auto, dove e a che ora: conti senza Unity, numeri in `affluenza.json`. La usano `Pedestrians.cs` e `Traffic.cs`. Dopo averla toccata lancia `python3 Tools/prova_affluenza.py`. L'utente la vuole naturale, mai esagerata (né folla né deserto), e i passanti non vanno diminuiti per far correre il gioco |
| `World/Percorso.cs` | Strada dal giocatore all'obiettivo sulla rete del traffico (`RoadNetwork`); la disegna `Missions/LineaPercorso.cs` sulle due mappe |
| `World/Precedenze.cs`, `World/Itinerario.cs`, `Core/VehicleAI.cs` | Il traffico. Regole pure (chi passa, velocità in curva, distanza, auto per ora), la strada davanti a ogni auto (incroci impegnati, corsia, frecce) e chi guida (sensori, pedali). Prime due senza scena: dopo averle toccate, o dopo `RoadNetwork.cs`, lancia `python3 Tools/prova_traffico.py` e guarda "si toccano" e "ferme" |
| `World/Carta.cs`, `Missions/CartaDisegno.cs`, `Missions/SalentoMinimap.Grande.cs` | Mappa grande (Tab): geometria e colori (in un altro thread, niente oggetti di Unity), disegno in una RenderTexture (`Carta.shader`), icone, nomi e comandi. Sfondo piatto: il rilievo disegnato l'utente lo trova illeggibile. I colori di `Carta.cs` li legge anche `Tools/genera_minimappa.py`: se cambiano, rilancialo. Icone: `Tools/genera_icone_mappa.py` |
| `World/Rilievo.cs` | Quota del terreno (`rilievo.bytes`): `Quota`, `Su`, `A`; `Posa` taglia la geometria sulle facce del terreno |
| `World/SalentoAtmosphere.cs`, `World/Cielo.cs` | Ora, meteo, luce e nebbia; il cielo (`Cielo.shader`) prende da lì i colori, e il mare che lo riflette (`Mare.shader`) anche: le formule in comune sono in `Cielo.cginc`. Le nuvole le disegna `Tools/genera_cielo.py`. Sole: est al mattino, sud a mezzogiorno, ovest la sera |
| `World/Riva.cs`, `Porti.cs`, `TerraPaese.cs` | Costa dei paesi di mare che scende in acqua, porti, suoli (dati da `Tools/porti.py`) |
| `World/Mura.cs` | Mura fra due strati di terreno (`Rilievo.Terrapieno`: due quote sullo stesso bordo), ponti ad archi, porte a volta, rampe, suolo di ogni strato |
| `World/Lampioni.cs`, `Resources/Salento/Lampioni.cginc` | I lampioni di notte: la mappa di luce vista dall'alto e le poche luci vere; la formula con cui la luce arriva su muri e pavimenti sta **solo** nel `.cginc`, incluso da Mondo, Facciata, Palazzo, Asfalto, Terreno e Monumento. I modelli dei monumenti la ricevono con `Salento/Monumento` (lo mette `LandmarkBuilder.Opachi` al posto dello Standard sui materiali opachi): uno shader nuovo per il mondo deve includere il `.cginc`, se no di notte resta buio |
| `Resources/Salento/Interno.shader` | Gli interni con la luce già nei vertici (campo `c` dei pezzi in `Props/*.json`, letto da `PropLibrary`): le luci della scena non li toccano, servono solo alle persone. Non ha trasparenze né ritagli |
| `World/MeshBuilder.cs` | `MeshBatcher`: unisce la geometria per materiale in pezzi da ≤ 60.000 vertici. Le sue mesh hanno i vertici stretti (normale in 4 byte): chi deve rileggere normali e coordinate di una mesh generata la chiede larga (`ToMesh(nome)`, o un batcher `Leggibile`) |
| `World/SalentoMaterials.cs` | Tavolozza e materiali (la stessa che usano i modelli Blender in `Modelli/kit.py`) |
| `Core/Tocco.cs` | Comandi a tocco (telefono, o prova del livello Cellulare sul PC): leva, visuale trascinata, pulsanti tondi che cambiano col mezzo. Il resto del gioco chiede a `Comandi` come sempre; regole in `armi-e-comandi.md`, sezione "Tocco" |
| `Core/Cellulare.cs`, `Editor/ImmaginiCellulare.cs`, `Editor/PacchettoAndroid.cs` | Il livello "Cellulare" (acceso da solo su telefono; sul PC dal menu Salento): un numero che sul telefono deve essere più basso (distanze, righe, quante luci) si chiede a `Cellulare`, non con `#if` sparsi. Le immagini più piccole solo su telefono e il pacchetto Android di prova. Con le mipmap Unity comprime solo le immagini a potenza di due: le altre restano a 32 bit senza dirlo (si vede dal peso nel log). Cambiando le regole di `ImmaginiCellulare` si alza il suo `GetVersion`. Prove sul telefono: vedi `DA_FARE.md`, "Versione per cellulare" |
| `Core/AutoLontana.cs` | Veicoli oltre i 40 m: un pezzo e un materiale solo (`Tools/veicoli_lontani.py`), con `LODGroup` |
| `Missions/MissionScene.Corpo.cs`, `Core/Gesti.cs` | Il corpo di chi sta in scena: gesti di chi parla e di chi ascolta, da `gesti.json`. Un gesto nuovo si aggiunge in `Tools/gesti_rocketbox.py`, che scrive anche lo stato in `Personaggio.controller`; `PersonaAnimator` rifà gli stessi stati dal JSON. All'utente piacciono misurati |
| `Core/SaleScende.cs` | Salire e scendere dagli sportelli: il Ped sta nel posto accanto (o già a bordo), si sposta solo il suo aspetto, e la clip `Entra_Auto` / `Esci_Auto` va agganciata da qui (da sola porta il bacino lontano dai piedi: mai `Gesto("Entra")` a mano). Gli istanti sono gli stessi di `TEMPI` in `Tools/sale_scende.py`: si cambiano insieme. `ExitVehicle` mette a piedi subito; `EnterVehicleAnimated` ci mette 1,5-3,5 secondi: si aspetta `StaSalendo`, non un tempo fisso |
| `World/Chiacchiera.cs` | Due o tre passanti che parlano fra loro: posti, turni, cenni, saluto. Non è un oggetto in scena: la fanno andare avanti i `SalentoWalker` che ci stanno dentro. Chi porta via un passante (fuga, riparo, rissa) chiama prima `Lascia` |
| `Core/Movenze.Conti.cs`: `Scale`, `ScegliPosto` | Le scale, un gradino a piede (chiesto dall'utente): `Passo` accorcia la camminata e `Ped` rallenta di altrettanto, il parametro `Speed` resta quello del piano; il posto del piede si sceglie quando si stacca. Toccato qualcosa: `python3 Tools/prova_movenze.py <file.npz> passante scale`, e i piedi dentro il suolo (95%) devono restare sotto 1 cm |
| `World/Pedestrians.Curiosi.cs`, `World/Sorvolo.cs` | Che cosa fanno i passanti quando succede qualcosa: chi la fa succedere chiama `SalentoWalker.Clacson`, `Incidente` o `Cielo`, che scelgono chi dà un'occhiata, chi si ferma (pochi, mai tutti) e chi riprende col telefono (`Ped.Riprende`, braccio in `Telefonino`). Un fatto nuovo passa da `Nota`. `Sorvolo` sono i jet di passaggio |
| `World/Scenetta.cs`, `Core/Arnese.cs`, `Arnese.Conti.cs`, `Core/SuonoChitarra.cs` | La vita di paese: panchine, scopa, sedia fuori casa, chitarra. Sono `SalentoWalker` normali con `Scenetta` impostata; non contano nell'affluenza. Chi porta via un passante chiama anche `Scenetta?.Lascia(w, fuga)`. Le porte delle case stanno in `Soglie`, le panchine in `Abbattibili.Panchine`. Chi sta seduto ha il `CharacterController` spento (una capsula al suo posto) e lo stato `Siede`, e si alza con `Gesto("A piedi")`: la posa è a 45 cm da terra col bacino 33 cm dietro ai piedi. Una cosa nuova da tenere in mano è un caso in `ArneseConti` e una scena in `Tools/prova_arnesi.py` ("non arriva" sotto i 2 cm); `Ped.DestraLibera` è falsa finché c'è. Musica e mano vanno insieme con `SuonoChitarra.Ottavo`: cambiati gli accordi si cambiano anche i tasti |
| `World/Pedestrians.Pioggia.cs`, `Core/Ombrello.cs` | I passanti sotto la pioggia (`SalentoAtmosphere.Pioggia`, da 0 a 1): chi apre l'ombrello, chi corre al riparo (`Riparo`: muro alto, meglio con qualcosa sopra). L'ombrello sta nella mano sinistra (`Presa`), la destra resta libera; chi altro vuole la sinistra lo chiuda prima (`Usa(false)`) |
| `Core/Ped.cs`: `InGuardia`, `Armato`, `Attende` | Da fermi si sta rilassati (`Gesto_Fermo_Loop`); la vecchia `Idle_Loop` è una guardia da pugile e serve solo con un'arma in pugno o in una rissa (parametro `Guardia`). Le clip di mira e di pugni sono fatte sulla guardia: su gambe normali il braccio punta 15° a sinistra. Un attacco nuovo chiama `InGuardia` |
| `Core/Andature.cs` | Come cammina e sta fermo ognuno (`Ped.Andatura`, `andature.json`): un `AnimatorOverrideController` per andatura, condiviso. La velocità la decide l'andatura e il parametro `Speed` passa da `Andatura.Parametro`: chi cambia velocità o soglie di "A piedi" guardi lì. Chi si batte torna alla camminata di tutti (`PedAI.Attack`) |
| `Core/Corpo.cs` | La corporatura di ognuno (`corporature` in `personaggi.json`, la pesca `CharacterRandomizer`): dosa le forme `Corpo_*` del modello e a chi è largo scosta le braccia dai fianchi. Chi scorre le blendshape del viso salti quelle con `Corpo.Forma` |
| `Core/Movenze.cs`, `Movenze.Conti.cs` | Il peso del corpo di chi gioca e dei più vicini (li sceglie `World/Vicini.cs`), sopra l'animazione: piega verso dove accelera, ginocchia, piedi alla quota dei gradini, testa che guarda. I conti non chiamano il motore (niente `Quaternion.AngleAxis`, `Slerp`...): dopo averli toccati `python3 Tools/prova_movenze.py`, "dentro il suolo (95%)" sotto i 2 cm. La velocità vera di chi gioca è `Ped.Andando` (`Movement` è solo il comando); una mossa con una posa tutta sua si fa con `Gesto(..., ferma)`, che le spegne |
| `Core/Fantoccio.cs`, `Fantoccio.Conti.cs`, `Core/Ped.Cade.cs` | Il corpo di chi cade (ragdoll chiesto dall'utente), senza i giunti di Unity: i conti si provano con `python3 Tools/prova_fantoccio.py`, che legge anche le costanti di `Fantoccio.cs`. Un danno nuovo passa da `Ped.Damage`; dopo, per spingere il corpo: `Travolto` (mezzo), `Scaraventato` (scoppio). Mentre `Ped.InBalia` l'animatore è spento: chi corregge le ossa si fermi, e nessuno sposti la persona. In una scena si usa `Abbatti(true)`, che resta l'animazione sempre uguale. Quanti insieme: `Cellulare.Fantocci` |
| `Core/Ped.Corpo.cs`, `World/Pedestrians.Attenti.cs` | Il corpo che sente: `Ped.Guarda` (testa verso qualcuno o un punto), `VoltaVerso` (girarsi sul posto senza scatti: mai scrivere `transform.rotation` su un passante), `Barcolla` (lo sposta a passi), `Movenze.Botta` (il busto cede). `SalentoWalker.Bada` e `Scansa` sono l'attenzione del passante. Un moto nuovo si prova con una scena di `Tools/prova_movenze.py` |
| `Core/Targhe.cs` | Targhe italiane al posto di quelle dei modelli: un foglio di disegni e un materiale per tutte (`Tools/genera_targhe.py`, `Tools/posa_targhe.py`) |
| `World/Fontana.cs` | Acqua viva nella vasca di un modello (zampilli, gocce, suono, fari di notte), dal campo `fontana` del luogo in `world.json`; vasca tonda (`raggio`) o di altra forma (`specchio`). Le fontane a più vasche sono in `Fontana.Coppe.cs`: `specchi` (acqua nelle coppe), `veli` (trabocca dagli orli), `zampilli`, `archi`, `luce` e `coloreFari`; esempio `lecce_fontana_mazzini`. Si guarda senza Unity con `anteprima_modello.py --scatto ... acqua`: se cambi una formula, cambiala anche in `Tools/anteprima_fontana.py` |
| `World/Interno.cs` | Locali in cui si entra a piedi senza dissolvenza, dal campo `interno` del luogo: penombra, lampade, gente (anche seduta) che c'è solo quando il giocatore è vicino; se in giro c'è già la stessa persona per una missione, lì dentro non compare. Il cerchio al banco lo mette `SalentoActivities.AddSpot`; il tavolo di briscola che si gioca è fuori (`TavoloBriscola`), quello dentro è arredo |
| `World/StanzaFerma.cs` | Le botteghe dietro una porta di strada senza meccaniche loro (ferramenta): modello e ingombri; gente, lampade e cerchio al banco vengono dal campo `interno` del luogo. Un'altra bottega parte da qui: forma in `StanzeVere.s_forme`, riga in `PortaVera.Qui`, ingombri in `StanzaFerma` |
| `Missions/Tabacchi.cs`, `Missions/Rapine.cs` | I negozi con la cassa da rapinare (tabacchi, alimentari di Nardò): una copia del componente per ogni voce di `rapine.json`, creata dalla prima. Uno nuovo: voce nel JSON (`stanza`, `banco`, battute, `chiamate` della nonna), forma in `StanzeVere.s_forme` e in `PortaVera.Qui`, ingombri in `Costruisci`. Bancone, cassa e porta stanno allo stesso posto in tutte le stanze (`negozio.py`) |
| `World/StanzeVere.cs`, `World/Varchi.cs` | Le stanze dietro una porta di strada, senza schermo nero (sale slot, tabacchi, ferramenta, alimentari, casa di Via Quarto, officine): `StanzeVere` ha le misure di ogni forma (le stesse di `Tools/modelli/ingressi.py`: si cambiano insieme) e sceglie quale stanza ha un luogo, `PortaVera` è la porta che chi gioca spinge con le mani: l'angolo dell'anta lo decide dove sta il corpo, e dove va il palmo lo dice a `Core/SpingePorta.cs` (che usa `Presa.Appoggia`). Cambiati quei numeri o una forma, `python3 Tools/spinge_porta.py <file.npz> <forma> [m/s] [esce]`: "non ci arriva" deve stare sotto i 5 cm. Nei luoghi con la stanza già nel modello (`interno`: bar, pasticceria, nonna, masseria, studio Carrozzo, cartapesta, fornace, cappella) c'è solo la porta, misure in `s_modelli` (più porte nello stesso luogo = più righe, con `postoX`, `postoZ` e `giro`), e il modello non deve avere ante; `Varchi` ritaglia la casa di OpenStreetMap dove passano porta e stanza. La stanza la riempiono `SalaSlotInterno`, `Tabacchi`, `Casa`, `OfficinaGarage`; il vecchio passaggio col nero resta solo nella Gym |
| `Core/Spuntino.cs`, `Core/Liquido.cs`, `Missions/AlBanco.cs`, `Missions/CaffeDellaMoka.cs` | Mangiare e bere con la cosa in mano, sopra l'animazione che c'è: la scena muove le mani con `Tieni`, poi `Mangia` va avanti da solo. Un cibo nuovo è una ricetta `Cibo` più le sue forme, una per boccone (`Tools/modelli/panino.py`, `spuntini_bar.py`). `AlBanco` è chi serve: `Porge` passa di mano, `Posa` mette sul banco, `InMano` se non c'è nessuno; il punto del bancone è il campo `servizio` dell'`interno`; se la macchina del caffè è lontana dalla cassa, `Banco.macchina`. Un recipiente nuovo ha le misure in `Cibo.Vaso`. `CaffeDellaMoka` è il caffè a casa, senza nessuno che serve. `Ped.ColCibo` = la destra è occupata e l'arma è in tasca; chi ha bisogno della mano lo mette a falso. Pose e tempi li rilegge `Tools/mangia_panino.py`: cambiati quelli si rilancia e si guarda |
| `World/Laghi.cs` | Laghetti a quota diversa dal mare, dal campo `lago` del luogo: acqua da disegnare e `Laghi.Pelo(p, out quota)`. Chi chiede "sono in acqua?" usa `SalentoWorld.SullAcqua`, non solo `Boat.WaterY` e `IsOnLand` |
| `World/Aeroporto.cs` | La base aerea di Galatina da `aeroporto.json` (lo scrive `Tools/aeroporto.py`): suolo, pista, edifici, rete, sbarre. `Dentro(p)` dice se si è oltre la rete |
| `World/PistaGuerra.cs` | La vecchia pista dei bombardieri di San Pancrazio da `pista_guerra.json` (lo scrive `Tools/pista_guerra.py`): lastre di cemento, erba, cespugli. `Sopra(p)` = si è sulla pista, `Dura(p)` = lastra dove le auto non alzano polvere |
| `Core/ZonaMilitare.cs`, `Core/Aereo.cs` | Avviso, stelle, avieri e sirena della base; i jet che si pilotano (`Ped.CurrentPlane`, `IsInCraft` = auto, barca o aereo) |
| `World/Spiagge.cs`, `Lidi.cs` | La sabbia fino al fondale e quello che c'è sopra; `Lidi` segna anche i posti della gente |
| `World/GenteMare.cs`, `Bagnanti.cs`, `Bagnante.cs` | La gente delle spiagge: chi e quando; figure leggere da lontano; persone vere in posa da vicino |
| `Core/Cannone.cs` | Il cannone dei jet: colpi che viaggiano e scoppiano, mirino e mira aiutata. I numeri sono in `Weapons` (`Weapons.Cannone`), il danno ad area in `Car.Onda`, lo stesso delle auto che esplodono |
| `Core/Tubo.cs`, `Core/Presa.cs`, `Core/Lancia.Forma.cs`, `Core/PrendeLancia.cs` | Il tubo del naspo (punti con lunghezza e curva minima, senza scena: dopo averlo toccato `python3 Tools/prova_tubo.py <immagine.png>`, il raggio più stretto deve stare di solito sopra i 10 cm), le mani che stringono una cosa tonda (`Presa.Stringi`: palmo voluto, dita che girano attorno finché toccano) e la mossa di chi prende la lancia. I conti di `Presa` e le tabelle di `PrendeLancia` li usa anche `Tools/prende_lancia.py`: dopo averli cambiati va rilanciato, se no mani e corpo non vanno insieme |
| `World/Fuochi.cs`, `World/Pompieri.cs`, `Core/Pompiere.cs`, `Core/Lancia.cs`, `World/MezzoSoccorso.cs` | I pompieri. Un fuoco nuovo che devono spegnere implementa `IFuoco` e si segna in `Fuochi` (lo fanno i relitti, `Core/Car.Relitto.cs`, e i focolai di `World/Incendio.cs`); `Pompieri` manda l'autopompa, `Pompiere` muove chi scende, `Lancia` è manichetta e getto (`Core/Effetti.Acqua.cs`). Per far correre un mezzo a un punto: `VehicleAI.Corri(meta, metri)`, poi `InCorsa` e `Arrivata`; si ferma con `ResumeTraffic`. I lampeggianti accesi vengono dal campo `soccorso` di `veicoli.json`. `World/LanciaGiocatore.cs` è la lancia in mano a chi gioca: finché `InMano`, sparo e mira comandano l'acqua (chi chiede "ha un'arma che si punta?" guardi anche lì), e `CiPensa` tiene a casa la squadra. `Core/PrendeLancia.cs` è la mossa di presa e riposta, per chi gioca e per i pompieri: le sue tabelle le rilegge `Tools/prende_lancia.py`, quindi cambiate quelle si rilancia lo script e si guarda con `anteprima_prende_lancia.py`; `Core/Naspo.cs` muove serranda e rullo. Per mandare un Ped a un posto e tenerlo lì per una mossa: `Ped.Accostati`, poi `Lasciato` |
| `Core/Granata.cs`, `Granata.Forma.cs`, `Core/ArcoLancio.cs` | La granata (arma 342): volo e rimbalzi con la fisica, scoppio con `Car.Botto` + `Car.Onda(..., ripari: true)` (dietro un muro fa meno), l'arco di chi mira. La mossa è lo stato `Lancio` (strato "UpperBody"), chiamato da `Ped.AlzaIlBraccio`; la mano si apre dopo `SiApre`. Forma fatta dal codice: `Tools/granata_icona.py` la ripete per le figure, si cambiano insieme |
| `Core/Effetti.cs`, `Core/Effetti.Fuochi.cs`, `World/FuochiArtificio.cs` | Particellari condivisi: fumo, fuoco, scintille, polvere e fumo delle gomme; i fuochi d'artificio (disegno e regia). Il particellare non sente le luci: di notte il colore si abbassa a mano. Di notte oltre 360-400 m non si disegna niente |
| `World/SalentoNavMesh.cs` | NavMesh dinamica attorno al giocatore |
| `Core/SalentoChatter.cs` | Frasi dei passanti, da `Resources/Salento/frasi_salento.json` (una categoria per situazione) |
| `Missions/Hud.cs` | Gli attrezzi con cui si disegna tutta la HUD (`Scritta` = lettere di tufo, `Riga`/`Paragrafo` = testo col contorno, `Invito` = tasto e frase, `Obiettivo`, `Titolo`, `Quadrante`): le scritte nuove sullo schermo passano da qui, con le misure per `Hud.U`. **Niente si deve sovrapporre** (chiesto dall'utente): un pezzo nuovo ha la sua voce in `Hud.Posto` (in ordine di importanza) e prima di disegnarsi chiede il rettangolo a `Posa` (si sposta o aspetta) o a `Occupa` (posto fisso); se risponde falso non si disegna. L'utente l'ha approvata sulle bozze: `Docs/Salento/hud/` |
| `Missions/Menu.cs` | Il telaio di tutti i menu (diario, negozi, officina, treno): `Apri` dà lo spazio dentro la cornice, poi `Schede`, `Elenco` + `Voce`, `Regola`, `Livello` (tacche, come i volumi), `Bottone`, `Dato`, in fondo `Comando` e `Chiudi`. Mouse, tastiera e pad li gestisce lui: un menu nuovo si fa così, non con `GUILayout`. Chi disegna da sé tutto lo schermo usa `Inizia`, `Tocca` e `Chiudi`: lo fa il terminale SalentoBet |
| `Missions/MissionHUD.Pausa.cs`, `Core/Opzioni.cs` | La pausa mette `Time.timeScale` e `AudioListener.pause`: quello che va avanti con `unscaledTime` in pausa non si ferma, e non deve aprire niente. Le scelte di chi gioca (volumi, mouse, scossa, nitidezza) stanno in `Opzioni`, che dà il valore già pronto: un suono nuovo passa dai volumi di `SalentoAudio`, un'opzione nuova è una riga in `Opzioni` e una nella pagina |
| `Missions/MissionHUD.Riprova.cs`, `Missions/MissionManager.Riprova.cs` | Missione fallita e ritorno all'inizio. Chi fa fallire una missione passa a `Fail` la `Causa` (una nuova vuole la sua figura in `motivi.png` e un consiglio **vero** in `s_cause`); senza causa vuol dire che l'ha lasciata il giocatore e non si chiede niente. Se una missione cambia qualcosa del mondo che `Cleanup` non rimette a posto, va rimesso anche in `TornaAllInizio` |
| `Missions/MissionHUD.Compiuta.cs` | Riepilogo della missione compiuta. I dati li prepara `MissionManager.RaccontaCompiuta`; quando si apre e si chiude lo decide `MissionHUD.Riprova.cs`, uguale per le due schermate. Una ricompensa di tipo nuovo va aggiunta alle righe di "Hai sbloccato" |
| `Missions/MissionHUD.Ruota.cs`, `Missions/SalentoRadio.cs` | La ruota delle armi (Q) e della radio (R): tocco = quello dopo, tenuto = ruota. Rallenta `Time.timeScale` e lo rimette a 1 solo se è ancora il suo, perché pausa e fine missione lo fermano a 0. Finché è aperta `PlayerController.RuotaAperta` toglie al giocatore spari, salto e visuale: un comando nuovo su levetta destra, clic, B o Esc deve guardarlo. Le stazioni si cambiano in `radio.json` (da 3 a 7, le immagini sono `Hud/ruota_4` … `ruota_8`); una stazione che parla vuole il suo caso in `PickLine` |
| `Missions/MissionHUD.Colpi.cs` | Da che parte arrivano i colpi: li segnala `Ped.Colpito`. Un danno nuovo al giocatore passa da `Ped.Damage` con chi l'ha fatto, o col punto `da` se non viene da una persona (scoppio, mezzo); un colpo al mezzo chiama anche `Ped.MezzoColpito`. Senza né l'uno né l'altro (una caduta) si arrossano solo i bordi |
| `Missions/TavoloBriscola.cs`, `TavoloBriscola.Scena.cs`, `Missions/Briscola.cs`, `Core/PosaCarte.cs`, `PosaCarte.Prese.cs` | La briscola senza HUD, come in Red Dead Redemption (chiesto dall'utente: i giochi di carte si fanno così, seduti al tavolo). Quello che vale per ogni gioco da seduti (sedersi e alzarsi, visuale, chi interrompe, righe dei tasti) sta in `Missions/GiocoSeduto.cs`: un gioco nuovo parte da lì. `PlayerController.Seduto` toglie HUD, comandi e telecamera di sempre; `PosaCarte` fa sedere chiunque e gli muove mani, busto e testa; `Briscola` sono le regole senza Unity, da provare con le simulazioni. Mazzo, banconote, voli delle carte e battute stanno in `Missions/TavoloCarte.cs`: un altro gioco di carte eredita da lì. **Nessuna carta si muove da sola** (chiesto dall'utente): mescolare, dare, raccogliere, calare e la bocca di chi parla sono in `Missions/TavoloCarte.Mani.cs` (`PrendeEMescola`, `Dai`, `Apre`, `Cala`, `Parla`), e una carta che va da qualche parte ha sempre una mano sopra o la spinta di una mano. Le dita su carta, ventaglio, mazzo e bicchiere stanno in `Core/PosaCarte.Prese.cs`: la mano segue la cosa che tiene, e quando cambia gesto parte dalla posizione e dalla velocità che ha (`Passa`), mai a scatto. Chi aggiunge un gesto aspetta `Arrivo` prima di muovere la cosa |
| `Missions/TavoloPatrunu.cs`, `TavoloPatrunu.Scena.cs`, `Missions/Patrunu.cs`, `Core/Sbornia.cs` | Il patrunu, in quattro con carte e vino. `PosaCarte` sa anche impugnare (`Impugna`, `Grosso`, `Asse`: le dita si mettono da sole attorno a una cosa tonda; in `Arto` il gomito è una cerniera: le ossa hanno la lunghezza su y e la punta del gomito su z, e gira finché il braccio resta fuori dal busto, `Tronco`; una mano tenuta contro la pancia non lascia posto al gomito: va spostata avanti), bere, barcollare e crollare. Al tavolo nessuno allunga il braccio attraverso i bicchieri: ognuno prende quello più comodo (`Comodo`), e un bicchiere negato lo passa avanti chi ce l'ha davanti. `Sbornia.Livello` è quanto ha bevuto chi gioca: vista doppia in `PsxPost.shader`, passi e volante storti, audio ovattato; lo alzano vino e birra, lo abbassa il caffè |
| `Missions/SlotTaranta.cs`, `SlotTaranta.Scena.cs`, `Missions/SlotRegole.cs` | Le slot della sala (`SalaSlotInterno`), da seduti e senza pannello; ci giocano anche i clienti. `SlotRegole` ha premi e probabilità (`slot.json`), `SlotRulli` come girano i rulli: li usa anche la scheda "Slot" del pannello di `SalentoActivities`, quello delle missioni con la scommessa |
| `Missions/CorsaCavalli.cs`, `DirettaCavalli.cs`, `CavalliTv.cs` | La corsa dei cavalli: chi vince e come si superano (`cavalli.json`), la diretta disegnata in una mesh sola con un foglio solo (`Tools/corsa_cavalli.py`), il televisore della sala. La stessa diretta va nel pannello di `SalentoActivities` con `InPannello` |
| `Missions/ListaAuto.cs`, `AutoSuCommissione.cs` | Le auto che Don Mimmo cerca. Un'auto data al giocatore da qualcuno (noleggio, prestito, missione) vuole `Car.nonRubata = true`, se no gliela rivende. Per far passare un modello nel traffico: `TrafficManager.Chiesto`; dove portano le mappe fuori dalle missioni: `SalentoJobs.Meta` |
| `Missions/SalaBet.cs`, `SalaBet.Terminale.cs`, `SalaBet.Diretta.cs` | SalentoBet: giornate, quote e schedine; la macchina con lo schermo a tocco e il biglietto stampato; la diretta e i riquadri in sala. Ha un aspetto suo, da terminale vero, chiesto dall'utente: non portarlo allo stile degli altri menu |
| `Missions/CopioneCalcio.cs`, `Missions/RegiaCalcio.cs` | I filmati di calcio della diretta: il copione (senza Unity) sceglie le inquadrature, la regia ha i due lettori e colora le divise (`Maglie.shader`, stessi conti di `vesti` in `Tools/cameraman.py`). Toccato il copione o i tagli: `python3 Tools/prova_diretta.py`, 0 errori |
| `Missions/` | Missioni da JSON, HUD, marcatori, salvataggi |
| `Editor/` | Menu "Salento": scena, prefab dei monumenti dai modelli |

## Regole per il codice

- **Dati prima del codice**: missioni, luoghi e paesi si cambiano nei JSON. Aggiungi codice solo per un comportamento
  che i dati non possono esprimere, e allora rendilo guidato da un campo JSON. Le armi fanno eccezione: i loro dati
  sono in `Core/Weapons.cs`. Un'impostazione uguale per tutti (fisica, camera) resta nel codice.
- Riusa quello che c'è: `MeshBatcher` per la geometria generata, `SalentoMaterials.Get` per i materiali,
  `TryGetPoi` / `RealMetersBetween` per le posizioni. Niente singleton nuovi o manager "che fanno tutto".
- **Il mondo non è piatto.** I costruttori (`OsmTownBuilder`, `LandmarkBuilder`, campagna...) lavorano "in piano":
  `y` è l'altezza dal suolo e `MeshBatcher` posa tutto sul rilievo quando svuota (`Rilievo.Posa`). Lo stesso fanno
  `PropInstancer.Add` e `Lampioni.Add`. Un oggetto creato a mano (`Instantiate`, `new GameObject`, `Car.Create`,
  `Ped.Spawn`) va messo con `Rilievo.Su(p)` (p in piano) o `Rilievo.A(p)` (appoggiato a terra). Le posizioni che
  `SalentoWorld` dà al gioco (`TryGetPoi`, `GetTownCenter`, `FindFreeSpot`) sono già alla quota vera; dentro i
  costruttori non usarne la `y`. Dentro le mura di Gallipoli e Otranto `Rilievo.Quota` dà lo strato più alto (su un ponte, il ponte; per il suolo sotto: `QuotaStrato`); `QuotaBassa` è il terreno ai piedi
  del muro (riva, moli). Mai scrivere `y = 0` per dire "a terra".
  Vicino a un muro di sostegno controlla `Rilievo.StessoPiano`: un oggetto sul filo resta metà sopra e metà sotto.
- Niente `Find`, `FindObjectOfType` o `GetComponent` dentro `Update`: prendi i riferimenti una volta e tienili.
- Gli strumenti dell'editor vanno in `Scripts/Editor/` con `[MenuItem("Salento/...")]`.
- Testi visibili al giocatore in italiano (o dialetto con traduzione, vedi la skill `salento-missioni`).

## Stile PS2 (vedi `Docs/Salento/STILE.md`)

- `Core/PsxLook.cs` sulla camera principale, aggiunto da `SalentoBootstrap`, con `Resources/Salento/PsxPost.shader`: immagine a 720 righe, morbida, bordi lisciati (l'utente ha voluto il filtro più leggero dei 480 iniziali). L'HUD in OnGUI resta nitido. Non tornare ai 240p della PS1.
- Priorità dell'utente: **prima le meccaniche**, tante cose da fare. Lista di idee (MIT, senza codice): github.com/raduacg/game-mechanics-optimizations.

## Approfondimenti (in questa cartella: leggi quello che serve prima di cominciare)

| Lavoro | File |
|---|---|
| Creare, rinominare o spostare script; campi serializzati; API obsolete; "Missing script" | `trappole-csharp.md` |
| Armi, sparo, bilanciamento; tastiera, mouse, pad | `armi-e-comandi.md` |
| Fisica, percorsi e IA, camera, audio, animazioni, salvataggi, shader, interfaccia, "non si sente", rifinitura | `skill-generiche.md`: dice quale skill generica caricare e cosa cambia qui |

Le skill generiche sono scritte per altri progetti: **le regole di questa skill vincono sempre**, e non si introducono
strumenti che qui non ci sono (Unity CLI, Cinemachine, AudioMixer, Input System, NavMeshAgent) senza chiederlo.

## Prestazioni (l'utente ha chiesto che "giri bene")

- **Draw call**: la geometria generata è già unita per materiale da `MeshBatcher`. I modelli 3D arrivano come una mesh
  sola per luogo: non spezzarli in tanti oggetti.
- **Materiali**: pochi e condivisi (`sharedMaterial`); non creare materiali nuovi per singolo oggetto o a runtime nel loop.
- **LOD**: i modelli esportati hanno `_LOD0` / `_LOD1` e il menu imposta il `LODGroup` (passaggio a LOD1 al 30%
  dell'altezza dello schermo, sparizione sotto l'1%). Per oggetti generati molto numerosi (ulivi, case) valuta di
  saltare i dettagli oltre una distanza, invece di aggiungere LOD a ognuno.
- **Collisioni**: nei modelli importati `MeshCollider` solo su mesh semplici (`_collider`; la geometria generata ha già un `MeshCollider` per blocco, messo da `MeshBatcher`); arredi piccoli senza collisione o con
  `BoxCollider`. Mai collider sulla mesh dettagliata di una chiesa.
- **Texture**: ≤ 256 px per i materiali generati, mipmap attive; negli interni 512, e 2048 x 1024 per i fogli dei cartelli (`props/*_fogli.png`, grandi anche sul telefono). Personaggi: 512 per volti e vestiti di chi parla, 256 per folla,
  rilievi e riflessi (lo impone `PersonaAnimator.LatoTexture` all'importazione, i PNG restano grandi).
- **Instancing**: chi disegna tante copie con `RenderMeshInstanced` passa da `World/Inquadratura.cs` (`Disegna` in `OnEnable`, poi `Zona`, `Vede`, `Scegli`): Unity scarta una chiamata intera, mai una copia, e decidere in `Update` usa la telecamera del fotogramma prima. Chi fa ombra da vicino non si scarta.
- **Copie nascoste**: `NavMeshPath.corners`, `Mesh.vertices`, `Renderer.materials` e simili danno un array nuovo a ogni lettura: si legge una volta e si tiene.
- **OnGUI**: uno script nuovo che disegna scritte mette `useGUILayout = false` in `Awake` ed esce subito se non è `Hud.Adesso`. Non farlo
  in chi cambia `GUI.depth`: l'ordine si decide nel passaggio Layout. Mai `GUILayout`.
- **Allocazioni**: niente `new` di liste o stringhe ogni frame in `Update`/`LateUpdate`; niente LINQ nei percorsi caldi.
- Quando l'utente segnala lag: chiedigli di aprire il **Profiler** (Window → Analysis → Profiler) e dirti cosa pesa
  (CPU: script, fisica, rendering; memoria). Non ottimizzare alla cieca.

## Prima di dire "fatto"

- Rileggi il diff: tipi e metodi devono esistere davvero (cercali con Grep nel progetto), poi compila in batch.
- Se tocchi i dati, lancia il validatore: `python3 Tools/validate_salento.py` dove c'è `python3` (sessioni cloud); sul PC
  dell'utente, con il Python di Blender:
  `"/c/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --python-exit-code 1 --python Tools/validate_salento.py`
- Elenca all'utente cosa controllare in Unity (errori in Console, il comportamento da provare in Play).

## Tenere aggiornato il README

Quando una modifica cambia qualcosa che si vede o si usa (una funzione di gioco nuova, un sistema rifatto, nuovi
paesi o stili di edifici, comandi, requisiti, strumenti in `Tools/`), aggiorna i documenti nello stesso commit.
**Il README resta corto**: è la vetrina, e l'utente lo vuole leggibile. I dettagli vanno nelle pagine in `Docs/Salento/`:

| Cosa cambia | Dove si scrive |
|---|---|
| Una funzione di gioco, il mondo, un modello | `COSA_CE.md`, alla voce giusta: punti corti, uno per cosa |
| Tasti, pad, jet | `COMANDI.md` (nel README solo i tasti principali) |
| File in `Resources/`, script in `Tools/`, menu Salento | `STRUTTURA.md` |
| Autori e licenze di materiale esterno | `CREDITI.md` |
| Numeri (paesi, missioni, veicoli, locali, stazioni), requisiti, una novità grossa | `README.md`: una riga, o il numero giusto |
| Un modello che si vede nelle immagini del README | si rifà l'immagine: `Docs/Salento/anteprime/LEGGIMI.md` |

Nel README niente immagini superate: se il gioco è cambiato, l'immagine si rifà o si toglie.
Le correzioni piccole e i ritocchi senza effetti visibili non vanno scritti da nessuna parte.
Prima di pushare fai `git fetch`: il README a volte viene aggiornato anche da altre sessioni, e va unito con un rebase.
