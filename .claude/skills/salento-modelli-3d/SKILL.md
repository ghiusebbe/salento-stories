---
name: salento-modelli-3d
description: Fare o migliorare i modelli 3D di Salento Stories (luoghi, chiese, piazze, edifici, veicoli e personaggi in stile GTA) con script Blender, mantenendoli coerenti tra loro, dettagliati e leggeri. Usala quando l'utente chiede un modello, un monumento, una piazza, un arredo, un veicolo, un personaggio, o di "migliorare" / "affinare" i dettagli di un modello esistente.
---

# Modelli 3D di Salento Stories (Luoghi, Veicoli e Personaggi)

L'utente non modella a mano: i modelli li costruisci tu con script Python eseguiti da Blender in background,
e glieli fai vedere con render PNG (spesso è al telefono). Altri dettagli: `Docs/Salento/MODELLI.md` e `Docs/Salento/WORKFLOW_VELOCE.md`; dove contraddicono questa skill o `STILE.md`, vincono questi.

## Ambiente

Prima guarda dove stai lavorando (`command -v blender python3`; dettagli in `CLAUDE.md`):

- **PC dell'utente (Windows)**: Blender è `"/c/Program Files/Blender Foundation/Blender 4.4/blender.exe"` (sempre con `-b`).
  Lì **non c'è Python di sistema**: qualunque script Python del repo si lancia con `blender -b --python <script>`.
  Unity 6 (`6000.6.3f1`) è installato (vedi la skill `salento-unity` per compilare in batch).
