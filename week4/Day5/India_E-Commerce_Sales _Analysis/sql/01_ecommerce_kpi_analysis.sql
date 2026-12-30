-- 1) Display 10 rows
SELECT * FROM customers limit 10;

-- 2) Display 10 rows
SELECT * FROM orders limit 10;

-- 3) Display 10 rows
SELECT * FROM order_details limit 10;

-- 4) Display 10 rows
SELECT * FROM product_cleaned_v3 limit 10;

-- 5) Display 10 rows
SELECT * FROM sale_employees limit 10;



-- 6) Display 10 rows
SELECT * FROM sale_employees limit 10;

-- Total Customers
SELECT COUNT(*) FROM customers;
-- Total Orders
SELECT COUNT(*) FROM orders;
-- Total Order_Details
SELECT COUNT(*) FROM order_details;
-- Total Products
SELECT COUNT(*) FROM products;
-- Total Delivery
SELECT COUNT(*) FROM delivery;
-- Total Employees
SELECT COUNT(*) FROM sale_employees;

-- Describe Customer
DESCRIBE customers;

-- Describe Customer
DESCRIBE customers;

-- Describe Order
DESCRIBE orders;

-- Describe Order_Details
DESCRIBE order_details;

-- Describe Product
DESCRIBE product_cleaned_v3;

-- Describe Delivery
DESCRIBE delivery;

-- Describe Sale_Employees
DESCRIBE sale_employees;

-- Total Revenue
SELECT
    SUM(Net_Sales) AS Total_Revenue
FROM order_details;

-- Total Customers
SELECT
    COUNT(*) AS Total_Customers
FROM customers;

-- Total Products
SELECT
    COUNT(*) AS Total_Products
FROM product_cleaned_v3;

-- Total Employees
SELECT
    COUNT(*) AS Total_Employees
FROM sale_employees;

-- Total Profit
SELECT
    SUM(Net_Sales - COGS) AS Total_Profit
FROM order_details;

-- Overall Business Performance
SELECT
    SUM(Net_Sales) AS Total_Revenue,
    SUM(COGS) AS Total_Cost,
    SUM(Net_Sales - COGS) AS Total_Profit
FROM order_details;

-- Profit Margin
SELECT
    ROUND(
        SUM(Net_Sales - COGS) / NULLIF(SUM(Net_Sales), 0) * 100,
        2
    ) AS Profit_Margin_Percentage
FROM order_details;


-- 03. Monthly Sales Analysis

SELECT
    o.Year,
    o.Month,
    o.Month_Name,
    ROUND(SUM(od.Net_Sales), 2) AS Monthly_Revenue

FROM orders o

INNER JOIN order_details od
    ON o.Order_ID = od.Order_ID

GROUP BY
    o.Year,
    o.Month,
    o.Month_Name

ORDER BY
    o.Year,
    o.Month;

-- Highest Revenue Month
SELECT
    o.Year,
    o.Month_Name,
    ROUND(SUM(od.Net_Sales), 2) AS Total_Revenue

FROM orders o

INNER JOIN order_details od
    ON o.Order_ID = od.Order_ID

GROUP BY
    o.Year,
    o.Month,
    o.Month_Name

ORDER BY
    Total_Revenue DESC

LIMIT 1;

-- Monthly Profit Analysis

SELECT
    o.Year,
    o.Month,
    o.Month_Name,

    ROUND(SUM(od.Net_Sales), 2) AS Total_Revenue,

    ROUND(SUM(od.COGS), 2) AS Total_Cost,

    ROUND(SUM(od.Net_Sales - od.COGS), 2) AS Total_Profit

FROM orders o

INNER JOIN order_details od
    ON o.Order_ID = od.Order_ID

GROUP BY
    o.Year,
    o.Month,
    o.Month_Name

ORDER BY
    o.Year,
    o.Month;
    
-- 04. Yearly Sales Analysis

SELECT
    o.Year,
    ROUND(SUM(od.Net_Sales), 2) AS Yearly_Revenue

FROM orders o

INNER JOIN order_details od
    ON o.Order_ID = od.Order_ID

GROUP BY
    o.Year

ORDER BY
    o.Year;
    
-- Unique Customers
SELECT
    COUNT(DISTINCT Customer_Id) AS Total_Unique_Customers
FROM customers;

-- Yearly Business Performance
-- Yearly Business Performance

SELECT
    o.Year,

    ROUND(SUM(od.Net_Sales), 2) AS Total_Revenue,

    ROUND(SUM(od.COGS), 2) AS Total_Cost,

    ROUND(SUM(od.Net_Sales - od.COGS), 2) AS Total_Profit,

    ROUND(
        SUM(od.Net_Sales - od.COGS) /
        NULLIF(SUM(od.Net_Sales), 0) * 100,
        2
    ) AS Profit_Margin_Percentage

FROM orders o

INNER JOIN order_details od
    ON o.Order_ID = od.Order_ID

GROUP BY
    o.Year

ORDER BY
    o.Year;
-- Total Quantity Sold
SELECT
    SUM(Quantity) AS Total_Quantity_Sold
FROM order_details;

-- Average Order Value (AOV)
SELECT
    ROUND(
        SUM(od.Net_Sales) /
        COUNT(DISTINCT od.Order_ID), 2
    ) AS Average_Order_Value
FROM order_details od;



-- Return Rate
SELECT
    ROUND(
        SUM(CASE
            WHEN Return_Status = 'Returned' THEN 1
            ELSE 0
        END) * 100.0 / COUNT(*),
        2
    ) AS Return_Rate
FROM orders;







