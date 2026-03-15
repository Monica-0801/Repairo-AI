"""
Pricing & Competitor Agent Page Module
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from config import CUSTOM_CSS, DARK_BG, TEXT_PRIMARY

def render():
    """Render Pricing & Competitor Agent page"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    st.title(" Pricing & Competitor Agent")
    st.caption("Competitor pricing analysis and optimal price recommendations")
    st.divider()
    
    # Sample data
    competitor_pricing = pd.DataFrame({
        "Product": ["Cotton Kurti", "Linen Shirt", "Summer Dress", "Casual Tee", "Palazzo Set"],
        "Client Price (₹)": [799, 999, 1199, 499, 1399],
        "Competitor A (₹)":  [899, 1099, 1299, 549, 1499],
        "Competitor B (₹)":  [749, 949, 1099, 469, 1299],
    })
    
    st.markdown('<div class="section-title"> Price Comparison: Client vs Competitors</div>',
                unsafe_allow_html=True)
    fig_price = px.bar(
        competitor_pricing, x="Product",
        y=["Client Price (₹)", "Competitor A (₹)", "Competitor B (₹)"],
        barmode="group",
        color_discrete_sequence=["#7c3aed", "#f59e0b", "#10b981"],
        template="plotly_dark",
        text_auto=True,
    )
    fig_price.update_layout(
        height=380, plot_bgcolor=DARK_BG, paper_bgcolor=DARK_BG,
        font_color=TEXT_PRIMARY, margin=dict(l=20, r=20, t=20, b=20)
    )
    st.plotly_chart(fig_price, use_container_width=True)
    
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<div class="section-title">📋 Pricing Intelligence</div>',
                    unsafe_allow_html=True)
        pricing_intel = competitor_pricing.copy()
        pricing_intel["AI Suggested Price (₹)"] = [799, 979, 1149, 489, 1349]
        pricing_intel["Recommendation"] = [
            " Competitive", " Reduce by ₹20", " Reduce by ₹50",
            " Reduce by ₹10", " Reduce by ₹50"
        ]
        st.dataframe(pricing_intel, use_container_width=True, hide_index=True)
    
    with c2:
        st.markdown('<div class="section-title"> Market Price Share</div>',
                    unsafe_allow_html=True)
        total = [
            competitor_pricing["Client Price (₹)"].sum(),
            competitor_pricing["Competitor A (₹)"].sum(),
            competitor_pricing["Competitor B (₹)"].sum(),
        ]
        fig_share = px.pie(
            names=["Client", "Competitor A", "Competitor B"],
            values=total,
            color_discrete_sequence=["#7c3aed", "#f59e0b", "#10b981"],
            hole=0.5, template="plotly_dark",
            title="Avg Price Positioning"
        )
        fig_share.update_layout(
            height=300, paper_bgcolor=DARK_BG, font_color=TEXT_PRIMARY,
            margin=dict(l=10, r=10, t=40, b=10)
        )
        st.plotly_chart(fig_share, use_container_width=True)
