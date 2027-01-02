# Luoghi: monumenti, piazze, edifici, arredi

Leggilo quando fai o ritocchi il modello di un luogo. Stile e controlli finali sono in `SKILL.md`.
**Se è un monumento vero, leggi anche `monumenti-da-foto.md`**: è il metodo da seguire per farlo o rifarlo.

## Prima di modellare un luogo vero

Otto monumenti sono stati rifatti da capo perché la prima versione era inventata a occhio (castelli di Otranto,
Corigliano e Copertino, villetta e stazione di Galatina, guglia di Soleto, convento di Melpignano, Santa Croce).
Per non rifarlo due volte:

1. **Il luogo c'è in `world.json`?** Se manca, aggiungilo prima con la skill `salento-mondo` (id, punto dentro la
   sagoma vicino alla facciata, `heading` verso la via).
2. **Pianta**: prendi la sagoma vera da OpenStreetMap (`Tools/osm_download.py`, oppure Overpass) e modella su quella.
   Il gioco toglie la sagoma OSM che contiene il punto del luogo: **se quella sagoma è un isolato intero** (più edifici
   uniti) sparirebbero anche i vicini. Dividi il poligono in `towns/<paese>.json` e scrivilo all'utente: rilanciando
   `Tools/osm_to_salento.py` la divisione va rifatta.
3. **Foto**: tre viste dell'edificio vero (Wikimedia Commons) per altezze, numero di piani, aperture e colori. Con
   meno di tre vai avanti lo stesso, ma dillo subito e chiedi all'utente una foto sua per le parti che non si vedono.
   L'API di Commons da cloud risponde spesso 429: riprova più tardi o apri la pagina della categoria; le miniature
   si scaricano solo a larghezze standard (es. 1280).
4. **Segna cosa è stimato** in `Tools/sorgenti/<id>/LEGGIMI.md` (fonti, licenze, misure stimate: lo hanno tutti i
   modelli recenti) e nella riga di `MODELLI_ELENCO.md`.
- **Muri fra due livelli e scalinate**: il modello fa da muro al terreno tagliato (vedi "Piazza su più livelli" in `salento-mondo`). Gradini con
  collisione entro 17-18 cm, porte finte chiuse anche nel `_collider`, e `ob["lod1_fermi"]` per i materiali dei piani grandi, che dimezzati si storcono.

## Sale sotto terra (frantoi, cripte, cantine)

Esempio: `Modelli/sogliano_frantoio.py`. `scavo` in `world.json` va fatto **solo** sopra la scala (e il lucernario): le sale possono stare sotto il terreno intero.
Il gioco toglie il terreno a pezzi fino a 3 m oltre lo scavo: lì il pavimento, con le collisioni, lo deve fare il modello. Auto e persone delle missioni nascono solo sul
terreno vero, quindi i loro punti vanno fuori da quella fascia. Una lastra nascosta sotto il cortile ripara le sale dal sole; di notte la luce la danno le `lanterna_muro`
negli `arredi`, con la quota (quinto numero) negativa. Prova sempre con raggi dall'alto su tutta la fascia: nessun punto deve cadere nel vuoto.

## Interni in cui si entra (negozi, sale, officine)

- "È brutto" = pareti e mobili lisci, di un colore solo, e stanza mezza vuota → legno, intonaco, pietra e pavimento con una texture
  vera; merce fitta con disegni leggibili; cornici e zoccoli; soffitto che dice dove siamo (volta, travi). Riferimento: `tabacchi_interno`.
