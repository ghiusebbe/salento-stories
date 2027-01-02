# Filmati di calcio per il televisore della sala SalentoBet

Spezzoni di partite vere, montati seguendo la partita virtuale in evidenza: `CopioneCalcio.cs` decide
che cosa si vede, `RegiaCalcio.cs` lo manda in onda. Senza spezzoni il televisore resta quello disegnato a pixel.

## Regole

- Solo video **CC0 o CC BY** (niente NC né ND). Link, autore e licenza vanno in `tagli.json` e in `Docs/Salento/CREDITI.md`.
- Solo partite fra **adulti**, inquadrature **larghe** (giocatori piccoli, non riconoscibili): niente primi piani,
  interviste o panchine. Niente sponsor o marchi grandi e leggibili.
- Meglio una telecamera alta e fissa, da tribuna, come una diretta TV. Quelli del gioco vengono da SoccerTrack v2: partite universitarie
  riprese apposta per la ricerca da una panoramica 4K che non si muove mai. L'inquadratura che segue la palla la fa `Tools/cameraman.py`.

## I colori delle squadre

Nelle riprese vere si gioca sempre in bianco contro blu. `cameraman.py` capisce di chi è ogni giocatore e fa diventare **grigie** le divise; sotto
l'immagine aggiunge due mappe a metà misura (di chi è la stoffa, dove sono i pantaloncini), quindi il filmato è alto 864 invece di 576. In gioco
`Maglie.shader` ci mette i colori sociali delle due squadre (`Maglia` e `Bordo` in `SalaBet.cs`); se si somigliano, una gioca con la seconda
maglia (`CopioneCalcio.Divise`). Così ogni azione va bene per tutte le squadre e per tutte e due le parti.

Prima di ricolorare si pulisce il prato: dove la ripresa è quasi uguale al campo vuoto si toglie la grana (di sera friggeva), ma restano le ombre lunghe e,
lungo lo scheletro di ognuno e attorno alla palla, la ripresa vera. Se cambi quei conti in `gira` guarda i **piedi** di chi sta sull'erba in ombra
(`azione_g10` a metà): sono i primi a sparire. `gol_g4` non si pulisce, lì la ripresa trema.
Il colore non deve sembrare appiccicato sopra (corretto dall'utente l'1/1/2027: coprendo la sagoma intera sembravano tute). Per questo `cameraman.py`
trova spalle, gomiti, fianchi e ginocchia di ognuno (`pose`, col modello RTMPose) e `_spoglia` colora solo la stoffa: maglia fino a metà braccio, pantaloncini
fin sopra il ginocchio, calzettoni; facce, braccia, gambe e numeri restano quelli ripresi, con le pieghe e le ombre vere. Chi cambia i conti dello shader cambia
anche `vesti` in `cameraman.py`, che serve a guardare il risultato senza Unity. Vale solo per le panoramiche: gli altri video tengono le loro maglie.

## Come si aggiunge un video

1. Metti l'originale in questa cartella. Resta fuori da git (`.gitignore`): le panoramiche di SoccerTrack v2, con le posizioni dei giocatori,
   si scaricano con `python3 Tools/cameraman.py --scarica <id>` (circa 300 MB a partita), anche dalle sessioni cloud; `--palla <id>` cerca la palla e dice quando va verso una porta. Se l'originale manca, resta il filmato già nel gioco.
2. Aggiungilo a `sorgenti` in `tagli.json`, poi i suoi spezzoni in `tagli`:

```json
{
  "partite": [ { "id": "sera" } ],
  "sorgenti": [ { "id": "118578", "file": "118578.mp4", "link": "https://...", "autore": "...", "licenza": "CC BY 4.0", "panoramica": true, "partita": "sera" } ],
  "tagli": [
    { "id": "azione_s3", "sorgente": "118578", "da": 61, "a": 79, "tipo": "azione", "bianchi": "sx", "attacca": "altri" },
    { "id": "gol_s1", "sorgente": "118578", "da": 2.6, "a": 12.9, "tipo": "gol", "bianchi": "sx", "attacca": "altri", "momento": 9.9,
      "mira": [[0, -1, -9], [6.4, 33, -13], [9.9, 47, -7]] }
  ]
}
```

- `partita`: gli spezzoni con lo stesso campo e la stessa luce (di giorno, di sera). Una diretta ne usa una sola.
- `tipo`: azione, tiro, parata, angolo, fallo, gol, esultanza, pubblico.
- `bianchi`: verso dove **attacca la squadra che nella ripresa è in bianco**, `dx` o `sx`, anche se in quel momento si difende.
- `attacca`: chi ha la palla, `bianchi` o `altri`. Per un gol è obbligatorio; si lascia fuori se ce l'hanno un po' e un po'.
- `momento` (gol, tiri, parate, angoli): dopo quanti secondi dall'inizio del taglio la palla entra o viene parata. Va guardato **fotogramma per
  fotogramma**: il punteggio cambia in quell'istante. Prima di un gol servono almeno 9,5 secondi.
- `tieni` [da, a]: che pezzo del taglio si usa. Serve a togliere i primi piani e le scritte coi nomi che arrivano dopo un gol.
- `erba` [r, g, b]: il colore del campo in uno spezzone con una tinta diversa: viene riportato a quello degli altri.
- Solo per le panoramiche (`"panoramica": true` nella sorgente), e i secondi si contano dal primo fotogramma:
  - `mira` [[secondo del taglio, x, y], ...]: dove guardare, in metri dal centro del campo (porte a x = ±52,5, y negativa = lato vicino).
    Serve dove la ricerca della palla si confonde, di solito nelle mischie.
  - `zoom`: più di 1 = più vicino.
- **Gol**: in quelle riprese non ce n'è nessuno. Si prende un tiro o una mischia davanti alla porta e si stacca (`a`) un attimo prima che la palla
  venga parata o esca, con `momento` a 0,2-0,4 s dalla fine: la regia passa subito al replay.
- `scartato`: il motivo per cui uno spezzone (o una sorgente intera) non va nel gioco.

3. Lancia `python3 Tools/video_calcio.py` (serve ffmpeg, e per le panoramiche `pip install numpy scipy pyarrow opencv-python-headless onnxruntime`; da due a cinque minuti a filmato, quattro insieme si può, meglio a gruppi: `video_calcio.py gol_s1 gol_s2`): scrive i filmati in `Assets/Salento/Resources/Salento/Video/Calcio/`
   (1024x576 più le mappe, 25 fotogrammi al secondo, senza audio, circa 130 KB al secondo) e `Resources/Salento/video_calcio.json`. `--prova` controlla e basta.
4. Lancia `python3 Tools/prova_diretta.py` (0 errori), poi guarda una partita intera: `--film <uscita.mp4> --seme <numero>`.

Se chi ha girato il video ci ha messo il suo logo, scrivi nella sorgente `"logo": [x, y, larghezza, altezza]` in pixel
del video originale: lo strumento lo cancella (filtro `delogo` di ffmpeg).
Se il video ha un tabellone fisso o una striscia di sponsor lungo un bordo, scrivi `"ritaglio": [x, y, larghezza, altezza]`:
lo strumento tiene solo quel rettangolo.
