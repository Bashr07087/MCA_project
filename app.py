# =========================================================
# DataVista Dashboard
# Covers:
# 1. Sales & Profit Analysis
# 2. Inventory Management & Analysis
# 3. Customer Segmentation
# =========================================================

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Business Analytics Dashboard",
    layout="wide"
)

st.title("📊 Business Analytics Dashboard")

# =========================================================
# LOAD DATA
# =========================================================

df = pd.read_csv("DataVista2026_dashboard_dataset.csv")

# Clean column names
df.columns = df.columns.str.strip()

# =========================================================
# AUTO DETECT DATE COLUMN
# =========================================================

date_col = None

for col in df.columns:
    if 'date' in col.lower():
        date_col = col
        break

if date_col:
    df[date_col] = pd.to_datetime(df[date_col])

# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.header("Filters")

# Region Filter
if 'Region' in df.columns:

    selected_regions = st.sidebar.multiselect(
        "Select Region",
        df['Region'].unique(),
        default=df['Region'].unique()
    )

    df = df[df['Region'].isin(selected_regions)]

# Segment Filter
if 'Segment' in df.columns:

    selected_segments = st.sidebar.multiselect(
        "Select Segment",
        df['Segment'].unique(),
        default=df['Segment'].unique()
    )

    df = df[df['Segment'].isin(selected_segments)]

# =========================================================
# KPI SECTION
# =========================================================

st.header("📌 KPI Overview")

col1, col2, col3, col4 = st.columns(4)

