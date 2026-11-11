
# Metodologjia e projektit

## 1. Qellimi

Qellimi i projektit Smart-Support-Classifier eshte
klasifikimi automatik i kerkesave te mbeshtetjes
teknike duke perdorur Machine Learning.

Sistemi klasifikon kerkesat ne kater kategori:

- Login Issue
- Software Issue
- Network Issue
- Access Request

## 2. Pergatitja e te dhenave

Fillimisht jane krijuar 100 kerkesa sintetike
te mbeshtetjes teknike.

Me pas jane shtuar 18 kerkesa te tjera
per permiresimin e modelit.

Te dhenat jane ndare ne grupe trajnimi dhe
testimi, duke ruajtur grupin origjinal te testimit.

## 3. Paraperpunimi i tekstit

Tekstet pastrohen perpara klasifikimit.

Ky proces perfshin:
- Shnderrimin e shkronjave ne te vogla
- Largimin e karaktereve te panevojshme
- Pergatitjen e tekstit per vektorizim

## 4. TF-IDF

TF-IDF perdoret per shnderrimin e tekstit
ne karakteristika numerike.

Vektorizuesi mesohet vetem nga te dhenat
e trajnimit dhe me pas perdoret per
transformimin e kerkesave te reja.

## 5. Modelet e Machine Learning

Jane perdorur dy algoritme:

- Multinomial Naive Bayes
- Logistic Regression

Modeli Logistic Regression eshte zgjedhur
per vleresimin e metejshem.

## 6. Vleresimi

Performanca eshte matur duke perdorur:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

Jane analizuar rezultatet ne te dhena
sintetike dhe ne nje grup te vogel
kerkesash nga nje dataset publik.

## 7. Parashikimi

Kur perdoruesi shkruan nje kerkese:

1. Teksti pastrohet.
2. Teksti transformohet me TF-IDF.
3. Modeli parashikon kategorine.
4. Shfaqet kategoria dhe besueshmeria.
5. Parashikimi regjistrohet ne historik.

## 8. Kufizimet

Modeli eshte trajnuar kryesisht me
te dhena sintetike ne gjuhen angleze.

Per permiresim te metejshem nevojiten
me shume kerkesa reale dhe nje dataset
me i madh e me i balancuar.


## 9. Ndarja e te dhenave dhe permiresimi i modelit

Dataset-i fillestar permban 100 kerkesa sintetike,
te shperndara ne menyre te barabarte ne kater kategori.

Te dhenat jane ndare ne:
- 75 kerkesa per trajnim (75%)
- 25 kerkesa per testim (25%)

Ndarja eshte realizuar duke ruajtur proporcionin
e kategorive dhe duke perdorur random_state=42.

Gjate zhvillimit jane shtuar 18 kerkesa sintetike
vetem ne grupin e trajnimit.

Keshtu, modeli i permiresuar eshte trajnuar me
93 kerkesa dhe eshte testuar me 25 kerkesat
e grupit origjinal te testimit.

Vektorizuesi TF-IDF eshte trajnuar vetem me
te dhenat e trajnimit, per te shmangur
rrjedhjen e informacionit nga grupi i testimit.

Modeli fillestar Logistic Regression arriti
92% Accuracy, ndersa modeli i permiresuar 96%.

Meqenese permiresimet jane bere pas analizes
se gabimeve te meparshme, rezultati prej 96%
nuk konsiderohet vleresim plotesisht i pavarur.

## 10. Testimi me te dhena publike

Per te analizuar aftesine e pergjithesimit,
modeli eshte testuar me 20 kerkesa te perzgjedhura
nga nje dataset publik.

Kerkesat jane shqyrtuar manualisht dhe jane
etiketuar sipas kater kategorive te projektit.

Ne kete testim modeli arriti:
- Accuracy: 70.00%
- Macro F1-score: 62.72%

Rezultatet tregojne se performanca ne te dhena
publike ishte me e ulet se ne te dhena sintetike.

Ky vleresim ka kufizime per shkak te numrit
te vogel te kerkesave, pabalancimit te
kategorive dhe pranise se gjuheve te ndryshme.
