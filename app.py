import streamlit as st

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------
st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------
st.markdown("""
<style>

.main{
    background-color:#F8F9FA;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
    padding-left:3rem;
    padding-right:3rem;
}

h1{
    color:#1F4E79;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------
# MAIN PAGE
# ---------------------------------------------------

st.title("🛍️ Shopper Spectrum")

st.subheader("Customer Segmentation & Personalized Recommendation System")

st.write("---")

st.markdown("""
Welcome to the **Shopper Spectrum** application.

This project uses **Machine Learning** to analyze customer shopping behavior and provide valuable business insights.

### Features

- Customer Segmentation using K-Means
- Product Recommendation System
- Interactive Analytics Dashboard
- Business KPIs
- Data Visualization

👈 Select a page from the sidebar to begin.
""")

st.info("Use the navigation menu on the left to explore different modules.")