
import pandas as pd

# FAZA 1 - Leximi i kerkesave
df = pd.read_csv("docs/public_labeling.csv")

# FAZA 2 - Etiketat e propozuara
labels = {
    829: "Login Issue",
    36: "Login Issue",

    1273: "Software Issue",
    1204: "Software Issue",
    933: "Software Issue",
    10315: "Software Issue",
    608: "Software Issue",
    821: "Software Issue",
    1013: "Software Issue",

    859: "Network Issue",
    11177: "Network Issue",

    8733: "Access Request",
    4306: "Access Request",
    714: "Access Request",
    7828: "Access Request",
    11470: "Access Request",
    1317: "Access Request",
    10119: "Access Request",
    14058: "Access Request",
    690: "Access Request",
    1124: "Access Request",
}

# FAZA 3 - Caktimi i kategorive
df["our_category"] = df["id"].map(labels)

# FAZA 4 - Statusi i shqyrtimit
df["review_status"] = df["our_category"].apply(
    lambda category: "Accepted"
    if pd.notna(category)
    else "Review"
)

# FAZA 5 - Ruajtja e rezultateve
df.to_csv(
    "docs/public_labeling.csv",
    index=False
)

# FAZA 6 - Statistikat
print("\n--- ETIKETIMI I KERKESAVE PUBLIKE ---")

print(f"Kerkesa gjithsej: {len(df)}")

print("\nStatusi:")
print(df["review_status"].value_counts())

print("\nKategorite e pranuara:")
print(
    df[df["review_status"] == "Accepted"]
    ["our_category"].value_counts()
)

print("\nRezultatet u ruajten ne docs/public_labeling.csv")
