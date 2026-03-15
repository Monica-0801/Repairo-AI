import streamlit as st
import pandas as pd
import plotly.express as px
from config import CUSTOM_CSS, DARK_BG, TEXT_PRIMARY

def render():
    """Render Review Analysis Agent page"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    st.title(" Review Analysis Agent")
    st.caption("Dual analysis: client reviews & competitor weaknesses")
    st.divider()
    
    # Sample data
    review_df = pd.DataFrame({
        "Category": ["Positive", "Negative", "Neutral"],
        "Client Reviews": [620, 180, 200],
        "Competitor A Reviews": [410, 390, 150],
        "Competitor B Reviews": [530, 270, 120],
    })
    
    issues_client = pd.DataFrame({
        "Complaint": ["Late Delivery", "Sizing Issue", "Color Mismatch", "Packaging", "Return Policy"],
        "Count": [145, 98, 72, 45, 38],
    })
    
    issues_competitor = pd.DataFrame({
        "Complaint": ["Poor Fabric Quality", "Stitching Issues", "Fading Color", "Wrong Item", "No Refund"],
        "Count": [210, 165, 130, 88, 55],
    })
    
    tab1, tab2 = st.tabs([" Client Reviews"," Competitor Analysis"])
    
    with tab1:
        st.markdown('<div class="section-title">Client Sentiment Breakdown</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        
        with c1:
            fig = px.pie(
                names=review_df["Category"], values=review_df["Client Reviews"],
                color_discrete_sequence=["#34d399", "#f87171", "#94a3b8"],
                hole=0.5, template="plotly_dark", title="Sentiment Distribution"
            )
            fig.update_layout(paper_bgcolor=DARK_BG, font_color=TEXT_PRIMARY, height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        with c2:
            fig2 = px.bar(
                issues_client, x="Complaint", y="Count",
                color="Count", color_continuous_scale="Blues",
                template="plotly_dark", title="Top Client Complaints"
            )
            fig2.update_layout(paper_bgcolor=DARK_BG, font_color=TEXT_PRIMARY,
                               height=300, coloraxis_showscale=False)
            st.plotly_chart(fig2, use_container_width=True)
        
        st.markdown("Recent Client Reviews (Sample)")
        sample_reviews = pd.DataFrame({
            "Review": [
                "Delivery took too long, but the fabric was good.",
                "Size was slightly off from chart.",
                "Color looks different from the website image.",
                "Love the quality! Will buy again.",
                "Packaging was damaged on arrival.",
            ],
            "Sentiment": ["Mixed", " Negative", " Negative", "Positive", " Negative"],
            "Action": [
                "Improve logistics", "Update size guide",
                "Improve product images", "Highlight in ads",
                "Upgrade packaging"
            ]
        })
        st.dataframe(sample_reviews, use_container_width=True, hide_index=True)
    
    with tab2:
        st.markdown('<div class="section-title">Competitor Weakness Detection</div>', unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        
        with c1:
            fig3 = px.bar(
                review_df, x="Category",
                y=["Client Reviews", "Competitor A Reviews", "Competitor B Reviews"],
                barmode="group",
                color_discrete_sequence=["#7c3aed", "#f59e0b", "#10b981"],
                template="plotly_dark", title="Sentiment: Client vs Competitors"
            )
            fig3.update_layout(paper_bgcolor=DARK_BG, font_color=TEXT_PRIMARY, height=320)
            st.plotly_chart(fig3, use_container_width=True)
        
        with c2:
            fig4 = px.bar(
                issues_competitor.sort_values("Count", ascending=True),
                x="Count", y="Complaint", orientation="h",
                color="Count", color_continuous_scale="Reds",
                template="plotly_dark", title="Competitor Top Complaints"
            )
            fig4.update_layout(paper_bgcolor=DARK_BG, font_color=TEXT_PRIMARY,
                               height=320, coloraxis_showscale=False)
            st.plotly_chart(fig4, use_container_width=True)
        
        st.markdown("**🎯 Strategic Opportunity from Competitor Weaknesses**")
        opps = pd.DataFrame({
            "Competitor Weakness": ["Poor Fabric Quality", "Stitching Issues", "Fading Color"],
            "Your Opportunity": [
                "Highlight '100% Premium Cotton' in all listings",
                "Show quality stitching in product photos",
                "Promote 'Colorfast guarantee' in descriptions"
            ],
            "Priority": ["🔴 High", "🔴 High", "🟡 Medium"]
        })
        st.dataframe(opps, use_container_width=True, hide_index=True)
