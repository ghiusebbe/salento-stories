# Com'è fatto il progetto

Pagina del [README](../../README.md), per chi ci mette le mani. Vai a: [cartelle](#cartelle-del-gioco) · [attrezzi](#attrezzi-in-tools) · [menu di Unity](#menu-salento-in-unity) · [controlli](#controlli)

## Cartelle del gioco

```
Assets/Salento/
  Resources/Salento/world.json        ← la mappa: costa, paesi, strade, luoghi
  Resources/Salento/missions/*.json   ← le missioni
  Resources/Salento/towns/<id>.json   ← vie, edifici e costa reali da OpenStreetMap (tutti i paesi)
  Resources/Salento/aeroporto.json    ← la base aerea: pista, edifici, rete, cancelli, posti di guardia, jet (generato da Tools/aeroporto.py)
  Resources/Salento/pista_guerra.json ← la vecchia pista dei bombardieri di San Pancrazio: stato di ogni lastra di cemento, erba e cespugli (generato da Tools/pista_guerra.py)
  Resources/Salento/gym.json          ← le stanze di prova della Gym: pezzi, scritte, misure ed esito atteso (generato da Tools/genera_gym.py); gym_paesino.json è la sua stanza 8, nel formato di towns/; gym_scene.json ha le missioni finte dei suoi totem
  Resources/Salento/rilievo.bytes     ← quote del terreno (generato da Tools/genera_rilievo.py)
  Resources/Salento/suolo.bytes       ← uso del suolo (generato da Tools/genera_suolo.py)
  Resources/Salento/animali/          ← gatto, cane, piccione, pecora e pastore tedesco: forme, mosse e mantelli (generati da Tools/modelli/animali.py e gregge.py)
  Resources/Salento/negozi.json       ← i locali (generato da Tools/genera_negozi.py)
  Resources/Salento/veicoli.json      ← nomi dei veicoli e quanto spesso compaiono parcheggiati
  Resources/Salento/personaggi.json   ← protagonista, vestiti, personaggi delle missioni, folla e corporature
  Resources/Salento/affluenza.json    ← quanta gente e quante auto, per tipo di posto e ora del giorno (si guarda con Tools/prova_affluenza.py)
  Resources/Salento/andature.json     ← i modi di camminare: clip e velocità vere (generato da Tools/andature_100style.py; chi li usa è scritto in personaggi.json)
  Resources/Salento/gesti.json        ← i gesti: chi parla, chi ascolta, cenni, come si sta fermi e in posa (generato da Tools/gesti_rocketbox.py)
  Resources/Salento/facciate.json     ← texture delle facciate delle case comuni
  Resources/Salento/palazzi.json      ← i condomini: da che altezza una casa lo diventa, stili, colori di muri, balconi e tende
  Resources/Salento/Palazzo.shader    ← facciate con le finestre che si accendono di notte (condomini e Palazzo di Vetro)
  Resources/Salento/audio.json, frasi_salento.json ← suoni, radio e frasi dei passanti
  Resources/Salento/briscola.json     ← tavoli di briscola: dove stanno, chi ci gioca e quanto è bravo, che cosa dice e con che faccia (umori); posa_carte.json è la posa di chi sta seduto (Tools/posa_carte.py)
  Resources/Salento/patrunu.json      ← il gioco del patrunu: tavoli, compagni (quanto sono bravi, quanta sete hanno, quanto reggono), battute e facce (umori), dove ci si sveglia
  Resources/Salento/Carte/            ← il mazzo napoletano, le banconote e il quaderno in un foglio solo (Tools/genera_carte.py), carattere della penna
  Resources/Salento/slot.json         ← la slot: puntate, simboli, quanto pagano e quanto escono, ordine sui rulli (poi Tools/genera_slot.py rifà le figure)
  Resources/Salento/cavalli.json      ← la corsa dei cavalli: nomi, quote, colori delle casacche, puntate (le figure le fa Tools/corsa_cavalli.py)
  Resources/Salento/radio.json        ← le stazioni radio: nome, genere, logo (Hud/<logo>.png, se manca la ruota scrive il nome), cartella dei brani in Radio/, chi parla. Da 3 a 7: "spenta" la aggiunge il gioco
  Resources/Salento/telefono.json     ← il telefono: chi c'è in rubrica e da quando, prezzi, che cosa risponde, facce di chi chiama
  Resources/Salento/messaggi.json     ← i messaggi sul telefono: testi provvisori, seguono la storia; nessun codice li legge ancora
  Resources/Salento/auto_commissione.json ← le auto che cerca Don Mimmo: fra che prezzi, in quanti paesi, premi (quanto vale ogni mezzo: "valore" in veicoli.json)
  Resources/Salento/cavallo_di_ritorno.json ← i padroni delle auto rubate: che cosa dicono, chi paga e chi no, chi si portano, quanto pagano, quante auto hanno il localizzatore, ore di quarantena
  Resources/Salento/tassista.json     ← il tassista abusivo: clienti (chi, a che ora, da dove, che cosa li spaventa, mancia, battute), posti di Lecce, tariffe, il tassista vero
  Resources/Salento/parcheggi.json    ← la guerra dei parcheggi: dove sono, chi li tiene e chi ci metti tu, prezzi, incassi, ogni quanto arrivano i guai, battute
  Resources/Salento/case.json         ← le case da comprare: luogo, prezzo, porta, posto auto, e fino a che ora si dorme
  Resources/Salento/video_calcio.json ← che cosa si vede in ogni filmato di calcio della sala (lo scrive Tools/video_calcio.py)
  Resources/Salento/barbiere.json     ← il barbiere: tagli e barbe con nome, prezzo e attrezzo, e quello che dice Mesciu Rafeli
  Resources/Salento/Tagli/            ← i capelli e le barbe che Uccio porta (li scrive Tools/tagli_in_gioco.py)
  Resources/Salento/rapine.json       ← le rapine: i negozi, chi sta alla cassa e che cosa dice, quanti soldi e ogni quanto escono, l'allarme, il passamontagna, le telefonate della nonna
  Resources/Salento/segnali.json, stemmi_veicoli.json, pose_mare.json ← cartelli e scritte a terra (Tools/genera_segnali.py), dove va lo stemma su ogni veicolo (Tools/posa_stemmi.py), pose dei bagnanti (Tools/bagnanti.py): generati, non si toccano a mano
  Resources/Salento/Interno.shader    ← interni (casa, tabacchi, ferramenta, alimentari, radio, caserma, negozio di vestiti, sala slot, officina): luci e ombre già dipinte nella stanza (le calcola Tools/modelli/luce_cotta.py; nella caserma e nei negozi di vestiti luce_mappa.py, in un'immagine, con rilievo e riflessi)
  Resources/Salento/Maglie.shader     ← i colori delle squadre sulle divise dei filmati di calcio della sala (stessi conti di "vesti" in Tools/cameraman.py)
  Resources/Salento/PsxPost.shader    ← l'effetto immagine in stile PS2
  Resources/Salento/Hud/              ← icone delle armi e dei tasti, figure della missione fallita e compiuta, caratteri, radar e quadranti della HUD, cornice dei menu, ruote delle armi e della radio, telefono con facce e sfondi, logo e dipinti d'avvio (crediti in LEGGIMI.md)
  Resources/Salento/Props/            ← arredi e oggetti ripetuti in JSON leggero (alberi, vetrine, serrande, interno dell'officina)
  Resources/Salento/fontane.json      ← pianta e acqua delle fontane vere dei paesi (lo scrive Tools/modelli/fontane.py)
  Resources/Salento/targhe.png, targhe.json ← disegni delle targhe (Tools/genera_targhe.py); targhe_veicoli.json dice dove vanno su ogni veicolo
  Resources/Salento/VeicoliLontani/   ← auto semplificate che si vedono oltre i 40 m (generate da Tools/veicoli_lontani.py)
  Resources/Salento/VeicoliPezzi/     ← i pezzi dell'officina su misura per ogni auto (generati da Modelli/tuning.py: scegli, poi esporta)
  Resources/Salento/VeicoliVernici/   ← le verniciature dell'officina adattate a ogni auto (generate da Modelli/verniciature.py: esporta)
  Resources/Salento/Pubblicita/       ← cartelloni (generati da Tools/genera_pubblicita.py)
  Resources/Salento/Landmarks/        ← modelli 3D dei monumenti (<id del luogo>.prefab)
  Resources/Salento/Veicoli/, Personaggi/, Persone/ ← veicoli (Modelli/veicoli.py) e personaggi CC0/MIT
  Icona/               ← icona dell'app: il logo su fondo trasparente
  Scripts/Core/       personaggi, veicoli, barche, armi, polizia, IA, comandi, telecamera, stile PS2, livello Cellulare (Cellulare.cs), comandi a tocco (Tocco.cs)
  Scripts/World/      generatori: terra e mare, paesi, campagna, monumenti, arredi, traffico, pedoni, NavMesh
  Scripts/Missions/   gestore missioni, marcatori, HUD, minimappa, attività, radio, salvataggio
  Scripts/Geo/        lettura di world.json e proiezione delle coordinate
  Scripts/SalentoBootstrap.cs         avvio della scena "Salento" e punto di partenza
  Scripts/Editor/     menu "Salento" in Unity
Modelli/               file .blend, script dei veicoli (veicoli.py; interni e vetri di auto, furgoni, camion, bus e Ape in abitacolo.py) e arredi CC0
Docs/Salento/          storia, missioni, modelli, stile, modding, workflow, roadmap (a che punto siamo), copione e voci
```

## Attrezzi in `Tools/`

```
  semafori.py           mette i semafori agli incroci veri (da OpenStreetMap)
  fondi_aerea.py        asfalto o pietra nelle vie del centro, dal colore della foto aerea (sorgenti/fondi_aerea.json): prima di viabilita.py
  viabilita.py          sensi unici, limiti, ZTL, svolte vietate, strisce e cartelli veri (rifà anche i semafori); --mappa disegna il paese
  isole.py              isole delle rotatorie, spartitraffico e isolette agli incroci, ricavate dai sensi unici (correzioni in sorgenti/isole.json): dopo viabilita.py; --foto li disegna sulla foto aerea
  rotatorie.py          rotatorie vere sulle strade fra i paesi (elenco in sorgenti/rotatorie.json, serve shapely) -> rotatorie.json; dopo: bordi_strade.py, segnali_strade.py, genera_minimappa.py, bordi_strade.py. --prova: dove ce ne starebbe una
  correggi_vie.py       sposta i punti di vie che OSM dà storti e che finirebbero contro un muro vero, coi loro cartelli, e allunga quelle tagliate al bordo del paese fino alla strada fra i paesi (sorgenti/vie.json): dopo viabilita.py; poi isole.py, terrapieni.py, bordi_strade.py e segnali_strade.py con --solo-attacchi
                        (le regole dei segnali minori, delle targhe e della vernice a terra sono in segnali_minori.py)
  segnali_strade.py     cartelli, vernice e delineatori delle strade fra i paesi (segnali_strade.json)
  rete_paesi.py         quale paese si raggiunge da ogni uscita e a quanti km veri: lo usano i cartelli di direzione
  guarda_segnali.py     disegna dall'alto la segnaletica di un punto qualsiasi, per controllarla
  genera_segnali.py     disegna i cartelli stradali, le scritte a terra, le lettere delle targhe e i cartelli d'inizio e fine paese
  forme_terra.py        divide in triangoli frecce e scritte a terra (dal foglio segnali_terra.png), lo chiama genera_segnali.py
  validate_salento.py   controlla mappa, missioni, veicoli, personaggi e i dati delle attività
  controlla_dialetto.py controlla il dialetto delle battute: missioni, telefono, passanti e attività (tavoli di carte, tassista, parcheggi, rapine, cavallo di ritorno)
  controlla_dialoghi.py segnala le battute da rileggere (skill salento-dialoghi); controlla_storia.py mette in fila la storia (skill salento-storia)
  genera_copione.py     rifà il copione di doppiaggio (Docs/Salento/COPIONE_DOPPIAGGIO.md) dalle missioni e dai file delle attività
  compila_csharp.py     compila il C# del gioco senza aprire Unity e dice gli errori, come la Console (sessioni cloud e GitHub); prima librerie_unity.sh
  piazze_anello.py      segna le piazze che OSM disegna come contorno, così il traffico non ci gira attorno: dopo viabilita.py
  prova_affluenza.py    quanti passanti e quante auto ci sono a ogni ora in un paese, in tabella e in mappa, coi conti veri del gioco, senza Unity (prova_affluenza.cs); prima librerie_unity.sh
  prova_traffico.py     fa girare auto finte sulla rete vera con le regole del gioco e conta urti e blocchi, senza Unity (prova_traffico.cs); prima librerie_unity.sh
  prova_diretta.py      monta migliaia di dirette dei virtualini col copione vero e controlla gol, colori delle maglie e versi, senza Unity; --film ne fa un mp4
  librerie_unity.sh     scarica le librerie di Unity e un compilatore per compila_csharp.py (una volta per sessione cloud; niente licenza)
  scrivi_prefab.py      prefab di un monumento senza aprire Unity (sessioni cloud)
  fotocamera_foto.py    misure di un edificio dalle foto, senza errori di prospettiva
  pilota_moto.py        anteprima di chi guida sulle moto: sella, mani sulle manopole, piedi sulle pedane
  controlla_aerea.py    confronta modelli e chiese con le foto aeree della Regione
  preview_map.py        disegna lo schema Docs/Salento/mappa_anteprima.png (paesi e luoghi delle missioni)
  osm_download.py       scarica un'area da OpenStreetMap
  osm_to_salento.py     la converte per il gioco (+ case generate dove mancano)
  preview_town.py       disegna la pianta di un paese importato
  anteprima_missione.py distanze, tempi dei timer e mappa dei punti di una missione (porti agganciati alla riva come in gioco); avvisa se un punto cade dentro una casa o in mare
  tempi_strada.py       tempo in auto fra due punti per le strade del gioco, vie di paese comprese (lo usa anteprima_missione.py)
  anteprima_modello.py  (con Blender) viste di un modello (col fossato aperto, se il luogo ha `scavo`; con `arredi` anche alberi e muretti, con `acqua` o `acqua=notte` la fontana che scorre, con `interno` lampade e gente di un locale in cui si entra) e confronto in scala con gli altri
  anteprima_fontana.py  l'acqua del campo `fontana` in quelle viste, con le stesse formule di World/Fontana.cs e Fontana.Coppe.cs
  foto_interni.py       (con Blender) foto da appendere negli interni: i personaggi del gioco in posa (squadra, partita, nozze, uliveto...)
  figure_interni.py     fogli dei disegni di un interno: foto, calendario, listino, insegne dei giochi (li usa Modelli/interni.py)
  linea_sportelli.py    (con Blender) legge sul modello la linea degli sportelli e controlla come si aprono
  negozi_auto.py        nomi storpiati automatici per le attività vere di un paese (negozi_<paese>.json)
  negozi_overture.py    bar, locali e negozi veri che OpenStreetMap non ha, da Overture Maps
  genera_negozi.py      mette i locali al loro posto e prepara le insegne (tutti i negozi_*.json)
  genera_pubblicita.py  disegna i cartelloni da pubblicita.json
  costa_osm.py          costa della terraferma da OpenStreetMap (natural=coastline) per world.json
  punte.py              punte di costa a misura vera attorno a un luogo fuori dai paesi, come le torri di Porto Cesareo (sorgenti/punte.json): dopo costa_osm.py e genera_suolo.py
  modelli_in_corso.sh   chi sta facendo quale modello 3D: guarda tutti i rami su GitHub e segnala i doppioni
  genera_icone_mappa.py foglio delle icone delle mappe (da Tools/sorgenti/icone_mappa/)
  genera_minimappa.py   disegna la minimappa (coi colori della mappa grande, World/Carta.cs) e salva le curve di strade e ferrovia (strade.json); quelle già tracciate restano ferme
  strade_nuove.py       traccia le strade aggiunte in world.json, con incroci, bivi, ponti e passaggi a livello (lo usa genera_minimappa.py)
  bordi_veri.py         muretti e guard-rail veri lungo le strade fra i paesi, da OpenStreetMap e DBT Puglia (Tools/sorgenti/bordi_veri.json)
  bordi_strade.py       li riporta sulle strade del gioco e completa dove le mappe non dicono niente (dopo genera_minimappa.py)
  ferrovia.py           fa posto a binari e stazioni nei paesi importati, scali e tronchini compresi (dopo ogni reimportazione di un paese)
  proiezione.py         da coordinate vere a coordinate di gioco, la stessa formula di GeoProjection.cs
  genera_cartelli.py    cartelli delle superstrade e loro posizioni (cartelli.json): dopo genera_minimappa.py se cambiano le strade
  porti.py              riva vera e porti dei paesi di mare: scogli, spiagge, banchine, pontili, barche, fanali (dati in Tools/sorgenti/porti.json)
  archi_ferrovia.py     archi dei ponti dove una strada passa sotto la ferrovia (li scrive in strade.json)
  terrapieni.py         città chiuse da mura, con fossato, ponti e porte, e la strada sulle arcate di Gallipoli (Gallipoli e Otranto vecchie), e piazze e vie su più livelli (Tuglie, Via Roma e Piazza Umberto I a Casarano, attorno al castello di Ugento) e lungomari sopra il muro della riva (Santa Maria al Bagno, piazza Malta e lungomare Marconi a Gallipoli, Leuca, Otranto, San Foca, Torre San Giovanni), anche a più piani uno sopra l'altro (porto di Castro), le cave di Melpignano coi blocchi accatastati, e il canale di Torre San Giovanni coi suoi ponti, e i due viadotti della tangenziale di Otranto, e gli scogli bassi senza muro alla quota vera (Torre Colimena, "rivaVera"); Tools/sorgenti/terrapieni.json: dopo porti.py, prima di genera_rilievo.py
  aeroporto.py          pianta della base aerea di Galatina dai dati veri (Tools/sorgenti/aeroporto): aeroporto.json e la sagoma del luogo
  pista_guerra.py       la vecchia pista di San Pancrazio: con --foto legge le lastre dalle ortofoto (Tools/sorgenti/pista_guerra), senza argomenti scrive pista_guerra.json, le texture del cemento e la sagoma del luogo
  genera_gym.py         le stanze di prova (GYM.md): gym.json, gym_paesino.json, le texture a quadretti e la pianta per il radar
  anteprima_gym.py      le stesse stanze in 3D e le loro foto (Blender)
  livree_nitide.py      livree di Gazzella, Pantera, ambulanza, taxi e Vigili del Fuoco ridisegnate a forme piene (poi Modelli/veicoli_esterni.py -- <id>)
  avieri_divisa.py      divisa mimetica degli avieri, ridipinta su quella dei carabinieri
  pompieri_texture.py   tuta ed elmo dei Vigili del Fuoco (nero, e rosso per il caposquadra), ridipinti sul pompiere di Microsoft Rocketbox
  sposa_vestito.py      vestito bianco della sposa di Tuglie, ridipinto su quello di una passante
  banda_personaggi.py   musicisti della banda (bandista_01..04.fbx), dai carabinieri senza fondina, radio e pistola
  casarano_vestiti.py   divisa della banda e del capobanda, e i gilet dei due calzolai di Casarano
  genera_rilievo.py     quote vere del terreno (rilievo.bytes): rilanciarlo se cambiano costa, paesi, luoghi, strade o mura
  costa_vera.py         altezza vera della prima fascia di costa dalla Carta Tecnica (Tools/ctr_cache/costa.npz): la usa genera_rilievo.py per le scogliere fuori dai paesi
  quote_vie.py          quote vere di vie, case e muri di un paese dal DBT della Regione Puglia (Tools/dbt_cache/<paese>_quote.json, tutti i paesi; a Torre Colimena con --carta, solo le quote confermate dalla Carta Tecnica; con --riva anche scogli, spiagge e moli in <paese>_riva.json): se il file c'è, genera_rilievo.py lo usa
  monumenti.py          la forma vera di ogni monumento (statua, busto, croce, caduti...) da OpenStreetMap; lo usa dettagli_citta.py
  natura_paesi.py       verde vero dentro un paese, albero per albero, con spiagge, scoglio, sentieri e scalinate (Leuca, le sei marine e Melpignano): sempre per ultimo, dopo viabilita.py; dove i colori ingannano, zone a mano in Tools/sorgenti/natura_zone.json (--solo-zone)
  genera_suolo.py       uso del suolo vero (suolo.bytes: colture, incolti, pinete, macchia, spiagge, roccia) dal DBT della Regione Puglia; --solo-pinete rifà solo i boschi messi a mano (Porto Selvaggio)
  modelli/spiaggia.py   ombrelloni, lettini, chioschi, cabine e tutto quello che c'è sulle spiagge, più la texture della sabbia (li posa World/Lidi.cs)
  modelli/cava.py       la texture della parete di cava (Melpignano), senza Blender
  modelli/scolpire.py   statue e rilievi senza Blender: forme fuse, lisciate e sfoltite, con le ombre delle pieghe
  modelli/leuca_monumenti.py  colonna, portico, croci e colonna romana di Leuca, senza Blender
  modelli/leuca_papa.py  la statua di papa Benedetto XVI a Leuca, senza Blender
  modelli/lecce_mosaico.py  il mosaico della lupa in Piazza Sant'Oronzo, senza Blender
  modelli/leuca_faro.py  il faro di Leuca, senza Blender
  modelli/leuca_cascata.py  cascata e scalinate di Leuca, senza Blender: modello, acqua, livelli del terreno e piante (l'acqua la muove World/Cascata.cs)
  modelli/livelli.py    attrezzi per i paesi su più livelli, senza Blender: gradini, muri a filari, parapetti e facce fra un livello e l'altro; li usano casarano_scalinate.py e ugento_muri.py
  fontane.py            mette nei paesi le fontane vere di sorgenti/fontane/fontane.json (con --controlla dice solo che cosa c'è attorno); lo usa dettagli_citta.py
  modelli/fontane.py    (con Blender) le 43 fontane vere e la fontanina dell'Acquedotto: modelli in Props/ e acqua in fontane.json (le posa World/Fontana.Paesi.cs); statue in modelli/statue_fontana.py
  genera_texture_fontane.py  pietre, tessere, mosaici, foglie d'acanto, alghe, bronzo e ringhiere delle fontane
  modelli/arbusti.py    oleandri, lentischi e palme nane leggeri per aiuole e giardini, senza Blender
  modelli/caserme.py    caserme dei Carabinieri, commissariati e Vigili del Fuoco, senza Blender: modelli in Props/caserma_*.json e i loro luoghi in world.json, da sorgenti/caserme.json (--disegni rifà anche insegne e facciate, con caserme_disegni.py); dopo: stacca_case.py, bordi_strade.py --solo-varchi, segnali_strade.py --solo-attacchi
  modelli/confine.py    cantiere eterno, recinzioni e cartelli del confine della mappa, senza Blender (li posa World/Confine.cs lungo la linea `confine` di world.json)
  fbx_modello.py        rifà forme e colori di un modello dentro il suo FBX, senza Blender: nomi e prefab restano gli stessi
  togli_pezzo_fbx.py    toglie o accorcia un pezzo dentro un FBX, senza Blender
  guarda_interno.py     (con Blender) una stanza di Props vista come nel gioco, da un punto a scelta
  modelli/ferramenta.py (con Blender) l'interno della ferramenta di Galatina (la monta World/StanzaFerma.cs); etichette e cartelli: ferramenta_texture.py
  modelli/barbiere.py (con Blender) il salone del barbiere di Galatina (--in-mano: forbici e macchinetta); mantella (stoffa simulata): barbiere_mantella.py; cartelli, foto e piastrelle: barbiere_texture.py
  barbiere_divisa.py    la giacca chiara di Mesciu Rafeli, dalle texture di un anziano della folla
  prova_barbiere.py     (con Blender) Mesciu Rafeli che taglia, con gli stessi conti di Missions/Barbiere.Scena.cs: numeri e immagini
  modelli/putea.py (con Blender) l'interno dell'alimentari di Nardò (lo monta Missions/Tabacchi.cs); etichette, cibi, legno e iuta: putea_texture.py
  modelli/radio.py, caserma.py, boutique.py, uvs.py (con Blender) gli interni di Radio Grecìa, della caserma di Galatina, del negozio Cielo e della catena Uvs (li monta World/StanzaFerma.cs); disegni: <nome>_texture.py; luce_mappa.py (luce, rilievo e riflessi) e stoffa.py (bandiere e tende che cadono davvero)
  modelli/varianti.py           la stessa stanza con altri colori e cartelli, senza rifarla (gli Uvs Kids): scrive Props/<variante>.json
  modelli/finiture.py   i pezzi che rendono definito un interno: grane di legno, vernice e tessuto (finiture_texture.py), spigoli smussati, prese, interruttori, cavi, maniglie, orologi
  nitidezza_interni.py  quanto sono definite le texture di una stanza e dove resta la tinta piatta
  modelli/ingressi.py   (con Blender) porte, ante e cornici dei posti in cui si entra dalla strada (le monta World/StanzeVere.cs)
  modelli/apri_stanze.py  toglie la parete della porta agli interni (Props/*_interno.json), senza Blender; lo richiamano gli script degli interni
  modelli/palazzi.py    facciate, insegne e pezzi dei condomini (balconi, tende, panni, condizionatori...), senza Blender: li monta World/OsmTownBuilder.Palazzi.cs
  andature_100style.py  i modi di camminare e di stare fermi dal dataset 100STYLE, senza Blender: li scarica, sceglie il giro migliore, li porta sul nostro scheletro e scrive clip e andature.json
  gesti_rocketbox.py    i gesti dei dialoghi e il modo di stare fermi dalle animazioni di Microsoft Rocketbox, senza Blender: sceglie il pezzo più calmo, scrive clip, gesti.json e gli stati di Personaggio.controller
  sale_scende.py        le mosse di chi sale e scende dall'auto, con mani e piedi agganciati allo sportello: clip Entra_Auto, Esci_Auto e _Destra, e gli stati del controller
  anteprima_sale_scende.py  le stesse mosse su un'auto vera, in immagini (Blender)
  prende_lancia.py      le mosse di chi prende la lancia dall'autopompa e la ripone (clip Prende_Lancia, Ripone_Lancia); tempi e percorsi li legge da Core/PrendeLancia.cs
  prova_tubo.py         il tubo del naspo mosso dal codice vero (Core/Tubo.cs), senza Unity: quanto si piega, quanto si allunga, e un disegno della passeggiata
  prova_volante.py      volante e mani di chi guida mossi dal codice vero (Core/GiroVolante.cs), senza Unity: le mani non si incrociano, non si staccano insieme e non saltano
  spinge_porta.py       Uccio che spinge una porta, con gli stessi conti del gioco: controlla che il palmo resti sull'anta e che il corpo non la tocchi
  cade_avanti.py        la caduta in avanti di chi è colpito alle spalle: clip e stato dell'animatore (--prova per guardarla); con "rialzati" la mossa di chi si rialza da faccia in giù
  prova_fantoccio.py    i corpi che cadono coi conti veri (Core/Fantoccio.Conti.cs), senza Unity: spari, auto, scale, muro, scoppio, e chi si rialza; quanto entrano nel suolo, se tremano, quando si fermano
  prova_movenze.py      Uccio e i passanti che corrono, frenano, salgono le scale, prendono colpi e spallate coi conti veri (Core/Movenze.Conti.cs), senza Unity: piedi nel suolo, scatti del bacino, vertici prima e dopo
  prova_abitudini.py    il fiatone, l'equilibrio, la schiena al muro, la mano per il sole coi conti veri (Core/Abitudini.Conti.cs), senza Unity: mani che arrivano, polsi, corpo nel muro
  prova_in_viaggio.py   chi sta in auto coi conti veri (Core/InViaggio.Conti.cs), con Blender: busto e testa mentre l'auto va, passeggero, gomito fuori; --controlla su tutte le auto, o i fotogrammi di una
  prova_arnesi.py       chi spazza, suona la chitarra, sta in panchina, cammina col bastone o con la spesa, coi conti veri (Core/Arnese.Conti.cs), senza Unity: mani che arrivano, polsi, scatti; con --suono scrive la musica della chitarra in un wav
  prova_animali.py      stormo di piccioni, cane al guinzaglio e gatto coi conti veri (Core/Stormo.Conti.cs, Cane.Conti.cs, Bestia.Conti.cs), senza Unity; con --suoni scrive i versi (Core/VersiAnimali.cs) in wav
  prova_gregge.py       pecore e cane da pastore coi conti veri (Core/Gregge.Conti.cs), senza Unity
  stati_seduto.py       gli stati "Siede" e "SiedeParla" nell'animatore dei personaggi
  modelli/arnesi.py     le cose di chi vive in paese: scopa, bastone, chitarra con la custodia, sedia impagliata, buste della spesa
  modelli/animali.py    gatto, cane e piccione del gioco dai modelli di Modelli/animali_esterni: forme, mantelli e mosse (Resources/Salento/animali/)
  modelli/gregge.py     pecora e pastore tedesco, come sopra
  mangia_panino.py      Uccio che compra panino, pasticciotto o caffè e se lo manda giù, o se lo fa a casa con la moka, con gli stessi conti del gioco: controlla che le mani ci arrivino e non passino nel bancone
  anteprima_prende_lancia.py  le stesse mosse accanto all'autopompa vera, in immagini (Blender)
  corporature.py        le corporature di passanti, scagnozzi e carabinieri, senza Blender: la differenza fra due corpi MakeHuman portata sui vestiti come forma dell'FBX (Corpo_*), con pancia e grosso tarati su misure di persone vere (VERE); si rilancia dopo aver rifatto un passante
  anziani.py            gli anziani (passanti, nonna Tetta, zia Filomena, za' Nunziata, donna Cesira, cummare Ndata, mesciu Chiccu), in Blender: la testa di un modello vecchio davvero (Sketchfab, voci "teste" di folla_salento.json) fusa col collo di un corpo Rocketbox, bocca che si apre coi denti, occhiali rifatti, corpo da anziano, scarpe basse, gonna più lunga; dopo genera_folla_rocketbox.py e prima di corporature.py
  modelli/presidente.py la foto del Presidente della Repubblica per gli uffici pubblici: monta testa e vestito, sposta i lineamenti, mette occhiali e bandiere e scatta (python3, chiama Blender)
  anteprima_andature.py li fa vedere coi personaggi del gioco, con Blender: foglio di pose o video, col pavimento che scorre alla velocità vera
  bagnanti.py           la gente in costume delle spiagge, senza Blender: corpi MakeHuman (corpo_makehuman.py) sullo scheletro e sotto le teste dei passanti (fbx_corpo.py), pose da mare e figure leggere per chi è lontano
  altezze_dbt.py        sagome degli edifici e una prima altezza per isolato dal DBT Puglia (cache in Tools/dbt_cache)
  riempi_isolati.py     rimette le case vere che mancano (isolati del DBT rimasti vuoti, al bordo del paese o coperti da case inventate)
  altezze_ctr.py        altezza vera di ogni casa dalla Carta Tecnica Regionale 1:5.000, dividendo gli isolati dove cambia (estratti in Tools/ctr_cache); con --curve le curve di livello, per i pendii senza vie né case; con --mancanti solo le case rimaste senza misura
  stacca_case.py        divide le case della mappa che entrano in parte sotto il modello di un luogo (Piazza Salandra a Nardò, Piazza Duomo a Lecce, campanile di Otranto, Sogliano, Noha; con --strisce anche i capi delle case dietro gli spigoli di una facciata larga): dopo altezze_ctr.py
  altezze_foto.py       corregge l'altezza delle case dove la carta sbaglia, con le misure prese su una foto (Tools/sorgenti/altezze_foto.json): dopo altezze_ctr.py
  tavola_disegno.py     legge un disegno di veicolo: calibrazione delle viste, griglia (in pixel e in metri), contorni, linee seguite sul tratto, vetri, e confronto delle sagome col modello
  foto_veicolo.py       misura un veicolo da foto vere quando il disegno non c'è: da dove è stata scattata ogni foto, viste raddrizzate, larghezze, e quanto il modello ci combacia
  foto_simmetria.py     misura auto, furgoni, camion e trattori da 4-8 foto dello stesso mezzo, usando i pezzi uguali a destra e a sinistra
  officina_viste.py     render di controllo di un veicolo dell'officina: viste con sole e ombre, viste dritte, un colore per pezzo, triangoli (con Blender)
  sagome_coincidenza.py    quanto un modello combacia col disegno (percentuale per vista e immagini rosso/blu)
  confronta_modelli.py  confronta un veicolo dell'officina con quello della serie (sagome, distanza delle superfici zona per zona, misure nello stesso punto, triangoli; con Blender)
  modelli/              script per Blender dei monumenti (FBX in Resources/Salento/Landmarks) e degli arredi (Resources/Salento/Props)
  genera_carattere.py   disegna il carattere del gioco, Salento Tufo, dalle lettere del logo (SalentoTufo.ttf)
  terminale_salentobet.py  la macchina del terminale SalentoBet, in Blender: telaio, stampante, biglietto, simboli (Resources/Salento/Hud)
  genera_hud.py         cornici a tamburello del radar e dei menu, lettere in rilievo, quadranti, icone delle armi e dei tasti, figure della missione fallita e compiuta, ruote da 4 a 8 spicchi, archi dei colpi (Resources/Salento/Hud)
  genera_telefono.py    il telefono di Uccio e di Gino: corpo, icone, facce tonde, sfondi (Resources/Salento/Hud)
  genera_tocco.py       i pulsanti dei comandi a tocco: disco, anello, pomello della leva e un simbolo per pulsante (Resources/Salento/Hud/tocco.png)
  ritratti_telefono.py  (con Blender) fotografa il volto dei personaggi per il telefono
  barbe_capelli.py      (con Blender) tagli e barbe di Uccio, quelli del barbiere, in Modelli/barbiere/: viso rasato, cranio, peli dipinti e ciocche
  anteprima_barbe.py    (con Blender) li fa vedere addosso a Uccio, dai file scritti: un taglio e una barba per riquadro
  pettorine.py          (con Blender) dipinge sui vestiti la pettorina dei parcheggiatori e la divisa del vigile
  vestiti_uccio.py      (con Blender) i vestiti di Uccio a pezzi: sopra, pantaloni, scarpe e giacche, dai corpi Rocketbox. Poi vestiti_fit.py (tagli della maglietta), vestiti_colori.py (colori), cappelli_occhiali.py, magliette.py (stampe); si guardano con anteprima_vestiti.py
  vestiti_strati.py     (con Blender) che cosa nascondere e far rientrare della maglia sotto ogni giacca, perché non si compenetrino; --prova conta i punti fuori in 22 pose
  stemmi_radio.py       i loghi delle stazioni radio, in smalto come gli stemmi delle marche (Resources/Salento/Hud)
  icone_armi.py         (con Blender) fotografa un modello d'arma per la sua icona
  granata_icona.py      (con Blender) la granata, con le stesse misure di Core/Granata.Forma.cs che la costruisce nel gioco, per la sua icona e le anteprime
  genera_effetti.py     texture di fumo, fuoco, esplosione, lampo dello sparo, scintille e acqua delle fontane (Resources/Salento/Effetti)
  sagome_da_proiezioni.py  profili di una carrozzeria da un disegno in proiezione ortogonale (per Modelli/officina)
  genera_texture_suoli.py  strade, pavimenti, muretti a secco, tufo, pietra leccese, tetti e prato, con il rilievo
  genera_calendario_officina.py  disegna il calendario appeso nell'officina (texture props/off_calendario.png)
  veicoli_lontani.py    versione leggera di ogni veicolo, da rilanciare quando se ne rifà uno (Blender)
  controlla_abitacolo.py cerca i buchi negli interni delle auto, guardando attraverso i vetri e da seduti (Blender)
  posto_guida.py        calcola dove sta seduto chi guida un'auto e lo scrive in veicoli.json (Blender)
  gira_volante.py       chi guida mentre gira il volante, in un foglio o in una gif, e controllo che le braccia non si tocchino su nessun mezzo (Blender)
  foto_auto.py          foto di controllo delle auto, verniciate e come le disegna Unity (Blender)
  texture_veicoli.py    tira fuori le texture chiuse nell'FBX di un veicolo rifatto e le ricollega, senza aprire Unity (Blender)
  stemmi.py             disegna gli stemmi delle marche senza IA: cromo, smalto e rilievo (Resources/Salento/Marche)
  stemma_stormo.py      stemma del 69° Stormo col dodo, per l'aeroporto (poi si rilancia Tools/modelli/aeroporto.py)
  insegne_vere.py       le insegne dei negozi come le farebbe un artigiano, una funzione l'una (Blender)
  insegne_vere_giro9.py, _giro10, _giro11, _giro12, _giro13, _giro14, _giro15, _giro16, _giro17, _giro18, _giro19, _giro20, _giro21, _giro22, _giro23, _giro24, _giro25, _giro26, _giro27, _giro28, _giro29, _giro30, _giro31, _giro32, _giro33, _giro34, _giro35, _giro36, _giro37, _giro38, _giro39, _giro40, _giro41, _giro42, _giro43, _giro44, _giro45, _giro46, _giro47, _giro48, _giro49, _giro50, _giro51, _giro55, _giro56, _giro57, _giro58, _giro59, _giro60, _giro61, _giro62, _giro63, _giro64, _giro65, _giro66, _giro67, _giro68, _giro69, _giro70, _giro71, _giro72, _giro73, _giro74, _giro75, _giro76, _giro77, _giro78, _giro79, _giro80, _giro81, _giro82, _giro83, _giro84, _giro85, _giro86, _giro87, _giro88, _giro89, _giro90, _giro91, _giro92, _giro93, _giro94, _giro95, _giro96   le ultime 1624, da tutti i paesi: le nuove si aggiungono nell'ultimo
  insegne_vere_galatina.py, _lecce, _costa, _paesi   le altre, divise per zona
  insegne_sagome.py     sagome, colori e montaggi già pronti per scriverne una in poche righe
  insegne_rapide.py     gli stessi in forma ancora più corta: dischi, facce, tazze, targhe (da Casarano in poi)
  insegne_officina.py   i pezzi con cui sono fatte: legni e metalli fotografati, lettere tagliate, cassonetti, led, tende, minuteria
  insegne_materiali.py  scarica le foto dei materiali da Poly Haven (CC0), elenco in sorgenti/insegne/materiali.json
  insegne_blender.py    i pezzi con cui sono fatte: legno, marmo, pietra, maiolica, neon, cassonetto, lettere e figure (scritte da lettere.py)
  insegne_prove.py      le disegna quattro alla volta, le affianca in un foglio, cerca spigoli storti e misura il muro del negozio
  insegne_installa.py   le mette nel gioco, col loro .meta, e copia quelle delle catene in tutti i loro negozi
  insegne_elenco.py     quali negozi hanno l'insegna disegnata, quante sedi ha ogni catena e quali conviene fare adesso (Docs/Salento/INSEGNE.md, si rifà da solo)
  sorgenti/insegne/catene.json  i marchi con più sedi: stesso nome e stessa insegna dappertutto
  loghi_paesi.py        i loghi dei paesi fatti senza IA: lettere scolpite, bordo e contorno (Resources/Salento/Loghi)
  loghi_figure.py       i disegnini accanto al nome (torri, faro, lanterna, maschera...), in Tools/sorgenti/loghi (Blender)
  posa_stemmi.py        misura dove attaccare gli stemmi su ogni veicolo, da rilanciare quando se ne rifà uno (Blender)
  genera_carte.py       compone il foglio delle carte da briscola dalle scansioni in Tools/sorgenti/carte, con le banconote della Banca Impopolare Pugliese e il quaderno
  soggetti_banconote.py  fotografa i monumenti del gioco per le banconote (Blender), poi genera_carte.py li incide
  simboli_slot.py       i sei simboli della slot, modellati e fotografati (Blender), in Tools/sorgenti/slot
  genera_slot.py        tutte le figure della slot in un foglio: rulli, arco di luminarie, premi, cifre (legge slot.json)
  corsa_cavalli.py      la corsa dei cavalli: fotografa cavalli, fantini e ippodromo (Blender) e li monta in un foglio (Python)
  posa_carte.py         la posa di chi gioca a carte, presa dalla clip seduta (Resources/Salento/posa_carte.json)
  genera_targhe.py      disegna le targhe italiane (tutte in un foglio) con i numeri del gioco
  posa_targhe.py        misura dove attaccarle su ogni veicolo, da rilanciare quando se ne rifà uno (Blender; "anteprima" fa le foto)
  video_calcio.py       taglia gli spezzoni di calcio per il televisore della sala (da Tools/sorgenti/video_calcio/tagli.json; serve ffmpeg)
  cameraman.py          l'inquadratura di quei filmati: dalla panoramica 4K fissa segue la palla come una telecamera da tribuna, e prepara le divise che il gioco colora (Resources/Salento/Maglie.shader)
  anteprime_readme.py   le immagini del README, coi modelli di adesso (comandi in Docs/Salento/anteprime/LEGGIMI.md)
```

## Menu Salento in Unity

| Voce del menu **Salento** | Cosa fa |
|---|---|
| **2. Anteprima mappa nell'editor** / **3. Rimuovi anteprima** | Guarda la mappa senza giocare |
| **4. Crea eseguibile Windows** | Build del gioco. Si può fare anche senza Unity, dal sito: [PROVE_CLOUD.md](PROVE_CLOUD.md) |
| **5. Crea pacchetto Android di prova** | Il gioco per telefono, in `Build/Android/SalentoStories.apk`; quanto pesa e che cosa pesa in `Logs/pacchetto_android.txt`. Serve il modulo Android di Unity; senza PC si fa dal sito: [PROVE_CLOUD.md](PROVE_CLOUD.md) |
| **Prova il livello Cellulare sul PC** | Dal prossimo Play il gioco gira come sul telefono (480 righe, nebbia più vicina, ombre corte) e coi [comandi a tocco](COMANDI.md#sul-telefono-a-tocco) sullo schermo, dove il dito è il mouse: per vedere com'è senza telefono. Tastiera e pad continuano a funzionare, tranne la tastiera sul jet: lì W/S e le frecce muovono la cloche, e gas e freno sono i due pulsanti sullo schermo (o i grilletti del pad). Si spegne dalla stessa voce |
| **Gym: prova le stanze** | Preme Play dentro le stanze di prova ([GYM.md](GYM.md)). Il Play normale parte sempre nel Salento |
| **Controllo missioni (circa 4 min)** | Avvia una per una tutte le missioni e segnala quelle che non partono, falliscono da sole o danno errori |
| **Foto dei luoghi delle missioni (in Play)** | Fogli 4×4 con le foto di tutti i posti usati dalle missioni |
| **Controllo partita (30 s)** | Avvia il Play, chiama i Carabinieri e dopo 30 s scrive OK o FALLITO (errori in console, RAM oltre 5,5 GB, nessuna volante arrivata) |
| **Giro di misura (circa 1 min)** | Porta Uccio nel centro di Lecce, a Galatina, in campagna e al porto di Gallipoli, misura i fotogrammi al secondo in ognuno e li scrive in `Logs/misure_fps.txt`: per confrontare prima e dopo un cambiamento |
| **Avanzate > Scrivi l'elenco dei modelli dei monumenti** | Scrive `Resources/Salento/ingombri_modelli.json` (nomi e pianta dei modelli dei monumenti). Si fa da solo a ogni costruzione del gioco: così il gioco costruito all'avvio non carica più tutti i modelli per misurarli. Il file non sta in git; nell'editor non si usa |
| **Verifica sistemi (Self-Test)** | Controlla che i sistemi di gioco siano a posto |
| **Test → Prova prima missione e armi** | Prova veloce della missione 1 |
| **Crea prefab dei monumenti dai modelli** / **Crea animazioni personaggi** | Rigenera prefab e animazioni dopo aver cambiato i modelli |
| **Azzera salvataggio** | Ricomincia da capo |

Le prove automatiche (sistemi, jet e cannone) sono in *Window > General > Test Runner*, scheda *EditMode*; girano anche nel cloud di Unity, senza PC: [PROVE_CLOUD.md](PROVE_CLOUD.md).

## Controlli

```bash
python3 Tools/validate_salento.py        # mappa, missioni, veicoli e personaggi: deve finire con "0 errori"
python3 Tools/controlla_dialetto.py -a   # dialetto delle battute
bash Tools/librerie_unity.sh && python3 Tools/compila_csharp.py   # il C# si compila? Dove Unity non c'è (la prima volta scarica le librerie: qualche minuto)
```

Girano da soli su GitHub a ogni pull request e a ogni push su `main` (`.github/workflows/controlli.yml`; si lanciano anche a mano dalla scheda *Actions*).
Il controllo del C# dice solo se il codice si compila: non apre Unity e non prova il gioco. Per costruire il gioco senza PC ci sono il cloud di Unity
e, per il pacchetto Android, GitHub stesso (`.github/workflows/pacchetto_android.yml`, a mano): tutti e due in [PROVE_CLOUD.md](PROVE_CLOUD.md).
Su GitHub serve la licenza gratuita di Unity salvata fra i segreti del repository, e il file della licenza nasce solo su un computer con Unity Hub.
