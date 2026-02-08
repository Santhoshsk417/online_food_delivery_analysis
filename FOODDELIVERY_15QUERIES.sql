select * from fooddelivery;

SELECT column_name
FROM information_schema.columns
WHERE table_name = 'fooddelivery';

--1)Identify top-spending customers
SELECT 
    "Customer_ID",
    SUM("Final_Amount") AS total_spent
FROM fooddelivery
WHERE "Order_Status" = 'Delivered'
  AND "Final_Amount" IS NOT NULL
GROUP BY "Customer_ID"
ORDER BY total_spent DESC;

--2)Analyze age group vs order value
SELECT
    "Customer_Age_Group",
    COUNT(*) AS total_orders,
    SUM("Order_Value") AS total_order_value
FROM fooddelivery
WHERE "Order_Value" IS NOT NULL
GROUP BY "Customer_Age_Group"
ORDER BY "Customer_Age_Group";

--3)Weekend vs weekday order patterns
SELECT "Order_Day",
	COUNT(*) AS total_orders
FROM fooddelivery
GROUP BY "Order_Day";

--4)Monthly revenue trends

SELECT
    TO_CHAR(TO_DATE("Order_Date", 'MM/DD/YYYY'), 'Month') AS order_month,
    COUNT(*) AS total_orders,
    SUM("Final_Amount") AS total_revenue
FROM fooddelivery
WHERE "Final_Amount" IS NOT NULL
GROUP BY TO_CHAR(TO_DATE("Order_Date", 'MM/DD/YYYY'), 'Month')
ORDER BY MIN(TO_DATE("Order_Date", 'MM/DD/YYYY'));

--5)Impact of discounts on profit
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

--6)High-revenue cities and cuisines
SELECT "City",
	"Cuisine_Type",
	COUNT(*) AS total_order,
	SUM("Final_Amount") AS total_revenue
FROM fooddelivery
WHERE "Final_Amount" IS NOT NULL
GROUP BY"City","Cuisine_Type"
ORDER BY total_revenue DESC;

--7)Average delivery time by city
SELECT "City",
	COUNT(*) AS total_order,
	AVG("Delivery_Time_Min") / 60 AS avg_delivery_time
FROM fooddelivery
WHERE "Delivery_Time_Min" IS NOT NULL
GROUP BY"City"
ORDER BY avg_delivery_time ASC;

--8)Distance vs delivery delay analysis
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

--9)Delivery rating vs delivery time
SELECT
    CASE 
        WHEN "Delivery_Time_Min" <= 60 THEN '0-60 MIN'
        WHEN "Delivery_Time_Min" <= 120 THEN '60-120 MIN'
        WHEN "Delivery_Time_Min" <= 180 THEN '120-180 MIN'
        ELSE '180+ MIN'
    END AS delivery_time,
    "Delivery_Rating",
    COUNT(*) AS total_orders
FROM fooddelivery
WHERE "Delivery_Time_Min" IS NOT NULL
	AND "Delivery_Rating" IS NOT NULL
GROUP BY delivery_time, "Delivery_Rating"
ORDER BY delivery_time, "Delivery_Rating";

--10)Top-rated restaurants
SELECT "Restaurant_Name",
	COUNT (*) AS total_orders,
	MAX("Restaurant_Rating") AS max_rating_rest
FROM fooddelivery
WHERE "Restaurant_Name" IS NOT NULL
	AND "Restaurant_Rating" IS NOT NULL
GROUP BY "Restaurant_Name"
ORDER BY total_orders DESC;

--11)Cancellation rate by restaurant
SELECT "Restaurant_Name",
	COUNT (*) AS total_orders,
	COUNT(*) FILTER(WHERE "Order_Status"='Cancelled')AS  canceL_rest,
	ROUND(
		COUNT(*) FILTER(WHERE "Order_Status"='Cancelled')*100.0
		/ COUNT(*)) AS Cancel_percent
FROM fooddelivery
WHERE "Restaurant_Name" IS NOT NULL
GROUP BY "Restaurant_Name"
ORDER BY total_orders DESC,canceL_rest DESC,Cancel_percent DESC;

--12)Cuisine-wise performance
SELECT "Cuisine_Type",
	COUNT(*) AS total_orders,
	SUM("Final_Amount") AS total_revenue,
	SUM("Profit_Margin") AS total_profit
FROM fooddelivery
WHERE "Order_Status" = 'Delivered'
	AND "Final_Amount" IS NOT NULL
GROUP BY "Cuisine_Type"
ORDER BY total_orders DESC,total_revenue DESC,total_profit DESC;

--13)Peak hour demand analysis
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

--14)Payment mode preferences
SELECT "Payment_Mode",
	COUNT(*) AS total_orders
FROM fooddelivery
GROUP BY "Payment_Mode"
ORDER BY "Payment_Mode" DESC;

--15)Cancellation reason analysis
SELECT "Cancellation_Reason",
	COUNT(*) AS total_orders
FROM fooddelivery
GROUP BY "Cancellation_Reason"
ORDER BY "Cancellation_Reason" DESC;

