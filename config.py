"""
Configuration and shared constants
"""

# Page config
PAGE_TITLE = "Competitive Intelligence System"
PAGE_ICON = "🛒"

# Color scheme
COLOR_PRIMARY = "#7c3aed"
COLOR_SUCCESS = "#34d399"
COLOR_WARNING = "#f59e0b"
COLOR_ERROR = "#f87171"
COLOR_NEUTRAL = "#94a3b8"

# Theme colors
DARK_BG = "#0f172a"
CARD_BG = "#1e1e2e"
SECONDARY_BG = "#1e293b"
TEXT_PRIMARY = "#e2e8f0"
TEXT_SECONDARY = "#94a3b8"

# CSS Styles
CUSTOM_CSS = """
<style>
    .kpi-card {
        background: linear-gradient(135deg, #1e1e2e, #2a2a3e);
        border-radius: 12px;
        padding: 20px 24px;
        border-left: 4px solid #7c3aed;
        color: white;
    }
    .kpi-value { font-size: 2rem; font-weight: 700; color: #a78bfa; }
    .kpi-label { font-size: 0.85rem; color: #94a3b8; margin-top: 4px; }
    .kpi-delta { font-size: 0.8rem; margin-top: 6px; }
    .positive { color: #34d399; }
    .negative { color: #f87171; }
    .section-title {
        font-size: 1.3rem; font-weight: 700;
        border-left: 4px solid #7c3aed;
        padding-left: 10px; margin: 20px 0 10px;
    }
    .strategy-box {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 10px;
        color: #e2e8f0;
    }
    .agent-badge {
        display: inline-block;
        background: #7c3aed22;
        color: #a78bfa;
        border: 1px solid #7c3aed55;
        border-radius: 20px;
        padding: 2px 12px;
        font-size: 0.75rem;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .auth-container {
        max-width: 450px;
        margin: 50px auto;
        background: linear-gradient(135deg, #1e1e2e 0%, #2a2a3e 100%);
        padding: 40px;
        border-radius: 15px;
        border: 2px solid #7c3aed;
    }
    .auth-title {
        text-align: center;
        color: #a78bfa;
        margin-bottom: 30px;
        font-size: 2rem;
        font-weight: 700;
    }
</style>
"""

# Sample data for dashboard
SAMPLE_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                 "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
