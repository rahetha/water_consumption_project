"""
Model training pipeline: train Linear Regression, Decision Tree, Random Forest.
Evaluate with R2, MAE, RMSE; save best model (by R2) and metrics.
"""

import os
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

from data_preprocessing import load_and_preprocess
from config import MODEL_PATH, METRICS_PATH, FEATURE_IMPORTANCE_PATH

TARGET_COL = "Total_Daily_Water_Consumption_Liters"
NUMERIC_COLS = [
    "Number_of_Members",
    "Drinking_Water_Liters_Per_Day",
    "Bathing_Liters_Per_Day",
    "Washing_Liters_Per_Day",
    "Cleaning_Liters_Per_Day",
]
TEST_SIZE = 0.2
RANDOM_STATE = 42


def _build_categorical_dummy_mapping(feature_names: list) -> dict:
    """Build mapping from categorical value to dummy column name for inference."""
    mapping = {}
    for col in feature_names:
        if col in NUMERIC_COLS:
            continue
        if col.startswith("Area_Type_"):
            category = col.replace("Area_Type_", "")
            mapping.setdefault("Area_Type", {})[category] = col
        elif col.startswith("Area_Name_"):
            category = col.replace("Area_Name_", "")
            mapping.setdefault("Area_Name", {})[category] = col
    return mapping


def get_feature_importance(model, feature_names: list, model_name: str) -> dict:
    """Extract feature importance (RF/DT) or absolute coefficients (Linear Regression)."""
    if hasattr(model, "feature_importances_"):
        return dict(zip(feature_names, model.feature_importances_))
    if hasattr(model, "coef_"):
        return dict(zip(feature_names, np.abs(model.coef_)))
    return {k: 0.0 for k in feature_names}


def save_feature_importance_plot(feature_importance: dict, save_path: str) -> None:
    """Save feature importance bar chart to assets folder."""
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    series = pd.Series(feature_importance).sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(10, 6))
    series.tail(20).plot(kind="barh", ax=ax, color="steelblue", edgecolor="navy")
    ax.set_xlabel("Importance")
    ax.set_title("Feature Importance")
    plt.tight_layout()
    plt.savefig(save_path, dpi=100, bbox_inches="tight")
    plt.close()


def train_and_evaluate():
    """Load data, split, train models, evaluate, save best model and metrics."""
    df = load_and_preprocess()
    X = df.drop(columns=[TARGET_COL])
    y = df[TARGET_COL]
    feature_names = X.columns.tolist()

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=RANDOM_STATE),
        "Random Forest": RandomForestRegressor(random_state=RANDOM_STATE),
    }

    results = {}
    best_name, best_model, best_r2 = None, None, -np.inf

    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        results[name] = {"R2": r2, "MAE": mae, "RMSE": rmse}
        if r2 > best_r2:
            best_r2, best_name, best_model = r2, name, model

    feature_importance = get_feature_importance(best_model, feature_names, best_name)
    categorical_mapping = _build_categorical_dummy_mapping(feature_names)

    # Save best model and metadata for inference
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(
        {
            "model": best_model,
            "feature_names": feature_names,
            "target_col": TARGET_COL,
            "numeric_cols": NUMERIC_COLS,
            "categorical_dummy_mapping": categorical_mapping,
        },
        MODEL_PATH,
    )

    # Save metrics and feature importance
    metrics_to_save = {
        "results": results,
        "best_model_name": best_name,
        "feature_names": feature_names,
        "feature_importance": feature_importance,
    }
    joblib.dump(metrics_to_save, METRICS_PATH)
    save_feature_importance_plot(feature_importance, FEATURE_IMPORTANCE_PATH)

    return results, best_name


if __name__ == "__main__":
    results, best = train_and_evaluate()
    print("Model comparison:", results)
    print("Best model:", best)
