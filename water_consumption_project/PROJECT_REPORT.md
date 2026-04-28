# Project Report  
## Household Water Consumption Prediction Based on Water Usage

---

## 1. Introduction

This document describes the **Household Water Consumption Prediction** project—an end-to-end Machine Learning application that predicts daily water consumption (in liters) for households using usage breakdown (drinking, bathing, washing, cleaning), household size, and area type/name. The project includes data preprocessing, model training, evaluation, and a web-based dashboard for predictions and insights.

---

## 2. Project Overview

| Item | Description |
|------|-------------|
| **Project Title** | Household Water Consumption Prediction Based on Water Usage |
| **Type** | Machine Learning (Regression) + Web Dashboard |
| **Goal** | Predict daily water consumption and provide usage estimates and saving suggestions |
| **Target Variable** | Total Daily Water Consumption (liters) |

---

## 3. Problem Statement

Water scarcity and sustainable usage require households to understand and optimize their consumption. This project:

- **Predicts** daily water consumption from usage components and household/area features.
- **Estimates** monthly and yearly usage from the predicted daily value.
- **Provides** smart water-saving suggestions and warnings when usage exceeds configurable thresholds (moderate / high).

---

## 4. Requirements

### 4.1 Software Requirements

| Requirement | Description |
|-------------|-------------|
| **Operating System** | Windows 10/11, macOS, or Linux |
| **Python** | Python 3.8 or higher (recommended: 3.9+) |
| **Package Manager** | pip (comes with Python) |

### 4.2 Hardware Requirements (Recommended)

| Item | Minimum |
|------|---------|
| **RAM** | 4 GB |
| **Disk Space** | 500 MB (for project + dependencies + dataset) |
| **Processor** | Any modern CPU |

### 4.3 Project Requirements (What You Need Before Running)

1. **Dataset**  
   - File: `data/dataset.csv`  
   - Must be present in the `data/` folder with columns: House_Number, Area_Type, Area_Name, Number_of_Members, Drinking_Water_Liters_Per_Day, Bathing_Liters_Per_Day, Washing_Liters_Per_Day, Cleaning_Liters_Per_Day, Total_Daily_Water_Consumption_Liters, Monthly_Water_Consumption_Liters.

2. **Folder structure**  
   - Folders `models/`, `data/`, `assets/`, and `screenshots/` should exist (they are created automatically when you run training or the app).

3. **Internet**  
   - Required only for installing packages via `pip install -r requirements.txt`.

---

## 5. Dependencies (Libraries to Download)

All dependencies are listed in `requirements.txt`. You must install them before running the project.

### 5.1 List of Dependencies

| Package | Purpose |
|---------|---------|
| **pandas** | Load and process dataset (CSV), DataFrames |
| **numpy** | Numerical operations and arrays |
| **scikit-learn** | Train/test split, models (Linear Regression, Decision Tree, Random Forest), metrics (R2, MAE, RMSE) |
| **matplotlib** | Plotting (e.g., feature importance chart) |
| **seaborn** | Correlation heatmap and visualizations |
| **streamlit** | Web dashboard (tabs, sidebar, metrics) |
| **joblib** | Save and load the trained model (.pkl files) |

### 5.2 How to Download / Install Dependencies

**Option 1: Install all at once (recommended)**

Open a terminal/command prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

**Option 2: Install one by one**

```bash
pip install pandas
pip install numpy
pip install scikit-learn
pip install matplotlib
pip install seaborn
pip install streamlit
pip install joblib
```

**Using a virtual environment (recommended for cleanliness)**

