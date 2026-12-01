import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Exercise 1: Q1 Revenue by Region
# Load cleaned sales data
df = pd.read_csv("data/clean_sales.csv")
# Check column names
print(df.columns.tolist())
# Exercise 1: Q1: Revenue by Region
revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()
# Sort revenue from highest to lowest
revenue_by_region = revenue_by_region.sort_values(
    by="revenue", ascending=False
)
print(revenue_by_region)
# Finding: The South region generated the highest total revenue
# with $605,454.95 in sales.
# Q1: Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    color="cornflowerblue",
    errorbar=None
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
# Save chart
plt.savefig("charts/q1_revenue_by_region.png")
# Difference: Seaborn provides a cleaner default style
# and requires less code to create a bar chart.

# Exercise 2: Q2: Monthly Revenue Trend
# Convert order_date into datetime format
df["order_date"] = pd.to_datetime(df["order_date"])
# Extract month number
df["month"] = df["order_date"].dt.month
# Calculate total revenue for each month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()
# Make sure months are sorted from January to December
monthly_revenue = monthly_revenue.sort_values(by="month")
print("\nMonthly Revenue:")
print(monthly_revenue)
# Create Q2 line chart
plt.figure(figsize=(10, 5))
plt.plot(
    monthly_revenue["month"],
    monthly_revenue["revenue"],
    marker="o",
    color="purple",
    linewidth=2
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
# Display all 12 months
plt.xticks(range(1, 13))
plt.tight_layout()
# Save Chart
plt.savefig("charts/q2_monthly_trend.png")
# Find the month with the highest revenue
peak_month = monthly_revenue.loc[monthly_revenue["revenue"].idxmax()]
# Calculate average monthly revenue
average_revenue = monthly_revenue["revenue"].mean()
# Calculate percentage above average
percentage_above_average = (
    (peak_month["revenue"] - average_revenue) / average_revenue
) * 100
# Print results
print("\nPeak Month:", int(peak_month["month"]))
print("Peak Revenue: $", round(peak_month["revenue"], 2))
print("Average Monthly Revenue: $", round(average_revenue, 2))
print("Percentage Above Average:", round(percentage_above_average, 2), "%")
plt.show()
# Finding: Month 12 (December) had the highest revenue at $199,684.11,
# which was 26.48% above the average monthly revenue.

# Exercise 3: Q3: Order Size Distribution
# Calculate mean and median order revenue
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
# Print results
print("\nOrder Size Distribution:")
print("Mean Order Revenue: $", round(mean_order, 2))
print("Median Order Revenue: $", round(median_order, 2))
# Create Q3 histogram
plt.figure(figsize=(8, 5))
plt.hist(
    df["revenue"],
    bins=20,
    color="mediumseagreen",
    edgecolor="black"
)
plt.title("Distribution of Order Revenues")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
# Save chart
plt.savefig("charts/q3_order_distribution.png")
plt.show()
# Finding: The distribution is right-skewed, meaning a few unusually
# large orders pull the mean above the median. A business analyst
# should use the median to better represent a typical order value.

# Exercise 4: Custom Business Question
# Which product category generates the most revenue
# Calculate total revenue by product category
category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
# Sort from highest to lowest
category_revenue = category_revenue.sort_values(by="revenue",ascending=False
)
print("\nRevenue by Product Category:")
print(category_revenue)
# Create Q4 bar chart
# A bar chart is appropriate because it compares revenue
# across different product categories.

plt.figure(figsize=(9, 5))

plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="mediumpurple"
)
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
# Save chart
plt.savefig("charts/q4_custom.png")
# Finding: The Electronics category generated the most revenue,
# with total sales of $622,376.87.

# Exercise 5: Seaborn Version
# Seaborn chart was created in Exercise 1

# Exercise 6: Q6: Multiple Aggregrations
# Calculate total revenue and order count by region
region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()
# Print results
print("\nRevenue and Order Count by Region:")
print(region_summary)
# Calculate average order value
region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)
print("\nAverage Order Value by Region:")
print(region_summary[["region", "average_order_value"]])
# Find region with the most orders
most_orders = region_summary.loc[
    region_summary["order_count"].idxmax()
]
# Find region with the highest average order value
highest_aov = region_summary.loc[
    region_summary["average_order_value"].idxmax()
]
print("\nRegion with Most Orders:")
print(most_orders["region"], most_orders["order_count"])
print("\nRegion with Highest Average Order Value:")
print(highest_aov["region"], round(highest_aov["average_order_value"], 2))