# Data Dictionary – India E-Commerce Sales Analysis

## 1. Project Overview

This document describes the datasets and their columns used in the India E-Commerce Sales Analysis project. It provides a reference for understanding the structure, meaning, and purpose of each field.

The project uses six datasets:

1. Customers
2. Orders
3. Order Details
4. Products
5. Delivery
6. Sales Employees

---

## 2. Customers Dataset

**File:** `customers_cleaned.csv`

| Column Name | Data Type | Description |
|---|---|---|
| Customer_Id | String | Unique identifier for each customer. |
| Customer_Age | Integer | Age of the customer. |
| City | String | Customer's city. |
| State | String | Customer's state. |
| Zone | String | Geographical zone of the customer. |
| Gender | String | Gender category of the customer. |
| Customer_Segment | String | Customer classification, such as New, Regular, Vip, or Loyal. |

**Purpose:** Used for customer demographics, segmentation, and geographical sales analysis.

---

## 3. Orders Dataset

**File:** `orders_cleaned.csv`

| Column Name | Data Type | Description |
|---|---|---|
| Order_ID | String | Unique identifier for each order. |
| Customer_ID | String | Identifier of the customer who placed the order. |
| Order_Date | Date | Date when the order was placed. |
| Payment_Method | String | Payment method used for the order. |
| Order_Status | String | Current status of the order. |
| Shipping_Address | String | Delivery address associated with the order. |
| Total_Amount | Decimal | Total amount recorded for the order. |

**Purpose:** Used to analyze order trends, order status, payment methods, and customer purchasing activity.

---

## 4. Order Details Dataset

**File:** `order_details_cleaned.csv`

| Column Name | Data Type | Description |
|---|---|---|
| Order_Detail_ID | String | Unique identifier for an order detail record. |
| Order_ID | String | Identifier linking the detail record to an order. |
| Product_ID | String | Identifier of the product associated with the order detail. |
| SKU_ID | String | Stock Keeping Unit identifier. |
| Category | String | Product category. |
| Sub_Category | String | Product sub-category. |
| Quantity | Integer | Number of units purchased. |
| Unit_Price | Decimal | Price per unit. |
| Gross_Sales | Decimal | Sales amount before discounts. |
| Coupon_Code | String | Coupon code applied to the purchase, if any. |
| Discount_Percentage | Decimal | Discount percentage applied. |
| Discount_Amount | Decimal | Monetary discount amount. |
| GST_Rate | Decimal | GST rate applied. |
| Net_Sales | Decimal | Net sales amount recorded after applicable adjustments. |
| GST_Amount | Decimal | GST amount associated with the transaction. |
| COGS | Decimal | Cost of Goods Sold. |

**Purpose:** Used for revenue, discount, product sales, GST, cost, and profitability analysis.

---

## 5. Products Dataset

**File:** `products_cleaned.csv`

| Column Name | Data Type | Description |
|---|---|---|
| Product_ID | String | Unique identifier for each product. |
| SKU_ID | String | Stock Keeping Unit identifier. |
| Product | String | Product name. |
| Category | String | Main product category. |
| Sub_Category | String | Product sub-category. |
| Brand | String | Product brand. |
| Product_Description | String | Description of the product. |
| Unit_Price | Decimal | Selling price per unit. |
| Cost_Price | Decimal | Cost price per unit. |
| GST_Rate | Decimal | GST rate applicable to the product. |
| Stock_Quantity | Integer | Available stock quantity. |
| Reorder_Level | Integer | Stock level at which replenishment may be required. |
| Supplier_ID | String | Identifier of the product supplier. |
| Product_Status | String | Current product status. |
| Launch_Date | Date | Product launch date. |
| Launch_Only_Date | Date | Date-only representation of the launch date. |
| Launch_Year | Integer | Year of product launch. |
| Launch_Month | Integer/String | Month of product launch. |

**Purpose:** Used for product performance, pricing, inventory, category, and launch-period analysis.

---

## 6. Delivery Dataset

**File:** `delivery_cleaned.csv`

