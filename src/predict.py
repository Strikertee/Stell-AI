import joblib
import pandas as pd

MODEL_PATH = "models/student_pipeline.pkl"


def load_pipeline():

    return joblib.load(
        MODEL_PATH
    )


pipeline = load_pipeline()


def predict(student_data):

    student_df = pd.DataFrame(
        [student_data]
    )

    prediction = pipeline.predict(
        student_df
    )

    return prediction[0]