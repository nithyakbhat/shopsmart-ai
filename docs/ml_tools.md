ML Tools Sheet
 1. predict_churn(customer)
What it does:
This function predicts how likely a customer is to leave the company. It also identifies whether the customer is at risk of leaving.

Input:
It takes a customer dictionary containing:
- `tenure_months`: Number of months the customer has stayed.
- `monthly_charges`: Monthly payment of the customer.
- `support_tickets`: Number of support tickets raised.
- `late_payments`: Number of late payments.
- `app_engagement`: Customer engagement value between 0 and 1.
- `contract_type`: Must be "Annual", "Monthly", or "Two-Year".

Output:
It returns a dictionary containing:
- `churn_probability`: Probability of the customer leaving.
- `at_risk`: True if the customer is at risk, otherwise False.
- `threshold`: The threshold used to identify customer risk.
- `model`: Name of the machine learning model used.

Example call and result:
predict_churn(steady_customer)

Result:
{
    'churn_probability': 0.007,
    'at_risk': False,
    'threshold': 0.4,
    'model': 'Logistic regression'
}

Errors it raises:
It raises a ValueError if any required field is missing, the contract type is invalid, a numerical value is negative, or app_engagement is greater than 1.

2. forecast_demand(days)
What it does:
This function predicts the number of orders expected for each of the next requested days using the Holt-Winters forecasting model.

Input:
It takes `days` as input. It must be a whole number between 1 and 60. The default value is 7.

Output:
It returns a list of dictionaries containing:
- `date`: The date of the forecast.
- `forecast_orders`: The predicted number of orders for that day.

Example call and result:
forecast_demand(1)

Result:
[
    {
        'date': '2026-01-01',
        'forecast_orders': 148.9
    }
]

Errors it raises:
It raises a ValueError if the number of days is not a whole number between 1 and 60. For example, values such as 0, -3, 61, 2.5, and "7" are invalid.

 3. recommend_reorder(sku, days)
What it does:
This function calculates how many units of a product should be ordered based on the expected demand, current stock, delivery time, and safety stock.

Input:
It takes two inputs:
- `sku`: Product code, such as "SHAMP-250", "SOAP-4PK", "DISH-500", "TOOTH-100", or "LOTION-400".
- `days`: Number of days the new stock should cover after delivery. It must be a whole number of 1 or more.

Output:
It returns a dictionary containing:
- `sku`: Product code.
- `name`: Product name.
- `current_stock`: Available stock.
- `lead_time_days`: Number of days required for delivery.
- `cover_days`: Number of days the stock should cover.
- `expected_demand_units`: Expected units to be sold.
- `safety_stock_units`: Extra units kept as a safety measure.
- `reorder_quantity`: Recommended number of units to order.
- `runs_out_before_delivery`: Indicates whether the stock will run out before delivery.
- `summary`: A simple explanation of the reorder recommendation.

Example call and result:
recommend_reorder("LOTION-400", 7)

Result (main values):
{
    'sku': 'LOTION-400',
    'name': 'Body lotion 400 ml',
    'current_stock': 45,
    'lead_time_days': 5,
    'cover_days': 7,
    'expected_demand_units': 133,
    'safety_stock_units': 2,
    'reorder_quantity': 90,
    'runs_out_before_delivery': True
}

Errors it raises:
It raises a ValueError if the given SKU does not exist in the inventory list or if the number of days is not a whole number greater than or equal to 1.