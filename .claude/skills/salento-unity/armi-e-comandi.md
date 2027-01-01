# Armi e comandi

Leggilo quando tocchi armi, sparo, bilanciamento dei danni, tastiera, mouse o pad.

**Armi** (`Core/Weapons.cs`, sparo in `Ped.Fire`). Le armi **non** stanno in un JSON: sono un dizionario C# in
`Weapons.cs`, e i valori si cambiano lì.

I punti qui sotto sono **regole per il codice nuovo**, non la descrizione di quello che c'è. Oggi la cadenza è
`m_nextShot = Time.time + w.interval` e il colpo parte da un punto fisso a 1,38 m dai piedi: non correggerli di passaggio
se l'utente non l'ha chiesto, ma dillo se c'entrano con il difetto.

- Le armi sono dati (`damage`, `range`, `interval`, `pellets`, `spread`). Per bilanciare, calcola la tabella dei
  **secondi per uccidere**: `(colpi necessari − 1) × interval`, per ogni arma contro la vita dei bersagli. Si corregge
  la tabella, non un numero alla volta; il colpo alla testa vale ×1,75.
- **Che arma è** si chiede alla struttura, non al numero: `IsFirearm` spara, `DaLancio` si tira (ha `lancio` e `miccia`), `SiPunta` è una delle due
  (mirino, visuale sulla spalla, pulsante della mira col tocco). Un'arma nuova in `Order` prende da sola il tasto e lo spicchio della ruota; vogliono
  la mano la voce in ferramenta (`s_armi`), l'icona (`Tools/genera_hud.py armi`), la chiave `ChiaveArmiProva` (se no chi ha già una partita non la riceve).
- **Cadenza indipendente dagli FPS**: il colpo successivo si programma con `prossimo += interval`, non con
  `prossimo = adesso + interval`, che butta via il resto del frame. La mitraglietta (0,09 s) a 30 FPS perderebbe colpi.
- **Terza persona**: un raggio dalla camera trova il punto mirato, poi il colpo parte dalla canna verso quel punto,
  così un riparo davanti all'arma blocca davvero.
- **Rinculo** come scostamento che torna a zero, non scritto nell'angolo di visuale (altrimenti lotta col giocatore).
- **Nemici**: 0,3-0,6 s prima del primo colpo dopo averti visto, e i primi colpi imprecisi. Senza, sembrano barare.
- Campi nuovi (calo del danno con la distanza, rinculo) vanno nella struttura `Weapon`, non in `if` sparsi per arma.

**Comandi** (`Core/Comandi.cs`, vecchio Input Manager: non aggiungere il pacchetto Input System):

- Il gioco legge tastiera e pad attraverso `Comandi`: una lettura nuova va lì, con il suo equivalente per il pad,
  non come `Input.GetKey` in mezzo al codice di gioco.
- **Comandi come in GTA, su PC e pad** (regola dell'utente, 1/1/2027): un comando nuovo va dove lo metterebbe GTA V (azione vicina = E; mira e
  sparo = destro e sinistro, LT e RT; clacson e sirena = E sul mezzo, levetta sinistra premuta). Se lì c'è già altro non spostarlo di passaggio: dillo.
- **Levette**: zona morta radiale (sul vettore intero, non per asse, che taglia le diagonali), poi una curva di
  risposta separata dalla sensibilità.
- **Mouse e levetta non sono la stessa cosa**: lo spostamento del mouse è già una distanza e non va moltiplicato per
  `deltaTime`; la levetta è una velocità e sì.
- **Premuto ora o tenuto**: azioni singole (sali, spara un colpo, conferma) sul fronte, azioni continue (gas, mira)
  sullo stato. Scambiarle dà ripetizioni a ogni frame o comandi persi.
- **Pressioni in anticipo**: un comando arrivato un attimo prima che sia valido si tiene per 0,1-0,2 s di tempo di
  gioco (non di orologio: in pausa non deve scadere) e si consuma una volta sola.
