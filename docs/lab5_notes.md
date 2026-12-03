Lab 5 Notes
1. Why can’t we split a time series at random? What did we do instead?
We cannot split time-series data randomly because order values depend on previous days. Instead, we used the first 351 days for training and the last 14 days for testing.

2. Describe the trend, weekly pattern and noise in ShopSmart’s orders.
The trend increased from about 99 to 135.6 orders per day. Friday is the busiest day, while Monday is the quietest. The average noise is about 4.4 orders.

3. Compare the MAE of the three forecasts. What does it tell you?
The baseline MAE is 6.64, Holt-Winters without weekly pattern is 8.92, and with weekly pattern is 3.13. This shows that including the weekly pattern gives a better forecast than the other two methods.

4. What does an MAE of about 3 orders a day mean? How much buffer would you suggest?
It means the forecast is wrong by about 3 orders per day on average. I would suggest keeping a buffer of 4 extra orders worth of riders or stock to handle unexpected demand.

5. Why is it important to compare a forecast with a simple baseline?
It helps us check whether our forecasting model is actually better than a simple prediction. If it cannot beat the baseline, there is no reason to trust it.