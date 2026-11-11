

import pandas as pd
from sklearn.model_selection import train_test_split

# FAZA 1 - Leximi i dataset-it origjinal
original_df = pd.read_csv("data/tickets.csv")

# FAZA 2 - Rikrijimi i ndarjes origjinale
train_df, test_df = train_test_split(
    original_df,
    test_size=0.25,
    random_state=42,
    stratify=original_df["category"]
)

# FAZA 3 - Leximi i kerkesave shtese
additional_df = pd.read_csv("data/additional_training.csv")

# FAZA 4 - Bashkimi vetem me grupin Train
extended_train_df = pd.concat(
    [train_df, additional_df],
    ignore_index=True
)

# FAZA 5 - Ruajtja e te dhenave
extended_train_df.to_csv(
    "data/train_extended.csv",
    index=False
)

test_df.to_csv(
    "data/test_original.csv",
    index=False
)

# FAZA 6 - Kontrollimi i ndarjes
print("\n--- NDARJA E DATASET-IT ---")

print(f"Train origjinal: {len(train_df)}")
print(f"Te dhena shtese: {len(additional_df)}")
print(f"Train i zgjeruar: {len(extended_train_df)}")
print(f"Test origjinal: {len(test_df)}")

overlap = set(extended_train_df["text"]) & set(test_df["text"])

print(f"Kerkesa te perbashketa Train/Test: {len(overlap)}")

print("\nFajllat u ruajten me sukses.")
