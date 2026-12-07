
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# FAZA 1 - Leximi i rezultateve
df = pd.read_csv("docs/final_results_comparison.csv")

# FAZA 2 - Pergatitja e te dhenave
x = np.arange(len(df))
width = 0.35

# FAZA 3 - Krijimi i grafikut
fig, ax = plt.subplots(figsize=(9, 6))

bars1 = ax.bar(
    x - width / 2,
    df["Accuracy (%)"],
    width,
    label="Accuracy"
)

bars2 = ax.bar(
    x + width / 2,
    df["Macro F1 (%)"],
    width,
    label="Macro F1"
)

# FAZA 4 - Formatimi
ax.set_ylabel("Percentage (%)")
ax.set_title("Model Performance Comparison")
ax.set_xticks(x)
ax.set_xticklabels(df["Dataset"])
ax.set_ylim(0, 110)
ax.legend()

ax.bar_label(bars1, fmt="%.2f%%", padding=3)
ax.bar_label(bars2, fmt="%.2f%%", padding=3)

plt.tight_layout()

# FAZA 5 - Ruajtja e grafikut
plt.savefig(
    "docs/final_results_comparison.png",
    dpi=300
)

plt.close()

print("\n--- GRAFIKU KRAHASUES ---")
print("Grafiku u ruajt ne docs/final_results_comparison.png")
