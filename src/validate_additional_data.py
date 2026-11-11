
import pandas as pd

# FAZA 1 - Leximi i te dhenave
df = pd.read_csv("data/additional_training.csv")

# FAZA 2 - Kontrollimi i struktures
print("\n--- VALIDIMI I DATASET-IT SHTESE ---")

print(f"Numri total i kerkesave: {len(df)}")

print("\nKerkesat sipas kategorive:")
print(df["category"].value_counts())

# FAZA 3 - Kontrollimi i vlerave qe mungojne
print("\nVlerat qe mungojne:")
print(df.isnull().sum())

# FAZA 4 - Kontrollimi i dublikateve
duplicates = df.duplicated(subset=["text"]).sum()

print(f"\nKerkesa te dyfishuara: {duplicates}")

# FAZA 5 - Kontrollimi i kategorive
valid_categories = {
    "Login Issue",
    "Software Issue",
    "Network Issue",
    "Access Request"
}

invalid_categories = set(df["category"]) - valid_categories

print(f"Kategori te pavlefshme: {invalid_categories}")

# FAZA 6 - Kontrollimi i dublikateve me dataset-in ekzistues
original_df = pd.read_csv("data/tickets.csv")

original_texts = set(
    original_df["text"].dropna().str.strip().str.lower()
)

additional_texts = (
    df["text"].dropna().str.strip().str.lower()
)

overlap = additional_texts.isin(original_texts).sum()

print(f"Dublikate me dataset-in ekzistues: {overlap}")
