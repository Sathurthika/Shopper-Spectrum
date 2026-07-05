import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------
st.set_page_config(
    page_title="About Project",
    page_icon="📖",
    layout="wide"
)

# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------
st.title("📖 About Shopper Spectrum")
st.subheader("Customer Segmentation & Personalized Recommendation System")

st.markdown("---")

# ---------------------------------------------------------
# PROJECT OVERVIEW
# ---------------------------------------------------------
st.header("📌 Project Overview")

st.write("""
**Shopper Spectrum** is a Machine Learning-based Retail Analytics System
developed to help businesses understand customer purchasing behaviour,
segment customers into meaningful groups, and recommend similar products
using collaborative filtering techniques.

The application combines Customer Segmentation, Product Recommendation,
and Business Analytics into one interactive dashboard.
""")

st.markdown("---")

# ---------------------------------------------------------
# OBJECTIVES
# ---------------------------------------------------------
st.header("🎯 Project Objectives")

st.markdown("""
- Segment customers based on purchasing behaviour
- Identify valuable customer groups
- Recommend similar products
- Analyze business performance through interactive dashboards
- Support data-driven business decisions
""")

st.markdown("---")

# ---------------------------------------------------------
# WORKFLOW
# ---------------------------------------------------------
st.header("⚙️ Project Workflow")

st.markdown("""
1. Data Collection
2. Data Cleaning & Preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. RFM Analysis
6. Customer Segmentation using K-Means
7. Product Recommendation using Item-Based Collaborative Filtering
8. Interactive Analytics Dashboard
""")

st.markdown("---")

# ---------------------------------------------------------
# MACHINE LEARNING
# ---------------------------------------------------------
st.header("🤖 Machine Learning Models")

col1, col2 = st.columns(2)

with col1:
    st.success("""
### Customer Segmentation

✔ K-Means Clustering

✔ RFM Analysis

✔ StandardScaler

✔ Elbow Method
""")

with col2:
    st.info("""
### Product Recommendation

✔ Item-Based Collaborative Filtering

✔ Cosine Similarity

✔ Customer Purchase Matrix
""")

st.markdown("---")

# ---------------------------------------------------------
# TECHNOLOGIES
# ---------------------------------------------------------
st.header("🛠 Technologies Used")

tech1, tech2, tech3 = st.columns(3)

with tech1:
    st.markdown("""
### Programming
- Python
- Pandas
- NumPy
""")

with tech2:
    st.markdown("""
### Machine Learning
- Scikit-learn
- K-Means
- Cosine Similarity
""")

with tech3:
    st.markdown("""
### Visualization
- Streamlit
- Plotly
- Matplotlib
""")

st.markdown("---")

# ---------------------------------------------------------
# BUSINESS BENEFITS
# ---------------------------------------------------------
st.header("📈 Business Benefits")

col1, col2, col3 = st.columns(3)

with col1:
    st.success("""
### Better Marketing

Target the right customers with personalized campaigns.
""")

with col2:
    st.info("""
### Product Recommendations

Recommend products based on customer buying patterns.
""")

with col3:
    st.warning("""
### Business Insights

Improve decision-making using analytics dashboards.
""")

st.markdown("---")

# ---------------------------------------------------------
# FUTURE ENHANCEMENTS
# ---------------------------------------------------------
st.header("🚀 Future Enhancements")

st.markdown("""
- Real-time recommendation system
- Customer login and personalization
- Cloud deployment (AWS/Azure)
- Sales forecasting
- Inventory prediction
- AI-powered chatbot support
""")

st.markdown("---")

# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------
st.success("""
### 🎉 Project Completed Successfully

Shopper Spectrum integrates Customer Segmentation,
Product Recommendation, and Business Analytics
into a single intelligent retail decision-support system.
""")

st.caption("Developed using Python • Streamlit • Plotly • Scikit-learn • Pandas")