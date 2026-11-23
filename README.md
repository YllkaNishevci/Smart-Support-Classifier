
# Smart-Support-Classifier

## Përshkrimi i projektit

Smart-Support-Classifier është një projekt Bachelor që synon klasifikimin automatik të kërkesave të mbështetjes teknike duke përdorur algoritme të Machine Learning.

Sistemi analizon tekstin e kërkesës dhe parashikon kategorinë përkatëse.

Projekti përfshin një aplikacion web të zhvilluar me Streamlit, i cili mundëson klasifikimin interaktiv, paraqitjen e probabiliteteve dhe ruajtjen e historikut të parashikimeve.

## Kategoritë e klasifikimit

Sistemi klasifikon kërkesat teknike në katër kategori:

- **Login Issue** - Probleme me hyrjen në llogari dhe autentikimin.
- **Software Issue** - Probleme me aplikacionet dhe softuerin.
- **Network Issue** - Probleme me rrjetin dhe lidhjen e internetit.
- **Access Request** - Kërkesa për leje dhe të drejta qasjeje.

## Teknologjitë e përdorura

- Python
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Streamlit
- Matplotlib
- Joblib
- Git dhe GitHub

## Metodologjia

Procesi i zhvillimit përfshin këto faza:

1. Mbledhja dhe përgatitja e të dhënave.
2. Pastrimi dhe normalizimi i tekstit.
3. Transformimi i tekstit në karakteristika numerike me TF-IDF.
4. Trajnimi i modeleve Multinomial Naive Bayes dhe Logistic Regression.
5. Vlerësimi dhe krahasimi i performancës së modeleve.
6. Përmirësimi i modelit Logistic Regression.
7. Testimi me kërkesa nga një dataset publik.
8. Zhvillimi i ndërfaqes web me Streamlit.
9. Implementimi i historikut dhe kontrollit manual për parashikimet me probabilitet të ulët.

## Rezultatet eksperimentale

| Testimi | Accuracy | Macro F1-score |
|---|---:|---:|
| Modeli fillestar Logistic Regression | 92% | 91.99% |
| Modeli i përmirësuar | 96% | 96.15% |
| Testimi me dataset publik | 70% | 62.72% |

Rezultatet e para janë marrë nga të dhëna sintetike të përdorura gjatë zhvillimit.

Testimi me 20 kërkesa të përzgjedhura nga një dataset publik tregoi performancë më të ulët.

Rezultatet duhen interpretuar duke marrë parasysh madhësinë e vogël dhe shpërndarjen jo të barabartë të kategorive në testimin publik.

Rezultati prej 96% nuk duhet interpretuar si vlerësim plotësisht i pavarur, pasi gjatë zhvillimit janë analizuar gabimet e mëparshme të modelit.

## Aplikacioni web - Streamlit

Për të mundësuar përdorimin praktik të klasifikuesit, është zhvilluar një ndërfaqe web me Streamlit.

Aplikacioni ofron këto funksione:

- Vendosjen e një kërkese teknike përmes një fushe teksti.
- Klasifikimin automatik të kërkesës.
- Shfaqjen e kategorisë së parashikuar.
- Paraqitjen e probabilitetit të modelit.
- Vizualizimin e probabiliteteve për katër kategoritë.
- Shfaqjen e një paralajmërimi për kontroll manual kur probabiliteti maksimal është nën 50%.
- Ruajtjen e parashikimeve në një fajll CSV.
- Shfaqjen e historikut të klasifikimeve.
- Leximin e tekstit të plotë të kërkesave të mëparshme.

Pragu prej 50% është një rregull praktik i aplikacionit dhe nuk garanton që parashikimet mbi këtë prag janë gjithmonë të sakta.

### 1. Ndërfaqja kryesore

Figura paraqet ndërfaqen fillestare të aplikacionit, ku përdoruesi mund të vendosë një kërkesë teknike.

![Ndërfaqja kryesore](docs/screenshots/01-main-interface.png)

*Figura 1. Ndërfaqja kryesore e aplikacionit Smart Support Classifier.*

### 2. Rezultati i klasifikimit

Pas shtypjes së butonit **Classify Ticket**, aplikacioni shfaq kategorinë e parashikuar dhe probabilitetin përkatës.

![Rezultati i klasifikimit](docs/screenshots/02-classification-result.png)

*Figura 2. Rezultati i klasifikimit automatik të një kërkese teknike.*

### 3. Probabilitetet sipas kategorive

Aplikacioni paraqet një grafik dhe një tabelë me probabilitetet e modelit për secilën kategori.

![Probabilitetet e kategorive](docs/screenshots/03-category-probabilities.png)

*Figura 3. Paraqitja grafike e probabiliteteve të klasifikimit.*

### 4. Historiku i parashikimeve

Çdo klasifikim ruhet në historik së bashku me datën, kërkesën, kategorinë, probabilitetin dhe statusin e kontrollit manual.

Funksioni **View Full Ticket** mundëson leximin e plotë të kërkesave të regjistruara.

![Historiku i klasifikimeve](docs/screenshots/04-prediction-history.png)

*Figura 4. Historiku i klasifikimeve dhe shfaqja e plotë e kërkesave teknike.*

