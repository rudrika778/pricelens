import streamlit as st

st.set_page_config(
    page_title="PriceLens",
    layout="wide"
)
import streamlit as st

st.set_page_config(
    page_title="PriceLens",
    layout="wide"
)

# ---------------- HEADER ----------------
st.markdown(
    """
    <h1 style='text-align: center;'>🔍 PriceLens</h1>
    <p style='text-align: center; font-size:18px;'>
    Bringing transparency to pricing, shrinkflation, and unit value
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# ---------------- MAIN LAYOUT ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📦 Shrinkflation Detection")
    st.write(
        "Identify when product quantity decreases without a price drop."
    )
    st.button("Analyze Shrinkflation")

with col2:
    st.subheader("📊 Unit Price Comparison")
    st.write(
        "Compare real value by analyzing price per unit."
    )
    st.button("Compare Unit Prices")

with col3:
    st.subheader("🤖 AI Explanation")
    st.write(
        "Get an AI-powered explanation of price changes."
    )
    st.button("Explain Price Change")

# ---------------- FOOTER ----------------
st.markdown(
    """
    <hr>
    <p style='text-align:center; color:grey;'>
    Built by Rudrika Trivedi • Powered by Streamlit
    </p>
    """,
    unsafe_allow_html=True
)
