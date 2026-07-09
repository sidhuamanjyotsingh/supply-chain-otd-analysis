"""
Supply Chain On-Time Delivery Analysis
Answers 3 business questions:
1. Which regions have the worst on-time delivery rates?
2. Which shipping modes correlate with more delays?
3. Which suppliers are the biggest risk contributors?
"""

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.figsize"] = (8, 5)
plt.rcParams["axes.titlesize"] = 13
plt.rcParams["axes.titleweight"] = "bold"

df = pd.read_csv("/home/claude/supply_chain_project/data/supply_chain_orders.csv")

CHART_DIR = "/home/claude/supply_chain_project/charts"

# ---------- Overall KPI ----------
overall_late_rate = df["late_delivery"].mean()
avg_delay_late_orders = df.loc[df["late_delivery"], "delay_days"].mean()
total_value_at_risk = df.loc[df["late_delivery"], "order_value_eur"].sum()

print("=== OVERALL KPIs ===")
print(f"Total orders: {len(df):,}")
print(f"Overall late delivery rate: {overall_late_rate:.1%}")
print(f"Average delay on late orders: {avg_delay_late_orders:.1f} days")
print(f"Total order value affected by delays: €{total_value_at_risk:,.0f}")

# ---------- Q1: Late rate by region ----------
region_stats = (
    df.groupby("region")["late_delivery"]
    .mean()
    .sort_values(ascending=False)
)
print("\n=== LATE DELIVERY RATE BY REGION ===")
print(region_stats.apply(lambda x: f"{x:.1%}"))

fig, ax = plt.subplots()
region_stats.mul(100).plot(kind="barh", ax=ax, color="#2E5EAA")
ax.set_xlabel("Late Delivery Rate (%)")
ax.set_title("On-Time Delivery Performance by Region")
ax.invert_yaxis()
for i, v in enumerate(region_stats.mul(100)):
    ax.text(v + 0.3, i, f"{v:.1f}%", va="center")
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/late_rate_by_region.png", dpi=150)
plt.close()

# ---------- Q2: Late rate by shipping mode ----------
mode_stats = (
    df.groupby("shipping_mode")["late_delivery"]
    .mean()
    .sort_values(ascending=False)
)
print("\n=== LATE DELIVERY RATE BY SHIPPING MODE ===")
print(mode_stats.apply(lambda x: f"{x:.1%}"))

fig, ax = plt.subplots()
mode_stats.mul(100).plot(kind="bar", ax=ax, color="#E8743B")
ax.set_ylabel("Late Delivery Rate (%)")
ax.set_title("Late Delivery Rate by Shipping Mode")
plt.xticks(rotation=20)
for i, v in enumerate(mode_stats.mul(100)):
    ax.text(i, v + 0.3, f"{v:.1f}%", ha="center")
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/late_rate_by_shipping_mode.png", dpi=150)
plt.close()

# ---------- Q3: Top 5 riskiest suppliers ----------
supplier_stats = (
    df.groupby("supplier")
    .agg(orders=("order_id", "count"), late_rate=("late_delivery", "mean"))
    .query("orders >= 50")  # ignore tiny samples
    .sort_values("late_rate", ascending=False)
    .head(5)
)
print("\n=== TOP 5 HIGHEST-RISK SUPPLIERS (min 50 orders) ===")
print(supplier_stats)

fig, ax = plt.subplots()
(supplier_stats["late_rate"] * 100).plot(kind="barh", ax=ax, color="#C0392B")
ax.set_xlabel("Late Delivery Rate (%)")
ax.set_title("Top 5 Highest-Risk Suppliers")
ax.invert_yaxis()
for i, v in enumerate(supplier_stats["late_rate"] * 100):
    ax.text(v + 0.3, i, f"{v:.1f}%", va="center")
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/top_risk_suppliers.png", dpi=150)
plt.close()

# ---------- Bonus: delay distribution ----------
fig, ax = plt.subplots()
df.loc[df["late_delivery"], "delay_days"].plot(kind="hist", bins=7, ax=ax, color="#6C5CE7", edgecolor="white")
ax.set_xlabel("Delay (days)")
ax.set_title("Distribution of Delay Length (Late Orders Only)")
plt.tight_layout()
plt.savefig(f"{CHART_DIR}/delay_distribution.png", dpi=150)
plt.close()

print("\nCharts saved to:", CHART_DIR)
