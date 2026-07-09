# Supply Chain On-Time Delivery Analysis

Analysis of on-time delivery (OTD) performance across a simulated 5,000-order, multi-region supply chain network — identifying where delivery reliability breaks down and what's driving it.

**Why this project:** Built to demonstrate practical supply chain analytics skills — the kind of quarterly OTD review an operations or supply chain analyst runs to turn raw order data into actionable recommendations.

## Business Questions
1. Which regions have the worst on-time delivery rates?
2. Does shipping mode meaningfully affect delay risk?
3. Which suppliers are the biggest risk contributors?

## Key Findings
- Overall on-time delivery rate: **82.5%** (17.5% of orders late), average delay of **4.1 days** on late orders, representing **€214,875** in delayed order value.
- **Region drives delay risk more than anything else**: South Asia (23.9% late) and Southeast Asia (22.1% late) run nearly double Western Europe's rate (12.2%).
- **Shipping mode has minimal impact** — faster shipping class doesn't meaningfully reduce delay risk.
- **5 of 15 suppliers** are responsible for a disproportionate share of delays, each above a 20% late rate.

## Recommendations
1. Prioritize a logistics/carrier infrastructure review for South Asia and Southeast Asia lanes.
2. Launch supplier performance reviews with the bottom 5 suppliers; consider dual-sourcing high-volume SKUs.
3. Redirect investment away from "faster shipping" upsells (low impact) toward supplier SLAs and regional carrier contracts (high impact).

## Repo Structure
```
├── Supply_Chain_OTD_Analysis.ipynb   # Main analysis notebook (run top to bottom)
├── generate_data.py                  # Synthetic dataset generator (documents assumptions)
├── analysis.py                       # Standalone script version of the analysis
├── data/
│   └── supply_chain_orders.csv       # Dataset (5,000 orders)
└── charts/                           # Exported chart images
```

## Tools Used
Python, pandas, matplotlib, Jupyter Notebook

## Data Note
This dataset is **synthetically generated** (see `generate_data.py`) with realistic, documented assumptions about regional logistics risk and supplier reliability, since real supply chain data is proprietary. The analysis methodology — KPI definition, grouping, root-cause breakdown, and recommendations — mirrors real-world OTD reporting.

## Author
Sidhu Amanjyotsingh — [LinkedIn](https://linkedin.com/in/sidhu-amanjyotsingh)
