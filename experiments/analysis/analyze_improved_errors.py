
import pandas as pd

# FAZA 1 - Leximi i rezultateve
df = pd.read_csv("docs/model_comparison.csv")

# FAZA 2 - Identifikimi i gabimeve
errors = df[
    df["Actual Category"] != df["Improved Prediction"]
].copy()

# FAZA 3 - Kontrollimi i modelit origjinal
errors["Original Correct"] = (
    errors["Actual Category"] == errors["Original Prediction"]
)

# FAZA 4 - Shfaqja e gabimeve
print("\n--- GABIMET E MODELIT TE PERMIRESUAR ---")

print(f"Numri total i kerkesave: {len(df)}")
print(f"Numri i gabimeve: {len(errors)}")

if not errors.empty:
    print("\nKerkesat e klasifikuara gabim:")
    print(errors.to_string(index=False))
else:
    print("\nNuk ka gabime ne kete test.")

# FAZA 5 - Ruajtja e gabimeve
errors.to_csv(
    "docs/improved_model_errors.csv",
    index=False
)

print("\nAnaliza u ruajt ne docs/improved_model_errors.csv")
