import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------------------------------
# Page Configuration
# -------------------------------------------------------
st.set_page_config(
    page_title="Home | Shopper Spectrum",
    page_icon="🏠",
    layout="wide"
)

# -------------------------------------------------------
# Load Dataset
# -------------------------------------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_shopper_spectrum_data.csv")

df = load_data()

# -------------------------------------------------------
# Title
# -------------------------------------------------------
st.title("🛍 Shopper Spectrum")
st.subheader("Customer Segmentation & Personalized Recommendation System")

st.markdown("---")

# -------------------------------------------------------
# KPI Cards
# -------------------------------------------------------
total_customers = df["CustomerID"].nunique()
total_transactions = df["InvoiceNo"].nunique()
total_products = df["Description"].nunique()
total_sales = df["TotalAmount"].sum()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("👥 Customers", f"{total_customers:,}")

with col2:
    st.metric("🧾 Transactions", f"{total_transactions:,}")

with col3:
    st.metric("📦 Products", f"{total_products:,}")

with col4:
    st.metric("💰 Total Sales", f"₹ {total_sales:,.2f}")

st.markdown("---")

# -------------------------------------------------------
# Project Overview
# -------------------------------------------------------
col1, col2 = st.columns([2,1])

with col1:
    st.header("📖 Project Overview")

    st.write("""
Shopper Spectrum is a Machine Learning based Retail Analytics project.

### Objectives

- Segment customers using K-Means Clustering.
- Recommend similar products using Item-Based Collaborative Filtering.
- Analyze customer purchasing behaviour.
- Help businesses make data-driven decisions.
""")

with col2:
    st.header("🤖 Machine Learning")

    st.success("✔ K-Means Clustering")

    st.success("✔ Item-Based Collaborative Filtering")

    st.success("✔ Interactive Dashboard")

st.markdown("---")

# -------------------------------------------------------
# Dataset Overview
# -------------------------------------------------------
st.header("📂 Dataset Overview")

c1, c2 = st.columns(2)

with c1:
    st.write("### Dataset Preview")
    st.dataframe(df.head())

with c2:

    info = pd.DataFrame({
        "Metric":[
            "Rows",
            "Columns",
            "Missing Values"
        ],
        "Value":[
            df.shape[0],
            df.shape[1],
            df.isnull().sum().sum()
        ]
    })

    st.write("### Dataset Information")
    st.dataframe(info)

st.markdown("---")

# -------------------------------------------------------
# Charts
# -------------------------------------------------------
c1, c2 = st.columns(2)

with c1:

    country_sales = (
        df.groupby("Country")["TotalAmount"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        country_sales,
        x="Country",
        y="TotalAmount",
        title="Top 10 Countries by Sales",
        color="TotalAmount"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:

    month_sales = (
        df.groupby("Month")["TotalAmount"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        month_sales,
        x="Month",
        y="TotalAmount",
        markers=True,
        title="Monthly Sales"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# -------------------------------------------------------
# Top Products
# -------------------------------------------------------
st.header("🏆 Top Selling Products")

top_products = (
    df.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig = px.bar(
    top_products,
    x="Quantity",
    y="Description",
    orientation="h",
    color="Quantity",
    title="Top 10 Selling Products"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# -------------------------------------------------------
# Business Benefits
# -------------------------------------------------------
st.header("📈 Business Benefits")

b1, b2, b3 = st.columns(3)

with b1:
    st.info("""
### Better Marketing

Identify valuable customer groups for targeted campaigns.
""")

with b2:
    st.info("""
### Personalized Recommendations

Recommend similar products to improve customer experience.
""")

with b3:
    st.info("""
### Business Insights

Understand purchasing behaviour with interactive analytics.
""")

st.markdown("---")

st.caption("Developed using Python • Streamlit • Plotly • Scikit-Learn")