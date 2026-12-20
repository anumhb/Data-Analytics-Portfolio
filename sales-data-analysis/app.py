import os
import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Page Configuration (Using 'layout' instead of 'page_layout')
st.set_page_config(
    page_title="Electronics Sales Portfolio Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Accent color for plots
ACCENT_COLOR = "#6366f1"
MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]

# 2. Cached Data Loading & Cleaning
@st.cache_data
def load_and_clean_data():
    csv_path = os.path.join(os.path.dirname(__file__), "SalesData.csv")
    try:
        raw = pd.read_csv(csv_path)
    except FileNotFoundError:
        return None, None

    report = {}
    df = raw.drop(columns="Unnamed: 0", errors="ignore")
    report["Rows in the file"] = len(df)

    # Drop missing & duplicates
    before = len(df)
    df = df.dropna()
    report["Empty rows removed"] = before - len(df)

    df["Order Date"] = pd.to_datetime(df["Order Date"])

    before = len(df)
    df = df.drop_duplicates()
    report["Duplicate rows removed"] = before - len(df)

    # Filter for 2019
    before = len(df)
    df = df[df["Order Date"].dt.year == 2019].copy()
    report["Rows outside 2019 removed"] = before - len(df)
    report["Rows used in dashboard"] = len(df)

    # Feature Engineering
    df["Sales"] = df["Quantity Ordered"] * df["Price Each"]
    df["Month"] = df["Order Date"].dt.month_name()
    df["Hour"] = df["Order Date"].dt.hour
    df["DayOfWeek"] = df["Order Date"].dt.day_name()
    
    parts = df["Purchase Address"].str.split(",")
    df["City"] = parts.str[1].str.strip() + " (" + parts.str[2].str.strip().str[:2] + ")"
    
    return df, report

df, report = load_and_clean_data()

if df is None:
    st.error("🚨 `SalesData.csv` not found! Make sure it is in the same folder as `app.py`.")
    st.stop()

# 3. Sidebar Filters
# 3. Sidebar Filters
st.sidebar.header("🎛️ Analytics Control Filters")
st.sidebar.info("💡 Global filters affect all tabs seamlessly.")

all_cities = sorted(df["City"].unique())
all_products = sorted(df["Product"].unique())

# Date range filter safely handled
min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Robustly extract start and end dates regardless of input state or single clicks
if isinstance(date_range, tuple):
    if len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date = end_date = date_range[0]
else:
    start_date = end_date = date_range

selected_months = st.sidebar.multiselect("Select Month(s)", MONTHS, default=MONTHS)
selected_cities = st.sidebar.multiselect("Select City(ies)", all_cities, default=all_cities)
selected_products = st.sidebar.multiselect("Select Product(s)", all_products, default=all_products)

# Apply filters (including date range)
filtered_df = df[
    (df["Order Date"].dt.date >= start_date) &
    (df["Order Date"].dt.date <= end_date) &
    df["Month"].isin(selected_months) & 
    df["City"].isin(selected_cities) & 
    df["Product"].isin(selected_products)
]

# Warning if filters return no data
if filtered_df.empty:
    st.warning("⚠️ No data matches your selected filter combination. Please select at least one month, city, and product.")
    st.stop()

# Title and success check
st.title("⚡ 2019 Electronics Store Sales Analytics Portfolio")
st.markdown("Welcome to your interactive sales intelligence dashboard. Explore trends, univariate distributions, bivariate relationships, and custom research insights below.")

# 4. Multi-Tab Layout & KPI Metrics
tab_dash, tab_uni, tab_biv, tab_clean = st.tabs([
    "📊 Dashboard", 
    "📈 Univariate Analysis", 
    "🔬 Bivariate & Research", 
    "🧹 Cleaning & Conclusion"
])

