
# Rezultatet eksperimentale

## 1. Modeli i perdorur

Per klasifikimin automatik te kerkesave te mbeshtetjes
teknike eshte perdorur modeli Logistic Regression.

Tekstet jane perpunuar duke perdorur TF-IDF,
ndersa modeli eshte trajnuar me te dhena sintetike.

## 2. Testimi me te dhena sintetike

Numri i kerkesave te testimit: 25

Accuracy: 96.00%
Macro F1-score: 96.15%

Modeli klasifikoi sakte 24 nga 25 kerkesat.

Ky test eshte perdorur gjate zhvillimit te modelit,
prandaj rezultatet nuk perfaqesojne nje vleresim
plotesisht te pavarur.

## 3. Testimi me dataset publik

Numri i kerkesave te testimit: 20

Accuracy: 70.00%
Macro F1-score: 62.72%

Modeli klasifikoi sakte 14 nga 20 kerkesat.

Kerkesat jane marre nga nje dataset publik dhe
jane pershtatur manualisht me kater kategorite
e projektit.

## 4. Krahasimi i rezultateve

Ne testimin sintetik modeli arriti 96% Accuracy,
ndersa ne testimin publik 70%.

Diferenca eshte 26 pike perqindjeje.

Kjo sugjeron se modeli ka veshtiresi ne
pergjithesimin e klasifikimit ne te dhena
nga burime te ndryshme.

## 5. Kufizimet

- Dataset-i i trajnimit eshte relativisht i vogel.
- Te dhenat e trajnimit jane sintetike.
- Dataset-i publik ka vetem 20 kerkesa te pranuara.
- Kategorite e testimit publik jane te pabalancuara.
- Disa kerkesa publike jane ne gjuhe te tjera.
- Testimi sintetik eshte perdorur gjate zhvillimit.

## 6. Perfundimi

Rezultatet tregojne se TF-IDF dhe Logistic Regression
mund te perdoren per klasifikimin automatik te
kerkesave te mbeshtetjes teknike.

Megjithate, nevojiten me shume te dhena reale,
te etiketuara dhe te balancuara, per te vleresuar
me besueshmeri performancen e modelit.


## 7. Krahasimi i modelit fillestar dhe modelit te permiresuar

Gjate zhvillimit te projektit jane trajnuar dhe
vleresuar dy versione te modelit Logistic Regression.

Modeli fillestar eshte trajnuar me 75 kerkesa
sintetike dhe eshte testuar me 25 kerkesa.

Rezultatet e modelit fillestar:
- Accuracy: 92.00%
- Macro F1-score: 91.99%

Pas analizes se gabimeve, grupit te trajnimit
i jane shtuar 18 kerkesa sintetike.

Modeli i permiresuar eshte trajnuar me 93 kerkesa,
ndersa grupi origjinal i testimit ka mbetur i njejte.

Rezultatet e modelit te permiresuar:
- Accuracy: 96.00%
- Macro F1-score: 96.15%

Permiresimi i Accuracy ishte 4 pike perqindjeje.

Megjithate, kerkesat shtese jane krijuar pas
analizes se gabimeve te modelit fillestar.
Prandaj, ky krahasim paraqet progresin gjate
zhvillimit dhe jo nje vleresim plotesisht te pavarur.