- Gli oggetti complicati (macchine, sgabelli, radio) si prendono CC0 o CC-BY con la funzione `arredo()`; scritte e marche si fanno a parte.
- Mai scritte col carattere 3D di Blender: un foglio disegnato con Pillow (`Tools/modelli/negozio_texture.py`) e cartelli piatti.
- Stanza piatta, senza ombre negli angoli → luce **cotta nei vertici** con `Tools/modelli/luce_cotta.py`: `stacca_piani()` → `collega_texture()` → `affina()` →
  `cuoci(LUCI)` → `dividi()` → `esporta_prop()` → `anteprima()`. In gioco la mostra lo shader `Salento/Interno`, con la stessa formula delle anteprime. Insegne accese piccole:
  `visible_diffuse = False` prima di cuocere, se no macchiano il muro. Esempi: `casa_interno.py`, `tabacchi.py`.
- Quadretti neri o sfarfallio agli angoli → facce sullo stesso piano una sull'altra → `_comune.stacca_piani()` prima di `dividi()`.
- Buchi neri in un mobile o in un arco → facce girate al contrario (la cottura scrive i nomi in "QUASI TUTTI AL BUIO") → si inverte il verso.
- Stessa bottega in più paesi (una catena) → non si rifà né si copia la stanza: `Tools/modelli/varianti.py` cambia solo colori e fogli dei cartelli (i due fogli hanno le stesse caselle). Esempio: `uvs_kids_interno`.
- Pareti nude → due colori con zoccolo e fascia a stampino (`zoccolatura()` in `casa_interno.py`), quadri, mensole, tende.
- La vetrina non resta grigia: dietro il vetro ci va la via (`Tools/modelli/tabacchi_strada.py`, una di giorno e una di notte).
- Telo, mantella o coperta che sembra un lenzuolo rigido → forma calcolata a mano e colore unito. Si fa cadere una stoffa vera (`Tools/modelli/barbiere_mantella.py`: un minuto), coi vestiti possibili tutti insieme sotto; righe, orlo e ombre delle pieghe si disegnano sul telo steso, che fa da UV.
- Oggetto che in gioco guarda al contrario, ma nell'anteprima era giusto → `esporta_prop` porta +Y di Blender in +z di Unity: il davanti di quello che si indossa o si impugna va verso +Y. Si vede solo ricaricando il JSON accanto a una persona (`Tools/prova_barbiere.py`, `guarda_interno.py`).
- Pianta con le foglie color vaso, poltrona di pelle color legno → un arredo scaricato con più materiali: `esporta_prop` ne tiene uno → passa da
  `N.dividi()` prima di esportare. Nelle anteprime di Blender non si vede: si vede con `Tools/guarda_interno.py`.

### Dettagli definiti (chiesto dall'utente il 2/1/2027)

Esempi: `caserma.py`, `radio.py`, `boutique.py`. I pezzi pronti sono in `Tools/modelli/finiture.py`.

