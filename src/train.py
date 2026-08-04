import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression

from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==========================================
# Load Dataset
# ==========================================

def load_data(filepath):
    return pd.read_csv(filepath)


# ==========================================
# Build Preprocessor
# ==========================================

def build_preprocessor(X):

    numerical_columns = X.select_dtypes(
        exclude="object"
    ).columns

    categorical_columns = X.select_dtypes(
        include="object"
    ).columns

    numerical_pipeline = Pipeline(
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

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numerical",
                numerical_pipeline,
                numerical_columns
            ),
            (
                "categorical",
                categorical_pipeline,
                categorical_columns
            )
        ]
    )

    return preprocessor


# ==========================================
# Build Pipeline
# ==========================================

def build_pipeline(preprocessor):

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor
            ),
            (
                "model",
                LinearRegression()
            )
        ]
    )

    return pipeline


# ==========================================
# Evaluate Model
# ==========================================

def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = mse ** 0.5
    r2 = r2_score(y_test, predictions)

    print("\n========== Model Performance ==========")

    print(f"MAE  : {mae:.2f}")
    print(f"MSE  : {mse:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"R²   : {r2:.2f}")


# ==========================================
# Save Pipeline
# ==========================================

def save_pipeline(model):

    joblib.dump(
        model,
        "models/student_pipeline.pkl"
    )

    print("\nPipeline saved successfully!")


# ==========================================
# Main
# ==========================================

def main():

    df = load_data(
        "data/StudentPerformanceFactors.csv"
    )

    X = df.drop(
        "Exam_Score",
        axis=1
    )

    y = df["Exam_Score"]

    preprocessor = build_preprocessor(X)

    pipeline = build_pipeline(preprocessor)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    pipeline.fit(
        X_train,
        y_train
    )

    evaluate_model(
        pipeline,
        X_test,
        y_test
    )

    save_pipeline(
        pipeline
    )


if __name__ == "__main__":
    main()