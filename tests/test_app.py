import sys
from pathlib import Path

import pandas as pd
import pytest

# Add project root to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from app import preprocess_input, predict_churn


# Test 1: Preprocessing output

def test_preprocess_input():

    data = {
        "gender": "Male",
        "SeniorCitizen": 0,
        "Partner": 1,
        "Dependents": 0,
        "PhoneService": 1,
        "MultipleLines": 0,
        "InternetService": "DSL",
        "OnlineSecurity": 1,
        "OnlineBackup": 0,
        "DeviceProtection": 1,
        "TechSupport": 0,
        "StreamingTV": 1,
        "StreamingMovies": 0,
        "Contract": "One year",
        "PaperlessBilling": 1,
        "PaymentMethod": "Electronic check",
        "MonthlyCharges": 50.0,
        "TotalCharges": 500.0,
        "tenure_group": 1
    }

    result = preprocess_input(data)

    assert isinstance(result, pd.DataFrame)

    assert result.shape[0] == 1

    assert result["gender"].iloc[0] == 1


# Test 2: Prediction output

def test_predict_churn():

    data = pd.DataFrame([{
        "feature": 10
    }])

    class DummyModel:

        classes_ = [0, 1]

        def predict(self, X):
            return [1]

        def predict_proba(self, X):
            return [[0.2, 0.8]]

    import app

    original_model = app.model

    try:

        app.model = DummyModel()

        prediction, probability = predict_churn(data)

        assert prediction == 1

        assert probability == 80.0

    finally:

        app.model = original_model