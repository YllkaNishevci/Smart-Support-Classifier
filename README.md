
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

- Python
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Pandas dhe NumPy
- Streamlit
- Matplotlib

## Funksionalitetet

- Klasifikimi automatik i kërkesave teknike.
- Shfaqja e kategorisë dhe probabiliteteve të modelit.
- Identifikimi i kërkesave për shqyrtim manual.
- Ruajtja dhe shfaqja e historikut.
- Ndërfaqja grafike dhe ndërfaqja CLI.

## Rezultatet

| Modeli | Dataset-i | Accuracy | Macro F1 |
|---|---|---:|---:|
| Naive Bayes | Sintetik | 92% | 91.99% |
| Logistic Regression | Sintetik | 92% | 91.99% |
| Improved Logistic Regression | Sintetik | 96% | 96.15% |
| Improved Logistic Regression | Publik | 70% | 62.72% |

Modeli përfundimtar është trajnuar me 93 kërkesa sintetike dhe është vlerësuar me 25 kërkesa sintetike dhe 20 kërkesa nga një dataset publik.

Rezultati prej 96% nuk përfaqëson një vlerësim plotësisht të pavarur, pasi përmirësimet janë realizuar pas analizimit të gabimeve të modelit fillestar.

![Model Performance](docs/final_results_comparison.png)

## Ndërfaqja e aplikacionit

![Main Interface](docs/screenshots/01-main-interface.png)

![Classification Result](docs/screenshots/02-classification-result.png)

## Struktura e projektit

```text
Smart-Support-Classifier/
├── data/
├── docs/
├── experiments/
│   ├── analysis/
│   ├── baseline/
│   ├── data_preparation/
│   └── evaluation/
├── models/
├── src/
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

```powershell
git clone https://github.com/YllkaNishevci/Smart-Support-Classifier.git
cd Smart-Support-Classifier

python -m venv .venv
.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

Repository kërkon qasje të autorizuar nëse është privat.

## Ekzekutimi

**Ndërfaqja grafike:**

```bash
python -m streamlit run app.py
```

**Ndërfaqja CLI:**

```bash
python -m src.predict
```

**Testet automatike:**

```bash
python -m unittest discover -s tests -v
```

Rezultati i fundit: 10/10 teste të kaluara.

## Kufizimet

Projekti përdor kryesisht të dhëna sintetike në gjuhën angleze. Probabilitetet e modelit nuk janë të kalibruara dhe nuk garantojnë saktësinë e parashikimeve.

Dataset-i publik dhe historiku ruhen lokalisht për arsye privatësie. Burimi dhe licenca e dataset-it publik mbeten për verifikim, ndërsa riprodhimi i plotë i testimit publik kërkon fajlla shtesë.

## Dokumentacioni

- [Metodologjia](docs/methodology.md)
- [Rezultatet eksperimentale](docs/experimental_results.md)
- [Udhëzimet e etiketimit](docs/labeling_guidelines.md)

---

Punim diplome Bachelor | FIEK | Universiteti i Prishtinës | 2026
