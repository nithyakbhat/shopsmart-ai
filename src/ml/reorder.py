import math
from functools import lru_cache
from pathlib import Path

import pandas as pd

from src.ml.forecast import forecast_demand, forecast_error

INVENTORY_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "inventory.csv"

# How many "typical misses" of cushion to keep. A higher number is safer but costs more stock.
SAFETY_FACTOR = 2.0


@lru_cache(maxsize=1)
def _load_inventory():
    return pd.read_csv(INVENTORY_PATH).set_index("sku")


def recommend_reorder(sku, days):
    """Recommend how many units of a product to order.

    sku: the product code, for example "SHAMP-250".
    days: how many days of sales the new stock should cover once it arrives.

    Returns a dictionary with the recommended quantity and the numbers behind it.
    """
    inventory = _load_inventory()
    if sku not in inventory.index:
        raise ValueError(f"Unknown SKU {sku!r}. Known SKUs: {list(inventory.index)}")
    if isinstance(days, bool) or not isinstance(days, int) or days < 1:
        raise ValueError(f"days must be a whole number of 1 or more, got {days!r}")

    item = inventory.loc[sku]
    current_stock = int(item["current_stock"])
    lead_time = int(item["lead_time_days"])  # days until a new order arrives
    planning_days = lead_time + days  # we must survive the wait, then cover `days` more

    # ---------- 1. How many units will customers buy? ----------
    orders_per_day = [day["forecast_orders"] for day in forecast_demand(planning_days)]
    units_per_order = float(item["share_of_orders"]) * float(item["units_per_order"])
    expected_demand = sum(orders_per_day) * units_per_order
    demand_before_delivery = sum(orders_per_day[:lead_time]) * units_per_order

    # ---------- 2. How big a cushion do we need? ----------
    # The forecast is off by about forecast_error() orders on a typical day. Over several
    # days the ups and downs partly cancel out, so the cushion grows with the square root
    # of the number of days, not with the number of days itself.
    safety_orders = SAFETY_FACTOR * forecast_error() * math.sqrt(planning_days)
    safety_stock = safety_orders * units_per_order

    # ---------- 3. Turn it into a decision ----------
    target_stock = expected_demand + safety_stock
    reorder_quantity = max(0, math.ceil(target_stock - current_stock))
    runs_out_first = current_stock < demand_before_delivery

    if reorder_quantity == 0:
        summary = (
            f"No reorder needed. The {current_stock} units in stock cover the expected "
            f"demand of about {round(expected_demand)} units over the next {planning_days} days."
        )
    else:
        summary = (
            f"Order {reorder_quantity} units of {item['name']}. Stock is {current_stock}; "
            f"about {round(expected_demand)} units are expected to sell over the next "
            f"{planning_days} days ({lead_time} until delivery plus {days} of cover), "
            f"plus a cushion of {round(safety_stock)}."
        )
    if runs_out_first:
        summary += " Warning: stock is expected to run out before a new order can arrive."

    return {
        "sku": str(sku),
        "name": str(item["name"]),
        "current_stock": current_stock,
        "lead_time_days": lead_time,
        "cover_days": days,
        "expected_demand_units": round(expected_demand),
        "safety_stock_units": round(safety_stock),
        "reorder_quantity": int(reorder_quantity),
        "runs_out_before_delivery": bool(runs_out_first),
        "summary": summary,
    }
