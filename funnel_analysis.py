import pandas as pd
import numpy as np
df = pd.read_csv(r"C:\Users\tanup\Downloads\events.csv")
#preview
print(df.head())
print(df.shape)
print(df.info())
#null check
print(df.isnull().sum())
#Datetime conversion
df["event_time"] = pd.to_datetime(df["event_time"], utc=True)
#Create date columns
df["date"] = df["event_time"].dt.date
df["month"] = df["event_time"].dt.to_period("M").astype(str)
#fill missing brand
df["brand"] = df["brand"].fillna("Unknown")
df["category_code"] = df["category_code"].fillna("Unknown")
#Unique users at each stage
views = df[df["event_type"] == "view"] ["user_id"]. nunique()
carts = df[df["event_type"] == "cart"]["user_id"].nunique()
purchases = df[df["event_type"] == "purchase"]["user_id"].nunique()
print("Views Users:", views)
print("Cart Users:", carts)
print("Purchase Users:", purchases)
#Conversion rates
view_to_cart = carts / views
cart_to_purchase = purchases / carts if carts != 0 else 0
overall_conversion = purchases / views
print("View = Cart:", round(view_to_cart * 100,2), "%")
print("Cart = Purchases:", round(cart_to_purchase * 100, 2), "%")
print("Overall conversion:", round(overall_conversion * 100, 2), "%")
#REVENUE + AOV + TOP KPI
purchase_df = df[df["event_type"] == "purchase"]
#total revenue
revenue = purchase_df["price"].sum()
#total orders
orders = purchase_df.shape[0]
#AOV
aov = revenue / orders if orders != 0 else 0
#unique buyers
buyers = purchase_df["user_id"].nunique()
print("Revenue:", revenue)
print("Orders:",orders)
print("AOV:", round(aov, 2))
print("Unique Buyers:", buyers)
#TOP BRANDS BY REVENUE
brand_revenue = ( purchase_df.groupby("brand")["price"]
                 .sum()
                 .sort_values(ascending=False)
                 .head(10)
)
print(brand_revenue)
#TOP CATEGORIES BY REVENUE
category_revenue = ( purchase_df.groupby("category_code")["price"]
                    .sum()
                    .sort_values(ascending=False)
                    .head(10)

)
print(category_revenue)
#COHORT RETENTION 
purchase_df = purchase_df.copy()
purchase_df["order_month"] = purchase_df["event_time"].dt.to_period("M")
#First purchase month
cohort = ( purchase_df.groupby("user_id")["order_month"]
          .min()
          .reset_index()
          .rename(columns={"order_month": "cohort_month"})
)
purchase_df = purchase_df.merge(cohort, on="user_id")
#retention table
retention = ( purchase_df.groupby(["cohort_month", "order_month"])["user_id"]
             .nunique()
             .reset_index()

)
print(retention.head())
retention.to_csv("cohort_retention.csv", index=False)
#MONTHLY REVENUE TREND
monthly_revenue =( purchase_df.groupby("order_month")["price"]
                  .sum()
                  .reset_index()

) 
print(monthly_revenue)
monthly_revenue.to_csv("monthly_revenue.csv", index=False)
#csv
df = pd.read_csv(r"C:\Users\tanup\Downloads\events.csv")
sample_df = df.sample(n = 10000, random_state=42)
sample_df.to_csv("events_sql_sample.csv", index=False)
print("SQL sample file created successfully")
print("Shape:", sample_df.shape)