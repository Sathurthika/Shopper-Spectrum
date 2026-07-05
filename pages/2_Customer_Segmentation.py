import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# ----------------------------------------------------
# PAGE CONFIGURATION
# ----------------------------------------------------
st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="👥",
    layout="wide"
)

st.title("👥 Customer Segmentation")
st.markdown("### Predict customer segments using the trained K-Means model")
st.markdown("---")

# ----------------------------------------------------
# LOAD MODEL
# ----------------------------------------------------
kmeans = joblib.load("models/kmeans_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# ----------------------------------------------------
# LOAD DATA
# ----------------------------------------------------
rfm = pd.read_csv("data/rfm_shopper_spectrum.csv")

# ----------------------------------------------------
# CUSTOMER SELECTION
# ----------------------------------------------------
customer_ids = sorted(rfm["CustomerID"].unique())

customer = st.selectbox(
    "Select Customer ID",
    customer_ids
)

customer_data = rfm[rfm["CustomerID"] == customer]

recency = customer_data["Recency"].iloc[0]
frequency = customer_data["Frequency"].iloc[0]
monetary = customer_data["Monetary"].iloc[0]
actual_cluster = customer_data["Cluster"].iloc[0]

# ----------------------------------------------------
# KPI CARDS
# ----------------------------------------------------
c1, c2, c3, c4 = st.columns(4)

c1.metric("📅 Recency", int(recency))
c2.metric("🛒 Frequency", int(frequency))
c3.metric("💰 Monetary", f"₹ {monetary:,.2f}")
c4.metric("📊 Existing Cluster", int(actual_cluster))

st.markdown("---")

# ----------------------------------------------------
# PREDICT BUTTON
# ----------------------------------------------------
if st.button("Predict Customer Segment"):

    data = [[recency, frequency, monetary]]

    scaled_data = scaler.transform(data)

    predicted_cluster = int(kmeans.predict(scaled_data)[0])

    st.success(f"Predicted Customer Cluster : {predicted_cluster}")

    if predicted_cluster == 0:
        st.success("""
### 🟢 Cluster 0 – Loyal Customers

• Purchase frequently

• Good spending

• Retain with loyalty programs
""")

    elif predicted_cluster == 1:
        st.warning("""
### 🟡 Cluster 1 – At Risk Customers

• Low purchase frequency

• Need promotional offers

• Re-engagement campaigns recommended
""")

    elif predicted_cluster == 2:
        st.info("""
### 🔵 Cluster 2 – Regular Customers

• Moderate purchase behaviour

• Upselling opportunities available
""")

    elif predicted_cluster == 3:
        st.error("""
### 🔴 Cluster 3 – High Value Customers

• Highest spending customers

• Premium services recommended

• Highest business value
""")

st.markdown("---")

# ----------------------------------------------------
# CLUSTER DISTRIBUTION
# ----------------------------------------------------
st.subheader("Customer Cluster Distribution")

cluster_count = (
    rfm["Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

cluster_count.columns = ["Cluster", "Customers"]

fig = px.bar(
    cluster_count,
    x="Cluster",
    y="Customers",
    color="Cluster",
    text="Customers",
    title="Customers in Each Cluster"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ----------------------------------------------------
# RFM SCATTER PLOT
# ----------------------------------------------------
st.subheader("Customer Segmentation Visualization")

fig = px.scatter(
    rfm,
    x="Frequency",
    y="Monetary",
    color=rfm["Cluster"].astype(str),
    size="Monetary",
    hover_data=["CustomerID", "Recency"],
    title="Customer Segments"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# ----------------------------------------------------
# CUSTOMER DETAILS
# ----------------------------------------------------
st.subheader("Selected Customer Details")

st.dataframe(customer_data, use_container_width=True)

st.markdown("---")

st.caption("Shopper Spectrum | Customer Segmentation using K-Means Clustering")