"""
Data preprocessing pipeline for water consumption dataset.
Loads data, handles missing values, encodes categoricals, returns processed DataFrame.
"""

import pandas as pd
import os

from config import DATA_PATH


def load_and_preprocess(data_path: str = None) -> pd.DataFrame:
    """
    Load dataset, handle missing values, encode categorical features using pd.get_dummies.
    Returns processed DataFrame ready for modeling (target = Total_Daily_Water_Consumption_Liters).
    """
    path = data_path or DATA_PATH
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found: {path}")

    df = pd.read_csv(path)

    # Drop identifier; keep only features and target
    if "House_Number" in df.columns:
        df = df.drop(columns=["House_Number"])

    # Target: daily consumption (monthly can be derived)
    target_col = "Total_Daily_Water_Consumption_Liters"
    if "Monthly_Water_Consumption_Liters" in df.columns:
        df = df.drop(columns=["Monthly_Water_Consumption_Liters"])

    # Handle missing values: numeric fill with median, categorical with mode
    for col in df.columns:
        if col == target_col:
            continue
        if df[col].dtype in ["int64", "float64"]:
            df[col] = df[col].fillna(df[col].median())
        else:
            mode_vals = df[col].mode()
            df[col] = df[col].fillna(mode_vals.iloc[0] if len(mode_vals) > 0 else "Unknown")

    # Encode categorical features using pd.get_dummies
    categorical_cols = df.select_dtypes(include=["object"]).columns.tolist()
    if categorical_cols:
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

    return df
