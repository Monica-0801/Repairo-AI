"""
Data handler module for storing and retrieving competitive intelligence data
"""
import csv
import os
from datetime import datetime

DATA_DIR = "data"

def ensure_data_files():
    """Create data files if they don't exist"""
    os.makedirs(DATA_DIR, exist_ok=True)
    
    # Create sales data file
    sales_file = os.path.join(DATA_DIR, "sales_data.csv")
    if not os.path.exists(sales_file):
        with open(sales_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['date', 'company', 'sales_amount', 'category', 'notes'])
    
    # Create competitor data file
    competitor_file = os.path.join(DATA_DIR, "competitor_data.csv")
    if not os.path.exists(competitor_file):
        with open(competitor_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['date', 'competitor_name', 'metric', 'value', 'source'])
    
    # Create market trends file
    trends_file = os.path.join(DATA_DIR, "market_trends.csv")
    if not os.path.exists(trends_file):
        with open(trends_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['date', 'category', 'trend_index', 'demand_level', 'notes'])

def add_sales_data(company, sales_amount, category, notes=""):
    """Add sales data entry (limit to 50)"""
    ensure_data_files()
    sales_file = os.path.join(DATA_DIR, "sales_data.csv")
    
    try:
        # Count existing entries
        with open(sales_file, 'r') as f:
            count = len(f.readlines()) - 1
        
        if count >= 50:
            return False, "Sales data limit reached (50 entries max)"
        
        # Add new entry
        with open(sales_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                company,
                sales_amount,
                category,
                notes
            ])
        return True, "Sales data added successfully"
    except Exception as e:
        return False, f"Error adding sales data: {str(e)}"

def add_competitor_data(competitor_name, metric, value, source=""):
    """Add competitor data entry (limit to 50)"""
    ensure_data_files()
    competitor_file = os.path.join(DATA_DIR, "competitor_data.csv")
    
    try:
        # Count existing entries
        with open(competitor_file, 'r') as f:
            count = len(f.readlines()) - 1
        
        if count >= 50:
            return False, "Competitor data limit reached (50 entries max)"
        
        # Add new entry
        with open(competitor_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                competitor_name,
                metric,
                value,
                source
            ])
        return True, "Competitor data added successfully"
    except Exception as e:
        return False, f"Error adding competitor data: {str(e)}"

def add_trend_data(category, trend_index, demand_level, notes=""):
    """Add market trend data (limit to 50)"""
    ensure_data_files()
    trends_file = os.path.join(DATA_DIR, "market_trends.csv")
    
    try:
        # Count existing entries
        with open(trends_file, 'r') as f:
            count = len(f.readlines()) - 1
        
        if count >= 50:
            return False, "Market trends limit reached (50 entries max)"
        
        # Add new entry
        with open(trends_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                category,
                trend_index,
                demand_level,
                notes
            ])
        return True, "Trend data added successfully"
    except Exception as e:
        return False, f"Error adding trend data: {str(e)}"

def get_sales_data():
    """Retrieve all sales data"""
    ensure_data_files()
    sales_file = os.path.join(DATA_DIR, "sales_data.csv")
    data = []
    
    try:
        with open(sales_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row:
                    data.append(row)
    except Exception as e:
        pass
    
    return data

def get_competitor_data():
    """Retrieve all competitor data"""
    ensure_data_files()
    competitor_file = os.path.join(DATA_DIR, "competitor_data.csv")
    data = []
    
    try:
        with open(competitor_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row:
                    data.append(row)
    except Exception as e:
        pass
    
    return data

def get_trend_data():
    """Retrieve all market trend data"""
    ensure_data_files()
    trends_file = os.path.join(DATA_DIR, "market_trends.csv")
    data = []
    
    try:
        with open(trends_file, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row:
                    data.append(row)
    except Exception as e:
        pass
    
    return data

def get_data_counts():
    """Get count of stored data entries"""
    ensure_data_files()
    counts = {}
    
    for file_name in ['sales_data.csv', 'competitor_data.csv', 'market_trends.csv']:
        file_path = os.path.join(DATA_DIR, file_name)
        try:
            with open(file_path, 'r') as f:
                counts[file_name.replace('.csv', '')] = len(f.readlines()) - 1
        except:
            counts[file_name.replace('.csv', '')] = 0
    
    return counts
