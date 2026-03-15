# 🛒 Competitive Intelligence System - Hackathon Edition

A professional Streamlit application for E-Commerce competitive intelligence with **User Authentication**, **Data Storage**, and **Modular Architecture**.

## 🎯 Features

### ✅ Authentication & Registration
- **User Registration** with email validation
- **Secure Login** system using SHA256 hashing
- **Session Management** for authenticated users
- **Maximum 50 users** supported for hackathon demo

### 📊 Dashboard Pages
1. **Executive Dashboard** - Real-time KPIs and sales comparison
2. **Review Analysis Agent** - Client vs competitor sentiment analysis
3. **Market Intelligence Agent** - Trend detection and seasonal forecasting
4. **Pricing Agent** - Competitor pricing analysis and recommendations
5. **Strategy Recommendations** - AI-generated strategic actions
6. **Content Generator** - Marketing content generator for social platforms

### 💾 Data Storage
- **Users Database (CSV)** - User credentials stored in `data/users.csv` (up to 50 users)
- **Sales Data (CSV)** - Competitive sales metrics in `data/sales_data.csv`
- **Competitor Data (CSV)** - Competitor metrics in `data/competitor_data.csv`
- **Market Trends (CSV)** - Trend data in `data/market_trends.csv`
- Each data file supports up to **50 records**

### 🏗️ Clean Architecture
```
competitive-intel/
├── app.py                      # Main entry point with auth
├── config.py                   # Configuration & theme colors
├── requirements.txt            # Dependencies
├── data/                       # CSV data storage
│   ├── users.csv              # User credentials (50 max)
│   ├── sales_data.csv         # Sales records (50 max)
│   ├── competitor_data.csv    # Competitor info (50 max)
│   └── market_trends.csv      # Trend data (50 max)
├── utils/                      # Utility modules
│   ├── auth.py                # Authentication logic
│   └── data_handler.py        # CSV data management
└── pages/                      # Page modules
    ├── dashboard.py           # Executive dashboard
    ├── review_analysis.py     # Review analysis page
    ├── market_intelligence.py # Market trends page
    ├── pricing_agent.py       # Pricing analysis page
    ├── strategy_recommendations.py
    └── content_generator.py   # Content generator page
```

## 🚀 Setup & Installation

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 🔐 How to Use

### First Time Users
1. Click **"📝 Create Account"** on the login page
2. Fill in:
   - **Username** (min 3 characters)
   - **Email** (valid email format)
   - **Company Name** (for dashboard context)
   - **Password** (min 6 characters)
3. Click **"📝 Register"**
4. Now log in with your credentials

### Returning Users
1. Enter your **Username** and **Password** on the login page
2. Click **"🔓 Login"**
3. Access all dashboard pages

### Dashboard Navigation
After login, use the **sidebar** to navigate:
- 📊 **Dashboard** - View executive KPIs and sales charts
- 🔍 **Review Analysis** - Analyze customer reviews
- 📈 **Market Intelligence** - See trend forecasts
- 💰 **Pricing Agent** - Compare competitor prices
- 🎯 **Strategy** - Get strategic recommendations
- ✍️ **Content Generator** - Generate social media content

## 📊 Data Management

### Adding Data
The system includes sample data for demonstration. To add your own:

```python
from utils.data_handler import (
    add_sales_data, 
    add_competitor_data, 
    add_trend_data
)

# Example: Add sales data
success, msg = add_sales_data(
    company="Your Company",
    sales_amount=50000,
    category="Electronics",
    notes="Q1 2026 sales"
)

# Example: Add competitor data
success, msg = add_competitor_data(
    competitor_name="Competitor A",
    metric="Q1 Revenue",
    value="₹75L",
    source="Market Analysis"
)
```

### Viewing Data Statistics
The sidebar shows real-time data counts:
- Sales Records (0-50)
- Competitor Records (0-50)
- Trend Records (0-50)
- Total Users (0-50)

## 🎨 Theme & Customization

### Colors
- **Primary:** Purple (#7c3aed)
- **Success:** Green (#34d399)
- **Warning:** Amber (#f59e0b)
- **Neutral:** Slate (#94a3b8)

### Modify Colors in `config.py`
```python
COLOR_PRIMARY = "#7c3aed"      # Change primary color
COLOR_SUCCESS = "#34d399"      # Change success color
```

## 📱 Tech Stack

- **Frontend:**  Streamlit 1.31+
- **Data:** Pandas 2.0+
- **Visualization:** Plotly 5.17+
- **Security:** SHA256 password hashing
- **Storage:** CSV files (lightweight, portable)

## 🔒 Security Features

- ✅ Password hashing (SHA256)
- ✅ Session-based authentication
- ✅ User registration validation
- ✅ Rate limiting (50 user max for hackathon)
- ✅ Email validation

## 📝 Sample Credentials (for testing)

After first registration, use your own credentials. Example:
- Username: `demo`
- Password: `demo123456`
- Company: `Demo Corporation`

## 🚨 Common Issues

### Issue: "ModuleNotFoundError"
**Solution:** Make sure you're in the project directory and virtual environment is activated.

### Issue: Deprecation Warning about `use_container_width`
**Solution:** This is a Streamlit library deprecation warning - it doesn't affect functionality. Will be auto-fixed in future versions.

### Issue: "CSVfile not found"
**Solution:** The system auto-creates CSV files on first run in the `data/` folder.

## 📚 Adding New Pages

1. Create a new file in `pages/` folder (e.g., `my_page.py`)
2. Add a `render()` function:
```python
def render():
    st.title("My New Page")
    st.write("Page content here")
```
3. Import in `app.py`:
```python
from pages import my_page
```
4. Add to navigation in `show_dashboard()`:
```python
elif page == "My Page":
    my_page.render()
```

## 🎓 For Hackathon Judges

### Key Features to Demonstrate
1. **Authentication Flow:** Register → Login → Dashboard
2. **Modular Architecture:** Clean separation of concerns
3. **Data Persistence:** CSV-based data storage (up to 50 records per file)
4. **Professional UI:** Dark theme with Plotly charts
5. **Complete Analytics:** 6 different dashboard pages with insights

### Time-Saving Tips
- Use demo account for quick testing
- Sample data is pre-loaded for immediate visualization
- All pages are fully functional - navigate freely

## 📞 Support

For questions or issues, check:
- Console output for error messages
- `data/` folder for CSV files
- `config.py` for theme customization

---

**Made for Hackathon Competition** 🏆
Built with ❤️ for competitive intelligence