| Column Name | Data Type | Description |
|---|---|---|
| Delivery_ID | String | Unique identifier for each delivery record. |
| Order_ID | String | Identifier of the associated order. |
| Customer_ID | String | Identifier of the customer receiving the order. |
| Delivery_Partner | String | Delivery service provider. |
| Delivery_Date | Date | Recorded delivery date. |
| Expected_Delivery_Date | Date | Expected delivery date. |
| Actual_Delivery_Date | Date | Actual delivery date, if available. |
| Delivery_Delay_Days | Integer | Number of days early or late compared with the expected date. |
| Delivery_Status | String | Delivery status, such as delivered, in transit, or delayed. |

**Purpose:** Used to analyze delivery performance, delays, delivery status, and delivery partner performance.

*Note: Confirm the exact delivery column names against the cleaned CSV before final submission.*

---

## 7. Sales Employees Dataset

**File:** `sale_employees_cleaned.csv`

| Column Name | Data Type | Description |
|---|---|---|
| Employee_ID | String | Unique identifier for each employee. |
| Employee_Name | String | Name of the employee. |
| Gender | String | Gender category of the employee. |
| Age | Integer | Age of the employee. |
| Email | String | Employee email address. |
| Department | String | Department in which the employee works. |
| Job_Title | String | Employee's job title. |
| Sales_Region | String | Sales region assigned to the employee. |
| State | String | State associated with the employee. |
| City | String | City associated with the employee. |
| Joining_Date | Date | Employee joining date. |
| Employment_Status | String | Current employment status. |
| Monthly_Sales_Target | Decimal | Monthly sales target assigned to the employee. |
| Commission_Rate | Decimal | Commission rate applicable to the employee. |

**Purpose:** Used for employee, department, sales-region, and sales-target analysis.

---

## 8. Data Types Used

| Data Type | Description | Examples |
|---|---|---|
| String | Text or identifier values | Customer_Id, City, Category |
| Integer | Whole-number values | Quantity, Customer_Age |
| Decimal | Numeric values containing fractional parts | Unit_Price, Net_Sales |
| Date | Calendar date values | Order_Date, Launch_Date |

---

## 9. Data Cleaning and Standardization

The following cleaning activities were included in the project workflow:

- Standardized column names.
- Removed duplicate records.
- Trimmed unnecessary spaces from text values.
- Handled missing values.
- Standardized gender categories.
- Standardized customer segment labels.
- Standardized product names such as `TShirt` to `T-Shirt`.
- Validated customer age values and treated invalid ages as missing.
- Converted date columns into date format.

---

## 10. Dataset Relationships

The following relationships are intended for analysis. Confirm key uniqueness and matching values before creating relationships in Power BI.

| Primary Dataset | Key | Related Dataset | Key |
|---|---|---|---|
| Customers | Customer_Id | Orders | Customer_ID |
| Orders | Order_ID | Order Details | Order_ID |
| Products | Product_ID | Order Details | Product_ID |
| Orders | Order_ID | Delivery | Order_ID |
| Customers | Customer_Id | Delivery | Customer_ID |

**Important:** Check unmatched IDs and duplicate keys before relying on these relationships. The employee dataset's relationship to sales transactions should only be created if a valid common key exists.

---

## 11. Important Measures and KPIs

The project uses business metrics such as:

- Total Revenue
- Total Orders
- Total Customers
- Total Products Sold
- Average Order Value (AOV)
- Total Gross Sales
- Total Discount Amount
- Total GST Amount
- Total Cost of Goods Sold (COGS)
- Profit
- Profit Margin
- On-Time Delivery Rate
- Delayed Deliveries

Metric definitions should follow the formulas implemented in the SQL queries and Power BI measures.

---

## 12. Conclusion

This data dictionary provides a reference for understanding the six datasets used in the India E-Commerce Sales Analysis project. It supports data cleaning, exploratory data analysis, SQL analysis, statistical analysis, machine learning, and Power BI dashboard development.

**Document Status:** Draft – verify all column names and data types against the final cleaned CSV files before submission.