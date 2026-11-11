
import pandas as pd

# FAZA 1 - Rezultatet nga testimi i meparshem
original_accuracy = 96.00
original_macro_f1 = 96.15

# FAZA 2 - Leximi i rezultateve publike
df = pd.read_csv("docs/public_test_results.csv")

from sklearn.metrics import accuracy_score, f1_score

public_accuracy = accuracy_score(
    df["category"],
    df["predicted_category"]
) * 100

public_macro_f1 = f1_score(
    df["category"],
    df["predicted_category"],
    average="macro",
    zero_division=0
) * 100

# FAZA 3 - Krijimi i tabeles krahasuese
comparison = pd.DataFrame({
    "Dataset": [
        "Synthetic Test",
        "Public Test"
    ],
    "Accuracy (%)": [
        original_accuracy,
        round(public_accuracy, 2)
    ],
    "Macro F1 (%)": [
        original_macro_f1,
        round(public_macro_f1, 2)
    ]
})

# FAZA 4 - Ruajtja e rezultateve
comparison.to_csv(
    "docs/final_results_comparison.csv",
    index=False
)

print("\n--- KRAHASIMI I REZULTATEVE ---")
print(comparison.to_string(index=False))

print("\nRezultatet u ruajten ne docs/final_results_comparison.csv")
