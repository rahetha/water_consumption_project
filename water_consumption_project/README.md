# Household Water Consumption Prediction

A professional end-to-end Machine Learning project that predicts **household daily water consumption** based on usage breakdown (drinking, bathing, washing, cleaning), number of members, and area type/name.

---

## Problem Statement

Water scarcity and sustainable usage require households to understand and optimize their consumption. This project builds a predictive model to:

- Estimate **daily water consumption (liters)** from usage components and household/area features.
- Provide **monthly and yearly** usage estimates.
- Surface **smart water-saving suggestions** and warn when usage exceeds configurable thresholds.

---

## Dataset Description

- **Location:** `data/dataset.csv`
- **Features:**
  - `House_Number` – Identifier (dropped for modeling)
  - `Area_Type` – Urban / Rural / Semi-Urban
  - `Area_Name` – Locality name
  - `Number_of_Members` – Household size
  - `Drinking_Water_Liters_Per_Day` – Drinking usage
  - `Bathing_Liters_Per_Day` – Bathing usage
  - `Washing_Liters_Per_Day` – Washing usage
  - `Cleaning_Liters_Per_Day` – Cleaning usage
- **Target:** `Total_Daily_Water_Consumption_Liters`
- **Additional:** `Monthly_Water_Consumption_Liters` (dropped; derived from daily)

---

## ML Workflow

1. **Preprocess** (`data_preprocessing.py`): Load CSV → handle missing values → one-hot encode categoricals (`pd.get_dummies`) → return cleaned DataFrame.
2. **Train** (`model_training.py`): 80–20 split → train Linear Regression, Decision Tree, Random Forest → evaluate with **R2, MAE, RMSE** → save best model (by R2) and metrics to `models/`.
3. **Serve** (`app.py`): Streamlit app loads saved model; user inputs are preprocessed to match training columns → prediction → monthly/yearly estimates and suggestions (no training in app).

---

## Model Comparison

| Model             | R2    | MAE  | RMSE |
|-------------------|-------|------|------|
| Linear Regression | *run training* | *run training* | *run training* |
| Decision Tree     | *run training* | *run training* | *run training* |
| Random Forest     | *run training* | *run training* | *run training* |

*Run `python model_training.py` and check the console or the **Model Performance** tab in the app for actual values.*

---

## Screenshots

Place screenshots of the Streamlit dashboard in the `screenshots/` folder and link them here (e.g. Data Analysis, Model Performance, Prediction, Insights).

---

## How to Run

1. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Train the model** (generates `models/best_model.pkl`, `models/metrics.pkl`, `assets/feature_importance.png`)
   ```bash
   python model_training.py
   ```

3. **Launch the Streamlit dashboard**
   ```bash
   streamlit run app.py
   ```

4. Use the **sidebar** to set inputs and switch **tabs**: Data Analysis, Model Performance, Prediction, Insights.

---

## Project Structure

```
water_consumption_project/
├── app.py                 # Streamlit dashboard
├── model_training.py      # Train and save best model + metrics
├── data_preprocessing.py  # Load, clean, encode
├── utils.py               # Load model, preprocess input, estimates, suggestions
├── config.py              # Thresholds and paths
├── models/
│   ├── best_model.pkl     # Saved best model + metadata
│   └── metrics.pkl        # R2/MAE/RMSE and feature importance
├── data/
│   └── dataset.csv
├── assets/
│   └── feature_importance.png
├── screenshots/
├── requirements.txt
└── README.md
```

---

## Configuration

In `config.py` you can adjust:

- `MODERATE_USAGE_THRESHOLD` – liters/day above which usage is considered moderate.
- `HIGH_USAGE_THRESHOLD` – liters/day above which a high-usage warning is shown.

---

## Notes

- Code is modular with clear separation of config, preprocessing, training, utils, and app.
- The app does **not** retrain; it loads the saved model from `models/best_model.pkl`.
- User inputs are preprocessed to match training columns (including one-hot encoding) for consistent predictions.
