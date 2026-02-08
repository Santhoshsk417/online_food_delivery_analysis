# --- Query 1: Identify top-spending customers ---
que_1 = """
SELECT 
    "Customer_ID",
    SUM("Final_Amount") AS total_spent
FROM fooddelivery
WHERE "Order_Status" = 'Delivered'
  AND "Final_Amount" IS NOT NULL
GROUP BY "Customer_ID"
ORDER BY total_spent DESC;
"""

# --- Query 2: Analyze age group vs order value ---
que_2 = """
SELECT
    "Customer_Age_Group",
    COUNT(*) AS total_orders,
    SUM("Order_Value") AS total_order_value
FROM fooddelivery
WHERE "Order_Value" IS NOT NULL
GROUP BY "Customer_Age_Group"
ORDER BY "Customer_Age_Group";
"""

# --- Query 3: Weekend vs weekday order patterns ---
que_3 = """
SELECT 
    "Order_Day",
    COUNT(*) AS total_orders
FROM fooddelivery
GROUP BY "Order_Day";
"""

# --- Query 4: Monthly revenue trends ---
que_4 = """
SELECT
    TO_CHAR(TO_DATE("Order_Date", 'MM/DD/YYYY'), 'Month') AS order_month,
    COUNT(*) AS total_orders,
    SUM("Final_Amount") AS total_revenue
FROM fooddelivery
WHERE "Final_Amount" IS NOT NULL
GROUP BY TO_CHAR(TO_DATE("Order_Date", 'MM/DD/YYYY'), 'Month')
ORDER BY MIN(TO_DATE("Order_Date", 'MM/DD/YYYY'));
"""

# --- Query 5: Impact of discounts on profit ---
que_5 = """
SELECT
    CASE 
        WHEN "Discount_Applied" = 0 THEN 'No Discount'
        WHEN "Discount_Applied" BETWEEN 0.01 AND 50 THEN 'Low Discount'
        WHEN "Discount_Applied" BETWEEN 50.01 AND 150 THEN 'Medium Discount'
        ELSE 'High Discount'
    END AS discount_category,
    COUNT(*) AS total_orders,
    SUM("Order_Value") AS total_order_value,
    SUM("Final_Amount") AS total_revenue
FROM fooddelivery
WHERE "Final_Amount" IS NOT NULL
GROUP BY discount_category
ORDER BY discount_category;
"""

# --- Query 6: High-revenue cities and cuisines ---
que_6 = """
SELECT 
    "City",
    "Cuisine_Type",
    COUNT(*) AS total_orders,
    SUM("Final_Amount") AS total_revenue
FROM fooddelivery
WHERE "Final_Amount" IS NOT NULL
GROUP BY "City", "Cuisine_Type"
ORDER BY total_revenue DESC;
"""

# --- Query 7: Average delivery time by city ---
que_7 = """
SELECT 
    "City",
    COUNT(*) AS total_orders,
    AVG("Delivery_Time_Min") / 60 AS avg_delivery_time_hours
FROM fooddelivery
WHERE "Delivery_Time_Min" IS NOT NULL
GROUP BY "City"
ORDER BY avg_delivery_time_hours ASC;
"""

# --- Query 8: Distance vs delivery delay analysis ---
que_8 = """
SELECT
    CASE 
        WHEN "Distance_km" <= 5 THEN '0-5 km'
        WHEN "Distance_km" <= 10 THEN '5-10 km'
        WHEN "Distance_km" <= 20 THEN '10-20 km'
        ELSE '20+ km'
    END AS distance_range,
    "Delivery_Delay",
    COUNT(*) AS total_orders
FROM fooddelivery
WHERE "Distance_km" IS NOT NULL
  AND "Delivery_Delay" IS NOT NULL
GROUP BY distance_range, "Delivery_Delay"
ORDER BY distance_range, "Delivery_Delay";
"""

# --- Query 9: Delivery rating vs delivery time ---
que_9 = """
SELECT
    CASE 
        WHEN "Delivery_Time_Min" <= 60 THEN '0-60 MIN'
        WHEN "Delivery_Time_Min" <= 120 THEN '60-120 MIN'
        WHEN "Delivery_Time_Min" <= 180 THEN '120-180 MIN'
        ELSE '180+ MIN'
    END AS delivery_time_range,
    "Delivery_Rating",
    COUNT(*) AS total_orders
FROM fooddelivery
WHERE "Delivery_Time_Min" IS NOT NULL
  AND "Delivery_Rating" IS NOT NULL
GROUP BY delivery_time_range, "Delivery_Rating"
ORDER BY delivery_time_range, "Delivery_Rating";
"""

# --- Query 10: Top-rated restaurants ---
que_10 = """
SELECT 
    "Restaurant_Name",
    COUNT(*) AS total_orders,
    MAX("Restaurant_Rating") AS max_rating
FROM fooddelivery
WHERE "Restaurant_Name" IS NOT NULL
  AND "Restaurant_Rating" IS NOT NULL
GROUP BY "Restaurant_Name"
ORDER BY total_orders DESC;
"""

# --- Query 11: Cancellation rate by restaurant ---
que_11 = """
SELECT 
    "Restaurant_Name",
    COUNT(*) AS total_orders,
    COUNT(*) FILTER (WHERE "Order_Status" = 'Cancelled') AS cancelled_orders,
    ROUND(
        COUNT(*) FILTER (WHERE "Order_Status" = 'Cancelled') * 100.0 
        / COUNT(*)
    ) AS cancel_percent
FROM fooddelivery
WHERE "Restaurant_Name" IS NOT NULL
GROUP BY "Restaurant_Name"
ORDER BY total_orders DESC, cancelled_orders DESC, cancel_percent DESC;
"""

# --- Query 12: Cuisine-wise performance ---
que_12 = """
SELECT 
    "Cuisine_Type",
    COUNT(*) AS total_orders,
    SUM("Final_Amount") AS total_revenue,
    SUM("Profit_Margin") AS total_profit
FROM fooddelivery
WHERE "Order_Status" = 'Delivered'
  AND "Final_Amount" IS NOT NULL
GROUP BY "Cuisine_Type"
ORDER BY total_orders DESC, total_revenue DESC, total_profit DESC;
"""

# --- Query 13: Peak hour demand analysis ---
que_13 = """
SELECT
    CASE
        WHEN "Peak_Hour" = TRUE THEN 'Peak Hour'
        WHEN "Peak_Hour" = FALSE THEN 'Non-Peak Hour'
        ELSE 'Unknown'
    END AS hour_type,
    COUNT(*) AS total_orders
FROM fooddelivery
WHERE "Order_Status" = 'Delivered'
GROUP BY hour_type
ORDER BY total_orders DESC;
"""

# --- Query 14: Payment mode preferences ---
que_14 = """
SELECT 
    "Payment_Mode",
    COUNT(*) AS total_orders
FROM fooddelivery
GROUP BY "Payment_Mode"
ORDER BY "Payment_Mode" DESC;
"""

# --- Query 15: Cancellation reason analysis ---
que_15 = """
SELECT 
    "Cancellation_Reason",
    COUNT(*) AS total_orders
FROM fooddelivery
GROUP BY "Cancellation_Reason"
ORDER BY "Cancellation_Reason" DESC;
"""
