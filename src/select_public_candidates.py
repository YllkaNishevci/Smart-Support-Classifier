
import pandas as pd

# FAZA 1 - Leximi i kandidateve
df = pd.read_csv("docs/public_candidates.csv")

# FAZA 2 - Perzgjedhja e 40 kerkesave
categories = [
    "Support general",
    "Fileservice",
    "O365",
    "Software",
    "Active Directory",
    "Computer-Services"
]

samples = []

for category in categories:
    category_df = df[
        df["category_truth"] == category
    ]

    selected = category_df.sample(
        n=min(10, len(category_df)),
        random_state=42
    )

    samples.append(selected)

# FAZA 3 - Bashkimi dhe perzgjedhja finale
candidates = pd.concat(
    samples,
    ignore_index=True
)

candidates = candidates.sample(
    n=40,
    random_state=42
)

# FAZA 4 - Ruajtja
candidates.to_csv(
    "docs/public_review_40.csv",
    index=False
)

# FAZA 5 - Statistikat
print("\n--- KANDIDATET PER SHQYRTIM ---")
print(f"Kerkesa te perzgjedhura: {len(candidates)}")

print("\nKategorite origjinale:")
print(candidates["category_truth"].value_counts())

print("\nFajlli u ruajt ne docs/public_review_40.csv")
