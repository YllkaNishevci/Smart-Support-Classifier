
import pandas as pd

# FAZA 1 - Leximi i kerkesave publike
df = pd.read_csv("docs/public_review_40.csv")

# FAZA 2 - Krijimi i kolonave per etiketim
df["our_category"] = ""
df["review_status"] = "Pending"

# FAZA 3 - Ruajtja e fajllit
df.to_csv(
    "docs/public_labeling.csv",
    index=False
)

# FAZA 4 - Shfaqja e rezultateve
print("\n--- PERGATITJA PER ETIKETIM ---")
print(f"Kerkesa gjithsej: {len(df)}")
print("Statusi fillestar: Pending")
print("\nFajlli u ruajt ne docs/public_labeling.csv")
