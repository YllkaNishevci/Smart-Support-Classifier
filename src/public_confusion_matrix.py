
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.metrics import (
    confusion_matrix,
    ConfusionMatrixDisplay
)

# FAZA 1 - Leximi i rezultateve
df = pd.read_csv("docs/public_test_results.csv")

# FAZA 2 - Percaktimi i kategorive
categories = [
    "Login Issue",
    "Software Issue",
    "Network Issue",
    "Access Request"
]

# FAZA 3 - Krijimi i matrices
cm = confusion_matrix(
    df["category"],
    df["predicted_category"],
    labels=categories
)

# FAZA 4 - Krijimi i grafikut
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=categories
)

fig, ax = plt.subplots(figsize=(9, 7))

display.plot(
    ax=ax,
    cmap="Blues",
    values_format="d",
    colorbar=False
)

plt.title("Confusion Matrix - Public Dataset")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()

# FAZA 5 - Ruajtja e grafikut
plt.savefig(
    "docs/public_confusion_matrix.png",
    dpi=300
)

plt.close()

print("\n--- MATRICA E KONFUZIONIT ---")
print(cm)
print("\nGrafiku u ruajt ne docs/public_confusion_matrix.png")
