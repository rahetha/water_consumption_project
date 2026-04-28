"""
Utility functions: load model, preprocess user input, estimates, and water-saving suggestions.
"""

import pandas as pd
import joblib

from config import MODEL_PATH, METRICS_PATH, MODERATE_USAGE_THRESHOLD, HIGH_USAGE_THRESHOLD


def load_saved_model():
    """
    Load the saved best model and metadata from models/ folder.
    Returns: (model, feature_names, target_col, numeric_cols, categorical_dummy_mapping)
    """
    data = joblib.load(MODEL_PATH)
    return (
        data["model"],
        data["feature_names"],
        data.get("target_col", "Total_Daily_Water_Consumption_Liters"),
        data.get("numeric_cols", []),
        data.get("categorical_dummy_mapping", {}),
    )


def preprocess_user_input(
    number_of_members: int,
    drinking_liters: float,
    bathing_liters: float,
    washing_liters: float,
    cleaning_liters: float,
    area_type: str,
    area_name: str,
    feature_names: list,
    numeric_cols: list,
    categorical_dummy_mapping: dict,
) -> pd.DataFrame:
    """
    Preprocess user input to match training columns (same order and dummies).
    Returns a single-row DataFrame with columns = feature_names.
    """
    row = {f: 0 for f in feature_names}

    # Numeric features
    row["Number_of_Members"] = number_of_members
    row["Drinking_Water_Liters_Per_Day"] = drinking_liters
    row["Bathing_Liters_Per_Day"] = bathing_liters
    row["Washing_Liters_Per_Day"] = washing_liters
    row["Cleaning_Liters_Per_Day"] = cleaning_liters

    # Categorical dummies: set 1 for selected category
    if "Area_Type" in categorical_dummy_mapping:
        for cat_value, col_name in categorical_dummy_mapping["Area_Type"].items():
            if col_name in row:
                row[col_name] = 1 if cat_value == area_type else 0
    if "Area_Name" in categorical_dummy_mapping:
        for cat_value, col_name in categorical_dummy_mapping["Area_Name"].items():
            if col_name in row:
                row[col_name] = 1 if cat_value == area_name else 0

    return pd.DataFrame([row])[feature_names]


def monthly_usage_estimate(daily_liters: float) -> float:
    """Estimate monthly usage (approx 30 days)."""
    return round(daily_liters * 30, 2)


def yearly_usage_estimate(daily_liters: float) -> float:
    """Estimate yearly usage (365 days)."""
    return round(daily_liters * 365, 2)


def get_water_saving_suggestions(daily_liters: float) -> list:
    """Generate smart water-saving suggestions based on daily consumption."""
    suggestions = []
    if daily_liters >= HIGH_USAGE_THRESHOLD:
        suggestions.append(
            "High usage detected. Consider fixing leaks and using low-flow fixtures."
        )
    if daily_liters >= MODERATE_USAGE_THRESHOLD:
        suggestions.append(
            "Moderate usage. Reduce bathing and washing machine loads where possible."
        )
    suggestions.append("Use rainwater for cleaning and gardening to reduce mains usage.")
    suggestions.append("Install aerators on taps to cut flow without reducing usability.")
    suggestions.append("Run washing machine and dishwasher only when full.")
    return suggestions
