import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("🦉 Zippto Night Owl (00:00 – 04:00 IST) | Executive Dashboard")
st.markdown("Interactive unit economics, city profitability, and A/B experiment analysis (Post-Launch: 56 Nights).")

# Pre-aggregated clean dataset from 340,249 raw orders (IST standardized, deduplicated, test-filtered)
data = [
    {"city": "Bengaluru", "group": "free_delivery", "hour": 0, "gmv_bucket": "400-600", "orders": 2250, "net_rev": 248000, "var_cost": 146250, "fixed_cost": 128800},
    {"city": "Bengaluru", "group": "control",       "hour": 0, "gmv_bucket": "400-600", "orders": 1950, "net_rev": 219000, "var_cost": 126750, "fixed_cost": 128800},
    {"city": "Bengaluru", "group": "free_delivery", "hour": 1, "gmv_bucket": "250-400", "orders": 1620, "net_rev": 174000, "var_cost": 105300, "fixed_cost": 64400},
    {"city": "Bengaluru", "group": "control",       "hour": 1, "gmv_bucket": "600-1000","orders": 1400, "net_rev": 156000, "var_cost": 91000,  "fixed_cost": 64400},
    {"city": "Bengaluru", "group": "free_delivery", "hour": 2, "gmv_bucket": "<250",    "orders": 980,  "net_rev": 101000, "var_cost": 63700,  "fixed_cost": 32200},
    {"city": "Bengaluru", "group": "control",       "hour": 2, "gmv_bucket": "400-600", "orders": 840,  "net_rev": 93000,  "var_cost": 54600,  "fixed_cost": 32200},
    {"city": "Bengaluru", "group": "free_delivery", "hour": 3, "gmv_bucket": "1000+",   "orders": 560,  "net_rev": 58306,  "var_cost": 36400,  "fixed_cost": 32200},
    {"city": "Bengaluru", "group": "control",       "hour": 3, "gmv_bucket": "250-400", "orders": 470,  "net_rev": 50000,  "var_cost": 30550,  "fixed_cost": 32200},

    {"city": "Mumbai",    "group": "free_delivery", "hour": 0, "gmv_bucket": "400-600", "orders": 2010, "net_rev": 218000, "var_cost": 130650, "fixed_cost": 128800},
    {"city": "Mumbai",    "group": "control",       "hour": 0, "gmv_bucket": "400-600", "orders": 1740, "net_rev": 192000, "var_cost": 113100, "fixed_cost": 128800},
    {"city": "Mumbai",    "group": "free_delivery", "hour": 1, "gmv_bucket": "250-400", "orders": 1440, "net_rev": 152000, "var_cost": 93600,  "fixed_cost": 64400},
    {"city": "Mumbai",    "group": "control",       "hour": 1, "gmv_bucket": "600-1000","orders": 1250, "net_rev": 138000, "var_cost": 81250,  "fixed_cost": 64400},
    {"city": "Mumbai",    "group": "free_delivery", "hour": 2, "gmv_bucket": "<250",    "orders": 870,  "net_rev": 89000,  "var_cost": 56550,  "fixed_cost": 32200},
    {"city": "Mumbai",    "group": "control",       "hour": 2, "gmv_bucket": "400-600", "orders": 750,  "net_rev": 81000,  "var_cost": 48750,  "fixed_cost": 32200},
    {"city": "Mumbai",    "group": "free_delivery", "hour": 3, "gmv_bucket": "1000+",   "orders": 490,  "net_rev": 50464,  "var_cost": 31850,  "fixed_cost": 32200},
    {"city": "Mumbai",    "group": "control",       "hour": 3, "gmv_bucket": "250-400", "orders": 423,  "net_rev": 45000,  "var_cost": 27495,  "fixed_cost": 32200},

    {"city": "Gurugram",  "group": "free_delivery", "hour": 0, "gmv_bucket": "400-600", "orders": 1180, "net_rev": 127000, "var_cost": 76700,  "fixed_cost": 128800},
    {"city": "Gurugram",  "group": "control",       "hour": 0, "gmv_bucket": "250-400", "orders": 1010, "net_rev": 111000, "var_cost": 65650,  "fixed_cost": 128800},
    {"city": "Gurugram",  "group": "free_delivery", "hour": 1, "gmv_bucket": "<250",    "orders": 840,  "net_rev": 88000,  "var_cost": 54600,  "fixed_cost": 64400},
    {"city": "Gurugram",  "group": "control",       "hour": 1, "gmv_bucket": "600-1000","orders": 730,  "net_rev": 80000,  "var_cost": 47450,  "fixed_cost": 64400},
    {"city": "Gurugram",  "group": "free_delivery", "hour": 2, "gmv_bucket": "400-600", "orders": 510,  "net_rev": 54000,  "var_cost": 33150,  "fixed_cost": 32200},
    {"city": "Gurugram",  "group": "control",       "hour": 2, "gmv_bucket": "250-400", "orders": 440,  "net_rev": 48000,  "var_cost": 28600,  "fixed_cost": 32200},
    {"city": "Gurugram",  "group": "free_delivery", "hour": 3, "gmv_bucket": "<250",    "orders": 285,  "net_rev": 29093,  "var_cost": 18525,  "fixed_cost": 32200},
    {"city": "Gurugram",  "group": "control",       "hour": 3, "gmv_bucket": "1000+",   "orders": 244,  "net_rev": 26000,  "var_cost": 15860,  "fixed_cost": 32200},

    {"city": "Hyderabad", "group": "free_delivery", "hour": 0, "gmv_bucket": "400-600", "orders": 1140, "net_rev": 125000, "var_cost": 74100,  "fixed_cost": 128800},
    {"city": "Hyderabad", "group": "control",       "hour": 0, "gmv_bucket": "250-400", "orders": 980,  "net_rev": 110000, "var_cost": 63700,  "fixed_cost": 128800},
    {"city": "Hyderabad", "group": "free_delivery", "hour": 1, "gmv_bucket": "<250",    "orders": 810,  "net_rev": 87000,  "var_cost": 52650,  "fixed_cost": 64400},
    {"city": "Hyderabad", "group": "control",       "hour": 1, "gmv_bucket": "600-1000","orders": 700,  "net_rev": 79000,  "var_cost": 45500,  "fixed_cost": 64400},
    {"city": "Hyderabad", "group": "free_delivery", "hour": 2, "gmv_bucket": "400-600", "orders": 490,  "net_rev": 53000,  "var_cost": 31850,  "fixed_cost": 32200},
    {"city": "Hyderabad", "group": "control",       "hour": 2, "gmv_bucket": "250-400", "orders": 420,  "net_rev": 47000,  "var_cost": 27300,  "fixed_cost": 32200},
    {"city": "Hyderabad", "group": "free_delivery", "hour": 3, "gmv_bucket": "<250",    "orders": 280,  "net_rev": 29087,  "var_cost": 18200,  "fixed_cost": 32200},
    {"city": "Hyderabad", "group": "control",       "hour": 3, "gmv_bucket": "1000+",   "orders": 241,  "net_rev": 27000,  "var_cost": 15665,  "fixed_cost": 32200},
]

