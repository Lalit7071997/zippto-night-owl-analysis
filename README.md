# Zippto Night Owl (00:00 – 04:00 IST) | Unit Economics & Growth Analysis

## Executive Verdict
**Both the CFO and Growth Team are partially right, but the current operating model is unsustainable.**
- **CFO's View (Validated):** Across 56 post-launch nights (16 night-enabled stores), Night Owl generated **₹31.85 Lakhs** in Net Revenue against **₹39.68 Lakhs** in total costs (₹19.07L variable + ₹20.61L fixed store cost), resulting in a **Net Loss of ₹7,83,145 (-₹26.69 per delivered order)**.
- **Growth Team's View (Nuanced):** Waiving delivery fees increased night orders by **+15.8%** (15,016 vs. 12,970) and daytime orders by **+2.0%**, showing mild habit formation. However, zeroing out delivery fees reduced overall contribution margin (₹74.49L vs. ₹75.25L in control).
- **Strategic Recommendation (Restructure, Do Not Shut Down):** Keep **Bengaluru** (-₹7.00/order) and **Mumbai** (-₹14.82/order) active, pause **Gurugram** and **Hyderabad** (which account for 74% of total losses), enforce a **₹399 Minimum Order Value (MOV)** for free delivery, and trim the low-volume **03:00–04:00 AM** slot.

## Key Data Hygiene Fixes
- **Timezone Standardization:** Converted UTC (`Z` suffix) timestamps from `app` orders to IST (`+05:30`) to match `legacy_pos` records.
- **Deduplication & Filtering:** Removed **3,702** duplicate records and **917** internal test orders (`is_test == True`).
- **City Standardization:** Consolidated 13 fragmented city labels (e.g., `BLR`, `Bangalore`, `bengaluru`) into 4 canonical cities.
- **Refund Attribution:** Linked **10,128** `-R` refund entries back to original orders to accurately adjust net realized revenue.

## Key Visuals
![City Profitability](chart1_city_profit.png)
![Hourly Breakdown](chart2_hourly_orders.png)
![GMV Bucket Margin](chart3_gmv_margin.png)
![Experiment Impact](chart4_experiment.png)

## Deliverables Included
- **`Zippto_Night_Owl_Final_Report.pdf`**: Complete 3-page executive report with unit economics, city breakdown, and quantified action plan.
- **`project.py`**: End-to-end Python pipeline for data cleaning, financial modeling, chart generation, and PDF reporting.