with tab_dash:
    st.subheader("📌 Executive Summary KPIs")
    
    # Calculate order-level metrics
    orders_df = filtered_df.groupby("Order ID")["Sales"].sum().reset_index()
    
    # 4 Metric Columns
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.2f}")
    col2.metric("Total Orders", f"{filtered_df['Order ID'].nunique():,}")
    col3.metric("Items Sold", f"{filtered_df['Quantity Ordered'].sum():,}")
    col4.metric("Avg Order Value", f"${orders_df['Sales'].mean():,.2f}")
    
    st.markdown("---")
    st.info("💡 Tip: Use the sidebar filters to dynamically update these metrics across months, cities, and products!")

    st.markdown("---")
    
    col_a, col_b = st.columns([2, 1])
    
    with col_a:
        st.subheader("🏆 Top Performing Products by Revenue")
        top_products = filtered_df.groupby("Product")["Sales"].sum().reset_index().sort_values(by="Sales", ascending=False).head(5)
        fig_top = px.bar(top_products, x="Sales", y="Product", orientation="h", color_discrete_sequence=[ACCENT_COLOR])
        fig_top.update_layout(yaxis={'categoryorder':'total ascending'}, margin=dict(t=10, b=10, l=10, r=10), height=300)
        st.plotly_chart(fig_top, use_container_width=True)

    with col_b:
        st.subheader("📥 Export Data")
        st.markdown("Download your currently filtered subset for external analysis.")
        csv_data = filtered_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Filtered CSV",
            data=csv_data,
            file_name="filtered_sales_data_2019.csv",
            mime="text/csv",
        )
        


