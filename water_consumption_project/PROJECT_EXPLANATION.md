# Complete Explanation of the Project  
## Household Water Consumption Prediction Based on Water Usage

Use this document when someone asks you to explain the project—in an interview, presentation, or to a teammate.

---

## 1. Short Summary (Elevator Pitch – 30 seconds)

*"This is a Machine Learning project that **predicts how much water a household uses per day** (in liters) based on things like number of members, how much they use for drinking, bathing, washing, cleaning, and where they live (area type and name). I trained three regression models—Linear Regression, Decision Tree, and Random Forest—picked the best one using R² score, saved it, and built a **Streamlit dashboard** where users can enter their details, get a prediction, see monthly and yearly estimates, and get **water-saving suggestions**. The code is modular: separate scripts for preprocessing, training, and the app; the app only loads the saved model and does not retrain."*

---

## 2. What Problem Does This Project Solve?

- **Real-world context:** Water scarcity and sustainability require households to understand and reduce their consumption.
- **What we do:** We predict **total daily water consumption (liters)** from:
  - Usage breakdown: drinking, bathing, washing, cleaning (liters per day)
  - Household size (number of members)
  - Location: area type (Urban / Rural / Semi-Urban) and area name (locality)
- **Why it’s useful:** Users can see predicted usage, monthly/yearly estimates, and get **actionable suggestions** when usage is moderate or high (based on configurable thresholds). It helps awareness and planning.

---

## 3. Dataset and Features

- **Source:** CSV file (`data/dataset.csv`) with thousands of household records.
- **Columns we use:**
  - **Numeric features:**  
    `Number_of_Members`, `Drinking_Water_Liters_Per_Day`, `Bathing_Liters_Per_Day`, `Washing_Liters_Per_Day`, `Cleaning_Liters_Per_Day`
  - **Categorical features:**  
    `Area_Type` (Urban / Rural / Semi-Urban), `Area_Name` (e.g. Governorpet, Gannavaram, Labbipet).
  - **Target (what we predict):**  
    `Total_Daily_Water_Consumption_Liters`
- **Columns we drop:**  
  `House_Number` (ID only), `Monthly_Water_Consumption_Liters` (we derive it from daily prediction × 30).

---

## 4. High-Level Approach (What We Built)

1. **Preprocess** the data (handle missing values, encode categories).
2. **Train** three regression models; evaluate with R², MAE, RMSE.
3. **Select** the best model by R² and **save** it (and metadata) with joblib.
4. **Serve** a Streamlit app that loads the saved model, takes user input, preprocesses it the same way, and shows prediction + monthly/yearly estimates + suggestions.

No training happens inside the app—only loading the saved model and running inference. That keeps the app fast and the pipeline clear.

---

## 5. Step-by-Step Technical Flow

### 5.1 Data preprocessing (`data_preprocessing.py`)

- **Load:** Read `data/dataset.csv` with pandas.
- **Drop:** `House_Number`, `Monthly_Water_Consumption_Liters`.
- **Missing values:**  
  - Numeric columns → fill with **median**.  
  - Categorical columns → fill with **mode** (most frequent value).
- **Encode categoricals:** Use **`pd.get_dummies()`** on `Area_Type` and `Area_Name` with `drop_first=True` to avoid multicollinearity. So we get binary columns like `Area_Type_Rural`, `Area_Type_Semi-Urban`, `Area_Name_Governorpet`, etc.
- **Output:** One cleaned DataFrame with only numeric and dummy columns, ready for sklearn.

### 5.2 Model training (`model_training.py`)

- **Input:** Cleaned DataFrame from `load_and_preprocess()`.
- **Split:** Features `X` (all except target), target `y` = `Total_Daily_Water_Consumption_Liters`.  
  **80–20 train–test split** with `train_test_split(..., test_size=0.2, random_state=42)`.
- **Models trained:**
  1. **Linear Regression** – baseline, interpretable.
  2. **Decision Tree Regressor** – captures non-linearity.
  3. **Random Forest Regressor** – ensemble, often good accuracy.
- **Evaluation (on test set):**
  - **R² (R-squared):** How much variance in the target is explained (higher is better, max 1).
  - **MAE (Mean Absolute Error):** Average absolute error in liters (lower is better).
  - **RMSE (Root Mean Squared Error):** Penalizes large errors more (lower is better).
- **Best model:** The one with **highest R²** on the test set.
- **Save with joblib:**
  - **`models/best_model.pkl`:** The best model + `feature_names`, `numeric_cols`, `categorical_dummy_mapping` (so at prediction time we build the same columns as in training).
  - **`models/metrics.pkl`:** All three models’ R²/MAE/RMSE, best model name, feature importance.
  - **`assets/feature_importance.png`:** Bar chart of feature importance (from the best model—coefficients for Linear Regression, `feature_importances_` for tree-based).

### 5.3 Utilities (`utils.py`)

- **`load_saved_model()`:** Loads `best_model.pkl`, returns model + feature names + numeric columns + categorical mapping.
- **`preprocess_user_input(...)`:** Takes the user’s raw inputs (members, drinking, bathing, washing, cleaning, area type, area name) and builds **one row** with the **exact same columns and order** as training (numeric + same one-hot dummies). This way the model gets input in the same format it was trained on.
- **`monthly_usage_estimate(daily_liters)`:** `daily_liters × 30`.
- **`yearly_usage_estimate(daily_liters)`:** `daily_liters × 365`.
- **`get_water_saving_suggestions(daily_liters)`:** Returns a list of suggestions; if usage is above **MODERATE_USAGE_THRESHOLD** (400 L/day) or **HIGH_USAGE_THRESHOLD** (600 L/day), adds stronger advice (e.g. fix leaks, reduce bathing/washing). Other tips (rainwater, aerators, full loads) are always included.

