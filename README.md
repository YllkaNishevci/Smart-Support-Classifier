
# Smart-Support-Classifier

## Përshkrimi i projektit

Smart-Support-Classifier është një projekt Bachelor që synon klasifikimin automatik të kërkesave të mbështetjes teknike duke përdorur algoritme të Machine Learning.

Sistemi analizon tekstin e kërkesës dhe parashikon kategorinë përkatëse.

## Kategoritë e klasifikimit

- Login Issue
- Software Issue
- Network Issue
- Access Request

## Teknologjitë e përdorura

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Matplotlib

## Metodologjia

1. Mbledhja dhe përgatitja e të dhënave.
2. Pastrimi i tekstit.
3. Transformimi i tekstit me TF-IDF.
4. Trajnimi i modeleve të klasifikimit.
5. Vlerësimi i performancës.
6. Përmirësimi i modelit Logistic Regression.
7. Testimi me kërkesa nga një dataset publik.

## Rezultatet eksperimentale

| Testimi | Accuracy | Macro F1-score |
|---|---:|---:|
| Modeli fillestar Logistic Regression | 92% | 91.99% |
| Modeli i përmirësuar | 96% | 96.15% |
| Testimi me dataset publik | 70% | 62.72% |

Rezultatet e para janë marrë nga të dhëna sintetike të përdorura gjatë zhvillimit. Testimi me 20 kërkesa të përzgjedhura nga një dataset publik tregoi performancë më të ulët.

Rezultatet duhen interpretuar duke marrë parasysh madhësinë e vogël dhe shpërndarjen jo të barabartë të kategorive në testimin publik.

## Struktura e projektit

- `data/` - Dataset-et për trajnim dhe testim.
- `models/` - Modelet e trajnuara dhe vektorizuesit TF-IDF.
- `src/` - Kodi Python për përpunim, trajnim, klasifikim dhe vlerësim.
- `docs/` - Dokumentacioni, rezultatet dhe grafikët.
- `main.py` - Programi kryesor.
- `requirements.txt` - Varësitë Python.

Disa dataset-e dhe rezultate të ndërmjetme ruhen vetëm lokalisht dhe nuk përfshihen në repository.

## Ekzekutimi i projektit

### 1. Krijimi i ambientit virtual

```powershell
python -m venv .venv
```

### 2. Aktivizimi në Windows PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalimi i varësive

```powershell
python -m pip install -r requirements.txt
```

### 4. Ekzekutimi i klasifikuesit

```powershell
python -m src.predict
```

Programi pranon një kërkesë teknike dhe shfaq kategorinë e parashikuar, probabilitetet dhe nivelin e besueshmërisë.

Kur besueshmëria është nën 50%, programi rekomandon kontroll manual.

## Modeli i përdorur

Aplikacioni përdor modelin e përmirësuar Logistic Regression:

- `models/logistic_regression_improved.pkl`
- `models/tfidf_vectorizer_improved.pkl`

## Dokumentacioni shtesë

- `docs/methodology.md` - Metodologjia e projektit.
- `docs/experimental_results.md` - Rezultatet eksperimentale.
- `docs/labeling_guidelines.md` - Rregullat e kategorizimit.

## Kufizimet

- Dataset-i fillestar është sintetik.
- Testimi publik përmban vetëm 20 kërkesa të pranuara pas shqyrtimit manual.
- Kategoritë e testimit publik nuk janë të balancuara.
- Performanca mund të ndryshojë për kërkesa reale dhe gjuhë të ndryshme.
- Modeli i përmirësuar është zhvilluar duke analizuar gabimet e mëparshme, prandaj rezultati sintetik nuk përfaqëson një vlerësim plotësisht të pavarur.

## Qëllimi akademik

Projekti është zhvilluar për të demonstruar përdorimin e teknikave të Machine Learning në automatizimin e klasifikimit të kërkesave të mbështetjes teknike.
