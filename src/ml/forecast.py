from functools import lru_cache

from sklearn.metrics import mean_absolute_error
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from src.ml.forecast_data import load_orders, split_orders

MAX_DAYS = 60
TEST_DAYS = 14


def _fit(series):
    """Fit the same Holt-Winters model you used in Lab 5."""
    return ExponentialSmoothing(series, trend="add", seasonal="add", seasonal_periods=7).fit()


@lru_cache(maxsize=1)
def _model_fitted_on_all_data():
    """Fit once on every day of data, then keep the fitted model in memory."""
    return _fit(load_orders())


@lru_cache(maxsize=1)
def forecast_error():
    """The typical size of the forecast's daily miss, in orders (the MAE).

    It is measured by hiding the last 14 days, forecasting them, and comparing
    with what really happened, exactly as in Lab 5.
    """
    train, test = split_orders(test_days=TEST_DAYS)
    forecast = _fit(train).forecast(TEST_DAYS)
    return round(float(mean_absolute_error(test, forecast)), 2)


def forecast_demand(days=7):
    """Forecast the number of orders for each of the next `days` days.

    days: a whole number from 1 to 60.

    Returns a list with one dictionary per day, holding the date and the
    forecast number of orders.
    """
    if isinstance(days, bool) or not isinstance(days, int) or not 1 <= days <= MAX_DAYS:
        raise ValueError(f"days must be a whole number from 1 to {MAX_DAYS}, got {days!r}")

    forecast = _model_fitted_on_all_data().forecast(days)
    return [
        {"date": date.strftime("%Y-%m-%d"), "forecast_orders": round(float(value), 1)}
        for date, value in forecast.items()
    ]
