# Chiesa madre dei Santi Pancrazio e Francesco d'Assisi (San Pancrazio Salentino): fonti

Modello tutto di geometria (`Modelli/sanpancrazio_chiesa_madre.py`), senza foto incollate: 33.495 triangoli da vicino, 17.489 da lontano, 500 per le collisioni.

- **Pianta**: ortofoto 2006-2023 della Regione Puglia (SIT Puglia) e OpenStreetMap (© contributori OSM, ODbL).
- **Alzati**, foto usate solo come riferimento, mai come texture né copiate qui (dove non è scritto, le pagine non indicano autore e licenza):
  - `via` (facciata) e `nord` (retro e campanile dalla via), più l'interno: Terra dei Messapi, https://www.terradeimessapi.it/en/?p=175
  - `notte` (facciata): foto di Florixc, Wikimedia Commons, CC0, vista su https://www.vivalapuglia.it/chiesa-santi-pancrazio-e-francesco-san-pancrazio-salentino/
  - `campo` (dalla piazza, col fianco a ponente): https://www.immaginasalento.it/salento/san-pancrazio-salentino/
  - `volo` (dall'aereo, da nord): Brindisiweb, https://www.brindisiweb.it/?p=san_pancrazio&s=vivieconosci
- **Storia e descrizione**: Comune di San Pancrazio, https://comune.sanpancraziosalentino.br.it/vivere-il-comune/luoghi/parrocchia-santi-pancrazio-e-francesco-dassisi-2/
  (croce latina a una navata, facciata neoclassica, cupola restaurata con la maiolica, campanile in asse a quattro piani con la statua del santo in cima; 1860-1872); Viva la Puglia (progetto di Giuseppe Magliola, restauro del 1954); Discover Terra dei Messapi (campana del 1619).
- **Rilievi e planimetrie**: cercati, non trovati.

## Come sono state prese le misure

Cinque foto risolte insieme (`misure.json`): scarto medio da 1 a 3 pixel. La larghezza viene dall'alto, le altezze dall'incrocio delle foto.
La foto dall'aereo da sola sbagliava l'inclinazione (campanile e coro più alti di 1,5 m): si è raddrizzata aggiungendo l'attico e le ali della facciata, e
dicendo al calcolo che ogni cornicione del campanile e ogni muro dietro sta in piano.

## Stimati o plausibili

- Fianco a levante: si vede solo dall'alto, è uguale a quello a ponente. Finestre della navata e del fianco ricavate dall'interno e dalla foto di scorcio.
- Fianchi corti delle sagrestie, lati sud e ovest del campanile (uguali agli altri due), testate del transetto sotto i 5 metri.
- La statua in cima al campanile è una figura col braccio alzato e la palma: nelle foto si vede solo la sagoma.
- La lapide in facciata ha righe senza testo; il totem davanti alla porta non porta scritte.
