"""
Configuration constants for Household Water Consumption Prediction.
Usage thresholds (liters/day) for insights and warnings.
"""

# Usage thresholds in liters per day (daily household consumption)
MODERATE_USAGE_THRESHOLD = 400   # Above this: moderate usage
HIGH_USAGE_THRESHOLD = 600       # Above this: high usage, show warning

# Paths
DATA_PATH = "data/dataset.csv"
MODEL_PATH = "models/best_model.pkl"
METRICS_PATH = "models/metrics.pkl"
FEATURE_IMPORTANCE_PATH = "assets/feature_importance.png"
