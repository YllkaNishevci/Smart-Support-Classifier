
# Metodologjia e projektit

## 1. Qëllimi

Qëllimi i projektit Smart-Support-Classifier është klasifikimi automatik i kërkesave të mbështetjes teknike duke përdorur Machine Learning dhe teknika të përpunimit të gjuhës natyrore (NLP).

Sistemi klasifikon kërkesat në katër kategori:

- Login Issue
- Software Issue
- Network Issue
- Access Request

## 2. Përgatitja dhe ndarja e të dhënave

Dataset-i fillestar përmban 100 kërkesa sintetike të mbështetjes teknike, të shpërndara në mënyrë të barabartë në katër kategori.

Të dhënat fillestare janë ndarë në:

- 75 kërkesa për trajnim (75%).
- 25 kërkesa për testim (25%).

Ndarja është realizuar duke ruajtur proporcionin e kategorive dhe duke përdorur parametrin `random_state=42`.

Gjatë zhvillimit janë shtuar 18 kërkesa sintetike vetëm në grupin e trajnimit.

Pas zgjerimit, dataset-i përmban gjithsej 118 kërkesa sintetike:

- 93 kërkesa për trajnim.
- 25 kërkesa për testim.

Grupi origjinal i testimit është ruajtur i pandryshuar.

## 3. Parapërpunimi i tekstit

Tekstet pastrohen përpara vektorizimit dhe klasifikimit.

Procesi përfshin:

- Shndërrimin e shkronjave në të vogla.
- Largimin e karaktereve jashtë alfabetit anglez dhe hapësirave.
- Normalizimin e hapësirave ndërmjet fjalëve.

Parapërpunimi zbatohet në mënyrë të njëjtë gjatë trajnimit dhe klasifikimit të kërkesave të reja.

Implementimi gjendet në `src/preprocessing.py`.

## 4. Vektorizimi me TF-IDF

TF-IDF (Term Frequency–Inverse Document Frequency) përdoret për transformimin e tekstit në karakteristika numerike.

Kjo teknikë mundëson përfaqësimin numerik të fjalëve duke marrë parasysh frekuencën dhe rëndësinë e tyre në koleksionin e dokumenteve.

Vektorizuesi trajnohet vetëm me të dhënat e trajnimit dhe përdoret më pas për transformimin e të dhënave të testimit dhe kërkesave të reja.

Kjo shmang përfshirjen e informacionit nga grupi i testimit gjatë përshtatjes së vektorizuesit.

## 5. Modelet e Machine Learning

Në projekt janë përdorur dy algoritme të klasifikimit të mbikëqyrur:

- Multinomial Naive Bayes.
- Logistic Regression.

Pas krahasimit të rezultateve fillestare, Logistic Regression është zgjedhur për përmirësimin e mëtejshëm dhe implementimin në aplikacion.

Modeli i përmirësuar përdor parametrat:

- `max_iter=1000`
- `class_weight="balanced"`
- `random_state=42`

Modeli dhe vektorizuesi ruhen në:

- `models/logistic_regression_improved.pkl`
- `models/tfidf_vectorizer_improved.pkl`

Implementimi i trajnimit përfundimtar gjendet në `src/train_improved.py`.

## 6. Vlerësimi i performancës

Performanca e modeleve është analizuar duke përdorur:

- Accuracy
- Precision
- Recall
- F1-score
- Macro F1-score
- Confusion Matrix
- Cross-validation

Rezultatet kryesore janë:

| Modeli | Dataset-i | Accuracy | Macro F1-score |
|---|---|---:|---:|
| Multinomial Naive Bayes | Sintetik | 92.00% | 91.99% |
| Logistic Regression | Sintetik | 92.00% | 91.99% |
| Improved Logistic Regression | Sintetik | 96.00% | 96.15% |
| Improved Logistic Regression | Publik | 70.00% | 62.72% |

Modeli i përmirësuar ka klasifikuar saktë 24 nga 25 kërkesat sintetike të testimit.

Meqenëse përmirësimet janë realizuar pas analizimit të gabimeve të modelit fillestar, rezultati prej 96% nuk konsiderohet një vlerësim plotësisht i pavarur.

## 7. Burimi i dataset-it publik

Për vlerësimin me kërkesa reale është përdorur dataset-i publik:

**Classification of IT Support Tickets**

- Autori: Leonardo Santiago Benitez Pereira
- Institucioni: Federal Institute of Santa Catarina
- Viti: 2022
- Platforma: Zenodo
- Versioni: v2
- Licenca: Creative Commons Attribution 4.0 International (CC BY 4.0)
- DOI: https://doi.org/10.5281/zenodo.7648117

Dataset-i origjinal përmban 2,229 kërkesa të mbështetjes teknike, të organizuara në shtatë kategori.

Burimi origjinal:
https://zenodo.org/records/7648117

Licenca:
https://creativecommons.org/licenses/by/4.0/

### 7.1. Verifikimi i integritetit

Integriteti i skedarëve burimorë është verifikuar më 7 dhjetor 2026 duke përdorur algoritmin MD5.

| Skedari | MD5 |
|---|---|
| X_test.csv | 02328C4E09A78A41ACB22CE17E6E0312 |
| y_test.csv | 2F054C0E3D8CBBBD76ADF30D13A7710A |

Vlerat e skedarëve lokalë përputhen me vlerat e publikuara në Zenodo.

