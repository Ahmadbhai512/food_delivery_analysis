import pandas as pd

# 1. Load (skip broken lines)
df = pd.read_csv("orders.csv", on_bad_lines="skip")
print("Before cleaning:", df.shape)

# 2. Remove duplicate orders
df = df.drop_duplicates(subset="Order_ID")

# 3. Fix dates -> standard YYYY-MM-DD (safe for Power BI)
df["Order_Date"] = pd.to_datetime(
    df["Order_Date"], dayfirst=True, format="mixed", errors="coerce"
)
df = df.dropna(subset=["Order_Date"])
df["Order_Date"] = df["Order_Date"].dt.strftime("%Y-%m-%d")

# 4. Trim extra spaces in text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# 5. Make number columns proper numbers
num_cols = [
    "Customer_Age", "Quantity", "Unit_Price_INR", "Gross_Value_INR",
    "Discount_INR", "Packaging_Fee_INR", "Delivery_Fee_INR", "Tax_INR",
    "Final_Order_Value_INR", "Restaurant_Payout_INR", "Platform_Revenue_INR",
    "Estimated_Cost_INR", "Estimated_Profit_INR", "Delivery_Time_Min",
    "Distance_KM", "Customer_Rating", "Order_Hour",
]
for col in num_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 6. Remove impossible values
df.loc[(df["Customer_Age"] < 10) | (df["Customer_Age"] > 100), "Customer_Age"] = None
df.loc[(df["Customer_Rating"] < 1) | (df["Customer_Rating"] > 5), "Customer_Rating"] = None

# 7. Save clean file
df.to_csv("orders_clean.csv", index=False)
print("After cleaning:", df.shape)