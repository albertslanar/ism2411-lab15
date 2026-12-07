import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

# Q1: Revenue by region (bar)
region_revenue = df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="#2563eb")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()

top = region_revenue.iloc[0]
print(f"Q1: {top['region']} was the top region with ${top['revenue']:,.2f} in revenue.")

# Q2: Monthly revenue trend (line)
monthly = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="#2563eb", linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

avg_month = monthly["revenue"].mean()
peak = monthly.loc[monthly["revenue"].idxmax()]
pct_above = (peak["revenue"] / avg_month - 1) * 100
print(f"Q2: Month {int(peak['month'])} was the peak at ${peak['revenue']:,.2f}, " f"{pct_above:.1f}% above the monthly average of ${avg_month:,.2f}.")

# Q3: Order size distribution (histogram, Seaborn)
# Exercise 5: Q3 uses Seaborn instead of matplotlib.
plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, color="#2563eb", edgecolor="black")
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Q3: Mean order = ${mean_order:,.2f}, median order = ${median_order:,.2f}")
# Q3: Right-skewed. The mean is higher than the median ($145.49), so use the median for a typical order.

# Seaborn vs matplotlib (Exercise 5):
# Seaborn looks cleaner by default and takes less code.

# Q4: Average order value by product category (bar)
# Chart choice: bar chart, because I am comparing categories.
cat_aov = df.groupby("product_category")["revenue"].mean().reset_index().sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(cat_aov["product_category"], cat_aov["revenue"], color="#2563eb")
plt.title("Average Order Value by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Product Category")
plt.ylabel("Average Order Value ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()

# Exercise 6: Multiple aggregations with .agg()
summary = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
summary["avg_order_value"] = summary["revenue"] / summary["order_id"]
print(summary)
# Most orders: South. Highest average order value: West.

# Self-Assessment
# 1. Yes, the titles and labels make each chart understandable.
# 2. 1. South drove $655449.95, about 29% above the average region.
#    2. Month 11 drove $241037.55, 41.5% above the monthly average.
#    3. The median order is $145.49, far below the mean of $440.97.
# 3. Writing findings as numbers with context was the hardest part.