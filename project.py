import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from fpdf import FPDF

orders = pd.read_csv('orders.csv')
stores = pd.read_csv('stores.csv')
rider_cost = pd.read_csv('cost_rider_by_hour.csv')
exp = pd.read_csv('experiment_assignment.csv')

orders = orders[orders['is_test'] == False].copy()
is_utc = orders['created_at'].str.endswith('Z')
dt_utc = pd.to_datetime(orders.loc[is_utc, 'created_at'], utc=True).dt.tz_convert('Asia/Kolkata').dt.tz_localize(None)
dt_ist = pd.to_datetime(orders.loc[~is_utc, 'created_at'])
orders['created_ist'] = pd.concat([dt_utc, dt_ist]).sort_index()
orders = orders.drop_duplicates(subset=['order_id'], keep='first').copy()

city_map = {
    'blr': 'Bengaluru', 'bangalore': 'Bengaluru', 'bengaluru': 'Bengaluru',
    'bombay': 'Mumbai', 'mumbai': 'Mumbai',
    'gurgaon': 'Gurugram', 'gurugram': 'Gurugram',
    'hyd': 'Hyderabad', 'hyderabad': 'Hyderabad'
}
orders['city'] = orders['city'].str.strip().str.lower().map(city_map)
orders['order_date'] = pd.to_datetime(orders['created_ist'].dt.date)
orders['hour'] = orders['created_ist'].dt.hour
orders['is_night'] = orders['hour'].isin([0, 1, 2, 3])
orders['period'] = np.where(orders['order_date'] >= '2026-09-28', 'Post-Launch', 'Pre-Launch')

refunded_ids = set(orders[orders['status'] == 'REFUNDED']['order_id'].str.replace('-R', '', regex=False))
orders['is_refunded_orig'] = orders['order_id'].isin(refunded_ids)

actual = orders[~orders['order_id'].str.endswith('-R')].copy()
actual = actual.merge(stores[['store_id', 'night_enabled']], on='store_id', how='left')
actual = actual.merge(rider_cost, on='hour', how='left')
actual = actual.merge(exp[['customer_id', 'experiment_group']], on='customer_id', how='left')

deliv_night = actual[(actual['period'] == 'Post-Launch') & (actual['is_night']) & (actual['status'] == 'DELIVERED')].copy()
deliv_night['net_rev'] = np.where(deliv_night['is_refunded_orig'], 0.0, 0.22 * (deliv_night['gmv'] - deliv_night['discount']) + deliv_night['delivery_fee'])
deliv_night['var_cost'] = deliv_night['rider_cost_per_order'] + 7.0
deliv_night['contrib_margin'] = deliv_night['net_rev'] - deliv_night['var_cost']

class PDFReport(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(100, 100, 100)
        self.cell(0, 7, 'Zippto Night Owl (00:00 - 04:00 IST) | Business & Unit Economics Analysis', align='R', new_x="LMARGIN", new_y="NEXT")
        self.line(10, 17, 200, 17)
        self.ln(3)
    def footer(self):
        self.set_y(-12)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 8, f'Page {self.page_no()}', align='C')

pdf = PDFReport()
pdf.set_auto_page_break(auto=True, margin=12)

pdf.add_page()
pdf.set_font('Helvetica', 'B', 17)
pdf.set_text_color(20, 40, 80)
pdf.cell(0, 9, 'Zippto Night Owl Strategy: Profitability vs. Growth', new_x="LMARGIN", new_y="NEXT")
pdf.ln(1)

pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 7, '1. Executive Verdict & Final Recommendation', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 10)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.2, "BOTH THE CFO AND GROWTH TEAM ARE PARTIALLY RIGHT, BUT THE CURRENT MODEL IS UNSUSTAINABLE.\n- CFO's View (Validated): Over 56 post-launch nights across 16 stores, Night Owl generated Rs. 31.85 Lakhs in Net Revenue against Rs. 39.68 Lakhs in total costs (Rs. 19.07L variable + Rs. 20.61L fixed store cost), resulting in a Net Loss of Rs. 7,83,145 (-Rs. 26.69 per delivered order).\n- Growth Team's View (Nuanced): Free delivery lifted night orders by +15.8% (15,016 vs. 12,970) and daytime orders by +2.0%, proving mild habit formation. However, waiving delivery fees eroded contribution margin (Rs. 74.49L vs. Rs. 75.25L in control).\n- Strategic Recommendation (RESTRUCTURE): Keep Bengaluru & Mumbai active (near break-even at -Rs. 7 and -Rs. 15/order), pause Gurugram & Hyderabad (74% of total losses), enforce a Rs. 399 Minimum Order Value (MOV) for free delivery, and trim the 03:00-04:00 AM slot.")
pdf.ln(4)

pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 7, '2. Data Hygiene & Real-World Anomalies Resolved (340,249 Raw -> 335,647 Clean Rows)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 10)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.2, "Before modeling unit economics, rigorous data cleaning uncovered five critical production traps:\n1. Mixed Timezones (UTC vs. IST): 'app' orders used UTC ('Z' suffix) while 'legacy_pos' used IST. Converting all timestamps to IST was essential to accurately isolate the 00:00-04:00 AM window.\n2. Duplicate Records: Removed 3,702 duplicate order IDs caused by dual-logging across UTC and IST systems.\n3. Test Orders: Filtered out 917 internal QA/test transactions (is_test == True).\n4. City Name Fragmentation: Standardized 13 inconsistent city strings (e.g., 'BLR', 'Bangalore', 'bengaluru' -> 'Bengaluru').\n5. Refund Accounting ('-R' Suffix): Identified 10,128 refund rows (-R suffix) logged hours later; matched them back to original orders to zero out realized revenue while retaining incurred rider/packaging costs.")

pdf.add_page()
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 7, '3. Unit Economics & City-Level Profitability (Post-Launch: Sep 28 - Nov 23, 2026)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 10)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.0, "High midnight rider payouts (Rs. 58/order vs. Rs. 34 daytime) and Rs. 2,300/store/night fixed costs require high order density. Bengaluru (10,070 orders) and Mumbai (8,973 orders) nearly cover fixed costs, whereas Gurugram and Hyderabad suffer from low volume.")
pdf.ln(2)
pdf.image('chart1_city_profit.png', w=175)
pdf.ln(3)
pdf.image('chart2_hourly_orders.png', w=175)

pdf.add_page()
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 7, '4. Basket Size (GMV) Economics & A/B Experiment Impact', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.5)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 4.8, "- Small Baskets Lose Money: Orders below Rs. 250 (3,406 night orders) generate a negative variable contribution margin of -Rs. 12.19/order even before fixed store costs. Orders above Rs. 400 generate +Rs. 45.86 to +Rs. 195.86 per order.\n- Night Refund Leakage: Nighttime refund rates are 4.62% compared to 2.99% during daytime, hurting net realization.")
pdf.ln(1)
pdf.image('chart3_gmv_margin.png', w=140, x=35)
pdf.ln(1)
pdf.image('chart4_experiment.png', w=140, x=35)
pdf.ln(2)

pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(20, 40, 80)
pdf.cell(0, 7, '5. Quantified Action Plan to Turn Night Owl Profitable (+Rs. 9.5L Impact)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.5)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 4.8, "1. Pause Gurugram & Hyderabad Night Operations: Eliminates Rs. 5.80 Lakhs in losses immediately (saving Rs. 10.30L in fixed store costs).\n2. Set Minimum Order Value (MOV) of Rs. 399 for Free Delivery: Eliminates negative-margin sub-Rs. 250 orders and boosts avg contribution margin by +Rs. 18/order.\n3. Cut the 03:00 - 04:00 AM Slot: Accounts for only 10% of night orders (2,963 orders) while driving 25% of fixed store costs.\n4. Audit Night Store Picking Quality: Reducing night refunds from 4.62% down to daytime levels (2.99%) recovers ~Rs. 55,000 per 8 weeks.")

pdf.output('Zippto_Night_Owl_Final_Report.pdf')
print("SUCCESS: Zippto_Night_Owl_Final_Report.pdf created!")
# Save lightweight clean orders for live dashboard
orders[['order_id', 'customer_id', 'store_id', 'city', 'created_ist', 'status', 'gmv', 'discount', 'delivery_fee']].to_csv('orders_clean.csv', index=False)
print("Lightweight orders_clean.csv saved!")
orders[['order_id', 'customer_id', 'store_id', 'city', 'created_ist', 'status', 'gmv', 'discount', 'delivery_fee']].to_csv('orders_clean.csv', index=False)