total_sales = df['Sales_Amount'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order_ID'].nunique()
total_customers = df['Customer_ID'].nunique()

col1.metric("Total Sales_Amount", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Orders", total_orders)
col4.metric("Customers", total_customers)

# =========================================================
# 1. SALES & PROFIT ANALYSIS
# =========================================================

st.header("1️⃣ Sales & Profit Analysis")

# ---------------------------------------------------------
# A. Trends Over Time
# ---------------------------------------------------------

st.subheader("📈 Sales & Profit Trends Over Time")

monthly = df.groupby(
    df[date_col].dt.to_period('M')
).agg({
    'Sales_Amount': 'sum',
    'Profit': 'sum'
}).reset_index()

monthly[date_col] = monthly[date_col].astype(str)

fig1, ax1 = plt.subplots(figsize=(12,5))

ax1.plot(
    monthly[date_col],
    monthly['Sales_Amount'],
    marker='o',
    label='Sales_Amount'
)

ax1.plot(
    monthly[date_col],
    monthly['Profit'],
    marker='o',
    label='Profit'
)

ax1.set_title("Monthly Sales & Profit Trend")
ax1.set_xlabel("Month")
ax1.set_ylabel("Amount")

ax1.legend()

plt.xticks(rotation=90)

st.pyplot(fig1)

# ---------------------------------------------------------
# B. Seasonal Patterns
# ---------------------------------------------------------

st.subheader("🌤 Seasonal Sales Pattern")

seasonal = df.groupby(
    df[date_col].dt.month
)['Sales_Amount'].sum()

fig2, ax2 = plt.subplots(figsize=(10,5))

seasonal.plot(
    kind='bar',
    ax=ax2
)

ax2.set_title("Seasonal Sales Pattern")
ax2.set_xlabel("Month")
ax2.set_ylabel("Sales")

st.pyplot(fig2)

# ---------------------------------------------------------
# C. Top Performing Products & Regions
# ---------------------------------------------------------

st.subheader("🏆 Top Performing Products")

subcategory_col = None

for col in ['Sub Category', 'Sub_Category', 'Category']:
    if col in df.columns:
        subcategory_col = col
        break

top_products = df.groupby(
    subcategory_col
)['Sales_Amount'].sum().sort_values(
    ascending=False
).head(10)

fig3, ax3 = plt.subplots(figsize=(10,5))

top_products.plot(
    kind='bar',
    ax=ax3
)

ax3.set_title("Top Products by Sales")
ax3.set_xlabel("Product")
ax3.set_ylabel("Sales")

st.pyplot(fig3)

# Region Chart

st.subheader("🌍 Regional Profit Analysis")

region_profit = df.groupby(
    'Region'
)['Profit'].sum()

fig4, ax4 = plt.subplots(figsize=(8,5))

region_profit.plot(
    kind='bar',
    ax=ax4
)

ax4.set_title("Profit by Region")
ax4.set_xlabel("Region")
ax4.set_ylabel("Profit")

st.pyplot(fig4)

# =========================================================
# 2. INVENTORY MANAGEMENT & ANALYSIS
# =========================================================

st.header("2️⃣ Inventory Management & Analysis")

# ---------------------------------------------------------
# A. Fast & Slow Moving Products
# ---------------------------------------------------------

st.subheader("📦 Fast & Slow Moving Products")

quantity_analysis = df.groupby(
    subcategory_col
)['Quantity'].sum().sort_values(
    ascending=False
)

col5, col6 = st.columns(2)

with col5:
    st.write("### Fast Moving Products")
    st.write(quantity_analysis.head(10))

with col6:
    st.write("### Slow Moving Products")
    st.write(quantity_analysis.tail(10))

# Chart

fig5, ax5 = plt.subplots(figsize=(10,5))

quantity_analysis.head(10).plot(
    kind='bar',
    ax=ax5
)

ax5.set_title("Top Fast Moving Products")
ax5.set_xlabel("Products")
ax5.set_ylabel("Quantity Sold")

st.pyplot(fig5)

# ---------------------------------------------------------
# B. Impact of Discount on Profit
# ---------------------------------------------------------

st.subheader("💸 Discount Impact on Profit")

correlation = df['Discount'].corr(df['Profit'])

st.metric(
    "Discount vs Profit Correlation",
    round(correlation, 4)
)

fig6, ax6 = plt.subplots(figsize=(8,5))

ax6.scatter(
    df['Discount'],
    df['Profit']
)

ax6.set_title("Discount vs Profit")
ax6.set_xlabel("Discount")
ax6.set_ylabel("Profit")

st.pyplot(fig6)

# =========================================================
# 3. CUSTOMER SEGMENTATION
# =========================================================

st.header("3️⃣ Customer Segmentation")

# ---------------------------------------------------------
# A. High Value Customers
# ---------------------------------------------------------

st.subheader("👑 High Value Customers")

high_value_customers = df.groupby(
    'Customer_ID'
)['Sales_Amount'].sum().sort_values(
    ascending=False
).head(10)

st.write(high_value_customers)

fig7, ax7 = plt.subplots(figsize=(10,5))

high_value_customers.plot(
    kind='bar',
    ax=ax7
)

ax7.set_title("Top High Value Customers")
ax7.set_xlabel("Customer_ID")
ax7.set_ylabel("Sales")

st.pyplot(fig7)

# ---------------------------------------------------------
# B. Segment Customers Based on Buying Behavior
# ---------------------------------------------------------

st.subheader("🧩 Customer Segments")

segment_sales = df.groupby(
    'Segment'
)['Sales_Amount'].sum()

fig8, ax8 = plt.subplots(figsize=(8,5))

segment_sales.plot(
    kind='pie',
    autopct='%1.1f%%',
    ax=ax8
)

ax8.set_ylabel("")

ax8.set_title("Sales Distribution by Segment")

st.pyplot(fig8)

# ---------------------------------------------------------
# C. Repeat Customers
# ---------------------------------------------------------

st.subheader("🔁 Repeat Customers")

repeat_customers = df.groupby(
    'Customer_ID'
)['Order_ID'].count()

repeat_customers = repeat_customers[
    repeat_customers > 1
]

st.metric(
    "Total Repeat Customers",
    len(repeat_customers)
)

# =========================================================
# FULL DATASET
# =========================================================

st.header("🗂 Dataset Preview")

st.dataframe(df)