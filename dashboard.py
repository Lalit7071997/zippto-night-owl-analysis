import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Zippto Night Owl Dashboard", layout="wide")
st.title("🦉 Zippto Night Owl (00:00 – 04:00 IST) | Executive Dashboard")
st.markdown("Interactive unit economics, city profitability, and A/B experiment analysis.")

@st.cache_data
def load_data():
    orders = pd.read_csv('orders_clean.csv')
    stores = pd.read_csv('stores.csv')
    rider_cost = pd.read_csv('cost_rider_by_hour.csv')
    exp = pd.read_csv('experiment_assignment.csv')

    orders['created_ist'] = pd.to_datetime(orders['created_ist'])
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
    return actual

df = load_data()

st.sidebar.header("Filters")
selected_cities = st.sidebar.multiselect("Select City", options=['Bengaluru', 'Mumbai', 'Gurugram', 'Hyderabad'], default=['Bengaluru', 'Mumbai', 'Gurugram', 'Hyderabad'])
selected_group = st.sidebar.selectbox("Experiment Group", options=['All', 'free_delivery', 'control'])

night_df = df[(df['period'] == 'Post-Launch') & (df['is_night']) & (df['status'] == 'DELIVERED') & (df['city'].isin(selected_cities))].copy()
if selected_group != 'All':
    night_df = night_df[night_df['experiment_group'] == selected_group]

night_df['net_rev'] = np.where(night_df['is_refunded_orig'], 0.0, 0.22 * (night_df['gmv'] - night_df['discount']) + night_df['delivery_fee'])
night_df['var_cost'] = night_df['rider_cost_per_order'] + 7.0
night_df['contrib_margin'] = night_df['net_rev'] - night_df['var_cost']

fixed_cost = len(selected_cities) * 4 * 56 * 2300.0 if selected_group == 'All' else (len(selected_cities) * 4 * 56 * 2300.0) / 2
net_profit = night_df['contrib_margin'].sum() - fixed_cost

col1, col2, col3, col4 = st.columns(4)
col1.metric("Delivered Night Orders", f"{len(night_df):,}")
col2.metric("Net Revenue", f"₹{night_df['net_rev'].sum():,.0f}")
col3.metric("Contribution Margin", f"₹{night_df['contrib_margin'].sum():,.0f}")
col4.metric("Net Profit / Loss (After Store Cost)", f"₹{net_profit:,.0f}")

st.divider()

c1, c2 = st.columns(2)
with c1:
    st.subheader("Night Orders by City")
    st.bar_chart(night_df.groupby('city')['order_id'].count())
with c2:
    st.subheader("Contribution Margin by Hour (00:00 - 03:59)")
    st.bar_chart(night_df.groupby('hour')['contrib_margin'].sum())

st.subheader("Average Contribution Margin by Order Value (GMV Bucket)")
night_df['gmv_bucket'] = pd.cut(night_df['gmv'], bins=[0, 250, 400, 600, 1000, 10000], labels=['<250', '250-400', '400-600', '600-1000', '1000+'])
st.bar_chart(night_df.groupby('gmv_bucket', observed=False)['contrib_margin'].mean())
