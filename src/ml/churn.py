from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent.parent.parent / "models" / "churn_model.joblib"

CONTRACT_TYPES = ["Annual", "Monthly", "Two-Year"]
NUMBER_FIELDS = [
    "tenure_months",
    "monthly_charges",
    "support_tickets",
    "late_payments",
    "app_engagement",
]


@lru_cache(maxsize=1)
def _load_saved_model():
    """Load the saved model file once, then keep it in memory."""
    return joblib.load(MODEL_PATH)


def predict_churn(customer):
    """Estimate how likely a customer is to leave.

    customer: a dictionary with tenure_months, monthly_charges, support_tickets,
        late_payments, app_engagement (0 to 1) and contract_type
        ("Annual", "Monthly" or "Two-Year").

    Returns a dictionary with the chance of leaving, whether the customer is
    flagged as at risk, the threshold used, and the name of the model.
    """
    # ---------- check the input before using it ----------
    missing = [field for field in NUMBER_FIELDS + ["contract_type"] if field not in customer]
    if missing:
        raise ValueError(f"Missing customer fields: {missing}")

    if customer["contract_type"] not in CONTRACT_TYPES:
        raise ValueError(
            f"contract_type must be one of {CONTRACT_TYPES}, got {customer['contract_type']!r}"
        )

    for field in NUMBER_FIELDS:
        value = customer[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{field} must be a number, got {value!r}")
        if value < 0:
            raise ValueError(f"{field} cannot be negative, got {value}")

    if customer["app_engagement"] > 1:
        raise ValueError("app_engagement must be between 0 and 1")

    # ---------- build one row, in the same shape the model was trained on ----------
    saved = _load_saved_model()
    row = {field: customer[field] for field in NUMBER_FIELDS}
    for contract in CONTRACT_TYPES:
        row[f"contract_type_{contract}"] = 1 if customer["contract_type"] == contract else 0
    features = pd.DataFrame([row])[saved["features"]]  # same columns, same order as training

    # ---------- predict, and return plain Python values ----------
    probability = float(saved["model"].predict_proba(features)[0, 1])
    return {
        "churn_probability": round(probability, 3),
        "at_risk": bool(probability >= saved["threshold"]),
        "threshold": float(saved["threshold"]),
        "model": str(saved["model_name"]),
    }