- **Sessione cloud (Linux)**: se l'ambiente del progetto è quello giusto, `blender` (4.4) è già nel PATH e `B=blender`;
  c'è anche `python3` con numpy e pillow. I `.blend`, `.fbx` e `.glb` sono in Git LFS e arrivano come segnaposto
  da 130 byte: scarica quelli che ti servono con `git lfs pull --include="Modelli/<id>.blend"`. I render EEVEE
  funzionano senza scheda grafica (circa 20 s l'uno; i messaggi `EGL Error` si possono ignorare se il PNG viene salvato).
  Un `.blend` aperto qui può avere le texture rosa (percorsi del PC): rilancia lo script del modello, che le rigenera.
  Blender 5 con MPFB (`$B5`, personaggi) qui non c'è. Unity non c'è: se non puoi provare in gioco, dillo.

## Che cosa devi fare? Leggi il file giusto prima di cominciare

| Lavoro | File (in questa cartella) |
|---|---|
| Monumento, piazza, edificio, arredo | `luoghi.md` |
| Monumento **vero**, nuovo o da rifare | `luoghi.md` e poi `monumenti-da-foto.md` |
| Monumento ai caduti, statua su piedistallo, busto, cippo con figure | i due qui sopra, poi la skill `salento-monumenti-statue` |
| Personaggio | `personaggi.md` |
| Veicolo (stile deciso: serie Sketchfab di riferimento) | `veicoli-stile.md`, poi `esterni-e-veicoli.md` |
| Sportelli e cerniere di un veicolo | `sportelli.md` |
| Modello fatto altrove da importare | `esterni-e-veicoli.md` |
| Una serie di modelli, un modello generato, "stona" | `coerenza.md` |
| Scrivere o correggere uno script `bpy` | `blender.md` |

Le sezioni qui sotto valgono per tutti.

## Prima di modellare: rilievi e planimetrie (per tutti i modelli)

L'utente (31/12/2026): vanno cercati e usati **rilievi e planimetrie** per **ogni** modello, a maggior ragione per i **ruderi**
(torri rotte, chiese scoperchiate...), dove dalle sole foto pianta, interni e altezze vengono inventati. Ordine:

1. Cercare online **prima** di misurare: pianta, prospetti, sezioni in scala; foto da drone; ortofoto. Dove: tesi universitarie,
   schede di restauro, Catalogo dei beni culturali, concorsi e progetti di riuso (le pagine degli studi che partecipano
   pubblicano il rilievo di partenza e i bandi hanno foto da drone), delibere dei comuni.
2. Se ci sono, le misure vengono da lì; le foto servono per pietre, colori e particolari. Controllare che i prospetti si
   chiudano agli spigoli, poi agganciare 2-3 foto al modello (`Tools/fotocamera_foto.py`) e confrontarle.
3. Se non si trovano, dirlo all'utente nella consegna ("misure stimate dalle foto").

Disegni e foto di altri restano fuori dal repository (scratchpad): si citano in `Tools/sorgenti/<id>/LEGGIMI.md`.

## Stile deciso: PS2 con misure vere (leggi `Docs/Salento/STILE.md`)

- Lo stile è **PS2** (GTA San Andreas): texture da 128 a 256 px, filtrate, niente PBR. Quando l'utente dice "psx" intende la PS2.
- **I dettagli devono essere più definiti** (chiesto dall'utente il 2/1/2027, vale per ogni modello che si guarda da vicino). PS2 è il modo di
  colorare, non una scusa per l'approssimazione: le scritte si leggono a un metro, i bordi prendono luce, i pezzi piccoli ci sono e sono veri.
  Negli interni le texture arrivano a 512 px e i fogli dei cartelli a 2048 x 1024: regole e numeri in `luoghi.md`, "Dettagli definiti".
- **Le misure restano quelle reali.**
- **Palazzi e monumenti storici**: devono essere **molto simili all'edificio vero**.
  - **Niente foto vere incollate sul modello** (deciso dall'utente, dic 2026): rilievi, statue, stemmi, portali e cornici si **modellano** in geometria semplificata, con texture di pietra generate. Vedi `gallipoli_fontana_greca` in `Modelli/citta_salento.py`.
  - Le foto vere di quell'edificio (Wikimedia Commons, Mapillary, foto dell'utente) servono solo come riferimento: per misure, proporzioni, posizioni e colori. Non entrano nel progetto come texture.
  - I monumenti già fatti con la foto in facciata restano così finché l'utente non chiede di rifarli.
  - L'IA generativa non deve mai inventare la facciata.
- **Case comuni**: bastano texture "di tipo" che sembrino Galatina, prese da foto di case qualsiasi o da immagini generate dall'utente. Il formato è in `STILE.md`.

## Coerenza in breve (il dettaglio è in `coerenza.md`)

- Ogni famiglia (monumenti, case e botteghe, arredi, veicoli, personaggi) ha un **modello di riferimento** approvato
  dall'utente: per i monumenti `nardo_san_domenico`. Se per una famiglia non c'è, chiedilo prima di farne una serie.
- Dentro una famiglia restano uguali: colori (solo `kit.COLORS`), grana delle texture (pixel per metro), quantità di
  dettaglio, niente luci dipinte, proporzioni, misure tecniche (`Z=0`, `_LOD0`, `_LOD1`, `_collider`).
- Una serie parte sempre dal riferimento, non dall'ultimo modello fatto.

## Elenco dei modelli fatti e da fare

- `Docs/Salento/MODELLI_ELENCO.md` tiene il conto: leggilo prima di scegliere un modello nuovo e aggiornalo nello stesso commit ogni volta che fai, rifai o togli un modello.
  `Tools/validate_salento.py` segnala i modelli presenti su disco ma assenti dall'elenco.

## Tenere traccia: mai due volte lo stesso modello

Chiesto dall'utente il 24/12/2026. Più sessioni lavorano insieme e l'elenco in `main` non fa vedere quello che le altre hanno in mano: la Basilica
e il Santuario di San Giuseppe di Copertino sono stati fatti due volte ciascuno, ore di lavoro buttate. Quindi **sempre**:

1. **Prima di scegliere**: `bash Tools/modelli_in_corso.sh`. Guarda tutti i rami, non solo `main`. Se il modello è lì, è preso: scegline un altro.
2. **Prima di cercare foto o scrivere codice**: aggiungi la riga in "In lavorazione" di `MODELLI_ELENCO.md` (luogo, id, ramo, data) e **pushala subito**
   da sola sul tuo ramo. Finché non è su GitHub le altre sessioni non la vedono. Vale anche per rifare un modello che c'è già. Uno per volta: non prenotare tutta la lista.
3. **A metà lavoro e prima di consegnare**: rilancia il comando. Deve dire "Nessun doppione".
4. **Finito**: nello stesso commit togli la riga da "In lavorazione" e scrivi quella in "Fatti". Se lasci perdere, toglila lo stesso e pusha.
5. **Se esce un doppione**: vince chi si è segnato per primo e l'altra sessione si ferma. Se sono già fatti tutti e due, non sovrascrivere niente: metti le due versioni
   nella stessa immagine, dalle stesse inquadrature, e **sceglie l'utente**. Scrivi in `MODELLI_ELENCO.md` quale ha scelto e in che commit sta l'altra.
6. Una riga ferma da più di due giorni su un ramo senza commit nuovi è forse abbandonata: chiedi all'utente prima di prenderla.

## Controllo visivo obbligatorio prima di dire "fatto"

- **Foto aerea** (palazzi e monumenti veri): `python3 Tools/controlla_aerea.py <scratchpad>/aerea --modelli <id>` dopo
  l'esportazione. Il contorno blu del modello deve combaciare col palazzo della foto, con la facciata sul filo della via
  vera. Fallo **prima** di modellare i dettagli: se il punto è sbagliato si rifà la pianta. Spiegazione e controprove in
  `salento-mondo`, "Controllo con la foto aerea".
- **Foglio di confronto** con il riferimento e i vicini della famiglia (vedi "Coerenza fra i modelli"): se stona lì, non è finito.
- **Render EEVEE con sole e ombre**: sempre **vista d'insieme + primo piano ravvicinato** (sui volti e dettagli sartoriali per i personaggi; su facciata, ingressi e arredi per gli edifici).
- **Scatto a un metro** sui 4-5 punti dove ci si ferma (banco, schermi, cartelli, scaffali): quello che da lontano sembra finito lì si vede
  sfocato, doppio o vuoto. Per le stanze: `Tools/guarda_interno.py` (legge il JSON del gioco, non la scena di Blender) e `Tools/nitidezza_interni.py`.
- **Ispeziona SEMPRE ogni PNG con `read_file`** controllando esplicitamente:
  - zero chiazze/righe UV o texture sfalsate;
  - zero bordi seghettati su maniche, giacche, colletti e pantaloni;
  - zero compenetrazioni (pelle sotto i vestiti, dita dalle scarpe, arredi sulle strade OSM);
  - colori caldi, leggibili e fedeli allo stile Salento Stories;
  - monumenti veri: foto e modello dallo stesso punto, sovrapposti (`--foto`), anche di lato;
  - ossa entro budget; triangoli senza tetto da vicino ma leggeri da lontano (`monumenti-da-foto.md`, punto 5).
- Mostra all'utente un'anteprima visiva chiara (artifact con figura intera + primo piano, o immagine composita).

## Automiglioramento della skill

Ogni volta che, facendo o ritoccando un modello, emerge un difetto ricorrente, un'accortezza tecnica o una regola generale che **non è ancora scritta** in questa cartella (`SKILL.md`, `luoghi.md`, `monumenti-da-foto.md`, `personaggi.md`, `veicoli-stile.md`), **aggiungila subito** nello stesso commit:
- usa una riga corta e concreta: **cosa si vede di sbagliato → causa → rimedio pratico**;
- scrivi solo regole riutilizzabili su altri modelli o torri (mai dettagli unici di un singolo luogo);
- non duplicare o contraddire regole già presenti: se una regola vecchia si è rivelata imprecisa, aggiornala sul posto.
