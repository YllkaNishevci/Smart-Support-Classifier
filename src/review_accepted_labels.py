
import pandas as pd

# FAZA 1 - Leximi i kerkesave te etiketuara
df = pd.read_csv("docs/public_labeling.csv")

# FAZA 2 - Perzgjedhja e kerkesave te pranuara
accepted = df[
    df["review_status"] == "Accepted"
].copy()

# FAZA 3 - Ruajtja per verifikim
accepted.to_csv(
    "docs/accepted_labels_review.csv",
    index=False
)

# FAZA 4 - Shfaqja e rezultateve
print("\n--- VERIFIKIMI I ETIKETAVE ---")
print(f"Kerkesa per verifikim: {len(accepted)}")

print("\nKategorite:")
print(accepted["our_category"].value_counts())

print("\nFajlli u ruajt ne docs/accepted_labels_review.csv")
