
# Smart-Support-Classifier

## Përshkrimi

Smart-Support-Classifier është një sistem për klasifikimin automatik të kërkesave të mbështetjes teknike duke përdorur Machine Learning dhe teknika të përpunimit të gjuhës natyrore (NLP).

Projekti është zhvilluar në kuadër të punimit të diplomës Bachelor në Universitetin e Prishtinës, Fakulteti i Inxhinierisë Elektrike dhe Kompjuterike (FIEK).

**Autorja:** Yllka Nishevci  
**Mentori:** Prof. Dr. Avni Rexhepi  
**Viti:** 2026

## Kategoritë e klasifikimit

- **Login Issue** – Probleme me autentikimin.
- **Software Issue** – Probleme me aplikacionet.
- **Network Issue** – Probleme me lidhjet e rrjetit.
- **Access Request** – Kërkesa për qasje dhe autorizime.

## Teknologjitë

- Python 3.12.10
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Pandas dhe NumPy
- Streamlit
- Matplotlib

## Funksionalitetet

- Klasifikimi automatik i kërkesave teknike.
- Shfaqja e kategorisë së parashikuar.
- Shfaqja e probabiliteteve për secilën kategori.
- Identifikimi i kërkesave që kërkojnë shqyrtim manual.
- Ruajtja e historikut të klasifikimeve.
- Shfaqja e përmbajtjes së plotë të kërkesave.
- Ndërfaqja grafike përmes Streamlit.
- Ndërfaqja përmes terminalit (CLI).

## Rezultatet eksperimentale

| Modeli | Dataset-i | Accuracy | Macro F1-score |
|---|---|---:|---:|
| Multinomial Naive Bayes | Sintetik | 92.00% | 91.99% |
| Logistic Regression | Sintetik | 92.00% | 91.99% |
| Improved Logistic Regression | Sintetik | 96.00% | 96.15% |
| Improved Logistic Regression | Publik | 70.00% | 62.72% |

Modeli i përmirësuar është trajnuar me 93 kërkesa dhe është vlerësuar me 25 kërkesa sintetike dhe 20 kërkesa nga dataset-i publik.

Rezultati prej 96% nuk përfaqëson një vlerësim plotësisht të pavarur, pasi analiza paraprake e gabimeve ka ndikuar në përmirësimin e modelit.

![Model Performance](docs/final_results_comparison.png)

## Ndërfaqja e aplikacionit

### Ndërfaqja kryesore

![Main Interface](docs/screenshots/01-main-interface.png)

### Rezultati i klasifikimit

![Classification Result](docs/screenshots/02-classification-result.png)

## Struktura e projektit

```text
Smart-Support-Classifier/
│
├── data/
├── docs/
├── experiments/
│   ├── analysis/
│   ├── baseline/
│   ├── data_preparation/
│   └── evaluation/
├── models/
├── src/
│   ├── __init__.py
│   ├── classifier.py
│   ├── preprocessing.py
│   ├── history.py
│   ├── predict.py
│   └── train_improved.py
├── tests/
├── app.py
├── requirements.txt
└── README.md
```

## Instalimi

Projekti është zhvilluar dhe testuar me Python 3.12.10.

```powershell
git clone https://github.com/YllkaNishevci/Smart-Support-Classifier.git
cd Smart-Support-Classifier
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Repository kërkon qasje të autorizuar nëse është privat.

## Ekzekutimi

### Ndërfaqja grafike (GUI)

```powershell
python -m streamlit run app.py
```

### Ndërfaqja përmes terminalit (CLI)

```powershell
python -m src.predict
```

### Trajnimi i modelit të përmirësuar

```powershell
python -m src.train_improved
```

## Testimi

```powershell
python -m unittest discover -s tests -v
```

Rezultati përfundimtar: **10/10 teste të kaluara.**

Instalimi i varësive, testet automatike dhe funksionimi i aplikacionit janë verifikuar edhe në një klon të ri të repository-t nga GitHub.

## Burimi i dataset-it publik

Për testimin me kërkesa reale është përdorur një nëngrup prej 20 kërkesash nga dataset-i publik *Classification of IT Support Tickets*.

- **Autori:** Leonardo Santiago Benitez Pereira
- **Institucioni:** Federal Institute of Santa Catarina
- **Viti:** 2022
- **Platforma:** Zenodo
- **Versioni:** v2
- **Licenca:** Creative Commons Attribution 4.0 International (CC BY 4.0)
- **DOI:** https://doi.org/10.5281/zenodo.7648117

Dataset-i origjinal përmban 2,229 kërkesa të klasifikuara në 7 kategori.

Për nevojat e projektit është realizuar përzgjedhja dhe rietiketimi i kërkesave sipas katër kategorive të sistemit.

Integriteti i skedarëve burimorë `X_test.csv` dhe `y_test.csv` është verifikuar përmes MD5, duke konfirmuar përputhjen me skedarët e publikuar në Zenodo.

Burimi: [Classification of IT Support Tickets](https://zenodo.org/records/7648117)

Licenca: [CC BY 4.0 International](https://creativecommons.org/licenses/by/4.0/)

## Kufizimet

- Projekti përdor kryesisht të dhëna sintetike në gjuhën angleze.
- Madhësia e dataset-it të trajnimit dhe testimit është e kufizuar.
- Probabilitetet e modelit nuk janë të kalibruara dhe nuk garantojnë saktësinë e parashikimeve.
- Dataset-i publik dhe historiku i klasifikimeve ruhen lokalisht për arsye privatësie.
- Riprodhimi i plotë i testimit publik kërkon skedarët burimorë dhe nëngrupin e përzgjedhur e të rietiketuar.

## Dokumentacioni

- [Metodologjia](docs/methodology.md)
- [Rezultatet eksperimentale](docs/experimental_results.md)
- [Udhëzimet e etiketimit](docs/labeling_guidelines.md)

---

Punim diplome Bachelor | FIEK | Universiteti i Prishtinës | 2026
