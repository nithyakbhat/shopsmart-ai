import json

import pytest

from src.ml.churn import predict_churn
from src.ml.forecast import forecast_demand, forecast_error
from src.ml.reorder import recommend_reorder

STEADY_CUSTOMER = {
    "tenure_months": 48,
    "monthly_charges": 60.0,
    "support_tickets": 0,
    "late_payments": 0,
    "app_engagement": 0.8,
    "contract_type": "Two-Year",
}
RISKY_CUSTOMER = {
    "tenure_months": 3,
    "monthly_charges": 95.0,
    "support_tickets": 5,
    "late_payments": 3,
    "app_engagement": 0.1,
    "contract_type": "Monthly",
}


# ---------- predict_churn ----------
def test_churn_probability_is_between_0_and_1():
    result = predict_churn(STEADY_CUSTOMER)
    assert 0 <= result["churn_probability"] <= 1


def test_risky_customer_scores_higher_than_steady_customer():
    steady = predict_churn(STEADY_CUSTOMER)["churn_probability"]
    risky = predict_churn(RISKY_CUSTOMER)["churn_probability"]
    assert risky > steady


def test_risky_customer_is_flagged_and_steady_customer_is_not():
    assert predict_churn(RISKY_CUSTOMER)["at_risk"] is True
    assert predict_churn(STEADY_CUSTOMER)["at_risk"] is False


def test_churn_rejects_an_unknown_contract_type():
    bad_customer = {**STEADY_CUSTOMER, "contract_type": "Weekly"}
    with pytest.raises(ValueError):
        predict_churn(bad_customer)


def test_churn_rejects_a_missing_field():
    bad_customer = dict(STEADY_CUSTOMER)
    del bad_customer["tenure_months"]
    with pytest.raises(ValueError):
        predict_churn(bad_customer)


# ---------- forecast_demand ----------
def test_forecast_returns_one_entry_per_requested_day():
    assert len(forecast_demand(5)) == 5


def test_forecast_starts_the_day_after_the_data_ends():
    assert forecast_demand(1)[0]["date"] == "2026-01-01"


def test_forecast_values_are_sensible():
    for day in forecast_demand(14):
        assert 50 < day["forecast_orders"] < 300


def test_forecast_rejects_bad_day_counts():
    for bad_days in [0, -3, 61, 2.5, "7"]:
        with pytest.raises(ValueError):
            forecast_demand(bad_days)


def test_forecast_error_is_small_and_positive():
    assert 0 < forecast_error() < 10


# ---------- recommend_reorder ----------
def test_reorder_quantity_is_never_negative():
    for sku in ["SHAMP-250", "SOAP-4PK", "DISH-500", "TOOTH-100", "LOTION-400"]:
        assert recommend_reorder(sku, 7)["reorder_quantity"] >= 0


def test_a_well_stocked_product_needs_no_reorder():
    assert recommend_reorder("TOOTH-100", 7)["reorder_quantity"] == 0


def test_covering_more_days_never_orders_less():
    short = recommend_reorder("SHAMP-250", 3)["reorder_quantity"]
    long = recommend_reorder("SHAMP-250", 14)["reorder_quantity"]
    assert long >= short


def test_low_stock_with_a_long_wait_is_flagged():
    assert recommend_reorder("LOTION-400", 7)["runs_out_before_delivery"] is True


def test_reorder_rejects_an_unknown_sku():
    with pytest.raises(ValueError):
        recommend_reorder("NOT-A-PRODUCT", 7)


# ---------- ready to be used as tools ----------
def test_every_result_can_be_turned_into_json():
    json.dumps(predict_churn(RISKY_CUSTOMER))
    json.dumps(forecast_demand(3))
    json.dumps(recommend_reorder("SHAMP-250", 7))