- **Scritte a schermo**: mostra il tasto del dispositivo usato per ultimo (`Comandi.PadInUso`), senza riavvio.

**Tocco** (`Core/Tocco.cs`: telefono, o prova del livello Cellulare sul PC, dove il mouse fa da dito). Scritto senza un telefono in mano:
finché in `Docs/Salento/DA_FARE.md` c'è scritto "mai provato", non dare per buone misure e posti.

- `Tocco` legge le dita e si presenta a `Comandi` come tasti finti: `Comandi.Giu(KeyCode.F)` è vero anche quando si tocca il pulsante
  "scendi". Per questo il codice di gioco non chiede mai a `Tocco` "che cosa ha premuto": continua a chiedere a `Comandi`.
  Una lettura con `Input.GetKey` in mezzo al codice, invece, il tocco non la vede.
- **Un invito disegnato con `Hud.Invito` o `Hud.InvitoLuogo` si tocca da solo** (ci pensa `Hud`, con `Tocco.Zona`). Una riga di
  tasti disegnata a mano no: registrala con `Tocco.Zona(rettangolo, tasto)` mentre la disegni (solo in `Repaint`; vale dal fotogramma dopo).
- **I menu a tutto schermo** (`PlayerController.UiOpen`, `Menu.*`) vanno già col dito: Unity dà a IMGUI il primo dito come mouse.
  Quello che si tocca mentre si gioca no (il primo dito di solito è sulla leva): lì `Tocco.Zona`, `Tocco.Toccato`, `Tocco.Trascinato`. Lo zoom con due dita c'è solo sulla
  mappa grande, che legge le dita da sé (`Missions/SalentoMinimap.Grande.cs`, `Gesti`).
  Un pannello che non è `UiOpen` e non vuole la leva o la visuale sotto di sé chiama `Tocco.Mio(rettangolo)`.
- **Un comando nuovo che serve giocando** vuole il suo pulsante in `Tocco.Disponi` (posto in millimetri dal bordo, simbolo nuovo in
  `Tools/genera_tocco.py` e nell'elenco `Icona`, nello stesso ordine) oppure un invito toccabile. Poi aggiorna la bozza:
  `python3 Tools/sorgenti/tocco/bozza.py Docs/Salento/hud/tocco`.
- **Spazio per la visuale** (chiesto dall'utente): i pulsanti stanno raccolti nell'angolo in basso a destra, il centro e la parte alta restano liberi per trascinare.
  Un comando nuovo prende il posto di uno che in quel momento non serve (con la lancia: via salto e accovacciati), e chi ha il suo pulsante non ha anche la scritta da toccare in mezzo.
- **Misure in millimetri** (`Tocco.Mm`), non in pixel né in `Hud.U`: un pulsante sotto i 9 mm non si prende. Gli angoli in basso sono dei pollici
  (deciso dall'utente: sul telefono via tachimetro, nome del paese e del mezzo; il radar sale in alto a sinistra). Un pezzo di HUD
  nuovo in basso si guarda anche con `Tocco.Mostra` acceso; i pulsanti hanno le loro voci in `Hud.Posto` e vincono loro.
- `Tocco.Attivo` = si gioca col tocco; `Tocco.Mostra` = i pulsanti si vedono (non con un pad collegato al telefono). Le differenze
  di comportamento si legano al primo, quello che si disegna al secondo. **Sul PC senza prova Cellulare non deve cambiare niente**:
  ogni ramo nuovo sta dietro uno dei due.
- Gas e freno del tocco passano da `Comandi.Pedali`, non da `Comandi.Gas`/`Freno` (che sono i grilletti del pad: anche mira e sparo).
- Frasi coi tasti (`Comandi.Nome`, `Comandi.Testo`): col tocco diventano "il pulsante"; se la frase non regge, scrivine una per il tocco.