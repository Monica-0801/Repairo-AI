"""
Market Intelligence Agent Page Module
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from config import CUSTOM_CSS, DARK_BG, TEXT_PRIMARY

def render():
    """Render Market Intelligence Agent page"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    st.title(" Market Intelligence Agent")
    st.caption("Trend detection, seasonal opportunities & demand forecasting")
    st.divider()
    
    # Sample data
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    trend_df = pd.DataFrame({
        "Month": months,
        "Linen Wear": [30, 32, 48, 75, 88, 92, 70, 55, 40, 32, 28, 25],
        "Cotton Kurta": [60, 58, 62, 70, 80, 78, 72, 68, 65, 60, 72, 85],
        "Festival Wear": [20, 22, 25, 30, 35, 30, 28, 55, 80, 95, 90, 70],
    })
    
    st.markdown('<div class="section-title"> Product Category Trend (Monthly Demand Index)</div>',
                unsafe_allow_html=True)
    fig_trend = px.line(
        trend_df, x="Month",
        y=["Linen Wear", "Cotton Kurta", "Festival Wear"],
        markers=True,
        color_discrete_sequence=["#f59e0b", "#7c3aed", "#ec4899"],
        template="plotly_dark",
    )
    fig_trend.update_layout(
        height=380, plot_bgcolor=DARK_BG, paper_bgcolor=DARK_BG,
        font_color=TEXT_PRIMARY, legend_title="Category",
        margin=dict(l=20, r=20, t=20, b=20)
    )
    fig_trend.add_vrect(x0="Apr", x1="Jun", fillcolor="#7c3aed", opacity=0.08,
                        annotation_text="Peak: Linen", annotation_position="top left")
    fig_trend.add_vrect(x0="Sep", x1="Nov", fillcolor="#ec4899", opacity=0.08,
                        annotation_text="Peak: Festival", annotation_position="top left")
    st.plotly_chart(fig_trend, use_container_width=True)
    
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<div class="section-title"> Seasonal Campaign Calendar</div>', unsafe_allow_html=True)
        calendar_df = pd.DataFrame({
            "Season / Event": ["Summer", "Eid / Festivals", "Diwali", "Year End Sale", "Winter"],
            "Months": ["Apr – Jun", "Apr & Oct", "Oct – Nov", "Dec", "Nov – Jan"],
            "Category": ["Linen Wear", "Festival Wear", "Festival Wear", "All", "Cotton Kurta"],
            "Action": ["Launch linen campaign", "Offer 10–15% discount",
                       "Festive bundle offers", "Year-end clearance", "Warm fabric push"]
        })
        st.dataframe(calendar_df, use_container_width=True, hide_index=True)
    
    with c2:
        st.markdown('<div class="section-title">📡 Trend Forecast (Next 3 Months)</div>',
                    unsafe_allow_html=True)
        forecast = pd.DataFrame({
            "Category": ["Linen Wear", "Cotton Kurta", "Festival Wear"],
            "Current Index": [25, 85, 70],
            "Forecasted Index": [40, 90, 60],
            "Signal": [" Rising", "Stable", "Declining"]
        })
        st.dataframe(forecast, use_container_width=True, hide_index=True)
        
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=78,
            title={"text": "Market Opportunity Score", "font": {"color": TEXT_PRIMARY}},
            delta={"reference": 65, "increasing": {"color": "#34d399"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#94a3b8"},
                "bar": {"color": "#7c3aed"},
                "bgcolor": "#1e293b",
                "steps": [
                    {"range": [0, 40], "color": "#1e293b"},
                    {"range": [40, 70], "color": "#2d1b69"},
                    {"range": [70, 100], "color": "#3b0764"},
                ],
                "threshold": {"line": {"color": "#f59e0b", "width": 3}, "value": 85}
            }
        ))
        fig_gauge.update_layout(
            height=220, paper_bgcolor=DARK_BG, font_color=TEXT_PRIMARY,
            margin=dict(l=20, r=20, t=40, b=10)
        )
        st.plotly_chart(fig_gauge, use_container_width=True)
