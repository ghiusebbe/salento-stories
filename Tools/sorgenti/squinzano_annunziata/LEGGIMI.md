# Santuario della Santissima Annunziata (Squinzano): fonti

Modello tutto di geometria (`Modelli/squinzano_annunziata.py`), senza foto incollate: 119.329 triangoli da vicino, 24.999 da lontano,
1.048 per le collisioni (scatole semplici; il portico e il sagrato si percorrono a piedi).

- **Pianta**: ortofoto 2006-2023 della Regione Puglia (SIT Puglia), Carta Tecnica e OpenStreetMap (© contributori OSM, ODbL).
- **Alzati**, foto usate solo come riferimento, mai come texture né copiate qui (autori e licenze non indicati nelle pagine):
  - `trequarti`: Comune di Squinzano, https://comune.squinzano.le.it/vivere-il-comune/luoghi/santuario-dell-annunziata-e-della-madonna-del-garofano/
  - `fronte`, `basso`: https://www.lalucedimaria.it/santuario-madonna-dellannunziata-e-del-garofano-dove-la-giovane-guari/
  - portico e pozzo: https://www.tgnordsalento.it/2026/09/25/il-pozzo-miracoloso-della-santissima-annunziata-di-squinzano-lacqua-che-sgorgo-quando-gli-uomini-avevano-ormai-rinunciato/
- **Storia**: https://www.valledellacupa.it/758-opere-maggiori/squinzano/2897-santuario-dell-annunziata.html e le pagine qui sopra: chiesa del 1618-1627, disegno di
  Marcello Ricciardi, voluta da Maria Manca dopo l'apparizione della Madonna del Garofano (21 ottobre 1618); ritoccata nel 1778; santuario dal 1971.
- **Rilievi e planimetrie**: cercati, non trovati.

## Come sono state prese le misure

Tre foto della chiesa risolte con `Tools/fotocamera_foto.py` (`misure.json`): scarto medio 2-3 pixel. Le due del portico, risolte a parte, 2-3 pixel.
z = 0 è il ripiano del sagrato, 0,84 m sopra la via. Il portico è girato di circa 5 gradi e mezzo rispetto alla chiesa.
Il contorno del modello combacia con le ortofoto 2016, 2019 e 2023, sagrato e portico compresi.

## Stimati o plausibili

- Fianco est: copiato dal fianco ovest, senza la porta laterale.
- Muro verso il chiostro: porte e finestre viste solo in parte; quelle a ponente sono plausibili. Ala bassa a levante e locali a ponente noti quasi solo dall'alto.
- Vani delle campane: forma vista, campane plausibili.
- Ornati minuti semplificati; la scritta del 1778 sul portale si vede come segni, senza testo. La vetrata ha piombi geometrici, non il disegno vero.
