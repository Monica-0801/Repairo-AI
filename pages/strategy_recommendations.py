"""
Strategy Recommendations Page Module - Interactive Product Strategy Engine
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from config import CUSTOM_CSS, DARK_BG, TEXT_PRIMARY

def render():
    """Render Strategy Recommendations page"""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    
    st.title(" Interactive Strategy Recommendations")
    st.caption("AI-powered strategies: Input your product & sentiment to get actionable recommendations")
    st.divider()
    
    # ═══════════════════════════════════════════════════════════════════════════
    #  INPUT SECTION - Product & Sentiment Analysis
    # ═══════════════════════════════════════════════════════════════════════════
    
    st.markdown('<div class="section-title"> Product Strategy Analyzer</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        product_name = st.text_input(
            " Product Name",
            placeholder="e.g., Premium Cotton Saree",
            help="Enter your product name"
        )
    
    with col2:
        sentiment = st.selectbox(
            " Review Sentiment",
            ["Negative Review", "Positive Review", "Neutral Review"],
            help="Select the type of customer feedback"
        )
    
    with col3:
        competitor_action = st.checkbox(
            "Client vs Competitor",
            value=False,
            help="Check to include competitor comparison strategies"
        )
    
    # ═══════════════════════════════════════════════════════════════════════════
    #  STRATEGY GENERATION LOGIC
    # ═══════════════════════════════════════════════════════════════════════════
    
    if product_name:
        st.divider()
        
        # Generate strategies based on sentiment
        if sentiment == "Negative Review":
            st.markdown(f'<div class="section-title">🔴 Turning Negative to Positive: {product_name}</div>', 
                       unsafe_allow_html=True)
            
            negative_strategies = [
                {
                    "Agent": "Product Quality Agent",
                    "Tag": "🔧 Improvement",
                    "Strategy": f"**Identify Quality Issues:** Analyze negative reviews to find specific defects in {product_name}. "
                               f"Common issues: fabric durability, stitching quality, color fading, sizing accuracy.",
                    "Action": [
                        f"✓ Upgrade material to premium grade for {product_name}",
                        "✓ Implement stricter quality control checks",
                        "✓ Use reinforced stitching techniques",
                        "✓ Apply color-fast treatment to fabric"
                    ]
                },
                {
                    "Agent": "Customer Service Agent",
                    "Tag": " Support",
                    "Strategy": f"**Respond to Negative Reviews:** Turn detractors into promoters of {product_name}. "
                               f"Offer solutions, replacements, or refunds with a personal touch.",
                    "Action": [
                        f"✓ Respond within 24 hours to negative {product_name} reviews",
                        "✓ Offer replacement or refund immediately",
                        "✓ Request feedback on solution provided",
                        "✓ Follow-up after 30 days with discount offer"
                    ]
                },
                {
                    "Agent": "Marketing Agent",
                    "Tag": " Positioning",
                    "Strategy": f"**Convert to Success Story:** Highlight how you fixed {product_name} issues. "
                               f"Show before-after improvements, new certifications, or upgraded features.",
                    "Action": [
                        f"✓ Create 'New & Improved {product_name}' campaign",
                        f"✓ Share customer transformation stories (with permission)",
                        "✓ Showcase quality certifications & lab tests",
                        "✓ Offer limited-time 'Confidence Guarantee' on repurchase"
                    ]
                },
                {
                    "Agent": "Product Development Agent",
                    "Tag": " Innovation",
                    "Strategy": f"**Product Redesign:** Based on negative feedback, redesign {product_name} with improved features. "
                               f"Address root causes, not just symptoms.",
                    "Action": [
                        f"✓ Redesign {product_name} with premium materials",
                        f"✓ Add warranty/guarantee sticker on {product_name}",
                        "✓ Include care instructions & durability tips",
                        "✓ Create variant with extended lifespan"
                    ]
                },
                {
                    "Agent": "Analytics Agent",
                    "Tag": " Tracking",
                    "Strategy": f"**Monitor Sentiment Shift:** Track how reviews improve after implementing changes to {product_name}. "
                               f"Measure success with before-after sentiment scores.",
                    "Action": [
                        f"✓ Track review sentiment monthly for {product_name}",
                        "✓ Monitor repeat purchase rate",
                        "✓ Measure response time effectiveness",
                        "✓ Compare with competitor {product_name} alternatives"
                    ]
                }
            ]
            
            for strategy in negative_strategies:
                st.markdown(f"""
                <div class="strategy-box">
                    <div class="agent-badge">{strategy['Agent']}</div>
                    <span style="background:#1e3a5f;color:#93c5fd;border-radius:20px;
                        padding:2px 10px;font-size:0.75rem;font-weight:600;margin-left:6px;">{strategy['Tag']}</span>
                    <p style="margin-top:10px;line-height:1.6;"><strong>{strategy['Strategy']}</strong></p>
                    <div style="background:#0f172a;border-left:3px solid #f87171;padding:10px;margin-top:8px;border-radius:5px;">
                """, unsafe_allow_html=True)
                for action in strategy['Action']:
                    st.markdown(f"**{action}**")
                st.markdown("</div>", unsafe_allow_html=True)
        
        elif sentiment == "Positive Review":
            st.markdown(f'<div class="section-title"> Maximizing Success: {product_name}</div>', 
                       unsafe_allow_html=True)
            
            positive_strategies = [
                {
                    "Agent": "Growth Strategy Agent",
                    "Tag": "Acceleration",
                    "Strategy": f"**Scale Sales:** {product_name} is loved by customers! Expand distribution, increase inventory, "
                               f"and launch aggressive marketing to capture more market share.",
                    "Action": [
                        f"✓ Increase production of {product_name} by 50%",
                        "✓ Expand to new e-commerce platforms (Amazon, Flipkart, etc.)",
                        "✓ Launch influencer partnerships for {product_name}",
                        "✓ Create bundle offers with complementary products"
                    ]
                },
                {
                    "Agent": "Premium Positioning Agent",
                    "Tag": " Value",
                    "Strategy": f"**Increase Price & Perception:** {product_name} has strong positive reviews - consider premium positioning. "
                               f"Raise price slightly while emphasizing quality and customer satisfaction.",
                    "Action": [
                        f"✓ Gradually increase {product_name} price by 10-15%",
                        f"✓ Highlight ' Customer Favorite' badge on {product_name}",
                        "✓ Create 'Premium Collection' line with {product_name}",
                        "✓ Add luxury packaging options (+₹100 premium)"
                    ]
                },
                {
                    "Agent": "Loyalty & Retention Agent",
                    "Tag": " Engagement",
                    "Strategy": f"**Build Brand Advocates:** Convert happy {product_name} customers into loyal brand ambassadors. "
                               f"Create referral programs, exclusive community, and rewards.",
                    "Action": [
                        f"✓ Launch '{product_name} Ambassador Program' - Refer & Earn",
                        f"✓ Offer 15% discount for every successful {product_name} referral",
                        "✓ Create VIP club for top {product_name} customers",
                        "✓ Send exclusive previews of new {product_name} variants"
                    ]
                },
                {
                    "Agent": "Product Extension Agent",
                    "Tag": " Innovation",
                    "Strategy": f"**Create Variants:** With {product_name} success, launch complementary variants and colors. "
                               f"Maximize revenue from existing customer base.",
                    "Action": [
                        f"✓ Launch 5 new colors of {product_name}",
                        f"✓ Create matching {product_name} accessories (dupatta, blouse, etc.)",
                        f"✓ Introduce {product_name} in different fabric weights (summer/winter)",
                        f"✓ Create kids' version of {product_name}"
                    ]
                },
                {
                    "Agent": "Competitive Advantage Agent",
                    "Tag": " Domination",
                    "Strategy": f"**Capture Competitor Customers:** Your {product_name} reviews beat competitors. Use this advantage "
                               f"to win over their dissatisfied customers.",
                    "Action": [
                        f"✓ Create comparison: '{product_name} vs competitors' (highlight positives)",
                        f"✓ Offer ' Switch to {product_name}' discount (20% for first purchase)",
                        "✓ Collect competitor customer emails & run targeted ads",
                        "✓ Highlight positive reviews vs competitor negative reviews"
                    ]
                }
            ]
            
            for strategy in positive_strategies:
                st.markdown(f"""
                <div class="strategy-box">
                    <div class="agent-badge">{strategy['Agent']}</div>
                    <span style="background:#065f46;color:#86efac;border-radius:20px;
                        padding:2px 10px;font-size:0.75rem;font-weight:600;margin-left:6px;">{strategy['Tag']}</span>
                    <p style="margin-top:10px;line-height:1.6;"><strong>{strategy['Strategy']}</strong></p>
                    <div style="background:#0f172a;border-left:3px solid #34d399;padding:10px;margin-top:8px;border-radius:5px;">
                """, unsafe_allow_html=True)
                for action in strategy['Action']:
                    st.markdown(f"**{action}**")
                st.markdown("</div>", unsafe_allow_html=True)
        
        elif sentiment == "Neutral Review":
            st.markdown(f'<div class="section-title"> Improving Neutral to Positive: {product_name}</div>', 
                       unsafe_allow_html=True)
            
            neutral_strategies = [
                {
                    "Agent": "Enhancement Agent",
                    "Tag": " Upgrade",
                    "Strategy": f"**Add Wow Factor:** {product_name} is fine but not outstanding. Add features that make it exceptional "
                               f"and memorable.",
                    "Action": [
                        f"✓ Add premium packaging to {product_name}",
                        f"✓ Include handwritten thank-you card with each {product_name}",
                        f"✓ Add surprise gift/sample in {product_name} package",
                        "✓ Create unboxing experience Instagram-worthy"
                    ]
                },
                {
                    "Agent": "Differentiation Agent",
                    "Tag": " Position",
                    "Strategy": f"**Unique Selling Point:** What makes {product_name} stand out? Create a unique story or feature "
                               f"that competitors don't have.",
                    "Action": [
                        f"✓ Share artisan story behind {product_name} creation",
                        f"✓ Add sustainability certification to {product_name}",
                        f"✓ Create limited edition version of {product_name}",
                        f"✓ Partner with local artists to design {product_name}"
                    ]
                },
                {
                    "Agent": "Customer Experience Agent",
                    "Tag": " Delight",
                    "Strategy": f"**Go Beyond Expectations:** Create moments of surprise and delight around {product_name} purchase. "
                               f"This converts neutral to positive sentiments.",
                    "Action": [
                        f"✓ Free alterations/customization for {product_name}",
                        f"✓ Video call consultation before {product_name} delivery",
                        f"✓ Personal styling tips for {product_name}",
                        f"✓ Video message from designer with each {product_name}"
                    ]
                },
                {
                    "Agent": "Value Enhancement Agent",
                    "Tag": " Deal",
                    "Strategy": f"**Improve Perceived Value:** Add bonuses, guarantees, or services that make {product_name} feel like "
                               f"unbeatable value.",
                    "Action": [
                        f"✓ Add 1-year money-back guarantee to {product_name}",
                        f"✓ Include free dry-clean voucher with {product_name}",
                        f"✓ Free repairs/adjustments for 1 year on {product_name}",
                        f"✓ Bundle {product_name} with free styling accessories"
                    ]
                },
                {
                    "Agent": "Review Catalyst Agent",
                    "Tag": " Social Proof",
                    "Strategy": f"**Encourage Reviews:** Neutral reviews don't help. Incentivize happy {product_name} customers to leave "
                               f"positive reviews.",
                    "Action": [
                        f"✓ Email follow-up 7 days after {product_name} delivery",
                        f"✓ Offer ₹200 discount for leaving positive review on {product_name}",
                        f"✓ Create Instagram hashtag #{{product_name}}Love campaign",
                        f"✓ Feature customer photos of {product_name} on your store"
                    ]
                }
            ]
            
            for strategy in neutral_strategies:
                st.markdown(f"""
                <div class="strategy-box">
                    <div class="agent-badge">{strategy['Agent']}</div>
                    <span style="background:#78350f;color:#fcd34d;border-radius:20px;
                        padding:2px 10px;font-size:0.75rem;font-weight:600;margin-left:6px;">{strategy['Tag']}</span>
                    <p style="margin-top:10px;line-height:1.6;"><strong>{strategy['Strategy']}</strong></p>
                    <div style="background:#0f172a;border-left:3px solid #f59e0b;padding:10px;margin-top:8px;border-radius:5px;">
                """, unsafe_allow_html=True)
                for action in strategy['Action']:
                    st.markdown(f"**{action}**")
                st.markdown("</div>", unsafe_allow_html=True)
        
        # ═══════════════════════════════════════════════════════════════════════════
        #  COMPETITOR COMPARISON (if enabled)
        # ═══════════════════════════════════════════════════════════════════════════
        
        if competitor_action:
            st.divider()
            st.markdown('<div class="section-title"> Competitive Strategy</div>', unsafe_allow_html=True)
            
            competitor_strategies = {
                "Negative Review": [
                    f"Capture Dissatisfied Competitors' Customers: Competitors with negative reviews = Your opportunity. "
                    f"Create targeted ads: 'Tired of [Competitor {product_name}]? Try ours - 4.8 rated'",
                    f"Highlight Your Advantage: Show why your {product_name} is better. Create comparison table highlighting "
                    f"superior quality, faster shipping, better customer service.",
                    f"Testimonial Campaign: Use positive customer testimonials from {product_name} buyers saying they switched "
                    f"from competitors."
                ],
                "Positive Review": [
                    f"Become Market Leader: Your {product_name} is winning. Aggressively compete for market share. "
                    f"Offer unique benefits competitors can't match.",
                    f"Dominate Search: Optimize SEO for '{product_name} best' / '{product_name} top rated' / '{product_name} reviews' - "
                    f"Own these keywords.",
                    f"Prevent Competitor Entry: Lock down supply chain, partner with top retailers, create exclusive varieties "
                    f"of {product_name}. Make it hard for competitors to compete."
                ],
                "Neutral Review": [
                    f"Balance the Field: Competitors have similar {product_name} ratings? You need differentiation. Create unique "
                    f"variants, exclusive designs, or premium service.",
                    f"Create Buzz: Make {product_name} trending. Use social media, influencers, events to generate excitement "
                    f"competitors can't easily replicate.",
                    f"First-Mover Advantage:** Before competitors improve their {product_name}, launch something innovative. "
                    f"Set new category standards."
                ]
            }
            
            for strategy in competitor_strategies.get(sentiment, []):
                st.markdown(f"""
                <div class="strategy-box" style="border-left:4px solid #7c3aed;">
                    {strategy}
                </div>""", unsafe_allow_html=True)
        
        # ═══════════════════════════════════════════════════════════════════════════
        #  ACTION PRIORITY & TIMELINE
        # ═══════════════════════════════════════════════════════════════════════════
        
        st.divider()
        st.markdown('<div class="section-title"> Implementation Timeline</div>', unsafe_allow_html=True)
        
        timeline_df = pd.DataFrame({
            "Phase": ["Week 1-2", "Week 3-4", "Month 2", "Month 3+"],
            "Action": [
                "Analyze feedback, Create strategy plan",
                "Implement quick wins, Launch campaigns",
                "Monitor results, Adjust strategy",
                "Scale successful initiatives"
            ],
            "Priority": ["🔴 High", "🔴 High", "🟡 Medium", "🟢 Low"]
        })
        
        st.dataframe(timeline_df, use_container_width=True, hide_index=True)
    
    else:
        st.info("👆 **Enter a product name above to generate personalized strategies!**")