## Struktura e projektit

```text
Smart-Support-Classifier/
|
|-- .streamlit/
|   |-- config.toml
|
|-- data/
|   |-- train_extended.csv
|   |-- final_test.csv
|   |-- ...
|
|-- models/
|   |-- logistic_regression_improved.pkl
|   |-- tfidf_vectorizer_improved.pkl
|   |-- ...
|
|-- src/
|   |-- preprocessing.py
|   |-- train.py
|   |-- train_improved.py
|   |-- predict.py
|   |-- history.py
|   |-- ...
|
|-- tests/
|   |-- test_preprocessing.py
|   |-- test_model.py
|   |-- test_history.py
|
|-- docs/
|   |-- screenshots/
|   |   |-- 01-main-interface.png
|   |   |-- 02-classification-result.png
|   |   |-- 03-category-probabilities.png
|   |   |-- 04-prediction-history.png
|   |
|   |-- prediction_history.csv
|   |-- methodology.md
|   |-- experimental_results.md
|   |-- labeling_guidelines.md
|
|-- app.py
|-- main.py
|-- README.md
|-- requirements.txt
|-- .gitignore
```

Disa dataset-e, dokumente dhe rezultate të ndërmjetme ruhen vetëm lokalisht dhe nuk përfshihen në repository.

## Ekzekutimi i projektit

### 1. Krijimi i ambientit virtual

Nga folderi kryesor i projektit:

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

### 4. Ekzekutimi i aplikacionit web

```powershell
python -m streamlit run app.py
```

Aplikacioni hapet në shfletues në adresën:

http://localhost:8501

Për ekzekutimin e aplikacionit kërkohen modeli i trajnuar dhe vektorizuesi TF-IDF në folderin `models/`.

### 5. Ekzekutimi përmes terminalit

Projekti mund të përdoret edhe pa ndërfaqe grafike:

```powershell
python -m src.predict
```

Programi pranon një kërkesë teknike dhe shfaq kategorinë e parashikuar, probabilitetet dhe nivelin e besueshmërisë.

Për të përfunduar përdorimin interaktiv, shkruhet `exit`.

## Modeli i përdorur

Aplikacioni web përdor modelin e përmirësuar Logistic Regression dhe vektorizuesin TF-IDF.

Fajllat përkatës janë:

- `models/logistic_regression_improved.pkl`
- `models/tfidf_vectorizer_improved.pkl`

Modeli është trajnuar duke përdorur Scikit-learn.

Teksti përpunohet përmes funksionit `clean_text`, transformohet me TF-IDF dhe klasifikohet nga modeli Logistic Regression.

Probabilitetet e parashikimit llogariten përmes metodës `predict_proba()`.

Këto vlera janë probabilitete të modelit dhe nuk përfaqësojnë domosdoshmërisht probabilitete të kalibruara të saktësisë.

## Ruajtja e historikut

Parashikimet regjistrohen në:

`docs/prediction_history.csv`

Për çdo parashikim ruhen:

- Data dhe ora.
- Teksti i kërkesës.
- Kategoria e parashikuar.
- Probabiliteti maksimal.
- Statusi i kontrollit manual.
- Probabilitetet për secilën kategori.

Historiku mund të shikohet përmes aplikacionit Streamlit.

## Testimi automatik

Projekti përmban teste automatike për përpunimin e tekstit, modelin dhe ruajtjen e historikut.

Testet mund të ekzekutohen me komandën:

```powershell
python -m unittest discover -s tests -v
```

Gjatë zhvillimit, 10 teste automatike kanë kaluar me sukses.

## Dokumentacioni shtesë

- `docs/methodology.md` - Metodologjia e projektit.
- `docs/experimental_results.md` - Rezultatet eksperimentale.
- `docs/labeling_guidelines.md` - Rregullat e kategorizimit.
- `docs/screenshots/` - Fotografitë e ndërfaqes së aplikacionit.

## Kufizimet

- Dataset-i fillestar është sintetik.
- Testimi publik përmban vetëm 20 kërkesa të pranuara pas shqyrtimit manual.
- Kategoritë e testimit publik nuk janë të balancuara.
- Performanca mund të ndryshojë për kërkesa reale dhe gjuhë të ndryshme.
- Modeli mund të japë parashikime edhe për tekst që nuk lidhet me mbështetjen teknike.
- Pragu i kontrollit manual nuk zbulon domosdoshmërisht të gjitha parashikimet e pasakta.
- Modeli i përmirësuar është zhvilluar duke analizuar gabimet e mëparshme, prandaj rezultati sintetik nuk përfaqëson një vlerësim plotësisht të pavarur.
- Testimi publik është i vogël dhe rezultatet nuk mund të përgjithësohen pa vlerësim shtesë.

## Qëllimi akademik

Projekti është zhvilluar si pjesë e punimit Bachelor për të demonstruar përdorimin e teknikave të Machine Learning në automatizimin e klasifikimit të kërkesave të mbështetjes teknike.

Ai kombinon përpunimin e gjuhës natyrore, algoritmet e klasifikimit, vlerësimin eksperimental dhe zhvillimin e një ndërfaqeje praktike për përdoruesin.
