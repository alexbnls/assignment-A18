# Assignment A18 -- Ridondanza dei segnali di localizzazione

**Strumenti Formali per la Bioinformatica, A.A. 2026/2027** ยท Gruppo
**BioLogic**: Gaetano Aprile, Alessandro De Bonis, Luigi Artuso

## Obiettivo

Domanda di ricerca: **quanti descrittori di localizzazione del lievito
contengono informazione ridondante?**

Sul dataset UCI Yeast (8 descrittori numerici, 10 classi di
localizzazione cellulare) si:

1.  calcola la matrice di correlazione tra gli 8 descrittori e si
    individuano i gruppi fortemente associati;
2.  applica una regola fissata a priori che conserva **un rappresentante
    per gruppo**, calcolata solo sul training di ogni fold;
3.  confronta lo **stesso classificatore sugli stessi fold** con tutti
    gli 8 descrittori e con il set ridotto, misurando F1 macro e recall
    per classe;
4.  aggiunge un controllo (rimozione casuale di descrittori della stessa
    numerositร ) e un'analisi di sensibilitร  alla soglia.

## Struttura

``` text
assignment-A18/
โ”โ”€โ”€ README.md
โ”โ”€โ”€ requirements.txt
โ”โ”€โ”€ data/                     yeast.data, yeast.names e istruzioni (data/README.md)
โ”โ”€โ”€ src/common.py             caricamento, parametri fissati, CV, modello, regola di riduzione
โ”โ”€โ”€ notebooks/
โ”   โ”โ”€โ”€ 01_eda.ipynb              analisi esplorativa
โ”   โ”โ”€โ”€ 02_correlazioni.ipynb     correlazioni, gruppi, stabilitร , controllo casuale
โ”   โ””โ”€โ”€ 03_classificazione.ipynb  confronto 8 descrittori vs set ridotto, recall, soglie
โ”โ”€โ”€ results/                  tabelle (.csv) e figure (.png)
โ””โ”€โ”€ report.pdf                relazione completa, con i testi dei risultati
```

## Parametri fissati prima dell'analisi (`src/common.py`)

  --------------------------------------------------------------------------------------------------
  Scelta                              Valore
  ----------------------------------- --------------------------------------------------------------
  Seed                                42

  Duplicati                           rimosse le righe con descrittori e classe identici (1.484 โ’
                                      1.453)

  Correlazione                        Pearson, valore assoluto, calcolata solo sul training del fold

  Soglia di ridondanza                \|r\| โฅ 0,5

  Gruppi                              componenti connesse del grafo con archi \|r\| โฅ 0,5

  Rappresentante                      \|r\| media piรน alta verso gli altri membri; a paritร , primo
                                      nell'ordine delle colonne

  Cross-validation                    5 fold stratificati ร— 10 ripetizioni (50 fold),
                                      `RepeatedStratifiedKFold`

  Classificatore                      `StandardScaler` +
                                      `LogisticRegression(max_iter=5000, class_weight="balanced")`

  Metriche                            F1 macro (`zero_division=0`), recall per classe
  --------------------------------------------------------------------------------------------------

## Come riprodurre

``` bash
git clone https://github.com/alexbnls/assignment-A18.git
cd assignment-A18
python -m venv .venv && source .venv/bin/activate   # Windows: python -m venv .venv\Scripts\activate
pip install -r requirements.txt
cd notebooks
jupyter nbconvert --to notebook --execute --inplace 01_eda.ipynb
jupyter nbconvert --to notebook --execute --inplace 02_correlazioni.ipynb
jupyter nbconvert --to notebook --execute --inplace 03_classificazione.ipynb
```

I notebook vanno eseguiti dalla cartella `notebooks/` (usano i percorsi
relativi `../data`, `../src`, `../results`). Ogni notebook รจ
indipendente dagli altri e scrive i propri file in `results/`.

## Output

  -----------------------------------------------------------------------
  Notebook                            File in `results/`
  ----------------------------------- -----------------------------------
  01_eda                              `eda_numerosita_classi.csv`,
                                      `eda_descrittive.csv`,
                                      `fig_eda_classi.png`,
                                      `fig_eda_distribuzioni.png`

  02_correlazioni                     `fig_heatmap_pearson.png`,
                                      `fig_heatmap_spearman.png`,
                                      `gruppi_per_soglia.csv`,
                                      `stabilita_gruppi_fold.csv`,
                                      `controllo_casuale.csv`,
                                      `fig_controllo_casuale.png`

  03_classificazione                  `f1_per_fold.csv`,
                                      `confronto_f1.csv`,
                                      `recall_per_classe.csv`,
                                      `fig_recall_per_classe.png`,
                                      `fig_confusione.png`,
                                      `sweep_soglia.csv`,
                                      `fig_sweep_soglia.png`
  -----------------------------------------------------------------------

I testi dei risultati e delle analisi sono inclusi direttamente in
`report.pdf` e non vengono salvati separatamente nella cartella
`results/`.

## Dati

Nakai, K. (1991). *Yeast* \[Dataset\]. UCI Machine Learning Repository.
https://doi.org/10.24432/C5KG68 --- licenza CC BY 4.0. Dettagli in
`data/README.md`.