Ky verifikim konfirmon përputhjen e skedarëve burimorë, por nuk përbën verifikim të pavarur të etiketimit të mëvonshëm.

### 7.2. Përzgjedhja dhe rietiketimi

Për nevojat e projektit janë përzgjedhur 20 kërkesa nga dataset-i publik.

Kërkesat janë shqyrtuar manualisht dhe janë rietiketuar sipas katër kategorive të sistemit Smart-Support-Classifier.

Shpërndarja përfundimtare është:

| Kategoria | Numri i kërkesave |
|---|---:|
| Login Issue | 2 |
| Software Issue | 7 |
| Network Issue | 1 |
| Access Request | 10 |
| Gjithsej | 20 |

Përzgjedhja dhe rietiketimi përfaqësojnë përshtatje të dataset-it origjinal për qëllimet e këtij projekti.

Skedarët burimorë dhe nëngrupi i përzgjedhur ruhen lokalisht për arsye privatësie.

## 8. Testimi me të dhëna publike

Modeli i përmirësuar është vlerësuar me 20 kërkesat e përzgjedhura nga dataset-i publik.

Rezultatet janë:

- Accuracy: 70.00%
- Macro F1-score: 62.72%
- Parashikime të sakta: 14
- Parashikime të pasakta: 6

Rezultatet tregojnë se performanca me kërkesa reale është më e ulët se performanca me kërkesa sintetike.

Faktorët e mundshëm përfshijnë:

- Dallimet ndërmjet të dhënave sintetike dhe reale.
- Fjalorin e kufizuar të modelit.
- Praninë e gjuhëve të ndryshme.
- Pabalancimin e kategorive.
- Madhësinë e vogël të grupit të testimit.

Rezultatet nuk mund të përgjithësohen për të gjithë dataset-in origjinal.

## 9. Procesi i klasifikimit

Kur përdoruesi shkruan një kërkesë:

1. Teksti kontrollohet dhe pastrohet.
2. Teksti transformohet me TF-IDF.
3. Modeli llogarit probabilitetet për kategoritë.
4. Përzgjidhet kategoria me probabilitetin më të lartë.
5. Shfaqet kategoria dhe probabilitetet.
6. Kontrollohet nevoja për shqyrtim manual.
7. Parashikimi regjistrohet në historik.

Pragu për shqyrtim manual është vendosur në 50%.

Kur probabiliteti maksimal është nën këtë prag, kërkesa shënohet për shqyrtim manual.

Ky prag është një rregull praktik i sistemit dhe nuk përfaqëson një prag të validuar statistikisht.

Probabilitetet e modelit nuk janë të kalibruara.

## 10. Arkitektura e sistemit

Logjika e klasifikimit është centralizuar në `src/classifier.py`.

Komponentët kryesorë janë:

| Skedari | Funksioni |
|---|---|
| src/preprocessing.py | Parapërpunimi i tekstit |
| src/classifier.py | Ngarkimi i modelit dhe klasifikimi |
| src/train_improved.py | Trajnimi i modelit |
| src/predict.py | Ndërfaqja CLI |
| src/history.py | Menaxhimi i historikut |
| app.py | Ndërfaqja grafike Streamlit |
| experiments/ | Eksperimentet dhe analizat |
| tests/ | Testet automatike |

Ndërfaqja grafike dhe ndërfaqja CLI përdorin të njëjtën logjikë të klasifikimit.

## 11. Testimi i softuerit

Për verifikimin e funksionaliteteve janë implementuar 10 teste automatike që mbulojnë:

- Parapërpunimin e tekstit.
- Ngarkimin dhe funksionimin e modelit.
- Vlefshmërinë e kategorive.
- Konsistencën e parashikimeve.
- Probabilitetet e klasifikimit.
- Trajtimin e hyrjeve të pavlefshme.
- Ruajtjen e historikut.

Testet ekzekutohen me komandën:

```powershell
python -m unittest discover -s tests -v
```

Rezultati përfundimtar: 10/10 teste të kaluara.

Instalimi i varësive dhe testet automatike janë verifikuar edhe në një klon të ri të repository-t nga GitHub. Gjithashtu është verifikuar nisja e aplikacionit Streamlit.

## 12. Kufizimet

Kufizimet kryesore të projektit janë:

- Përdorimi kryesisht i të dhënave sintetike.
- Madhësia e kufizuar e dataset-it të trajnimit.
- Madhësia dhe pabalancimi i dataset-it publik të testimit.
- Përqendrimi kryesisht në gjuhën angleze.
- Fjalori i kufizuar i modelit.
- Mungesa e kalibrimit të probabiliteteve.
- Mungesa e validimit statistikor të pragut për shqyrtim manual.
- Ruajtja lokale e historikut.
- Riprodhimi i plotë i testimit publik kërkon skedarë shtesë.

Sistemi përfaqëson një prototip akademik dhe nuk është validuar për përdorim në një mjedis real prodhimi.

## 13. Referencat teknike

- Scikit-learn: https://scikit-learn.org/
- Python: https://docs.python.org/3.12/
- Pandas: https://pandas.pydata.org/docs/
- Streamlit: https://docs.streamlit.io/
- Matplotlib: https://matplotlib.org/stable/
- Dataset: https://doi.org/10.5281/zenodo.7648117
- Licenca e dataset-it: https://creativecommons.org/licenses/by/4.0/

---

Smart-Support-Classifier

Punim diplome Bachelor | FIEK | Universiteti i Prishtinës | 2026
