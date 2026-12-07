
import pandas as pd

# FAZA 1 - Leximi i dataset-it publik
X_test = pd.read_csv("data/X_test.csv")
y_test = pd.read_csv("data/y_test.csv")

# FAZA 2 - Bashkimi sipas ID-se
df = pd.merge(
    X_test,
    y_test,
    on="id",
    validate="one_to_one"
)

# FAZA 3 - Perjashtimi i kerkesave te shqyrtuara
reviewed = pd.read_csv(
    "docs/public_dataset_samples.csv"
)

candidates = df[
    ~df["id"].isin(reviewed["id"])
].copy()

# FAZA 4 - Ruajtja e kandidateve
candidates.to_csv(
    "docs/public_candidates.csv",
    index=False
)

# FAZA 5 - Statistikat
print("\n--- KANDIDATET PER TESTIM ---")

print(f"Kerkesa publike gjithsej: {len(df)}")
print(f"Kerkesa te shqyrtuara: {len(reviewed)}")
print(f"Kandidate te mbetur: {len(candidates)}")

print("\nKategorite origjinale:")
print(candidates["category_truth"].value_counts())

print("\nFajlli u ruajt ne docs/public_candidates.csv")
