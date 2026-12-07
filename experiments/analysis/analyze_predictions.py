
import pandas as pd
import matplotlib.pyplot as plt

# FAZA 1 - Leximi i historikut
df = pd.read_csv("docs/prediction_history.csv")

# FAZA 2 - Statistikat kryesore
total_predictions = len(df)
average_confidence = df["Confidence"].mean()
manual_reviews = df["Manual Review"].sum()

print("\n--- RAPORTI I KLASIFIKIMEVE ---")

print(f"Numri total i kerkesave: {total_predictions}")
print(f"Besueshmeria mesatare: {average_confidence:.2f}%")
print(f"Rastet per kontroll manual: {manual_reviews}")

# FAZA 3 - Shperndarja sipas kategorive
print("\n--- KERKESAT SIPAS KATEGORIVE ---")

category_counts = df["Predicted Category"].value_counts()

print(category_counts)

# FAZA 4 - Ruajtja e raportit
report = pd.DataFrame({
    "Metric": [
        "Total Predictions",
        "Average Confidence",
        "Manual Reviews"
    ],
    "Value": [
        total_predictions,
        round(average_confidence, 2),
        manual_reviews
    ]
})

report.to_csv("docs/prediction_statistics.csv", index=False)

print("\nRaporti u ruajt ne docs/prediction_statistics.csv")


# FAZA 5 - Grafiku i klasifikimeve sipas kategorive

categories = [
    "Login Issue",
    "Software Issue",
    "Network Issue",
    "Access Request"
]

counts = df["Predicted Category"].value_counts()
counts = counts.reindex(categories, fill_value=0)

plt.figure(figsize=(9, 5))

bars = plt.bar(categories, counts)

plt.title("Distribution of Predicted Support Tickets")
plt.xlabel("Ticket Category")
plt.ylabel("Number of Tickets")

plt.yticks(range(0, int(counts.max()) + 2))

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        str(int(height)),
        ha="center",
        va="bottom"
    )

plt.tight_layout()

plt.savefig("docs/prediction_distribution.png", dpi=300)

plt.close()

print("Grafiku u ruajt ne docs/prediction_distribution.png")



# FAZA 6 - Grafiku i nivelit te besueshmerise

plt.figure(figsize=(9, 5))

confidence_values = df["Confidence"]

plt.hist(
    confidence_values,
    bins=[0, 20, 40, 60, 80, 100],
    edgecolor="black"
)

# Pragu eksperimental per kontroll manual
plt.axvline(
    x=50,
    color="red",
    linestyle="--",
    label="Manual Review Threshold (50%)"
)

plt.title("Distribution of Prediction Confidence Scores")
plt.xlabel("Confidence Score (%)")
plt.ylabel("Number of Predictions")

plt.xticks(range(0, 101, 10))
plt.legend()
plt.tight_layout()

plt.savefig("docs/confidence_distribution.png", dpi=300)

plt.close()

print("Grafiku u ruajt ne docs/confidence_distribution.png")
