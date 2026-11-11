
import pandas as pd

# FAZA 1 - Leximi i dataset-it
X_test = pd.read_csv("data/X_test.csv")
y_test = pd.read_csv("data/y_test.csv")

# FAZA 2 - Bashkimi sipas ID-se
df = pd.merge(
    X_test,
    y_test,
    on="id",
    validate="one_to_one"
)

# FAZA 3 - Perzgjedhja e shembujve
samples = (
    df.groupby("category_truth", group_keys=False)
    .sample(n=5, random_state=42)
    .sort_values("category_truth")
)

# FAZA 4 - Ruajtja per shqyrtim
samples.to_csv(
    "docs/public_dataset_samples.csv",
    index=False
)

# FAZA 5 - Shfaqja e rezultateve
print("\n--- SHEMBUJ NGA DATASET-I PUBLIK ---")

print(f"Kerkesa gjithsej: {len(df)}")
print(f"Shembuj te perzgjedhur: {len(samples)}")

print("\nShperndarja sipas kategorive:")
print(samples["category_truth"].value_counts())

print(
    "\nShembujt u ruajten ne "
    "docs/public_dataset_samples.csv"
)
