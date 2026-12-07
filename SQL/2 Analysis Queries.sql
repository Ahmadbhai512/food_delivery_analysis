-- SHOW VARIABLES LIKE 'secure_file_priv';

-- SELECT VERSION();

-- TRUNCATE TABLE food_delivery.orders;

-- LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/orders.csv'
-- IGNORE
-- INTO TABLE food_delivery.orders
-- FIELDS TERMINATED BY ','
-- OPTIONALLY ENCLOSED BY '"'
-- LINES TERMINATED BY '\r\n'
-- IGNORE 1 ROWS
-- (Order_ID, Order_Date, Order_Time, Customer_ID, Customer_Name, @age, City, Area,
--  Restaurant, Cuisine, Item_Name, @qty, @price, @gross, @disc, @pack, @deliv, @tax,
--  @final, @payout, @rev, @cost, @profit, Payment_Method, Order_Status, @dtime,
--  @dist, @rating, Promo_Code, New_Customer, Device, Acquisition_Channel, Weather,
--  @hour, Meal_Period, Weekend)
-- SET
--  Customer_Age = NULLIF(@age,''),
--  Quantity = NULLIF(@qty,''),
--  Unit_Price_INR = NULLIF(@price,''),
--  Gross_Value_INR = NULLIF(@gross,''),
--  Discount_INR = NULLIF(@disc,''),
--  Packaging_Fee_INR = NULLIF(@pack,''),
--  Delivery_Fee_INR = NULLIF(@deliv,''),
--  Tax_INR = NULLIF(@tax,''),
--  Final_Order_Value_INR = NULLIF(@final,''),
--  Restaurant_Payout_INR = NULLIF(@payout,''),
--  Platform_Revenue_INR = NULLIF(@rev,''),
--  Estimated_Cost_INR = NULLIF(@cost,''),
--  Estimated_Profit_INR = NULLIF(@profit,''),
--  Delivery_Time_Min = NULLIF(@dtime,''),
--  Distance_KM = NULLIF(@dist,''),
--  Customer_Rating = NULLIF(@rating,''),
--  Order_Hour = NULLIF(@hour,'');

-- SELECT COUNT(*) FROM food_delivery.orders;

-- SELECT * FROM food_delivery.orders LIMIT 10;

--                         Query 1: Business Overview (Total Orders, Revenue & Average Order Value)
     
SELECT
  COUNT(*) AS total_orders,
  ROUND(SUM(Final_Order_Value_INR), 0) AS total_revenue,
  ROUND(AVG(Final_Order_Value_INR), 0) AS avg_order_value,
  ROUND(SUM(Platform_Revenue_INR), 0) AS platform_revenue
FROM food_delivery.orders;


--                         Query 2: City-wise Performance (Orders, Revenue & Average Rating)
SELECT
  City,
  COUNT(*) AS orders,
  ROUND(SUM(Final_Order_Value_INR), 0) AS revenue,
  ROUND(AVG(Customer_Rating), 2) AS avg_rating
FROM food_delivery.orders
GROUP BY City
ORDER BY revenue DESC;
--                         Query 3: Top 10 Restaurants by Revenue
SELECT
  Restaurant,
  Cuisine,
  COUNT(*) AS orders,
  ROUND(SUM(Final_Order_Value_INR), 0) AS revenue
FROM food_delivery.orders
GROUP BY Restaurant, Cuisine
ORDER BY revenue DESC
LIMIT 10;

--                        Query 4: Delivery Speed vs Customer Rating
SELECT
  CASE
    WHEN Delivery_Time_Min <= 30 THEN '1. Fast (<=30 min)'
    WHEN Delivery_Time_Min <= 45 THEN '2. Normal (31-45 min)'
    ELSE '3. Slow (>45 min)'
  END AS delivery_speed,
  COUNT(*) AS orders,
  ROUND(AVG(Customer_Rating), 2) AS avg_rating
FROM food_delivery.orders
WHERE Delivery_Time_Min IS NOT NULL
GROUP BY delivery_speed
ORDER BY delivery_speed;

-- --                         Query 5: Monthly Orders & Revenue Trend
SELECT
  DATE_FORMAT(STR_TO_DATE(Order_Date, '%d/%m/%y'), '%Y-%m') AS month,
  COUNT(*) AS orders,
  ROUND(SUM(Final_Order_Value_INR), 0) AS revenue
FROM food_delivery.orders
GROUP BY month
ORDER BY month;


--                               Query 6: Order Status Breakdown & Profit
SELECT
  Order_Status,
  COUNT(*) AS orders,
  ROUND(SUM(Estimated_Profit_INR), 0) AS profit
FROM food_delivery.orders
GROUP BY Order_Status
ORDER BY orders DESC;