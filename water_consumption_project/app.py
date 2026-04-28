"""
Streamlit dashboard for Household Water Consumption Prediction.
Tabs: Data Analysis, Model Performance, Prediction, Insights.
Model is loaded from saved file; no training in app.
"""

import os
import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import joblib

from data_preprocessing import load_and_preprocess
from utils import (
    load_saved_model,
    preprocess_user_input,
    monthly_usage_estimate,
    yearly_usage_estimate,
    get_water_saving_suggestions,
)
from config import (
    DATA_PATH,
    METRICS_PATH,
    MODEL_PATH,
    FEATURE_IMPORTANCE_PATH,
    MODERATE_USAGE_THRESHOLD,
    HIGH_USAGE_THRESHOLD,
)

st.set_page_config(page_title="Water Consumption Prediction", layout="wide")

# Load area options from dataset for dropdowns
@st.cache_data
def get_area_options():
    df = pd.read_csv(DATA_PATH)
    return (
        sorted(df["Area_Type"].unique().tolist()),
        sorted(df["Area_Name"].unique().tolist()),
    )

area_type_options, area_name_options = get_area_options()

# Sidebar for prediction inputs
with st.sidebar:
    st.header("Inputs for Prediction")
    num_members = st.number_input("Number of Members", min_value=1, max_value=15, value=4)
    drinking = st.number_input("Drinking (L/day)", min_value=0, value=15, step=1)
    bathing = st.number_input("Bathing (L/day)", min_value=0, value=120, step=5)
    washing = st.number_input("Washing (L/day)", min_value=0, value=80, step=5)
    cleaning = st.number_input("Cleaning (L/day)", min_value=0, value=50, step=5)
    area_type = st.selectbox("Area Type", area_type_options)
    area_name = st.selectbox("Area Name", area_name_options)

# Load model once (cached)
@st.cache_resource
def get_model():
    return load_saved_model()

# Check if model exists before using
model_available = os.path.exists(MODEL_PATH)
metrics_available = os.path.exists(METRICS_PATH)

# Main title
st.title("Household Water Consumption Prediction")
st.markdown("Predict daily water usage and get smart saving suggestions.")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "Data Analysis",
    "Model Performance",
    "Prediction",
    "Insights",
])

# Tab 1: Data Analysis
with tab1:
    st.subheader("Dataset preview")
    df = load_and_preprocess()
    st.dataframe(df.head(20), use_container_width=True)
    st.subheader("Correlation heatmap")
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(df.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
    st.pyplot(fig)
    plt.close()

# Tab 2: Model Performance
with tab2:
    if metrics_available:
        metrics_data = joblib.load(METRICS_PATH)
        results = metrics_data["results"]
        best_name = metrics_data.get("best_model_name", "N/A")
        st.subheader("Model comparison (R2, MAE, RMSE)")
        st.dataframe(pd.DataFrame(results).T, use_container_width=True)
        st.success(f"Best model (by R2): **{best_name}**")
        st.subheader("Feature importance")
        fi = metrics_data.get("feature_importance", {})
        if fi:
            fig, ax = plt.subplots(figsize=(8, 6))
            pd.Series(fi).sort_values(ascending=True).tail(20).plot(kind="barh", ax=ax, color="steelblue")
            ax.set_xlabel("Importance")
            ax.set_title("Feature Importance (Bar Chart)")
            st.pyplot(fig)
            plt.close()
        if os.path.exists(FEATURE_IMPORTANCE_PATH):
            st.image(FEATURE_IMPORTANCE_PATH, caption="Saved feature importance plot")
    else:
        st.info("Run `python model_training.py` first to train and save metrics.")

# Tab 3: Prediction
with tab3:
    if model_available:
        model, feature_names, _, numeric_cols, categorical_mapping = get_model()
        X_input = preprocess_user_input(
            num_members, drinking, bathing, washing, cleaning,
            area_type, area_name,
            feature_names, numeric_cols, categorical_mapping,
        )
        pred = model.predict(X_input)[0]
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Predicted daily consumption (L)", f"{pred:.2f}")
        with col2:
            st.metric("Estimated monthly (L)", f"{monthly_usage_estimate(pred):,.2f}")
        with col3:
            st.metric("Estimated yearly (L)", f"{yearly_usage_estimate(pred):,.2f}")
    else:
        st.warning("Run `python model_training.py` first to save the model.")

# Tab 4: Insights
with tab4:
    if model_available:
        model, feature_names, _, numeric_cols, categorical_mapping = get_model()
        X_input = preprocess_user_input(
            num_members, drinking, bathing, washing, cleaning,
            area_type, area_name,
            feature_names, numeric_cols, categorical_mapping,
        )
        pred = model.predict(X_input)[0]
        suggestions = get_water_saving_suggestions(pred)
        st.subheader("Smart water-saving suggestions")
        for s in suggestions:
            st.write(f"- {s}")
        if pred >= HIGH_USAGE_THRESHOLD:
            st.warning(
                f"Usage ({pred:.0f} L/day) exceeds high threshold ({HIGH_USAGE_THRESHOLD} L/day). "
                "Consider reducing consumption."
            )
        elif pred >= MODERATE_USAGE_THRESHOLD:
            st.info(
                f"Usage ({pred:.0f} L/day) is above moderate threshold ({MODERATE_USAGE_THRESHOLD} L/day)."
            )
        else:
            st.success(f"Usage ({pred:.0f} L/day) is within a reasonable range.")
    else:
        st.warning("Run `python model_training.py` first to use insights.")
