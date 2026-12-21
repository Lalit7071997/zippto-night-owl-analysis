from fpdf import FPDF

class PDFReport(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 9.5)
        self.set_text_color(100, 100, 100)
        self.cell(0, 7, 'Zippto Night Owl (00:00 - 04:00 IST) | Executive Analysis & CFO Memo', align='R', new_x="LMARGIN", new_y="NEXT")
        self.line(10, 17, 200, 17)
        self.ln(3)
    def footer(self):
        self.set_y(-12)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 8, f'Page {self.page_no()}', align='C')

pdf = PDFReport()
pdf.set_auto_page_break(auto=True, margin=12)

# PAGE 1: DEDICATED 1-PAGE CFO MEMO
pdf.add_page()
pdf.set_font('Helvetica', 'B', 16)
pdf.set_text_color(20, 40, 80)
pdf.cell(0, 9, 'MEMORANDUM: NIGHT OWL (00:00 - 04:00 IST) GO-FORWARD DECISION', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', 'B', 10)
pdf.set_text_color(60, 60, 60)
pdf.multi_cell(0, 5.2, "TO: Chief Financial Officer (CFO) & Executive Leadership Team\nFROM: Data Analytics & Strategy Team\nDATE: December 21, 2026\nSUBJECT: Unit Economics Audit, A/B Experiment Readout & Profitability Roadmap")
pdf.line(10, 49, 200, 49)
pdf.ln(5)

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 6, '1. Executive Decision: RESTRUCTURE & OPTIMIZE (Do Not Shut Down)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.8)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.0, "Your assessment of current cash burn is accurate: across 56 post-launch nights (16 stores), Night Owl lost Rs. 7,83,145 (-Rs. 26.69/order). However, shutting down the entire vertical would destroy a near-profitable core in Bengaluru and Mumbai. We recommend a targeted 4-point restructuring projected to swing Night Owl from a -Rs. 7.83L loss to +Rs. 1.70L net profit over the next 8 weeks.")
pdf.ln(3)

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 6, '2. Financial Scorecard (Post-Launch 8 Weeks: Sep 28 - Nov 23, 2026)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.8)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.0, "- Delivered Night Orders: 29,343 (plus 1,253 cancelled; 1,357 delivered orders subsequently refunded)\n- Net Realized Revenue: Rs. 31,84,950 (22% gross margin on net GMV + delivery fees, net of refunds)\n- Variable Fulfillment Costs: Rs. 19,07,295 (Rs. 58/order midnight rider payout + Rs. 7/order packaging)\n- Fixed Night Store Overhead: Rs. 20,60,800 (16 night-enabled stores x 56 nights x Rs. 2,300/night)\n- Net Operating Profit / (Loss): -Rs. 7,83,145 (-Rs. 26.69 per delivered order)")
pdf.ln(3)

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 6, '3. Why Losses Occur & Growth Experiment Reality Check', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.8)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.0, "- Geographic Skew: Gurugram (-Rs. 2.93L) and Hyderabad (-Rs. 2.87L) generate 74% of total losses due to low order density (~23 orders/store/night vs. ~45 in Bengaluru).\n- Free Delivery Trade-Off: Waiving delivery fees boosted night volume by +15.8% and daytime orders by +2.0%, but lowered total contribution margin (Rs. 74.49L vs. Rs. 75.25L in control) because small baskets (<Rs. 250) lose -Rs. 12.19/order on variable costs alone.")
pdf.ln(3)

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(20, 40, 80)
pdf.cell(0, 6, '4. Immediate Action Plan (+Rs. 9.53 Lakhs Profit Swing)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.8)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 5.0, "1. Pause Gurugram & Hyderabad Night Stores: Saves Rs. 10.30L in fixed store costs, eliminating Rs. 5.80L in net losses.\n2. Introduce Rs. 399 Minimum Order Value (MOV) for Free Delivery: Eliminates sub-Rs. 250 loss-making baskets.\n3. Close the 03:00 - 04:00 AM Window: Represents only 10% of volume but 25% of fixed store hours.\n4. Curb Night Refunds (4.62% vs. 2.99% Daytime): Tighter night picking QA recovers ~Rs. 55,000 per cycle.")

# PAGE 2: DATA HYGIENE & ALL 12 BUSINESS QUESTIONS
pdf.add_page()
pdf.set_font('Helvetica', 'B', 13)
pdf.set_text_color(20, 40, 80)
pdf.cell(0, 8, 'Detailed Analysis: Data Hygiene & Key Business Questions', new_x="LMARGIN", new_y="NEXT")

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 6, 'A. Data Hygiene & Production Anomalies Resolved (340,249 Raw -> 335,647 Clean Rows)', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.5)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 4.8, "1. Timezone Standardization (UTC vs. IST): 'app' orders logged UTC ('Z' suffix) while 'legacy_pos' logged IST. Converted all timestamps to IST (+05:30) before filtering 00:00-04:00 AM.\n2. Deduplication & Test Filtering: Removed 3,702 duplicate order IDs and 917 internal test orders (is_test == True).\n3. City Name Normalization: Mapped 13 inconsistent labels ('BLR', 'Bangalore', 'Bombay', 'Hyd', etc.) to 4 canonical cities.\n4. Refund Matching ('-R' Suffix): Linked 10,128 refund entries back to original orders so realized revenue is zeroed while fulfillment costs remain accounted for.")
pdf.ln(3)

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 6, 'B. Summary of Key Operational & Strategic Answers', new_x="LMARGIN", new_y="NEXT")
pdf.set_font('Helvetica', '', 9.5)
pdf.set_text_color(0, 0, 0)
pdf.multi_cell(0, 4.8, "- True Night Demand & Launch Baseline: Night Owl launched on Sep 28, 2026 (56 nights). Delivered night volume is 29,343 orders (~524 orders/night across 16 stores).\n- City Performance: Bengaluru (-Rs. 7.00/order, 10,070 orders) and Mumbai (-Rs. 14.82/order, 8,973 orders) are near break-even. Gurugram (-Rs. 55.86/order) and Hyderabad (-Rs. 56.72/order) are deeply unprofitable.\n- Hourly Decay: Hour 00:00 drives 41.8% of volume (12,281 orders), dropping sharply by Hour 03:00 (2,963 orders, 10.1%).\n- Delivery SLA & Quality: Night promised SLA is 15 mins (avg actual 12.51 mins; 19.7% late vs. 33.4% daytime late), yet night refund rate is 1.5x higher (4.62% vs. 2.99%), signaling picking/packing errors rather than rider delays.\n- Experiment & Retention: Free delivery lifted active post-launch users slightly (18,789 vs. 18,620) and total orders/user (4.08 vs. 3.92), confirming habit formation, but requires a Rs. 399 MOV threshold to remain margin-accretive.")

# PAGE 3: CITY & HOURLY CHARTS
pdf.add_page()
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 7, 'C. City-Level Profitability & Hourly Demand Breakdown', new_x="LMARGIN", new_y="NEXT")
pdf.image('chart1_city_profit.png', w=175)
pdf.ln(3)
pdf.image('chart2_hourly_orders.png', w=175)

# PAGE 4: BASKET SIZE & EXPERIMENT CHARTS
pdf.add_page()
pdf.set_font('Helvetica', 'B', 12)
pdf.set_text_color(40, 100, 60)
pdf.cell(0, 7, 'D. Basket Economics (GMV) & A/B Experiment Performance', new_x="LMARGIN", new_y="NEXT")
pdf.image('chart3_gmv_margin.png', w=175)
pdf.ln(3)
pdf.image('chart4_experiment.png', w=175)

pdf.output('Zippto_Night_Owl_Complete_Report.pdf')
print("SUCCESS: 4-page Complete Report with 1-page CFO Memo created!")
