"""
Executive Dashboard Page Module
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from config import (
    CUSTOM_CSS, DARK_BG, TEXT_PRIMARY, SECONDARY_BG
)

def render():
    """Render Executive Dashboard page"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    st.title(" Executive Dashboard")
    st.caption("Real-time overview of sales, sentiment, and competitive position")
    st.divider()
    
    # Sample data
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    
    sales_df = pd.DataFrame({
        "Month": months,
        "Client Sales (₹K)": [420, 390, 460, 530, 610, 700, 680, 720, 650, 590, 640, 810],
        "Competitor A (₹K)": [500, 480, 510, 490, 560, 620, 600, 650, 610, 570, 600, 750],
        "Competitor B (₹K)": [300, 320, 350, 380, 420, 470, 450, 490, 460, 430, 460, 580],
    })
    
    review_df = pd.DataFrame({
        "Category": ["Positive", "Negative", "Neutral"],
        "Client Reviews": [620, 180, 200],
        "Competitor A Reviews": [410, 390, 150],
        "Competitor B Reviews": [530, 270, 120],
    })
    
    issues_competitor = pd.DataFrame({
        "Complaint": ["Poor Fabric Quality", "Stitching Issues", "Fading Color", "Wrong Item", "No Refund"],
        "Count": [210, 165, 130, 88, 55],
    })
    
    # KPI Cards
    k1, k2, k3, k4 = st.columns(4)
    kpis = [
        ("₹8.19L", "Total Sales (FY)", "+12.4%", True),
        ("77.5%", "Positive Sentiment", "+5.2%", True),
        ("₹799", "Avg. Price", "-₹100 vs Comp A", True),
        ("3", "Active Agents", "All Running", True),
    ]
    
    for col, (val, label, delta, pos) in zip([k1, k2, k3, k4], kpis):
        col.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-value">{val}</div>
            <div class="kpi-label">{label}</div>
            <div class="kpi-delta {'positive' if pos else 'negative'}">{delta}</div>
        </div>""", unsafe_allow_html=True)
    
    st.markdown("")
    
    # Sales Chart
    st.markdown('<div class="section-title"> Monthly Sales Comparison</div>', unsafe_allow_html=True)
    fig_sales = px.line(
        sales_df, x="Month",
        y=["Client Sales (₹K)", "Competitor A (₹K)", "Competitor B (₹K)"],
        markers=True,
        color_discrete_sequence=["#7c3aed", "#f59e0b", "#10b981"],
        template="plotly_dark",
    )
    fig_sales.update_layout(
        legend_title="", height=350,
        plot_bgcolor=DARK_BG, paper_bgcolor=DARK_BG,
        font_color=TEXT_PRIMARY, margin=dict(l=20, r=20, t=20, b=20)
    )
    st.plotly_chart(fig_sales, use_container_width=True)
    
    col_l, col_r = st.columns(2)
    
    # Sentiment Pie
    with col_l:
        st.markdown('<div class="section-title"> Client Review Sentiment</div>', unsafe_allow_html=True)
        fig_pie = px.pie(
            names=review_df["Category"],
            values=review_df["Client Reviews"],
            color_discrete_sequence=["#34d399", "#f87171", "#94a3b8"],
            hole=0.5, template="plotly_dark",
        )
        fig_pie.update_layout(
            height=300, plot_bgcolor=DARK_BG, paper_bgcolor=DARK_BG,
            font_color=TEXT_PRIMARY, margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # Competitor Issues Bar
    with col_r:
        st.markdown('<div class="section-title"> Competitor Weaknesses</div>', unsafe_allow_html=True)
        fig_bar = px.bar(
            issues_competitor.sort_values("Count"),
            x="Count", y="Complaint", orientation="h",
            color="Count", color_continuous_scale="Purples",
            template="plotly_dark",
        )
        fig_bar.update_layout(
            height=300, plot_bgcolor=DARK_BG, paper_bgcolor=DARK_BG,
            font_color=TEXT_PRIMARY, coloraxis_showscale=False,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_bar, use_container_width=True)
