"""
Main Streamlit Application - Competitive Intelligence System for E-Commerce
With Authentication, Registration, and Modular Pages
"""
import streamlit as st
from config import PAGE_TITLE, PAGE_ICON, CUSTOM_CSS
from utils.auth import (
    register_user, verify_login, ensure_users_file, get_user_count
)
from utils.data_handler import ensure_data_files, get_data_counts
from pages import dashboard, review_analysis, market_intelligence, pricing_agent, strategy_recommendations, content_generator

# ═══════════════════════════════════════════════════════════════════════════
#  PAGE CONFIG
# ═══════════════════════════════════════════════════════════════════════════

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Ensure data files exist
ensure_users_file()
ensure_data_files()

# ═══════════════════════════════════════════════════════════════════════════
#  SESSION STATE MANAGEMENT
# ═══════════════════════════════════════════════════════════════════════════

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.email = None
    st.session_state.company = None
    st.session_state.current_page = "Dashboard"

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "login"  # login or register


# ═══════════════════════════════════════════════════════════════════════════
#  AUTHENTICATION UI
# ═══════════════════════════════════════════════════════════════════════════

def show_registration_page():
    """Display Registration Form"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="auth-container">
            <div class="auth-title">🛒 Create Account</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### Register for CI System")
        
        with st.form("registration_form"):
            username = st.text_input(
                "Username",
                placeholder="Choose a unique username",
                help="3-20 characters, alphanumeric only"
            )
            email = st.text_input(
                "Email",
                placeholder="your@email.com",
                help="We'll never share your email"
            )
            company = st.text_input(
                "Company Name",
                placeholder="Your Company Name",
                help="Required for dashboard context"
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Min 6 characters",
                help="Use a strong password"
            )
            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Repeat your password"
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                submitted = st.form_submit_button("📝 Register", use_container_width=True)
            
            with col2:
                back = st.form_submit_button("← Back to Login", use_container_width=True)
            
            if back:
                st.session_state.auth_mode = "login"
                st.rerun()
            
            if submitted:
                # Validation
                if not username or len(username) < 3:
                    st.error("❌ Username must be at least 3 characters")
                elif not email or "@" not in email:
                    st.error("❌ Please enter a valid email")
                elif not company:
                    st.error("❌ Company name is required")
                elif not password or len(password) < 6:
                    st.error("❌ Password must be at least 6 characters")
                elif password != confirm_password:
                    st.error("❌ Passwords don't match")
                else:
                    # Attempt registration
                    success, message = register_user(username, email, password, company)
                    if success:
                        st.success(f"✅ {message}")
                        st.balloons()
                        st.session_state.auth_mode = "login"
                        st.info("Now log in with your credentials")
                        st.rerun()
                    else:
                        st.error(f"❌ {message}")
        
        # Show user count
        user_count = get_user_count()
        st.caption(f"👥 {user_count}/50 users registered")

def show_login_page():
    """Display Login Form"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="auth-container">
            <div class="auth-title">🛒 Competitive Intelligence</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### E-Commerce Analytics Platform")
        
        with st.form("login_form"):
            username = st.text_input(
                "Username",
                placeholder="Enter your username"
            )
            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                submitted = st.form_submit_button("🔓 Login", use_container_width=True)
            
            with col2:
                register = st.form_submit_button("📝 Create Account", use_container_width=True)
            
            if register:
                st.session_state.auth_mode = "register"
                st.rerun()
            
            if submitted:
                if not username or not password:
                    st.error("❌ Please enter both username and password")
                else:
                    success, user_data = verify_login(username, password)
                    if success:
                        st.session_state.authenticated = True
                        st.session_state.username = username
                        st.session_state.email = user_data.get('email')
                        st.session_state.company = user_data.get('company')
                        st.success(f"✅ Welcome {username}!")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("❌ Invalid username or password")
        
        # Show user count
        user_count = get_user_count()
        st.caption(f"👥 {user_count}/50 users registered")

# ═══════════════════════════════════════════════════════════════════════════
#  MAIN APP - AUTHENTICATED
# ═══════════════════════════════════════════════════════════════════════════

def show_dashboard():
    """Display authenticated dashboard"""
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/artificial-intelligence.png", width=60)
        st.markdown(f"**👤 {st.session_state.username}**")
        st.caption(f"🏢 {st.session_state.company}")
        st.divider()
        
        # Navigation - Clean sidebar without duplicate names
        st.markdown("**📊 Pages**")
        st.session_state.current_page = st.selectbox(
            "Select Page",
            ["Dashboard",
             "Review Analysis",
             "Market Intelligence",
             "Pricing Agent",
             "Strategy",
             "Content Generator"],
            index=["Dashboard", "Review Analysis", "Market Intelligence", "Pricing Agent", "Strategy", "Content Generator"].index(st.session_state.current_page),
            label_visibility="collapsed",
            key="page_nav"
        )
        
        st.divider()
        
        # Data stats
        data_counts = get_data_counts()
        st.markdown("** Data Statistics**")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Sales", f"{data_counts.get('sales_data', 0) or 0}/50")
        with col2:
            st.metric("Competitors", f"{data_counts.get('competitor_data', 0) or 0}/50")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Trends", f"{data_counts.get('market_trends', 0) or 0}/50")
        with col2:
            st.metric("Users", f"{get_user_count()}/50")
        
        st.divider()
        
        # Logout
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.username = None
            st.session_state.email = None
            st.session_state.company = None
            st.rerun()
    
    # Page routing
    if st.session_state.current_page == "Dashboard":
        dashboard.render()
    elif st.session_state.current_page == "Review Analysis":
        review_analysis.render()
    elif st.session_state.current_page == "Market Intelligence":
        market_intelligence.render()
    elif st.session_state.current_page == "Pricing Agent":
        pricing_agent.render()
    elif st.session_state.current_page == "Strategy":
        strategy_recommendations.render()
    elif st.session_state.current_page == "Content Generator":
        content_generator.render()

# ═══════════════════════════════════════════════════════════════════════════
#  MAIN ROUTER
# ═══════════════════════════════════════════════════════════════════════════

if st.session_state.authenticated:
    show_dashboard()
else:
    if st.session_state.auth_mode == "register":
        show_registration_page()
    else:
        show_login_page()
