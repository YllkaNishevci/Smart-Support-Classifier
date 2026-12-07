
"""Ndërfaqja grafike e Smart Support Classifier."""

from pathlib import Path

import pandas as pd
import streamlit as st

from src.classifier import (
    predict_ticket,
    get_categories,
    requires_manual_review
)
from src.history import save_prediction


BASE_DIR = Path(__file__).resolve().parent
HISTORY_FILE = BASE_DIR / "docs" / "prediction_history.csv"


def configure_page():
    """Konfiguron faqen e aplikacionit."""

    st.set_page_config(
        page_title="Smart Support Classifier",
        page_icon="\U0001F9E0",
        layout="wide"
    )


def display_header():
    """Shfaq titullin dhe përshkrimin."""

    st.title("\U0001F9E0 Smart Support Classifier")

    st.write(
        "Automatic classification of technical support tickets "
        "using Machine Learning."
    )

    st.divider()


def display_result(prediction, confidence, probabilities):
    """Shfaq rezultatin e klasifikimit."""

    st.divider()
    st.subheader("Classification Result")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Predicted Category", prediction)

    with col2:
        st.metric("Model Confidence", f"{confidence:.2f}%")

    if requires_manual_review(confidence):
        st.warning(
            "Manual Review Required: "
            "The model has low confidence in this prediction."
        )
    else:
        st.success(
            "Prediction passed the confidence threshold."
        )

    st.subheader("Category Probabilities")

    probability_df = pd.DataFrame({
        "Category": get_categories(),
        "Probability (%)": probabilities * 100
    })

    st.bar_chart(
        probability_df.set_index("Category")
    )

    st.dataframe(
        probability_df.style.format({
            "Probability (%)": "{:.2f}"
        }),
        width="stretch",
        hide_index=True
    )


def display_classifier():
    """Mundëson klasifikimin e kërkesave teknike."""

    st.subheader("Ticket Classification")

    ticket = st.text_area(
        "Enter a technical support request:",
        height=130,
        placeholder=(
            "Example: My VPN connection keeps disconnecting "
            "and I cannot access the company network."
        )
    )

    if st.button("Classify Ticket", type="primary"):

        try:
            prediction, confidence, probabilities = predict_ticket(
                ticket
            )

        except ValueError:
            st.warning(
                "Please enter a valid technical support request."
            )
            return

        display_result(
            prediction,
            confidence,
            probabilities
        )

        try:
            save_prediction(
                ticket=ticket,
                prediction=prediction,
                confidence=confidence,
                probabilities=probabilities,
                classes=get_categories(),
                history_file=HISTORY_FILE
            )

        except OSError as error:
            st.error(
                f"Could not save prediction history: {error}"
            )


def display_history():
    """Shfaq historikun e klasifikimeve."""

    st.divider()
    st.subheader("Prediction History")

    if not HISTORY_FILE.exists() or HISTORY_FILE.stat().st_size == 0:
        st.info(
            "No predictions have been recorded yet."
        )
        return

    try:
        history_df = pd.read_csv(HISTORY_FILE)

        history_df = history_df.iloc[::-1].reset_index(
            drop=True
        )

        history_df = history_df[
            [
                "Timestamp",
                "Ticket",
                "Predicted Category",
                "Confidence",
                "Manual Review"
            ]
        ]

        st.dataframe(
            history_df,
            width="stretch",
            hide_index=True,
            column_config={
                "Timestamp": st.column_config.TextColumn(
                    "Date & Time",
                    width="medium"
                ),
                "Ticket": st.column_config.TextColumn(
                    "Technical Support Request",
                    width="large"
                ),
                "Predicted Category": st.column_config.TextColumn(
                    "Category",
                    width="medium"
                ),
                "Confidence": st.column_config.NumberColumn(
                    "Confidence (%)",
                    format="%.2f%%"
                ),
                "Manual Review": st.column_config.CheckboxColumn(
                    "Manual Review"
                )
            }
        )

        if not history_df.empty:

            st.markdown("#### View Full Ticket")

            selected_ticket = st.selectbox(
                "Select a ticket to view its complete text:",
                options=range(len(history_df)),
                format_func=lambda i: (
                    f"{history_df.iloc[i]['Timestamp']} - "
                    f"{history_df.iloc[i]['Predicted Category']}"
                )
            )

            st.text_area(
                "Complete Technical Support Request",
                value=history_df.iloc[selected_ticket]["Ticket"],
                height=120,
                disabled=True
            )

    except (
        OSError,
        KeyError,
        pd.errors.ParserError,
        pd.errors.EmptyDataError
    ) as error:

        st.error(
            f"Could not read prediction history: {error}"
        )


def display_footer():
    """Shfaq informacionin për projektin."""

    st.divider()

    st.caption(
        "Bachelor Thesis Project | "
        "Smart Support Classifier | "
        "TF-IDF + Logistic Regression"
    )


def main():
    """Funksioni kryesor i aplikacionit."""

    configure_page()
    display_header()
    display_classifier()
    display_history()
    display_footer()


if __name__ == "__main__":
    main()
