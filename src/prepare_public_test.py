
import pandas as pd

# Leximi i dataset-it te etiketuara
df = pd.read_csv("docs/public_labeling.csv")

# Marrim vetem kerkesat e pranuara
test_data = df[df["review_status"] == "Accepted"].copy()

# Ruajme vetem tekstin dhe kategorine
test_data = test_data[["text", "our_category"]]

# Pershtatim emrin e kolones
test_data = test_data.rename(
    columns={"our_category": "category"}
)

# Ruajtja e dataset-it
test_data.to_csv("data/final_test.csv", index=False)

print("\n--- DATASET-I FINAL PER TESTIM ---")
print(f"Kerkesa gjithsej: {len(test_data)}")

print("\nKategorite:")
print(test_data["category"].value_counts())

print("\nDataset-i u ruajt ne data/final_test.csv")