```bash
# Create virtual environment
python -m venv venv

# Activate it:
# On Windows (Command Prompt):
venv\Scripts\activate
# On Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# On macOS/Linux:
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

---

## 6. Project Structure

```
water_consumption_project/
│
├── app.py                  # Streamlit dashboard (run this to open the app)
├── model_training.py       # Train models and save best model + metrics
├── data_preprocessing.py  # Load dataset, handle missing values, encode categories
├── utils.py               # Load model, preprocess input, estimates, suggestions
├── config.py              # Usage thresholds and file paths
│
├── models/
│   ├── best_model.pkl     # Saved best model (created after training)
│   └── metrics.pkl       # R2, MAE, RMSE, feature importance (created after training)
│
├── data/
│   └── dataset.csv       # Input dataset (must be present)
│
├── assets/
│   └── feature_importance.png   # Feature importance plot (created after training)
│
├── screenshots/           # Place dashboard screenshots here
│
├── requirements.txt       # List of dependencies
├── README.md              # Short project overview and run instructions
└── PROJECT_REPORT.md      # This report
```

---

## 7. Module Description

| Module | File | Role |
|--------|------|------|
| **Config** | `config.py` | Stores usage thresholds (MODERATE_USAGE_THRESHOLD, HIGH_USAGE_THRESHOLD) and paths for data, model, metrics, and assets. |
| **Data preprocessing** | `data_preprocessing.py` | Loads CSV, handles missing values, encodes categorical features with `pd.get_dummies`, returns a cleaned DataFrame. |
| **Model training** | `model_training.py` | Imports cleaned data, splits with `train_test_split`, trains Linear Regression, Decision Tree, and Random Forest; evaluates with R2, MAE, RMSE; saves the best model (by R2) and metrics. |
| **Utils** | `utils.py` | Loads saved model, preprocesses user input to match training columns, computes monthly/yearly estimates, generates water-saving suggestions. |
| **App** | `app.py` | Streamlit dashboard: sidebar for inputs, tabs for Data Analysis, Model Performance, Prediction, and Insights. Uses saved model only (no training in app). |

---

## 8. How to Run This Project

Follow these steps in order.

### Step 1: Open the project folder in terminal

```bash
cd path\to\water_consumption_project
```

Example (Windows):

```bash
cd C:\Users\G Rakesh\Desktop\water_consumption_project
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

Wait until all packages are installed. If you see “Successfully installed …”, you are done.

### Step 3: Train the model (first time only)

Run the training script. This creates `models/best_model.pkl`, `models/metrics.pkl`, and `assets/feature_importance.png`.

```bash
python model_training.py
```

You should see output similar to:

- Model comparison (R2, MAE, RMSE for each model)
- Best model name (e.g., Linear Regression or Random Forest)

### Step 4: Run the Streamlit dashboard

```bash
streamlit run app.py
```

- A browser window will open (or open the URL shown in the terminal, usually `http://localhost:8501`).
- Use the **sidebar** to enter: Number of Members, Drinking/Bathing/Washing/Cleaning (L/day), Area Type, Area Name.
- Use the **tabs**:
  - **Data Analysis**: Dataset preview and correlation heatmap.
  - **Model Performance**: R2, MAE, RMSE and feature importance.
  - **Prediction**: Predicted daily consumption and monthly/yearly estimates.
  - **Insights**: Water-saving suggestions and threshold warnings.

### Step 5: Stop the app

In the terminal, press **Ctrl + C** to stop the Streamlit server.

---

## 9. Quick Reference: Commands Summary

| Step | Command |
|------|---------|
| Install dependencies | `pip install -r requirements.txt` |
| Train model | `python model_training.py` |
| Run dashboard | `streamlit run app.py` |

---

## 10. Dataset Description

- **File:** `data/dataset.csv`
- **Features:** House_Number (dropped), Area_Type, Area_Name, Number_of_Members, Drinking_Water_Liters_Per_Day, Bathing_Liters_Per_Day, Washing_Liters_Per_Day, Cleaning_Liters_Per_Day
- **Target:** Total_Daily_Water_Consumption_Liters
- **Note:** Monthly_Water_Consumption_Liters is dropped in preprocessing (derived from daily).

---

## 11. Configuration (Optional)

In `config.py` you can change:

- **MODERATE_USAGE_THRESHOLD** (default: 400 L/day) – above this, usage is treated as “moderate”.
- **HIGH_USAGE_THRESHOLD** (default: 600 L/day) – above this, a high-usage warning is shown in the Insights tab.

---

## 12. Troubleshooting

| Issue | What to do |
|-------|------------|
| `FileNotFoundError: Dataset not found` | Ensure `data/dataset.csv` exists inside the project folder. |
| `ModuleNotFoundError` for pandas, sklearn, etc. | Run `pip install -r requirements.txt` again. |
| Model/Performance tabs say “Run model_training.py first” | Run `python model_training.py` once to generate `models/best_model.pkl` and `models/metrics.pkl`. |
| Streamlit does not open in browser | Copy the URL from the terminal (e.g. http://localhost:8501) and open it manually. |
| Port 8501 already in use | Run `streamlit run app.py --server.port 8502` (or another free port). |

---

## 13. Conclusion

This project delivers a complete pipeline: **data preprocessing → model training (Linear Regression, Decision Tree, Random Forest) → evaluation (R2, MAE, RMSE) → saved best model → Streamlit dashboard** for predictions, monthly/yearly estimates, and water-saving insights. All requirements and dependencies are listed in this report; installing them with `pip install -r requirements.txt` and following the “How to Run” steps above is sufficient to run the project end to end.

---

**Document:** PROJECT_REPORT.md  
**Project:** Household Water Consumption Prediction Based on Water Usage