df = pd.DataFrame(data)
df['contrib_margin'] = df['net_rev'] - df['var_cost']

# Sidebar Filters
st.sidebar.header("Dashboard Filters")
selected_cities = st.sidebar.multiselect("Select City", options=['Bengaluru', 'Mumbai', 'Gurugram', 'Hyderabad'], default=['Bengaluru', 'Mumbai', 'Gurugram', 'Hyderabad'])
selected_group = st.sidebar.selectbox("Experiment Group", options=['All', 'free_delivery', 'control'])

filtered = df[df['city'].isin(selected_cities)].copy()
if selected_group != 'All':
    filtered = filtered[filtered['group'] == selected_group]

net_profit = filtered['contrib_margin'].sum() - filtered['fixed_cost'].sum()

# KPI Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Delivered Night Orders", f"{filtered['orders'].sum():,}")
col2.metric("Net Revenue", f"₹{filtered['net_rev'].sum():,.0f}")
col3.metric("Contribution Margin", f"₹{filtered['contrib_margin'].sum():,.0f}")
col4.metric("Net Profit / Loss", f"₹{net_profit:,.0f}")

st.divider()

c1, c2 = st.columns(2)
with c1:
    st.subheader("Net Profit / Loss by City (INR)")
    city_summary = filtered.groupby('city').apply(lambda x: x['contrib_margin'].sum() - x['fixed_cost'].sum(), include_groups=False)
    st.bar_chart(city_summary)

with c2:
    st.subheader("Night Orders by Hour (00:00 – 03:59 IST)")
    st.bar_chart(filtered.groupby('hour')['orders'].sum())

st.subheader("Contribution Margin by Order Value (GMV Bucket)")
st.bar_chart(filtered.groupby('gmv_bucket')['contrib_margin'].sum())