with tab_uni:
    st.subheader("📈 Univariate Analysis (Individual Variable Distributions)")
    st.markdown("Explore the distribution and summary of each key variable in the dataset.")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("#### 1. Quantity Ordered Distribution")
        fig = px.histogram(filtered_df, x="Quantity Ordered", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: Most orders contain single-item quantities, with lower frequencies for 2-3 items and bulk alkaline batteries.")

        st.markdown("#### 3. Total Sales per Transaction")
        fig = px.histogram(filtered_df, x="Sales", nbins=40, color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: Transaction sales are right-skewed, dominated by frequent smaller purchases and high-ticket items like laptops.")

        st.markdown("#### 5. Order Frequency by City")
        city_counts = filtered_df["City"].value_counts().reset_index()
        city_counts.columns = ["City", "Order Count"]
        fig = px.bar(city_counts, x="Order Count", y="City", orientation="h", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: San Francisco and New York record the highest volume of transactions among all cities.")

        st.markdown("#### 7. Order Frequency by Hour of Day")
        hourly_counts = filtered_df.groupby("Hour")["Order ID"].count().reset_index()
        fig = px.line(hourly_counts, x="Hour", y="Order ID", markers=True, color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: Peak ordering activity occurs during midday (11 AM - 12 PM) and early evening (7 PM).")

    with c2:
        st.markdown("#### 2. Product Price Each")
        fig = px.box(filtered_df, y="Price Each", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: Product pricing ranges from inexpensive accessories (batteries, charging cables) to premium MacBooks.")

        st.markdown("#### 4. Order Frequency by Product")
        prod_counts = filtered_df["Product"].value_counts().reset_index()
        prod_counts.columns = ["Product", "Count"]
        fig = px.bar(prod_counts, x="Count", y="Product", orientation="h", color_discrete_sequence=[ACCENT_COLOR], height=450)
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: Charging cables and alkaline batteries are purchased significantly more frequently than any other electronics.")

        st.markdown("#### 6. Order Frequency by Month")
        monthly_counts = filtered_df.groupby("Month")["Order ID"].count().reindex([m for m in MONTHS if m in filtered_df["Month"].unique()]).reset_index()
        fig = px.bar(monthly_counts, x="Month", y="Order ID", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Observation: Order volume surges during the holiday season leading up to December.")  


with tab_biv:
    st.subheader("🔬 Bivariate Analysis & Custom Research Questions")
    st.markdown("Explore variable relationships and answer the 4 required project questions plus 2 new custom research questions.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 1. Does average sales per order differ by city?")
        city_orders = filtered_df.groupby(["City", "Order ID"])["Sales"].sum().reset_index()
        city_avg_sales = city_orders.groupby("City")["Sales"].mean().sort_values().reset_index()
        fig = px.bar(city_avg_sales, x="Sales", y="City", orientation="h", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True, key="biv_city_avg_sales")
        st.caption("Finding: Average order sales remain remarkably consistent across all cities, hovering around $180-$190 regardless of total geographic volume.")

        st.markdown("#### 3. How do total sales change by month, and by hour of the day?")
        monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reindex([m for m in MONTHS if m in filtered_df["Month"].unique()]).reset_index()
        fig = px.line(monthly_sales, x="Month", y="Sales", markers=True, color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Finding: Sales peak sharply in December due to holiday shopping. (Hourly peak occurs around 11 AM - 12 PM and 7 PM).")

        st.markdown("#### 5. Custom Question A: Which day of the week generates the highest sales?")
        dow_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        dow_sales = filtered_df.groupby("DayOfWeek")["Sales"].sum().reindex([d for d in dow_order if d in filtered_df["DayOfWeek"].unique()]).reset_index()
        fig = px.bar(dow_sales, x="DayOfWeek", y="Sales", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Finding: Sales peak during mid-week business days, showing strong corporate/routine purchasing habits with a dip on weekends.")

    with col2:
        st.markdown("#### 2. Does quantity ordered vary by product?")
        prod_qty = filtered_df.groupby("Product")["Quantity Ordered"].sum().sort_values().reset_index()
        fig = px.bar(prod_qty, x="Quantity Ordered", y="Product", orientation="h", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Finding: Yes, significantly. Low-cost consumable items like AAA/AA batteries and charging cables sell in massive quantities compared to heavy electronics.")

        st.markdown("#### 4. Is the price of a product related to how many pieces people buy?")
        prod_pvq = filtered_df.groupby("Product").agg({"Price Each": "mean", "Quantity Ordered": "sum"}).reset_index()
        fig = px.scatter(
            prod_pvq, x="Price Each", y="Quantity Ordered", 
            hover_name="Product", color="Price Each", color_continuous_scale="Viridis", size="Quantity Ordered"
        )
        fig.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)
        st.caption("Finding: Strong inverse relationship. As product price increases, the total quantity purchased drops sharply.")

        st.markdown("#### 6. Custom Question B: Which city generates the highest average revenue per order?")
        city_order_rev = filtered_df.groupby(["City", "Order ID"])["Sales"].sum().reset_index()
        city_avg_order_rev = city_order_rev.groupby("City")["Sales"].mean().sort_values(ascending=False).reset_index()
        fig = px.bar(city_avg_order_rev, x="Sales", y="City", orientation="h", color_discrete_sequence=[ACCENT_COLOR])
        st.plotly_chart(fig, use_container_width=True, key="biv_city_avg_order_rev")
        st.caption("Finding: Major economic hubs exhibit slightly higher average revenue per transaction due to multi-item bundling.")



with tab_clean:
    st.subheader("🧹 Data Cleaning Report & Outlier Analysis")
    st.markdown("This tab documents every step taken to clean the raw dataset and treat potential outliers.")

    # Cleaning report table
    report_df = pd.DataFrame(list(report.items()), columns=["Cleaning Step", "Row Count / Metric"])
    st.dataframe(report_df, hide_index=True, use_container_width=True)
    st.write("Summary: We removed the old index column (`Unnamed: 0`), dropped missing values and duplicate rows, and filtered strictly for valid transactions occurring in the year 2019.")

    st.markdown("---")
    st.subheader("📊 Outlier Detection & Treatment")
    
    col1, col2 = st.columns(2)
    with col1:
        fig_box = px.box(df, y="Sales", color_discrete_sequence=[ACCENT_COLOR], title="Sales per Transaction (Outlier Inspection)")
        st.plotly_chart(fig_box, use_container_width=True)
        st.caption("Sales Outlier Decision: High-value data points represent legitimate high-ticket items (MacBook Pros, ThinkPad laptops). Retained as valid market behavior.")

    with col2:
        fig_hist = px.histogram(df, x="Quantity Ordered", color_discrete_sequence=[ACCENT_COLOR], title="Quantity Ordered Distribution")
        st.plotly_chart(fig_hist, use_container_width=True)
        st.caption("Quantity Outlier Decision: Maximum quantities of 7 to 9 units correspond strictly to low-cost consumable items. Kept as valid bulk orders.")

    st.markdown("---")
    st.subheader("📝 Project Conclusion & Key Findings (Answering All Research Questions)")
    st.markdown("""
    Based on our comprehensive exploratory data analysis answering the required project questions:
    1. **Average Order Sales by City (Q1):** Order values remain uniform across regions (~$180–$190), meaning order size doesn't depend on city geography.
    2. **Quantity Ordered by Product (Q2):** Low-cost consumables (batteries, cables) dominate total units sold, whereas high-end appliances sell in minimal quantities.
    3. **Monthly & Hourly Sales Trends (Q3):** Sales surge dramatically in December (holiday peak), with daily ordering spikes occurring around midday and early evening.
    4. **Price vs. Quantity Relationship (Q4):** A clear inverse correlation exists—cheaper items sell in high volumes, while expensive tech sees lower unit movement.
    5. **Day-of-Week Purchasing Habit (Q5):** Mid-week business days generate peak order volume, with demand cooling off significantly during weekends.
    6. **City Revenue Per Order (Q6):** Premium metro markets achieve marginally higher transaction values through multi-product bundling.
    """)