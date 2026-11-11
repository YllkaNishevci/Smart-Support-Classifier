
import pandas as pd
from sklearn.model_selection import train_test_split

# FAZA 1 - Leximi i dataset-it
df = pd.read_csv("data/tickets.csv")

X = df["text"]
y = df["category"]

# FAZA 2 - Ndarja identike me modelin ekzistues
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# FAZA 3 - Kontrollimi i termave teknike
terms = ["dns", "dhcp", "vpn"]

print("\n--- ANALIZA TRAIN / TEST ---")

for term in terms:
    train_count = X_train.str.contains(
        rf"\b{term}\b", case=False, regex=True
    ).sum()

    test_count = X_test.str.contains(
        rf"\b{term}\b", case=False, regex=True
    ).sum()

    print(f"\nTermi: {term}")
    print(f"Train: {train_count}")
    print(f"Test: {test_count}")

print(f"\nTotal Train: {len(X_train)}")
print(f"Total Test: {len(X_test)}")
