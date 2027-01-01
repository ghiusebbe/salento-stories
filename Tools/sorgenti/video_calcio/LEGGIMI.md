# Filmati di calcio per il televisore della sala SalentoBet

Spezzoni veri, a bassa risoluzione, montati seguendo la partita virtuale in evidenza: `CopioneCalcio.cs` decide
che cosa si vede, `RegiaCalcio.cs` lo manda in onda. Senza spezzoni il televisore resta quello disegnato a pixel.

## Regole

- Solo video **CC0 o CC BY** (niente NC né ND). Link, autore e licenza vanno in `tagli.json` e in `Docs/Salento/CREDITI.md`.
- Solo partite fra **adulti**, inquadrature **larghe** (giocatori piccoli, non riconoscibili): niente primi piani,
  interviste o panchine. Niente sponsor o marchi grandi e leggibili.
- Meglio una telecamera alta e fissa, da tribuna, come una diretta TV.

## Come si aggiunge un video

1. Metti l'originale in questa cartella. Resta fuori da git (`.gitignore`: le partite intere pesano centinaia di MB): chi non ce l'ha lo riscarica dal `link`.
   In `spezzoni/` c'è la copia piccola (320x180, 15 fps) di ogni taglio fatto finora: se l'originale manca lo strumento lavora da lì.
   Dalle sessioni cloud YouTube non fa scaricare: con gli originali sul PC gli stessi tagli vengono più nitidi.
2. Aggiungilo a `sorgenti` in `tagli.json`, poi i suoi spezzoni in `tagli`:

```json
{
  "partite": [ { "id": "rossoblu", "maglia": [190, 32, 46], "bordo": [38, 66, 160] } ],
  "sorgenti": [ { "id": "a", "file": "partita_a.mp4", "link": "https://...", "autore": "...", "licenza": "CC BY 3.0", "partita": "rossoblu" } ],
  "tagli": [
    { "id": "azione_a1", "sorgente": "a", "da": "3:12", "a": "3:20", "tipo": "azione", "bianchi": "dx" },
    { "id": "gol_a1", "sorgente": "a", "da": "14:02", "a": "14:20", "tipo": "gol", "bianchi": "sx", "attacca": "altri", "momento": 10.1, "tieni": [0, 14.8] }
  ]
}
```

- `partita`: gli spezzoni con le stesse maglie. Una diretta usa una partita sola, se no le squadre cambiano colore a ogni stacco. Una delle due è sempre
  in bianco; `maglia` e `bordo` sono i colori dell'altra, per il tabellone.
- `tipo`: azione, tiro, parata, angolo, fallo, gol, esultanza, pubblico.
- `bianchi`: verso dove **attacca la squadra in bianco**, `dx` o `sx`, anche se in quel momento si difende.
- `attacca`: chi ha la palla, `bianchi` o `altri`. Per un gol è obbligatorio; si lascia fuori se ce l'hanno un po' e un po'.
- `momento` (gol, tiri, parate, angoli): dopo quanti secondi dall'inizio del taglio la palla entra o viene parata. Va guardato **fotogramma per
  fotogramma**: il punteggio cambia in quell'istante. Prima di un gol servono almeno 9,5 secondi.
- `tieni` [da, a]: che pezzo del taglio si usa. Serve a togliere i primi piani e le scritte coi nomi che arrivano dopo un gol.
- `erba` [r, g, b]: il colore del campo in uno spezzone con una tinta diversa: viene riportato a quello degli altri.
- `scartato`: il motivo per cui uno spezzone (o una sorgente intera) non va nel gioco.

3. Lancia `python3 Tools/video_calcio.py` (serve ffmpeg, circa un minuto): scrive i filmati in `Assets/Salento/Resources/Salento/Video/Calcio/`
   (512x288, 30 fotogrammi al secondo, senza audio) e `Resources/Salento/video_calcio.json`. `--prova` controlla e basta.
4. Lancia `python3 Tools/prova_diretta.py` (0 errori), poi guarda una partita intera: `--film <uscita.mp4> --seme <numero>`.

Se chi ha girato il video ci ha messo il suo logo, scrivi nella sorgente `"logo": [x, y, larghezza, altezza]` in pixel
del video originale: lo strumento lo cancella (filtro `delogo` di ffmpeg).
Se il video ha un tabellone fisso o una striscia di sponsor lungo un bordo, scrivi `"ritaglio": [x, y, larghezza, altezza]`:
lo strumento tiene solo quel rettangolo.
