
import pandas as pd

# FAZA 1 - Leximi i dataset-eve
original_df = pd.read_csv("data/tickets.csv")
additional_df = pd.read_csv("data/additional_training.csv")

# FAZA 2 - Bashkimi i dataset-eve
combined_df = pd.concat(
    [original_df, additional_df],
    ignore_index=True
)

# FAZA 3 - Kontrollimi i dublikateve
combined_df = combined_df.drop_duplicates(subset=["text"])

# FAZA 4 - Ruajtja e dataset-it te zgjeruar
combined_df.to_csv(
    "data/tickets_extended.csv",
    index=False
)

# FAZA 5 - Shfaqja e statistikave
print("\n--- DATASET-I I ZGJERUAR ---")
print(f"Dataset-i origjinal: {len(original_df)}")
print(f"Dataset-i shtese: {len(additional_df)}")
print(f"Dataset-i i bashkuar: {len(combined_df)}")

print("\nShperndarja sipas kategorive:")
print(combined_df["category"].value_counts())

print("\nDataset-i u ruajt ne data/tickets_extended.csv")
