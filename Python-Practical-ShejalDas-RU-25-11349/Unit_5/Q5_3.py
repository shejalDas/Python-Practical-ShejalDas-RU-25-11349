# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 5 | Question: 5.3
# Executive business analytics dashboard using Matplotlib subplots
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "Revenue": [120, 135, 128, 150, 165, 172, 180, 176, 190, 205, 215, 230],
    "Expenses": [80, 88, 85, 95, 101, 108, 112, 110, 118, 125, 130, 138],
    "Ad_Spend": [12, 14, 13, 16, 18, 19, 20, 18, 21, 23, 24, 26],
    "Profit": [40, 47, 43, 55, 64, 64, 68, 66, 72, 80, 85, 92]
})
categories = pd.Series({"Electronics": 420, "Clothing": 310, "Food": 260, "Books": 180})
order_values = [250, 300, 450, 500, 550, 600, 650, 700, 750, 800, 900, 1000, 1100, 1200]

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].plot(df["Month"], df["Revenue"], marker="o", label="Revenue")
axes[0, 0].plot(df["Month"], df["Expenses"], marker="s", label="Expenses")
axes[0, 0].set_title("Monthly Revenue vs Expenses")
axes[0, 0].legend()
axes[0, 0].grid(True)

axes[0, 1].scatter(df["Ad_Spend"], df["Profit"], label="Monthly data")
axes[0, 1].set_title("Advertising Spend vs Profit")
axes[0, 1].set_xlabel("Advertising Spend")
axes[0, 1].set_ylabel("Profit")
axes[0, 1].legend()
axes[0, 1].grid(True)

axes[1, 0].bar(categories.index, categories.values, label="Category sales")
axes[1, 0].set_title("Category-wise Sales")
axes[1, 0].tick_params(axis="x", rotation=15)
axes[1, 0].legend()

axes[1, 1].hist(order_values, bins=6, edgecolor="black", label="Orders")
axes[1, 1].set_title("Order Value Distribution")
axes[1, 1].set_xlabel("Order Value")
axes[1, 1].legend()
axes[1, 1].grid(True)

fig.suptitle("Executive Business Analytics Dashboard")
fig.tight_layout()
fig.savefig("dashboard.png", dpi=300)
print("Dashboard saved as dashboard.png")
