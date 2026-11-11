
import pandas as pd

# FAZA 1 - Leximi i dataset-it publik
X_test = pd.read_csv("data/X_test.csv")
y_test = pd.read_csv("data/y_test.csv")

# FAZA 2 - Kontrollimi i struktures
print("\n--- DATASET-I PUBLIK ---")

print("\nX_test:")
print("Dimensionet:", X_test.shape)
print("Kolonat:", X_test.columns.tolist())
print(X_test.head())

print("\ny_test:")
print("Dimensionet:", y_test.shape)
print("Kolonat:", y_test.columns.tolist())
print(y_test.head())

# FAZA 3 - Kontrollimi i vlerave
print("\nVlerat qe mungojne ne X_test:")
print(X_test.isnull().sum())

print("\nVlerat qe mungojne ne y_test:")
print(y_test.isnull().sum())

# FAZA 4 - Kontrollimi i kategorive
print("\nKategorite e dataset-it publik:")

for column in y_test.columns:
    print(f"\nKolona: {column}")
    print(y_test[column].value_counts().head(20))
