import streamlit as st
import pandas as pd
import altair as alt
from PIL import Image
import io
import requests
from logic.unit_price import calculate_unit_price_change
from logic.shrinkflation import detect_shrinkflation
from logic.ai_explainer import explain_price_change

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="PriceLens AI",
    layout="wide",
    page_icon="💰"
)

# -----------------------------
# GLOBAL STYLES + HEADER
# -----------------------------
st.markdown("""
<style>
.stApp {
    background-color: #050A18;
    color: #FFFFFF;
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

.ripple-header {
    position: relative;
    display: inline-block;
    font-size: 2.8em;
    font-weight: 700;
    color: #EAEAF0;
    overflow: hidden;
}

.ripple-header span {
    color: #D4AF37;
}

.card {
    background: rgba(255,255,255,0.04);
    border-radius: 18px;
    padding: 22px;
    box-shadow: 0 12px 32px rgba(0,0,0,0.6);
    margin-bottom: 20px;
}

.section-title {
    font-size: 1.6em;
    font-weight: 600;
    margin-bottom: 10px;
}

.muted {
    color: #B9C0D9;
}

/* =====================
   SIDEBAR THEME
===================== */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #050A18 0%,
        #070E26 50%,
        #050A18 100%
    );
    border-right: 1px solid rgba(212, 175, 55, 0.15);
}

section[data-testid="stSidebar"] * {
    color: #EAEAF0 !important;
}

.sidebar-title {
    font-size: 1.4em;
    font-weight: 700;
    color: #D4AF37;
    margin-bottom: 10px;
}

.sidebar-card {
    background: rgba(255, 255, 255, 0.04);
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 18px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.5);
    backdrop-filter: blur(6px);
}

section[data-testid="stSidebar"] input {
    background-color: rgba(255,255,255,0.06);
    border-radius: 10px;
    border: 1px solid rgba(255,255,255,0.1);
    color: #161617 !important;
}

.sidebar-divider {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(212,175,55,0.6),
        transparent
    );
    margin: 14px 0;
}
</style>

<h1 class='ripple-header'>PriceLens <span>AI</span></h1>
<p class='muted'>AI-powered price transparency & consumer trust platform</p>
""", unsafe_allow_html=True)


st.markdown("---")

# ======================================================
# 🧠 ABOUT SECTION (NEW)
# ======================================================
st.markdown("""
<div class='card'>
<h3 class='section-title'>🔍 What is PriceLens?</h3>
<p>
PriceLens helps consumers <b>understand hidden price changes</b> such as
<b>shrinkflation</b>, stealth price hikes, and misleading packaging.
Instead of guessing, users get <b>clear AI-powered explanations</b>.
</p>
</div>
""", unsafe_allow_html=True)

# ======================================================
# ⚠️ PROBLEM → SOLUTION (NEW)
# ======================================================
colA, colB = st.columns(2)

with colA:
    st.markdown("""
    <div class='card'>
    <h3 class='section-title'>⚠️ The Problem</h3>
    <ul>
        <li>Prices increase without clear notice</li>
        <li>Package sizes shrink silently</li>
        <li>Consumers lack transparent explanations</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with colB:
    st.markdown("""
    <div class='card'>
    <h3 class='section-title'>✅ Our Solution</h3>
    <ul>
        <li>Detect shrinkflation automatically</li>
        <li>Compare unit prices fairly</li>
        <li>Explain changes using AI (plain language)</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ======================================================
# 🔁 HOW IT WORKS (NEW)
# ======================================================
st.markdown("""
<div class='card'>
<h3 class='section-title'>🔁 How It Works</h3>
<ol>
<li>User selects a product</li>
<li>Price & quantity changes are analyzed</li>
<li>Shrinkflation & unit price shifts detected</li>
<li>AI explains what really changed</li>
</ol>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# -----------------------------
# Sidebar (UNCHANGED)
# -----------------------------
st.sidebar.markdown("""
<div class="sidebar-card">
    <div class="sidebar-title">📦 Product Input</div>
    <p style="font-size:0.9em; opacity:0.8;">
        Enter a product to analyze hidden price changes and shrinkflation.
    </p>
</div>
""", unsafe_allow_html=True)

product_name = st.sidebar.text_input(
    "Product Name",
    placeholder="e.g. Chips, Soap, Cereal"
)

st.sidebar.markdown("<div class='sidebar-divider'></div>", unsafe_allow_html=True)

product_image = st.sidebar.text_input(
    "Product Image URL (optional)",
    placeholder="Paste image URL if available"
)

st.sidebar.markdown("""
<div class="sidebar-card">
    <p style="font-size:0.85em; opacity:0.75;">
        💡 Tip: Try common packaged goods to see how prices evolve over time.
    </p>
</div>
""", unsafe_allow_html=True)


# -----------------------------
# Load Demo Data
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("app/demo_data.csv")

df = load_data()

# ======================================================
# 📊 PRODUCT ANALYSIS (YOUR ORIGINAL LOGIC — UNCHANGED)
# ======================================================
if product_name:
    st.subheader(f"📊 Analysis for: {product_name}")
    product_data = df[df['product_name'].str.lower() == product_name.lower()]

    if product_data.empty:
        st.warning("No data found for this product.")
    else:
        row = product_data.iloc[0]

        img_url = product_image.strip() if product_image else row.get('image_url', '')
        if img_url:
            try:
                image = Image.open(io.BytesIO(requests.get(img_url).content))
                st.image(image, width=220)
            except:
                st.warning("Cannot load product image.")

        tabs = st.tabs(["Comparison 📈", "Unit Price & Shrinkflation 📏", "AI Explanation 🤖"])

        with tabs[0]:
            price_df = pd.DataFrame({
                'version': ['old', 'new'],
                'price': [float(row['old_price']), float(row['new_price'])]
            })
            chart = alt.Chart(price_df).mark_bar().encode(
                x='version:N',
                y='price:Q',
                color='version:N',
                tooltip=['version:N', 'price:Q']
            )
            st.altair_chart(chart, use_container_width=True)

        with tabs[1]:
            col1, col2 = st.columns(2)
            summary_text = f"Old: {row['old_price']} {row['old_qty']}; New: {row['new_price']} {row['new_qty']}"

            shrink_detected = detect_shrinkflation(summary_text)
            col1.markdown(f"""
            <div class='card'>
            <h3>📏 Shrinkflation</h3>
            <p>{"Possible shrinkflation detected." if shrink_detected else "No shrinkflation signals found."}</p>
            </div>
            """, unsafe_allow_html=True)

            unit_info = calculate_unit_price_change(summary_text)
            col2.markdown(f"""
            <div class='card'>
            <h3>🧮 Unit Price</h3>
            <p>{unit_info or "No unit price anomaly detected."}</p>
            </div>
            """, unsafe_allow_html=True)

        with tabs[2]:
            explanation = explain_price_change(summary_text)
            st.info(explanation)

# ======================================================
# 🌱 ETHICS + FOOTER (NEW)
# ======================================================
st.markdown("""
<div class='card'>
<h3 class='section-title'>🌱 Transparency & Ethics</h3>
<p>
PriceLens does not promote or shame brands.
It empowers <b>informed decision-making</b> and encourages fair pricing.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<center><b>PriceLens AI</b> — See beyond the price 💡</center>", unsafe_allow_html=True)
