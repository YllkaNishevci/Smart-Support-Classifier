
import pandas as pd

# FAZA 1 - Leximi i dataset-it
df = pd.read_csv("data/tickets.csv")

# FAZA 2 - Termat teknike
terms = ["dns", "dhcp", "vpn"]

print("\n--- KONTROLLIMI I TERMAVE NE DATASET ---")

for term in terms:
    matches = df[
        df["text"].str.contains(
            rf"\b{term}\b",
            case=False,
            regex=True,
            na=False
        )
    ]

    print(f"\nTermi: {term}")
    print(f"Numri i kerkesave: {len(matches)}")

    if not matches.empty:
        print(matches[["text", "category"]].to_string(index=False))
