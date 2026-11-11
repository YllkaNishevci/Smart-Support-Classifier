
import pandas as pd
from sklearn.metrics import classification_report

# FAZA 1 - Leximi i rezultateve
df = pd.read_csv("docs/model_comparison.csv")

y_true = df["Actual Category"]
y_pred = df["Improved Prediction"]

# FAZA 2 - Gjenerimi i raportit
print("\n--- CLASSIFICATION REPORT ---")

report = classification_report(
    y_true,
    y_pred,
    digits=4,
    zero_division=0
)

print(report)

# FAZA 3 - Ruajtja e raportit si CSV
report_dict = classification_report(
    y_true,
    y_pred,
    output_dict=True,
    zero_division=0
)

report_df = pd.DataFrame(report_dict).transpose()

report_df.to_csv(
    "docs/improved_classification_report.csv"
)

print(
    "\nRaporti u ruajt ne "
    "docs/improved_classification_report.csv"
)
