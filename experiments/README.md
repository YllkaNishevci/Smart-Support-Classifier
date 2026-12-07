# Eksperimentet – Smart-Support-Classifier

Ky direktorium përmban skriptet e përdorura gjatë zhvillimit, trajnimit, analizimit dhe vlerësimit të modeleve të Machine Learning.

## 1. Organizimi

| Direktoriumi | Përshkrimi |
|---|---|
| `baseline/` | Trajnimi fillestar dhe krahasimi i modeleve |
| `data_preparation/` | Përgatitja dhe etiketimi i dataset-eve |
| `evaluation/` | Vlerësimi i performancës |
| `analysis/` | Analiza e gabimeve dhe rezultateve |

## 2. Riprodhimi i eksperimenteve

Komandat ekzekutohen nga direktoriumi kryesor i projektit, me ambientin virtual të aktivizuar.

### Trajnimi fillestar

```bash
python -m experiments.baseline.train
```

Trajnon Logistic Regression dhe Multinomial Naive Bayes duke përdorur 75 kërkesa për trajnim dhe 25 për testim.

### Trajnimi i modelit të përmirësuar

```bash
python -m src.train_improved
```

Përdor dataset-in e zgjeruar me 93 kërkesa për trajnim.

### Krahasimi i modeleve

```bash
python -m experiments.baseline.compare_models
```

### Testimi me dataset publik

```bash
python -m experiments.evaluation.evaluate_public_test
```

Ky eksperiment kërkon skedarin lokal `data/final_test.csv`.

### Krahasimi përfundimtar

```bash
python -m experiments.evaluation.compare_final_results
```

### Testet automatike

```bash
python -m unittest discover -s tests -v
```

## 3. Rezultatet e verifikuara

| Modeli | Accuracy | Macro F1 |
|---|---:|---:|
| Logistic Regression | 92.00% | 91.99% |
| Naive Bayes | 92.00% | 91.99% |
| Improved Logistic Regression | 96.00% | 96.15% |
| Improved LR – Public Test | 70.00% | 62.72% |

Cross-validation me 5 folds:

- Logistic Regression: 93.33%.
- Naive Bayes: 89.33%.

## 4. Etiketimi i dataset-it publik

Nga 40 kërkesa të shqyrtuara manualisht, 20 janë pranuar për testimin përfundimtar.

- Access Request: 10
- Software Issue: 7
- Login Issue: 2
- Network Issue: 1

Skripti i etiketimit është harmonizuar me përzgjedhjen përfundimtare manuale.

Të dhënat publike të përdorura lokalisht nuk përfshihen në repository.

## 5. Skedarët e rezultateve

- `docs/baseline_model_comparison.csv` – metrikat e modeleve fillestare.
- `docs/model_comparison.csv` – krahasimi i parashikimeve individuale.
- `docs/cross_validation_results.csv` – rezultatet e cross-validation.
- `docs/final_results_comparison.csv` – krahasimi përfundimtar.

## 6. Kufizimet

Dataset-et janë relativisht të vogla. Dataset-i publik ka shpërndarje jo të balancuar të kategorive.

Rezultati prej 96% është arritur në testin sintetik, i cili është përdorur gjatë procesit të përmirësimit të modelit, prandaj nuk përfaqëson një vlerësim plotësisht të pavarur.

Disa skripte janë ruajtur për dokumentimin e fazave eksperimentale dhe nuk kërkohen për funksionimin e aplikacionit.

Skriptet e trajnimit dhe përgatitjes së të dhënave mund të mbishkruajnë skedarët ekzistues. Rekomandohet krijimi i kopjeve rezervë para ekzekutimit.