"""
Content Generator Page Module
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from config import CUSTOM_CSS, DARK_BG, TEXT_PRIMARY

def render():
    """Render Content Generator page"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    st.title(" Content Generator")
    st.caption("Generate marketing content for social media platforms")
    st.divider()
    
    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.markdown("###  Content Configuration")
        theme = st.text_input(" Key Theme", placeholder="e.g. Premium cotton summer wear")
        platform = st.selectbox(" Target Platform",
                                ["Instagram", "Amazon Listing", "Blog Post", "Pinterest Caption"])
        length = st.radio(" Content Length", ["Short", "Long"], horizontal=True)
        generate = st.button("⚡ Generate Content", use_container_width=True)
    
    # Content templates
    templates = {
        "Instagram": {
            "Short": " Stay cool & stylish this summer with our 100% cotton collection. "
                     "Premium quality. Unbeatable price. Shop now!  #SummerFashion #CottonWear",
            "Long": " Summer is here — and so is your perfect wardrobe upgrade!\n\n"
                    "Introducing our **Premium 100% Cotton Summer Collection** — crafted for "
                    "comfort, designed for style.\n\n✅ Breathable & lightweight\n✅ Colorfast "
                    "guarantee\n✅ Premium stitching\n\n Shop now and experience the difference. "
                    "Link in bio! \n\n#SummerFashion #CottonCollection #EthnicWear",
        },
        "Amazon Listing": {
            "Short": "Premium 100% Cotton Kurti | Breathable Summer Wear | Colorfast | "
                     "Available in 10+ Colors | Free Delivery",
            "Long": "Premium 100% Cotton Kurti for Women – Summer Collection\n\n"
                    "About this product:**\n• Made from 100% pure cotton for maximum comfort\n"
                    "• Colorfast fabric – colors stay vibrant after multiple washes\n"
                    "• Perfect for daily wear, office, and casual outings\n"
                    "• Machine washable | Size: XS–3XL\n• Free delivery on orders above ₹499",
        },
        "Blog Post": {
            "Short": "Looking for the perfect summer outfit? Our cotton collection blends "
                     "comfort with style — because you deserve both.",
            "Long": " Why 100% Cotton is Your Best Summer Investment\n\nWith temperatures "
                    "rising, choosing the right fabric matters more than ever. Cotton stands "
                    "out for its breathability, softness, and durability...\n\n"
                    "Our Summer 2025 collection features hand-picked cotton fabrics designed "
                    "to keep you cool and confident all day long.",
        },
        "Pinterest Caption": {
            "Short": " Summer style sorted | Premium cotton kurtas starting ₹799 |  Shop the collection",
            "Long": " Your dream summer wardrobe is just a click away ✨\n\n"
                    " Shop our **Premium Cotton Collection** — lightweight, breathable, and beautifully "
                    "crafted for the modern woman.\n\n 100% Cotton |  10+ Colors |  Fast Delivery\n\n"
                    "Starting at just ₹799!",
        },
    }
    
    with c2:
        st.markdown(" Generated Content")
        if generate and theme:
            output = templates.get(platform, {}).get(length, "Content generated based on your inputs.")
            st.text_area("Copy this content:", value=output, height=200, key="output", disabled=True)
            st.success("Content generated! Copy and use it directly.")
        elif generate and not theme:
            st.warning(" Please enter a key theme first.")
        else:
            st.info("Fill in the form and click **Generate Content**.")
    
    st.divider()
    
    st.markdown('<div class="section-title"> Platform Content Performance (Historical)</div>',
                unsafe_allow_html=True)
    perf_df = pd.DataFrame({
        "Platform": ["Instagram", "Amazon Listing", "Blog Post", "Pinterest"],
        "Avg Engagement (%)": [8.4, 12.1, 4.2, 6.8],
        "Conversions (%)": [3.2, 9.5, 1.8, 2.9],
    })
    fig_perf = px.bar(
        perf_df, x="Platform",
        y=["Avg Engagement (%)", "Conversions (%)"],
        barmode="group",
        color_discrete_sequence=["#7c3aed", "#34d399"],
        template="plotly_dark",
        text_auto=True,
    )
    fig_perf.update_layout(
        height=300, plot_bgcolor=DARK_BG, paper_bgcolor=DARK_BG,
        font_color=TEXT_PRIMARY, margin=dict(l=20, r=20, t=20, b=20)
    )
    st.plotly_chart(fig_perf, use_container_width=True)
