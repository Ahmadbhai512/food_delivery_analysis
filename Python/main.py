import pandas as pd
import matplotlib.pyplot as plt

# Load data (skip malformed rows)
df = pd.read_csv("orders.csv", on_bad_lines="skip")
print("Rows and columns:", df.shape)
print(df.head())

# Chart 1: Revenue by city
city_revenue = (
    df.groupby("City")["Final_Order_Value_INR"]
    .sum()
    .sort_values(ascending=False)
)

city_revenue.plot(kind="bar", figsize=(10, 5), color="steelblue")
plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("revenue_by_city.png", dpi=150)
plt.show()

# Chart 2: Top 10 restaurants by revenue
top_restaurants = (
    df.groupby("Restaurant")["Final_Order_Value_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Convert to lakhs so numbers are short and readable
values = top_restaurants / 100000

fig, ax = plt.subplots(figsize=(11, 6))
bars = ax.barh(top_restaurants.index, values, color="darkorange")
ax.invert_yaxis()  # biggest on top

# Show the number at the end of each bar
for bar, v in zip(bars, values):
    ax.text(
        bar.get_width() + 0.05,
        bar.get_y() + bar.get_height() / 2,
        f"{v:,.1f} L",
        va="center",
        fontsize=11,
        fontweight="bold",
    )

ax.set_title("Top 10 Restaurants by Revenue (INR Lakhs)", fontsize=14, fontweight="bold")
ax.set_xlabel("Revenue (Lakhs)")
ax.set_xlim(0, values.max() * 1.15)
plt.tight_layout()
plt.savefig("charts/top_10_restaurants.png", dpi=150)
plt.show()

# Chart 3: Delivery speed vs average customer rating
d = df.dropna(subset=["Delivery_Time_Min", "Customer_Rating"]).copy()

d["Delivery_Speed"] = pd.cut(
    d["Delivery_Time_Min"],
    bins=[0, 30, 45, float("inf")],
    labels=["Fast (<=30 min)", "Normal (31-45 min)", "Slow (>45 min)"],
)

summary = d.groupby("Delivery_Speed", observed=True).agg(
    avg_rating=("Customer_Rating", "mean"),
    orders=("Customer_Rating", "count"),
)

fig, ax = plt.subplots(figsize=(9, 6))
bars = ax.bar(
    summary.index.astype(str),
    summary["avg_rating"],
    color=["seagreen", "goldenrod", "indianred"],
)

# Show rating and order count on each bar
for bar, rating, n in zip(bars, summary["avg_rating"], summary["orders"]):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.05,
        f"{rating:.2f}\n({n:,} orders)",
        ha="center",
        fontsize=12,
        fontweight="bold",
    )

ax.set_title("Delivery Speed vs Average Customer Rating", fontsize=14, fontweight="bold")
ax.set_ylabel("Average Rating (out of 5)")
ax.set_ylim(0, 5.5)
plt.tight_layout()
plt.savefig("charts/delivery_vs_rating.png", dpi=150)
plt.show()

# Chart 4: Monthly revenue trend
m = df.copy()
m["Order_Date"] = pd.to_datetime(m["Order_Date"], dayfirst=True, format="mixed", errors="coerce")
m = m.dropna(subset=["Order_Date"])
m["Month"] = m["Order_Date"].dt.to_period("M")

monthly = m.groupby("Month").agg(
    revenue=("Final_Order_Value_INR", "sum"),
    orders=("Order_ID", "count"),
)
monthly.index = monthly.index.astype(str)
rev_lakh = monthly["revenue"] / 100000

fig, ax = plt.subplots(figsize=(13, 6))
ax.plot(monthly.index, rev_lakh, marker="o", linewidth=2.5, color="royalblue")

# Show the value above each point
for x, y in zip(monthly.index, rev_lakh):
    ax.annotate(f"{y:,.1f}", (x, y), textcoords="offset points",
                xytext=(0, 10), ha="center", fontsize=10, fontweight="bold")

ax.set_title("Monthly Revenue Trend (INR Lakhs)", fontsize=14, fontweight="bold")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue (Lakhs)")
ax.set_ylim(0, rev_lakh.max() * 1.2)
ax.grid(axis="y", alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/monthly_revenue_trend.png", dpi=150)
plt.show()

# Chart 5: Revenue share by cuisine (pie chart)
cuisine = (
    df.groupby("Cuisine")["Final_Order_Value_INR"]
    .sum()
    .sort_values(ascending=False)
)

# Keep top 6 cuisines, group the rest as "Others"
top = cuisine.head(6)
others = cuisine.iloc[6:].sum()
if others > 0:
    top = pd.concat([top, pd.Series({"Others": others})])

total = top.sum()

def show_value(pct):
    amount = pct * total / 100 / 100000
    return f"{pct:.1f}%\n({amount:,.1f} L)"

fig, ax = plt.subplots(figsize=(9, 9))
ax.pie(
    top,
    labels=top.index,
    autopct=show_value,
    startangle=90,
    pctdistance=0.75,
    textprops={"fontsize": 11, "fontweight": "bold"},
    wedgeprops={"edgecolor": "white", "linewidth": 2},
)
ax.set_title("Revenue Share by Cuisine", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("charts/revenue_share_by_cuisine.png", dpi=150)
plt.show()

# Chart 6: Heatmap - orders by city and meal period
import seaborn as sns

heat = pd.crosstab(df["City"], df["Meal_Period"])

# Keep top 8 cities by total orders
heat = heat.loc[heat.sum(axis=1).sort_values(ascending=False).head(8).index]

fig, ax = plt.subplots(figsize=(11, 7))
sns.heatmap(
    heat,
    annot=True,
    fmt=",d",
    cmap="YlOrRd",
    linewidths=1,
    linecolor="white",
    annot_kws={"fontsize": 11, "fontweight": "bold"},
    cbar_kws={"label": "Number of Orders"},
    ax=ax,
)
ax.set_title("Orders by City and Meal Period", fontsize=14, fontweight="bold")
ax.set_xlabel("Meal Period")
ax.set_ylabel("City")
plt.tight_layout()
plt.savefig("charts/orders_heatmap.png", dpi=150)
plt.show()