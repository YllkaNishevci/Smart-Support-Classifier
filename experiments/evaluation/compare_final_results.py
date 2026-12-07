from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score


BASE_DIR = Path(__file__).resolve().parents[2]
DOCS_DIR = BASE_DIR / "docs"


def calculate_metrics(y_true, y_pred):
    """Llogaritja automatike e metrikave."""

    return {
        "Accuracy (%)": round(
            accuracy_score(y_true, y_pred) * 100, 2
        ),
        "Macro F1 (%)": round(
            f1_score(
                y_true,
                y_pred,
                average="macro",
                zero_division=0
            ) * 100, 2
        )
    }


def main():

    # 1. Leximi i rezultateve sintetike

    synthetic = pd.read_csv(
        DOCS_DIR / "model_comparison.csv"
    )

    synthetic_metrics = calculate_metrics(
        synthetic["Actual Category"],
        synthetic["Improved Prediction"]
    )

    # 2. Leximi i rezultateve publike

    public_path = DOCS_DIR / "public_test_results.csv"

    if not public_path.exists():
        raise FileNotFoundError(
            "Mungojnë rezultatet e testimit publik. "
            "Ekzekutoni fillimisht evaluate_public_test."
        )

    public = pd.read_csv(public_path)

    public_metrics = calculate_metrics(
        public["category"],
        public["predicted_category"]
    )

    # 3. Krahasimi i rezultateve

    comparison = pd.DataFrame([
        {
            "Dataset": "Synthetic Test",
            **synthetic_metrics
        },
        {
            "Dataset": "Public Test",
            **public_metrics
        }
    ])

    # 4. Ruajtja e rezultateve

    output_path = DOCS_DIR / "final_results_comparison.csv"

    comparison.to_csv(
        output_path,
        index=False
    )

    print("\n--- KRAHASIMI I REZULTATEVE ---")
    print(comparison.to_string(index=False))

    print(f"\nRezultatet u ruajtën në {output_path}")


if __name__ == "__main__":
    main()