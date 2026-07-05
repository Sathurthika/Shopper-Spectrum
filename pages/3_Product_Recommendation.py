import streamlit as st
import pandas as pd
import joblib
import plotly.express as px

# ------------------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------------------
st.set_page_config(
    page_title="Product Recommendation",
    page_icon="🎯",
    layout="wide"
)

# ------------------------------------------------------------
# TITLE
# ------------------------------------------------------------
st.title("🎯 Product Recommendation System")
st.markdown(
    "### Recommend similar products using Item-Based Collaborative Filtering"
)

st.markdown("---")

# ------------------------------------------------------------
# LOAD MODEL
# ------------------------------------------------------------
@st.cache_resource
def load_similarity():
    return joblib.load("models/product_similarity.pkl")

product_similarity = load_similarity()

# ------------------------------------------------------------
# CHECK MODEL
# ------------------------------------------------------------
if not isinstance(product_similarity, pd.DataFrame):
    st.error("❌ product_similarity.pkl is not a DataFrame.")
    st.stop()

# ------------------------------------------------------------
# PRODUCT DROPDOWN
# ------------------------------------------------------------
product_list = sorted(product_similarity.index.tolist())

selected_product = st.selectbox(
    "Select a Product",
    product_list
)

# ------------------------------------------------------------
# RECOMMENDATION FUNCTION
# ------------------------------------------------------------
def recommend_products(product_name, top_n=5):

    if product_name not in product_similarity.index:
        return None

    recommendations = (
        product_similarity.loc[product_name]
        .sort_values(ascending=False)
        .drop(product_name)
        .head(top_n)
    )

    return recommendations

# ------------------------------------------------------------
# BUTTON
# ------------------------------------------------------------
if st.button("🚀 Recommend Products"):

    recommendations = recommend_products(selected_product)

    if recommendations is None or recommendations.empty:

        st.error("No recommendations found.")

    else:

        st.success(f"Top {len(recommendations)} Recommended Products")

        result = pd.DataFrame({
            "Recommended Product": recommendations.index,
            "Similarity Score": recommendations.values.round(4)
        })

        st.dataframe(
            result,
            use_container_width=True
        )

        st.markdown("### 📊 Similarity Scores")

        fig = px.bar(
            result,
            x="Recommended Product",
            y="Similarity Score",
            color="Similarity Score",
            text="Similarity Score",
            title="Top Recommended Products"
        )

        fig.update_layout(
            xaxis_title="Products",
            yaxis_title="Similarity Score",
            height=500
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

# ------------------------------------------------------------
# ABOUT
# ------------------------------------------------------------
st.markdown("---")

st.subheader("📘 About Recommendation System")

st.info("""
### Recommendation Technique

✔ Item-Based Collaborative Filtering

✔ Cosine Similarity

✔ Customer Purchase History

The system recommends products that are frequently purchased together by customers.
""")

# ------------------------------------------------------------
# MODEL INFORMATION
# ------------------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    st.metric("Products in Model", len(product_similarity.index))

with col2:
    st.metric("Similarity Matrix Size", product_similarity.shape[0])

st.markdown("---")

st.caption(
    "Developed using Python • Streamlit • Scikit-Learn • Pandas • Plotly"
)