### 5.4 Configuration (`config.py`)

- **MODERATE_USAGE_THRESHOLD = 400** (L/day)  
- **HIGH_USAGE_THRESHOLD = 600** (L/day)  
- Paths for data, model, metrics, and feature importance image.  
Changing these values changes when the app shows “moderate” vs “high” usage and the tone of suggestions.

### 5.5 Streamlit app (`app.py`)

- **No training.** Only loads the saved model (and caches it with `@st.cache_resource`).
- **Sidebar:** User enters number of members, drinking/bathing/washing/cleaning (L/day), area type, area name (dropdowns from the dataset).
- **Tabs:**
  1. **Data Analysis:** Shows first 20 rows of the preprocessed dataset and a **correlation heatmap** (seaborn).
  2. **Model Performance:** Shows the comparison table (R², MAE, RMSE), best model name, and **feature importance** (table + bar chart + saved image).
  3. **Prediction:** Uses `preprocess_user_input()` and `model.predict()`; displays **predicted daily consumption** and **monthly/yearly estimates** in metric cards.
  4. **Insights:** Same prediction + **water-saving suggestions** and a **warning/info/success** message based on thresholds (high / moderate / within range).

---

## 6. Why These Choices?

| Decision | Reason |
|----------|--------|
| **R² to select best model** | We care how much variance we explain; R² is standard for regression and easy to compare. |
| **Save model with joblib** | Fast load in the app, no retraining; production-friendly. |
| **`pd.get_dummies` with drop_first=True** | Converts categories to numbers; dropping one category avoids multicollinearity in linear models. |
| **Save feature_names and categorical_dummy_mapping** | At prediction time we must build the **exact same columns** as in training; the mapping tells us which dummy column to set to 1 for each area type/name. |
| **No training in app** | Keeps app fast and simple; training is a one-time offline step. |
| **Streamlit** | Quick to build an interactive dashboard with tabs and sidebar; good for demos and portfolios. |

---

## 7. Metrics in Simple Words

- **R² (R-squared):** “What fraction of the variation in daily consumption is explained by our features?”  
  Example: R² = 0.95 → model explains 95% of the variation.
- **MAE:** “On average, by how many liters are we off per prediction?”  
  Example: MAE = 10 → average error 10 liters per day.
- **RMSE:** Like MAE but larger errors matter more.  
  Example: RMSE = 15 → typical error magnitude is around 15 liters; a few big errors increase RMSE more than MAE.

---

## 8. Project Structure (What Each File Does)

| File / Folder | Role |
|--------------|------|
| **config.py** | Central place for usage thresholds and file paths. |
| **data_preprocessing.py** | Load CSV, handle missing values, one-hot encode; returns cleaned DataFrame. |
| **model_training.py** | Load cleaned data, split, train 3 models, evaluate, save best model + metrics + feature importance plot. |
| **utils.py** | Load model, convert user input to model input, monthly/yearly estimates, suggestion logic. |
| **app.py** | Streamlit UI: sidebar inputs, 4 tabs (Data, Performance, Prediction, Insights); uses saved model only. |
| **models/** | `best_model.pkl` (model + metadata), `metrics.pkl` (scores + feature importance). |
| **data/** | `dataset.csv` (raw data). |
| **assets/** | `feature_importance.png` (saved plot). |

---

## 9. How to Explain It in an Interview

**“Walk me through your project.”**

- Start with the **problem**: predicting household daily water consumption for awareness and suggestions.
- **Data:** CSV with household-level usage (drinking, bathing, washing, cleaning), size, and location; target is total daily liters.
- **Pipeline:** Preprocessing (missing values + one-hot encoding) → train–test split → train three regression models → evaluate with R², MAE, RMSE → pick best by R² → save model and metadata with joblib.
- **App:** Streamlit dashboard that loads the saved model; user enters inputs; we preprocess the same way (same columns as training); show prediction, monthly/yearly estimates, and suggestions; warn if above moderate/high thresholds.
- **Why modular:** Preprocessing, training, and app are separate so we can retrain without touching the app and keep the app lightweight.

**“How do you handle categorical variables?”**

- We use **one-hot encoding** with `pd.get_dummies(..., drop_first=True)` for `Area_Type` and `Area_Name`. That gives binary columns the model can use; dropping one category avoids the dummy trap.

**“How do you ensure the app gets the same features as training?”**

- We save **feature names** and **categorical_dummy_mapping** with the model. When the user submits the form, `preprocess_user_input()` builds one row: numeric columns from inputs, and for area type/name it sets the matching dummy column to 1 and others to 0, in the same order as `feature_names`. So the model always receives the same structure as in training.

**“Why did you choose R² to select the best model?”**

- For regression we want to explain variance and compare models on the same scale; R² is standard and interpretable. We also report MAE and RMSE so we can discuss error magnitude in liters.

---

## 10. One-Page Cheat Sheet (Quick Reference)

- **Project:** Predict **daily household water consumption (L)** from usage breakdown + members + area.
- **Target:** `Total_Daily_Water_Consumption_Liters`.
- **Models:** Linear Regression, Decision Tree, Random Forest; best by **R²**.
- **Metrics:** R², MAE, RMSE.
- **Preprocessing:** Median/mode for missing; `get_dummies` for Area_Type, Area_Name.
- **Saving:** Best model + feature names + categorical mapping in `best_model.pkl`; metrics in `metrics.pkl`.
- **App:** Streamlit; loads model; sidebar → inputs; tabs: Data, Performance, Prediction, Insights; thresholds 400 (moderate) and 600 (high) L/day for suggestions and warnings.

Use **PROJECT_EXPLANATION.md** when you need to give a complete, consistent explanation of the project to anyone who asks.
