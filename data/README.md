# Dati

**Dataset:** Yeast (UCI Machine Learning Repository, id 110)
**Pagina:** https://archive.ics.uci.edu/dataset/110/yeast
**Citazione:** Nakai, K. (1991). *Yeast* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5KG68
**Licenza:** Creative Commons Attribution 4.0 International (CC BY 4.0)

## File

| File | Contenuto |
|---|---|
| `yeast.data` | 1.484 righe, 10 colonne separate da spazi, senza intestazione |
| `yeast.names` | descrizione originale del dataset e delle variabili |

I due file sono già inclusi in questa cartella (dimensioni ridotte, licenza CC BY 4.0).
Per riscaricarli: dalla pagina UCI scegliere *Download*, estrarre lo zip e copiare `yeast.data` e `yeast.names` qui.

## Colonne

1. `sequence_name`: codice SWISS-PROT della proteina (identificativo, **non** usato come predittore)
2. `mcg`: riconoscimento della sequenza segnale, metodo di McGeoch
3. `gvh`: riconoscimento della sequenza segnale, metodo di von Heijne
4. `alm`: punteggio del programma ALOM (regioni transmembrana)
5. `mit`: analisi discriminante della regione N-terminale (proteine mitocondriali e non)
6. `erl`: presenza della sottostringa HDEL (ritenzione nel lume del reticolo endoplasmatico), binario
7. `pox`: segnale di indirizzamento perossisomiale nel C-terminale
8. `vac`: analisi discriminante del contenuto amminoacidico (proteine vacuolari ed extracellulari)
9. `nuc`: analisi discriminante dei segnali di localizzazione nucleare
10. `localization`: classe di localizzazione (CYT, NUC, MIT, ME3, ME2, ME1, EXC, VAC, POX, ERL)

## Preprocessing comune

`load_yeast()` in `src/common.py` rimuove le righe con descrittori e classe identici, mantenendo la prima occorrenza: da 1.484 si passa a **1.453** righe (31 rimosse). Nessun valore mancante.