| Cosa | Regola | Come |
|---|---|---|
| Luce | in un'immagine, non nei vertici: ombre vere sotto i mobili e negli angoli | `luce_mappa.py`: `LM.lucida(M, {...})`, `LM.cuoci(nome, LUCI, (X, ALTA, Y))`, `LM.anteprima()`. Esempi: `caserma.py`, `uvs.py`, `boutique.py` (con la volta: l'altezza è quella in cima). Un pezzo viene nero (piante, metri, nastri) → è più sottile di un punto dell'immagine: va escluso in `_grande`, così prende la luce nei vertici. Vaso o poltrona con crepe scure → alleggerito troppo, la parete interna buca quella fuori: più triangoli in `O.arredo` (la pianta ne vuole 3600). Le stanze con `luce_cotta.py` restano valide finché non si rifanno |
| Riflessi e rilievo | ogni materiale ha il suo (pavimento lucido, metallo, legno verniciato); la grana del rilievo resta bassa (0,1-0,3): a 0,7 il legno sembra corteccia | `LM.GRANE`, `LM.LISCI`; rilievi `<texture>_r.png` da `finiture_texture.py`. Conti in `Interno.shader` e in `interno.osl`: si cambiano insieme |
| Stoffe (bandiere, tende, tovaglie) | **mai pieghe disegnate con le onde**: sembrano lamiera (l'utente: "non sono ancora stoffa"). Il telo si fa cadere davvero | `stoffa.py` (pochi secondi; le tende sugli anelli già pronte con `F.tenda_vera`): si provano più `seme` e si sceglie guardando. Le due facce con la stessa diagonale |
| Foto e ritratti appesi | **mai un viso disegnato a campiture**: l'utente l'ha chiamato «disegno di un bambino». Si mette in posa un personaggio 3D e gli si scatta la foto; nel progetto entra solo lo scatto | `presidente.py` (testa da anziano di Sketchfab CC BY, lineamenti spostati su punti misurati, occhiali, sfondo sfocato). Cornice in un pezzo solo col profilo che gira (angoli a 45°): con quattro assi separate gli smussi aprono gli angoli. Fasce di 1-2 cm vanno con la luce nei vertici (`_grande` in `luce_mappa.py`), se no vengono nere |
| Scritte nei negozi | (utente, 2/1/2027, per UVS: «togli ste battutine riferite al Salento che qua non c'entrano nulla», e poi «cartelli normali» anche per la boutique Cielo, che non è una catena) cartelli, orari, manifesti e zerbini come in un negozio vero, senza battute, dialetto, torri o ulivi. Prima di disegnare un marchio guarda l'insegna che c'è già (`Resources/Salento/Insegne/<id>.png`, ricetta in `Tools/insegne_vere_*.py`): logo, caratteri e colori dell'interno sono quelli. Un negozio di vestiti vende solo vestiti. |
| Cartelli, manifesti, schermi, etichette | almeno 330 px per metro | foglio 2048 x 1024, disegnato a quattro volte e rimpicciolito. Sul telefono resta grande solo se il file finisce in `_fogli.png` (`ImmaginiCellulare.cs`) |
| Legno, intonaco, pavimenti, pietra | almeno 190 px per metro | 512 px su circa 2,6 m |
| Superfici grandi a tinta piatta | nessuna sopra i 2 m2 (metalli e plastiche lisce a parte) | `F.legno`, `F.vernice`, `F.tessuto`: una grana chiara sola, il colore lo dà la tinta; poi `TB.vesti(M, F.FINITI)` |
| Spigoli | smussati: quelli vivi sembrano cartone | `F.smussa()`, prima di `TB.vesti` |
| Pezzi che fanno vera una stanza | sempre: interruttore accanto alla porta, prese, canaline e cavi di quello che è acceso, maniglie, serrature, cerniere, viti, piedini, cestino, termosifone | `F.interruttore`, `F.presa`, `F.canalina`, `F.cavo`, `F.maniglia`, `F.serratura`... |
| Orologi, manopole, cursori, tasti | modellati, non disegnati sul foglio. Se un pezzo è in rilievo **si toglie dal disegno**, se no si vede doppio | `F.orologio`; il mixer in `radio.py` |
| Disegno tondo su un oggetto tondo | senza gli angoli del riquadro | `F.tondo` |
| Arredi scaricati | texture 256, e 512 per divani, poltrone e piante accanto a cui si passa | argomento `lato` di `O.arredo` |

Misura: `python3 Tools/nitidezza_interni.py <stanza>_interno` scrive POCO DEFINITO e TINTA PIATTA. Prove: `-- --piccole` (luce in bozza, mezzo minuto); la luce definitiva ci mette parecchi minuti: in sottofondo, a modelli finiti. Peso: fino a circa 60.000 triangoli per stanza (ce n'è una sola
accesa alla volta).

## Senza Blender (sessione cloud): modello della libreria

Se Blender manca, un edificio si può scrivere con uno script `python3` (numpy e pillow) che produce `Resources/Salento/Props/<nome>.json`
e i suoi disegni in `Textures/props/`: vedi `Tools/modelli/stazione_lecce.py`. Nel luogo si mette `"modello": "<nome>"` e una `clearArea`
grande quanto la pianta (la sagoma OSM qui non si toglie da sola). Il gioco lo fonde nelle mesh del paese (`LandmarkBuilder`, `PropLibrary`):
le parti il cui materiale comincia con `deco_` non hanno collisione e da lontano spariscono, `luci` sono i punti luce di notte.
Non ha LOD e resta in memoria per tutta la partita: va bene per pochi edifici, sotto i 15-20.000 triangoli.
Albero monumentale: `Tools/modelli/tricase_quercia.py` (chioma con la pianta dell'ortofoto, fronde sfrangiate e non dischi, rami che reggono ogni ciuffo).

## Flusso (`Tools/blender_landmark.py`)

```bash
B="/c/Program Files/Blender Foundation/Blender 4.4/blender.exe"
"$B" -b --python Tools/blender_landmark.py -- crea <id>                      # una volta: Modelli/<id>.blend in scala, origine sul luogo
"$B" -b Modelli/<id>.blend --python Modelli/<script>.py                      # (ri)costruisce la collezione "Modello"
"$B" -b Modelli/<id>.blend --python Tools/blender_landmark.py -- esporta     # FBX in Assets/Salento/Modelli/
```
- `<id>` è l'id del luogo in `Assets/Salento/Resources/Salento/world.json` (es. `galatina_bar`).
- Senza Unity il prefab lo scrive `"$B" -b Modelli/<id>.blend --python Tools/scrivi_prefab.py` (con i `.meta`); non tocca quelli che ci sono già.
- `esporta` unisce tutto in una mesh e crea `<id>_LOD0`, `<id>_LOD1` (senza pezzi < 1 m, metà triangoli, mai più di 25.000) e `<id>_collider`.
- **Scritta che nel render c'è e in gioco no** (insegna vuota) → `kit.inscription` fa un foglio piatto: col materiale di altri pezzi il ricalcolo delle normali può girarlo verso il muro, e dal LOD1 sparisce perché è sotto 1 m. Rimedio: un colore solo per le lettere, aggiunto a `kit.FLAT_SHEETS`, staccate 2 cm; se si devono leggere da lontano, `lod1_via` + collezione "Lontano" (esempio: `galatina_stazione`). Il render va fatto col retro delle facce nascosto (`use_backface_culling`).

## Dove scrivere

- **Luoghi**: i monumenti nuovi vanno in `Modelli/citta_salento.py` (una funzione con il nome dell'id, più la voce in `WHAT`); `Modelli/piazza.py` e `Modelli/monumenti.py` sono quelli di Galatina. Gli script in `Tools/modelli/` (`_comune.py`...) sono la vecchia pipeline: non aggiungerne.
  Si scrive usando gli attrezzi di `Modelli/kit.py` (`box`, `prism`, `wedge`, `slab`, `lathe`, `tube`, `disc`, `arch_band`, `spiral`, `entablature`, `statue`, `inscription`, `prop`/`place`, `build`, `save`). Sculture, colonne, cornicioni e fregi stanno in `Modelli/scultura.py`: usa quelli, non `kit.statue` e `column()`, che sono la versione vecchia e povera. Il riferimento per le facciate ricche è `nardo_san_domenico`.

## Regole

1. **Colori da `kit.COLORS`** (allineati a `SalentoMaterials.cs`); aggiungi nuove tinte lì con commento.
2. **Texture da 128 a 256 px** per edifici e arredi (`kit._textures`, `Tools/genera_texture_citta.py`). Fino a **512 px** solo per la facciata intera di un monumento importante, per il protagonista e per gli interni in cui si entra (vedi "Dettagli definiti").
3. **Dettaglio leggibile e non "a scatola"**: ogni edificio deve avere cornicioni, fasce marcapiano, balconi 3D, persiane/infissi incassati, zoccolatura a piano terra, comignoli/parapetti e arredi coerenti.
4. **Triangoli**: nessun tetto da vicino, purché un telefono regga (deciso dall'utente, dicembre 2026). Come fare: `monumenti-da-foto.md`, punto 5.
5. **Arredi CC0**: da `Modelli/props_cc0/` via `kit.prop(id, triangoli)` (150–500 tris). Solo CC0 (Poly Haven, Kenney, Quaternius, MakeHuman) documentati in `LEGGIMI.md`. Mai modelli estratti da altri giochi.
6. **Niente marchi reali** sulle insegne (vedi `Docs/Salento/STORIA.md`).

## Fedeltà ai luoghi veri

- Monumenti reali: cerca foto su **Wikimedia Commons** (`commons.wikimedia.org/w/api.php`), scarica nello scratchpad, misura in proporzione alla sagoma OSM. Le foto restano nello scratchpad come riferimento: non vanno incollate sul modello né salvate nel progetto.

## Texture dei monumenti in Unity

- Unity non usa le immagini messe dentro l'FBX: cerca la texture **per nome del file** in `Assets/Salento/Resources/Salento/Textures/`. Se un monumento usa una texture nuova (es. `coppi.png`), copiala anche lì, altrimenti in gioco quella parte esce grigia.
- L'FBX porta la texture solo se l'Image Texture è collegata **direttamente** al Base Color. Nodi in mezzo (AO, Mix per tinte) → in Unity il modello esce tutto bianco anche se il render Blender è perfetto. `galatina_santa_caterina.py` ricollega le texture prima di `esporta()` e poi ripristina i nodi: copia quel blocco. Controlla sempre con le foto in gioco, non solo col render.
- (Solo per i vecchi modelli con la foto in facciata: per i nuovi le foto non si incollano più.) Facciate da foto prese di sbieco: raddrizzale con un'omografia (4 spigoli di un rettangolo vero + un cerchio, es. il rosone, che deve venire tondo), vedi `_genera_facciata_intera` in `galatina_santa_caterina.py`. Le parti su un altro piano (pilastri, fianchi visibili) restano storte: correggile a mano. Misura altezze vere dalla foto raddrizzata e confrontale con l'interno prima di costruire.
- Foto proiettate su pareti spesse (`uv_planare_x/y`): le facce di taglio (sottarchi, fianchi dei pilastri) vanno su un altro materiale, se no la foto si stira a righe (vedi `_lati_a_parte`).
- Alberi dei paesi: `Tools/modelli/alberi_citta.py` (pino_1-2, leccio_1-2, palma_1). Per metterli attorno a un monumento (villette, sagrati) non modellarli dentro: campo `arredi` del luogo in `world.json`, `"nome:x,z[,scala];..."` (x = est, z = nord dal punto del luogo), li piazza `LandmarkBuilder.Arredi`; i lampioni con il campo `luci` nel JSON (`lampione_tre_luci`) si accendono di notte. Vetrine dei negozi: `Tools/modelli/vetrine.py` (vetrina_1-2). Le parti con il nome che comincia per `vetro` diventano vetro trasparente. Per un luogo largo e non tondo (un parco) il campo `clearArea` (`"x,z;x,z;..."`, metri dal punto del luogo) tiene libera la sagoma vera invece di un cerchio enorme: vedi `galatina_villa`. Per un fossato o una cava il campo `scavo` (stessa forma) fa il buco nel terreno: terra e selciato non vengono stesi dentro la sagoma, e il modello deve portare fondo, muri e un bordo largo almeno 3,6 m a quota 0,09 che copre lo scalino del terreno: vedi `copertino_castello`. Dove si passa da varchi stretti (androni, ponti) metti nel .blend una collezione `Collider` con i soli pezzi strutturali: l'esportatore la usa così com'è al posto della copia decimata.
- Con `box()` di `_comune.py` l'origine dell'oggetto è nell'origine del mondo: per inclinare un pezzo usa `o.data.transform(Matrix.Translation(c) @ Matrix.Rotation(...))`, non `rotation_euler`.
