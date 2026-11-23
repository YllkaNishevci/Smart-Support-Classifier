
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

from src.preprocessing import clean_text
from src.history import save_prediction


# FAZA 1 - Konfigurimi i faqes
st.set_page_config(
    page_title="Smart Support Classifier",
    page_icon="\U0001F9E0",
    layout="wide"
)


# FAZA 2 - Ngarkimi i modelit dhe TF-IDF
@st.cache_resource
def load_model():
    model = joblib.load(
        "models/logistic_regression_improved.pkl"
    )

    vectorizer = joblib.load(
        "models/tfidf_vectorizer_improved.pkl"
    )

    return model, vectorizer


model, vectorizer = load_model()


# FAZA 3 - Titulli dhe pershkrimi
st.title("\U0001F9E0 Smart Support Classifier")

st.write(
    "Automatic classification of technical support tickets "
    "using Machine Learning."
)

st.divider()


# FAZA 4 - Klasifikimi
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

    cleaned_ticket = clean_text(ticket)

    if not cleaned_ticket.strip():
        st.warning(
            "Please enter a valid technical support request."
        )

    else:
        ticket_vector = vectorizer.transform(
            [cleaned_ticket]
        )

        probabilities = model.predict_proba(
            ticket_vector
        )[0]

        prediction = model.classes_[
            probabilities.argmax()
        ]

        confidence = float(
            max(probabilities) * 100
        )

        st.divider()
        st.subheader("Classification Result")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Predicted Category",
                prediction
            )

        with col2:
            st.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )

        # Kontrollimi i besueshmerise
        if confidence < 50:
            st.warning(
                "Manual Review Required: "
                "The model has low confidence "
                "in this prediction."
            )
        else:
            st.success(
                "Prediction passed the confidence threshold."
            )

        # Probabilitetet per secilen kategori
        st.subheader("Category Probabilities")

        probability_df = pd.DataFrame({
            "Category": model.classes_,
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

        # Ruajtja e parashikimit ne historik
        try:
            save_prediction(
                ticket=ticket,
                prediction=prediction,
                confidence=confidence,
                probabilities=probabilities,
                classes=model.classes_
            )

        except OSError as error:
            st.error(
                f"Could not save prediction history: {error}"
            )


# FAZA 5 - Historiku i klasifikimeve
st.divider()
st.subheader("Prediction History")

history_file = Path(
    "docs/prediction_history.csv"
)

if (
    history_file.exists()
    and history_file.stat().st_size > 0
):

    try:
        # Leximi i historikut
        history_df = pd.read_csv(
            history_file
        )

        # Renditja nga me e reja tek me e vjetra
        history_df = history_df.iloc[::-1].reset_index(
            drop=True
        )

        # Shfaqja e vetem kolonave kryesore
        history_df = history_df[
            [
                "Timestamp",
                "Ticket",
                "Predicted Category",
                "Confidence",
                "Manual Review"
            ]
        ]

        # Tabela e permiresuar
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

        # FAZA 6 - Shfaqja e kerkeses se plote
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
        pd.errors.ParserError,
        pd.errors.EmptyDataError
    ) as error:

        st.error(
            f"Could not read prediction history: {error}"
        )

else:
    st.info(
        "No predictions have been recorded yet."
    )


# FAZA 7 - Informacion mbi projektin
st.divider()

st.caption(
    "Bachelor Thesis Project | "
    "Smart Support Classifier | "
    "TF-IDF + Logistic Regression"
)
