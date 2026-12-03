import json

from src.ml.churn import predict_churn
from src.ml.forecast import forecast_demand, forecast_error
from src.ml.reorder import recommend_reorder

print("=== 1. CHURN: two very different customers ===")
steady_customer = {
    "tenure_months": 48,
    "monthly_charges": 60.0,
    "support_tickets": 0,
    "late_payments": 0,
    "app_engagement": 0.8,
    "contract_type": "Two-Year",
}
risky_customer = {
    "tenure_months": 3,
    "monthly_charges": 95.0,
    "support_tickets": 5,
    "late_payments": 3,
    "app_engagement": 0.1,
    "contract_type": "Monthly",
}
print("Steady customer:", predict_churn(steady_customer))
print("Risky customer: ", predict_churn(risky_customer))
print()

print("=== 2. FORECAST: the next 7 days ===")
print(f"Typical daily miss of the forecast: about {forecast_error()} orders")
for day in forecast_demand(7):
    print(f"  {day['date']}: {day['forecast_orders']} orders")
print()

print("=== 3. REORDER: every product, covering 7 days after delivery ===")
print(f"{'product':<20} {'stock':>5} {'lead':>4} {'demand':>6} {'cushion':>7} {'order':>5}  runs out first?")
for sku in ["SHAMP-250", "SOAP-4PK", "DISH-500", "TOOTH-100", "LOTION-400"]:
    result = recommend_reorder(sku, 7)
    print(
        f"{result['name']:<20} {result['current_stock']:>5} {result['lead_time_days']:>4} "
        f"{result['expected_demand_units']:>6} {result['safety_stock_units']:>7} "
        f"{result['reorder_quantity']:>5}  {result['runs_out_before_delivery']}"
    )
print()

print("=== 4. One full answer, as the assistant will receive it ===")
print(json.dumps(recommend_reorder("LOTION-400", 7), indent=2))
