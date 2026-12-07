from pathlib import Path

import joblib
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score
)

from sklearn.pipeline import make_pipeline

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from src.preprocessing import clean_text


BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
DOCS_DIR = BASE_DIR / "docs"

RANDOM_STATE = 42
TEST_SIZE = 0.25


def load_dataset():
    """Leximi dhe parapërpunimi i dataset-it."""

    data = pd.read_csv(DATA_DIR / "tickets.csv")

    data["clean_text"] = data["text"].apply(clean_text)

    return data


def create_models():
    """Inicializimi i algoritmeve të klasifikimit."""

    return {
        "Logistic Regression": LogisticRegression(
            max_iter=1000,
            class_weight="balanced",
            random_state=RANDOM_STATE
        ),
        "Naive Bayes": MultinomialNB()
    }


def calculate_metrics(y_true, y_pred):
    """Llogaritja e metrikave të performancës."""

    return {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Macro Precision": precision_score(
            y_true,
            y_pred,
            average="macro",
            zero_division=0
        ),
        "Macro Recall": recall_score(
            y_true,
            y_pred,
            average="macro",
            zero_division=0
        ),
        "Macro F1-Score": f1_score(
            y_true,
            y_pred,
            average="macro",
            zero_division=0
        )
    }


def save_confusion_matrix(
    y_true,
    y_pred,
    labels,
    model_name,
    filename
):
    """Gjenerimi dhe ruajtja e matricës së konfuzionit."""

    matrix = confusion_matrix(
        y_true,
        y_pred,
        labels=labels
    )

    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=labels
    )

    fig, ax = plt.subplots(figsize=(9, 6))

    display.plot(
        ax=ax,
        cmap="Blues",
        values_format="d"
    )

    ax.set_title(f"Confusion Matrix - {model_name}")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    fig.savefig(
        DOCS_DIR / filename,
        dpi=300
    )

    plt.close(fig)


def run_cross_validation(X_train, y_train):
    """Vlerësimi i modeleve me 5-Fold Cross-Validation."""

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=RANDOM_STATE
    )

    results = {"Fold": list(range(1, 6))}

    for name, model in create_models().items():

        pipeline = make_pipeline(
            TfidfVectorizer(),
            model
        )

        scores = cross_val_score(
            pipeline,
            X_train,
            y_train,
            cv=cv,
            scoring="accuracy"
        )

        results[name] = scores

        print(f"\n{name}")
        print(f"Rezultatet: {scores}")
        print(f"Mesatarja: {scores.mean():.2%}")

    pd.DataFrame(results).to_csv(
        DOCS_DIR / "cross_validation_results.csv",
        index=False
    )


def main():

    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Leximi i dataset-it

    data = load_dataset()

    X = data["clean_text"]
    y = data["category"]

    # 2. Ndarja e dataset-it

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=TEST_SIZE,
        random_state=RANDOM_STATE,
        stratify=y
    )

    print("\n--- NDARJA E DATASET-IT ---")
    print(f"Trajnim: {len(X_train)}")
    print(f"Testim: {len(X_test)}")

    print("\nShpërndarja e kategorive:")
    print(y_train.value_counts())

    # 3. Transformimi me TF-IDF

    vectorizer = TfidfVectorizer()

    X_train_tfidf = vectorizer.fit_transform(X_train)
    X_test_tfidf = vectorizer.transform(X_test)

    print("\nDimensionet TF-IDF:")
    print(f"Train: {X_train_tfidf.shape}")
    print(f"Test: {X_test_tfidf.shape}")

    # 4. Trajnimi dhe vlerësimi

    models = create_models()
    comparison = []

    filenames = {
        "Logistic Regression":
            "confusion_matrix_logistic_regression.png",
        "Naive Bayes":
            "confusion_matrix_naive_bayes.png"
    }

    labels = sorted(y.unique())

    for name, model in models.items():

        model.fit(X_train_tfidf, y_train)

        predictions = model.predict(X_test_tfidf)

        metrics = calculate_metrics(
            y_test,
            predictions
        )

        comparison.append({
            "Model": name,
            **metrics
        })

        print(f"\n--- {name} ---")

        for metric, value in metrics.items():
            print(f"{metric}: {value:.2%}")

        print("\nClassification Report:")

        print(classification_report(
            y_test,
            predictions,
            zero_division=0
        ))

        save_confusion_matrix(
            y_test,
            predictions,
            labels,
            name,
            filenames[name]
        )

    # 5. Ruajtja e rezultateve fillestare

    comparison_df = pd.DataFrame(comparison)

    comparison_df.to_csv(
        DOCS_DIR / "baseline_model_comparison.csv",
        index=False
    )

    print("\n--- KRAHASIMI I MODELEVE ---")
    print(comparison_df.to_string(index=False))

    # 6. Cross-Validation

    print("\n--- CROSS-VALIDATION ---")

    run_cross_validation(X_train, y_train)

    # 7. Ruajtja e modeleve

    joblib.dump(
        models["Logistic Regression"],
        MODELS_DIR / "logistic_regression.pkl"
    )

    joblib.dump(
        vectorizer,
        MODELS_DIR / "tfidf_vectorizer_lr.pkl"
    )

    joblib.dump(
        models["Naive Bayes"],
        MODELS_DIR / "naive_bayes_model.pkl"
    )

    joblib.dump(
        vectorizer,
        MODELS_DIR / "tfidf_vectorizer.pkl"
    )

    print("\nModelet u ruajtën me sukses!")
    print("Trajnimi fillestar përfundoi.")


if __name__ == "__main__":
    main()