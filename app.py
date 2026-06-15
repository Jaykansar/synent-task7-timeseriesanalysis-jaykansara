import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="Time Series Analysis Dashboard",
    page_icon="📈",
    layout="wide"
)

# ---------------------------------
# LOAD DATA
# ---------------------------------

df = pd.read_csv(
    "Sample - Superstore.csv",
    encoding="latin1"
)

df["Order Date"] = pd.to_datetime(
    df["Order Date"]
)

# ---------------------------------
# TITLE
# ---------------------------------

st.title("📈 Superstore Time Series Analysis Dashboard")

st.markdown(
    "Analyze sales trends, seasonality and business performance over time."
)

# ---------------------------------
# MONTHLY SALES
# ---------------------------------

monthly_sales = (
    df.groupby(
        pd.Grouper(
            key="Order Date",
            freq="ME"
        )
    )["Sales"]
    .sum()
    .reset_index()
)

# ---------------------------------
# KPI CARDS
# ---------------------------------

total_sales = monthly_sales["Sales"].sum()

best_month = monthly_sales.loc[
    monthly_sales["Sales"].idxmax()
]

avg_monthly_sales = monthly_sales["Sales"].mean()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "💰 Total Sales",
        f"${total_sales:,.0f}"
    )

with col2:
    st.metric(
        "📅 Months Analyzed",
        len(monthly_sales)
    )

with col3:
    st.metric(
        "📊 Avg Monthly Sales",
        f"${avg_monthly_sales:,.0f}"
    )

# ---------------------------------
# MONTHLY TREND
# ---------------------------------

st.subheader("📈 Monthly Sales Trend")

fig_trend = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Revenue Trend"
)

st.plotly_chart(
    fig_trend,
    use_container_width=True
)

# ---------------------------------
# MOVING AVERAGE
# ---------------------------------

monthly_sales["3 Month Moving Average"] = (
    monthly_sales["Sales"]
    .rolling(window=3)
    .mean()
)

st.subheader("📊 Trend Smoothing")

fig_ma = px.line(
    monthly_sales,
    x="Order Date",
    y=[
        "Sales",
        "3 Month Moving Average"
    ],
    title="Sales vs Moving Average"
)

st.plotly_chart(
    fig_ma,
    use_container_width=True
)

# ---------------------------------
# SEASONALITY ANALYSIS
# ---------------------------------

seasonality_df = monthly_sales.copy()

seasonality_df["Month"] = (
    seasonality_df["Order Date"]
    .dt.month_name()
)

month_order = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

seasonality = (
    seasonality_df.groupby("Month")["Sales"]
    .mean()
    .reindex(month_order)
    .reset_index()
)

st.subheader("🌦 Seasonality Analysis")

fig_seasonality = px.bar(
    seasonality,
    x="Month",
    y="Sales",
    title="Average Sales by Month"
)

st.plotly_chart(
    fig_seasonality,
    use_container_width=True
)

# ---------------------------------
# BEST SALES MONTH
# ---------------------------------

st.subheader("🏆 Best Performing Month")

col4, col5 = st.columns(2)

with col4:
    st.success(
        f"Best Month: {best_month['Order Date'].strftime('%B %Y')}"
    )

with col5:
    st.success(
        f"Sales: ${best_month['Sales']:,.2f}"
    )

# ---------------------------------
# YEARLY SALES
# ---------------------------------

yearly_sales = (
    df.groupby(
        df["Order Date"].dt.year
    )["Sales"]
    .sum()
    .reset_index()
)

st.subheader("📅 Yearly Sales Comparison")

fig_year = px.bar(
    yearly_sales,
    x="Order Date",
    y="Sales",
    title="Yearly Sales"
)

st.plotly_chart(
    fig_year,
    use_container_width=True
)

# ---------------------------------
# DATA TABLE
# ---------------------------------

st.subheader("📋 Monthly Sales Data")

st.dataframe(
    monthly_sales,
    use_container_width=True
)

# ---------------------------------
# DOWNLOAD
# ---------------------------------

csv = monthly_sales.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇ Download Monthly Sales Data",
    data=csv,
    file_name="monthly_sales_analysis.csv",
    mime="text/csv"
)
