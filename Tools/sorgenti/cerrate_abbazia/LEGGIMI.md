# Abbazia di Santa Maria di Cerrate (fra Squinzano e Casalabate): fonti

Modello tutto di geometria (`Modelli/cerrate_abbazia.py`), senza foto incollate: 86.902 triangoli da vicino, 24.999 da lontano, 1.549 per le collisioni.
Aranci, cipresso e pini sono arredi della libreria (`Tools/modelli/agrumi_cipresso.py`, campo `arredi` del luogo), non stanno nel modello.

- **Rilievo** (pianta di tutto il complesso, pianta e prospetti della chiesa), usato solo per le misure: Marcella D'Onofrio e altri, «Territori della Cultura» 29 (2017), Centro Universitario Europeo
  per i Beni Culturali, https://univeur.org/wp-content/uploads/2026/02/TdC29_DOnofrio.pdf
- **Controprova in pianta**: ortofoto 2016-2023 e Carta Tecnica, © Regione Puglia – SIT Puglia. La pianta del rilievo cade sulle case, sui muri e sul frutteto della foto.
  La Carta Tecnica sbaglia le altezze (museo 5,6 m: dalle foto sono 9): non usata per quelle.
- **Foto** (solo riferimento, mai come texture né copiate qui): Brundarte, https://www.brundarte.it/labbazia-santa-maria-cerrate-recenti-restauri/
- **Storia e descrizione**: FAI, https://fondoambiente.it/news/riapre-al-culto-la-chiesa-dellabbazia-di-cerrate ;
  Finestre sull'Arte, https://www.finestresullarte.info/opere-e-artisti/abbazia-santa-maria-cerrate ;
  Touring Club, https://www.touringclub.it/destinazioni/lecce/vedere/214652-abbazia-di-s-maria-di-cerrate

## Come sono state prese le misure

Le misure in orizzontale vengono dalla pianta del rilievo (10,42 pixel al metro: la funzione `M()` della ricetta). Le altezze dall'incrocio di 16 foto risolte insieme alla pianta
(`misure.json`): scarto medio da 0,1 a 3,5 pixel; due fotocamere indipendenti danno la stessa altezza entro 10-20 cm. Di `f20` (le absidi) la posizione è un po' incerta: il modello
appare più grande di un decimo, mentre torna nel rilievo. `f127` è scattata dalla loggia e `f15` dalla terrazza, a ridosso dei muri (`taglia` in `misure.json`).

## Stimati o plausibili

- Lati esterni della casa monastica (finestre, altezza degli speroni), retro di museo e scuderie: nelle foto si vede soprattutto il cortile.
- I sedici capitelli del portico sono tre tipi della libreria messi a rotazione, non il ritratto di ognuno. Le sei figure dell'arco del portale hanno posto e misura veri, pose di libreria.
- L'affresco della lunetta è ridotto a macchie di colore; gli scudi del pozzo sono lisci; non c'è nessuna scritta.
- Numero e posto degli aranci dall'ortofoto 2019, i pini attorno solo come massa.
- La chiesa è chiusa dalla tenda: l'interno con gli affreschi non è fatto.
- La stradina è accorciata come tutta la campagna del gioco.
