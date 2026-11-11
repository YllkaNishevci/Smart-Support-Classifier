
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay
)

# FAZA 1 - Leximi i rezultateve
df = pd.read_csv("docs/model_comparison.csv")

y_true = df["Actual Category"]
y_pred = df["Improved Prediction"]

# FAZA 2 - Percaktimi i kategorive
categories = [
    "Login Issue",
    "Software Issue",
    "Network Issue",
    "Access Request"
]

# FAZA 3 - Llogaritja e Confusion Matrix
cm = confusion_matrix(
    y_true,
    y_pred,
    labels=categories
)

# FAZA 4 - Shfaqja e rezultateve
print("\n--- CONFUSION MATRIX ---")
print(cm)

# FAZA 5 - Krijimi i grafikut
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=categories
)

fig, ax = plt.subplots(figsize=(9, 6))

display.plot(
    ax=ax,
    cmap="Blues",
    values_format="d",
    xticks_rotation=30
)

plt.title("Confusion Matrix - Improved Logistic Regression")
plt.tight_layout()

# FAZA 6 - Ruajtja e grafikut
plt.savefig(
    "docs/improved_confusion_matrix.png",
    dpi=300
)

plt.show()

print("\nGrafiku u ruajt ne docs/improved_confusion_matrix.png")
