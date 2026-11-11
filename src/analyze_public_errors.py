
import pandas as pd

# FAZA 1 - Leximi i rezultateve
df = pd.read_csv("docs/public_test_results.csv")

# FAZA 2 - Perzgjedhja e gabimeve
errors = df[df["correct"] == False].copy()

# FAZA 3 - Shfaqja e gabimeve
print("\n--- ANALIZA E GABIMEVE ---")

print(f"Kerkesa gjithsej: {len(df)}")
print(f"Parashikime te sakta: {len(df) - len(errors)}")
print(f"Parashikime te gabuara: {len(errors)}")

for index, row in errors.iterrows():
    print("\n------------------------------")
    print(f"Teksti: {row['text']}")
    print(f"Kategoria reale: {row['category']}")
    print(f"Parashikimi: {row['predicted_category']}")

# FAZA 4 - Ruajtja e gabimeve
errors.to_csv(
    "docs/public_test_errors.csv",
    index=False
)

print("\nGabimet u ruajten ne docs/public_test_errors.csv")
