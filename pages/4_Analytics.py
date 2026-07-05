import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------
st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------------------------------
# LOAD DATA
# ---------------------------------------------------------
df = pd.read_csv("data/cleaned_shopper_spectrum_data.csv")
rfm = pd.read_csv("data/rfm_shopper_spectrum.csv")

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------
st.title("📊 Analytics Dashboard")
st.markdown("Interactive Business Intelligence Dashboard")

st.markdown("---")

# ---------------------------------------------------------
# KPI CARDS
# ---------------------------------------------------------
total_sales = df["TotalAmount"].sum()
customers = df["CustomerID"].nunique()
products = df["Description"].nunique()
transactions = df["InvoiceNo"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("💰 Total Sales", f"₹ {total_sales:,.0f}")
col2.metric("👥 Customers", customers)
col3.metric("📦 Products", products)
col4.metric("🛒 Transactions", transactions)

st.markdown("---")

# ---------------------------------------------------------
# MONTHLY SALES
# ---------------------------------------------------------
monthly = df.groupby("Month")["TotalAmount"].sum().reset_index()

fig1 = px.line(
    monthly,
    x="Month",
    y="TotalAmount",
    markers=True,
    title="Monthly Sales Trend"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------------------------------------------------
# TOP COUNTRIES
# ---------------------------------------------------------
country = (
    df.groupby("Country")["TotalAmount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig2 = px.bar(
    country,
    x="Country",
    y="TotalAmount",
    title="Top 10 Countries by Sales",
    color="TotalAmount"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------------------------------------------------------
# TOP PRODUCTS
# ---------------------------------------------------------
products_df = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    products_df,
    x="Quantity",
    y="Description",
    orientation="h",
    title="Top 10 Selling Products",
    color="Quantity"
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------------------------------------------------
# CUSTOMER CLUSTERS
# ---------------------------------------------------------
if "Cluster" in rfm.columns:

    cluster = (
        rfm["Cluster"]
        .value_counts()
        .reset_index()
    )

    cluster.columns = ["Cluster", "Customers"]

    fig4 = px.pie(
        cluster,
        values="Customers",
        names="Cluster",
        title="Customer Segments"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ---------------------------------------------------------
# TOP CUSTOMERS
# ---------------------------------------------------------
customers_df = (
    df.groupby("CustomerID")["TotalAmount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig5 = px.bar(
    customers_df,
    x="CustomerID",
    y="TotalAmount",
    title="Top Customers by Revenue",
    color="TotalAmount"
)

st.plotly_chart(fig5, use_container_width=True)

# ---------------------------------------------------------
# DATA PREVIEW
# ---------------------------------------------------------
st.markdown("---")

st.subheader("Dataset Preview")

st.dataframe(df.head(20), use_container_width=True)

st.caption("Developed using Python • Streamlit • Plotly • Scikit-learn")