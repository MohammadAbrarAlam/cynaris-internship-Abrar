
"""
India E-Commerce Sales Analysis
File: src/model_training.py

Purpose:
1. Load feature-engineered sales data.
2. Prepare machine learning features.
3. Train Random Forest Regression model.
4. Evaluate model performance.
5. Generate sales predictions.
6. Save trained model and evaluation reports.
"""

from pathlib import Path
import json

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_DIR / "data" / "feature_engineered"
MODEL_DIR = PROJECT_DIR / "models"
REPORT_DIR = PROJECT_DIR / "reports"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

DATA_FILE = DATA_DIR / "order_details_cleaned.csv"

MODEL_FILE = MODEL_DIR / "sales_prediction_model.joblib"


# --------------------------------------------------
# 2. CONFIGURATION
# --------------------------------------------------

TARGET = "Net_Sales"

# Only use features available before the sales outcome.
NUMERIC_FEATURES = [
    "Quantity",
    "Unit_Price",
    "Discount_Percentage",
    "GST_Rate"
]

CATEGORICAL_FEATURES = [
    "Category",
    "Sub_Category",
    "Coupon_Code"
]

RANDOM_STATE = 42


# --------------------------------------------------
# 3. LOAD DATASET
# --------------------------------------------------

def load_data():

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    print("\nDataset loaded successfully!")
    print("Dataset shape:", df.shape)

    return df


# --------------------------------------------------
# 4. PREPARE DATA
# --------------------------------------------------

def prepare_data(df):

    if TARGET not in df.columns:
        raise ValueError(
            f"Target column '{TARGET}' not found."
        )

    available_numeric = [
        col for col in NUMERIC_FEATURES
        if col in df.columns
    ]

    available_categorical = [
        col for col in CATEGORICAL_FEATURES
        if col in df.columns
    ]

    feature_columns = (
        available_numeric + available_categorical
    )

    if not feature_columns:
        raise ValueError(
            "No suitable input features found in dataset."
        )

    # Convert target to numeric
    df[TARGET] = pd.to_numeric(
        df[TARGET], errors="coerce"
    )

    # Remove rows with missing or infinite target values
    df = df.replace([np.inf, -np.inf], np.nan)
    df = df.dropna(subset=[TARGET])

    # Separate input features and target
    X = df[feature_columns].copy()
    y = df[TARGET].copy()

    # Convert numerical columns
    for column in available_numeric:
        X[column] = pd.to_numeric(
            X[column], errors="coerce"
        )

    # Convert categorical columns
    for column in available_categorical:
        X[column] = (
            X[column]
            .astype("string")
            .fillna("Unknown")
            .astype(str)
        )

    print("\nSelected features:")
    print(feature_columns)

    print("\nTarget variable:", TARGET)
    print("Training records available:", len(X))

    return X, y, available_numeric, available_categorical


# --------------------------------------------------
# 5. DATA PREPROCESSING
# --------------------------------------------------

def create_pipeline(numeric_features, categorical_features):

    numeric_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="median")
            )
        ]
    )

    categorical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="most_frequent")
            ),
            (
                "encoder",
                OneHotEncoder(handle_unknown="ignore")
            )
        ]
    )

    transformers = []

    if numeric_features:
        transformers.append(
            ("numeric", numeric_pipeline, numeric_features)
        )

    if categorical_features:
        transformers.append(
            ("categorical", categorical_pipeline, categorical_features)
        )

    preprocessor = ColumnTransformer(
        transformers=transformers
    )

    model_pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "model",
                RandomForestRegressor(
                    n_estimators=200,
                    max_depth=10,
                    min_samples_split=2,
                    random_state=RANDOM_STATE,
                    n_jobs=-1
                )
            )
        ]
    )

    return model_pipeline


# --------------------------------------------------
# 6. TRAIN MODEL
# --------------------------------------------------

def train_model(X_train, y_train, pipeline):

    print("\nTraining Random Forest Regressor...")

    pipeline.fit(X_train, y_train)

    print("Model training completed!")

    return pipeline


# --------------------------------------------------
# 7. EVALUATE MODEL
# --------------------------------------------------

def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test, predictions
    )

    rmse = np.sqrt(
        mean_squared_error(y_test, predictions)
    )

    r2 = r2_score(
        y_test, predictions
    )

    metrics = {
        "MAE": float(mae),
        "RMSE": float(rmse),
        "R2_Score": float(r2),
        "Test_Records": int(len(y_test))
    }

    print("\nMODEL EVALUATION RESULTS")
    print("-" * 40)

    for name, value in metrics.items():
        print(f"{name}: {value:.4f}" if isinstance(
            value, float
        ) else f"{name}: {value}")

    return metrics, predictions


# --------------------------------------------------
# 8. SAVE MODEL
# --------------------------------------------------

def save_model(model):

    joblib.dump(model, MODEL_FILE)

    print("\nModel saved successfully!")
    print("Location:", MODEL_FILE)


# --------------------------------------------------
# 9. SAVE EVALUATION REPORT
# --------------------------------------------------

def save_reports(metrics, y_test, predictions):

    # Save model metrics
    metrics_file = REPORT_DIR / "model_metrics.json"

    with open(metrics_file, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)

    # Save actual vs predicted values
    predictions_df = pd.DataFrame({
        "Actual_Net_Sales": y_test.to_numpy(),
        "Predicted_Net_Sales": predictions
    })

    predictions_file = REPORT_DIR / "sales_predictions.csv"

    predictions_df.to_csv(
        predictions_file,
        index=False
    )

    print("\nReports saved:")
    print(metrics_file)
    print(predictions_file)


# --------------------------------------------------
# 10. MAIN FUNCTION
# --------------------------------------------------

def main():

    print("=" * 55)
    print("INDIA E-COMMERCE SALES MODEL TRAINING")
    print("=" * 55)

    try:

        # Load dataset
        df = load_data()

        # Prepare features
        X, y, numeric_features, categorical_features = (
            prepare_data(df)
        )

        if len(X) < 5:
            raise ValueError(
                "At least 5 valid records are required."
            )

        # Split dataset
        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=RANDOM_STATE
        )

        print("\nTraining records:", len(X_train))
        print("Testing records:", len(X_test))

        # Create pipeline
        pipeline = create_pipeline(
            numeric_features,
            categorical_features
        )

        # Train model
        trained_model = train_model(
            X_train,
            y_train,
            pipeline
        )

        # Evaluate model
        metrics, predictions = evaluate_model(
            trained_model,
            X_test,
            y_test
        )

        # Save model
        save_model(trained_model)

        # Save reports
        save_reports(
            metrics,
            y_test,
            predictions
        )

        print("\n" + "=" * 55)
        print("MODEL TRAINING COMPLETED SUCCESSFULLY!")
        print("=" * 55)

    except Exception as error:

        print("\nMODEL TRAINING FAILED!")
        print("Error:", error)


if __name__ == "__main__":
    main()
