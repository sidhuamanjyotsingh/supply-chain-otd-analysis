"""
Generate a realistic synthetic supply chain dataset.
Simulates ~5000 orders across regions, product categories, shipping modes,
and suppliers, with realistic delay patterns baked in (so the analysis
finds genuine, explainable insights rather than pure noise).
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

N = 5000

regions = ["Western Europe", "Eastern Europe", "North America", "South Asia", "Southeast Asia"]
region_weights = [0.30, 0.15, 0.25, 0.15, 0.15]

product_categories = ["Electronics", "Automotive Parts", "Apparel", "Home Goods", "Industrial Equipment"]
category_weights = [0.25, 0.20, 0.20, 0.20, 0.15]

shipping_modes = ["Standard Class", "Second Class", "First Class", "Same Day"]
shipping_weights = [0.55, 0.20, 0.15, 0.10]

suppliers = [f"Supplier_{i:02d}" for i in range(1, 16)]

# base processing/shipping days by shipping mode
mode_base_days = {"Standard Class": 6, "Second Class": 4, "First Class": 2, "Same Day": 1}

# regions with historically weaker logistics infrastructure get more delay risk
region_delay_bias = {
    "Western Europe": 0.05,
    "Eastern Europe": 0.15,
    "North America": 0.08,
    "South Asia": 0.28,
    "Southeast Asia": 0.22,
}

# some suppliers are just less reliable (baked in on purpose)
supplier_reliability = {s: np.random.uniform(0.05, 0.35) for s in suppliers}

start_date = datetime(2025, 1, 1)

rows = []
for i in range(N):
    order_id = 100000 + i
    order_date = start_date + timedelta(days=int(np.random.uniform(0, 365)))
    region = np.random.choice(regions, p=region_weights)
    category = np.random.choice(product_categories, p=category_weights)
    ship_mode = np.random.choice(shipping_modes, p=shipping_weights)
    supplier = np.random.choice(suppliers)

    scheduled_days = mode_base_days[ship_mode]
    scheduled_ship_date = order_date + timedelta(days=1)
    scheduled_delivery_date = scheduled_ship_date + timedelta(days=scheduled_days)

    # delay probability combines region risk + supplier reliability + a bit of randomness
    delay_prob = 0.5 * region_delay_bias[region] + 0.5 * supplier_reliability[supplier]
    is_late = np.random.random() < delay_prob

    if is_late:
        actual_delay = np.random.randint(1, 8)  # 1-7 extra days
    else:
        actual_delay = max(0, int(np.random.normal(0, 0.5)))  # tiny noise, mostly 0

    actual_delivery_date = scheduled_delivery_date + timedelta(days=int(actual_delay))
    order_value = round(np.random.gamma(shape=2.0, scale=120), 2)
    quantity = np.random.randint(1, 50)

    rows.append({
        "order_id": order_id,
        "order_date": order_date.date(),
        "region": region,
        "product_category": category,
        "shipping_mode": ship_mode,
        "supplier": supplier,
        "scheduled_delivery_date": scheduled_delivery_date.date(),
        "actual_delivery_date": actual_delivery_date.date(),
        "delay_days": int(actual_delay),
        "late_delivery": is_late,
        "order_value_eur": order_value,
        "quantity": quantity,
    })

df = pd.DataFrame(rows)
df.to_csv("/home/claude/supply_chain_project/data/supply_chain_orders.csv", index=False)
print(df.shape)
print(df.head())
print("\nOverall late delivery rate: {:.1%}".format(df["late_delivery"].mean()))
