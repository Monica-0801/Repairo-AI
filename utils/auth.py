"""
Authentication module for user registration and login
"""
import csv
import os
import hashlib
from datetime import datetime

USERS_CSV = "data/users.csv"

def ensure_users_file():
    """Create users.csv if it doesn't exist"""
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(USERS_CSV):
        with open(USERS_CSV, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['username', 'email', 'password_hash', 'created_at', 'company'])

def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def user_exists(username):
    """Check if user already exists"""
    ensure_users_file()
    try:
        with open(USERS_CSV, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row and row.get('username') == username:
                    return True
    except FileNotFoundError:
        pass
    return False

def email_exists(email):
    """Check if email already registered"""
    ensure_users_file()
    try:
        with open(USERS_CSV, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row and row.get('email') == email:
                    return True
    except FileNotFoundError:
        pass
    return False

def register_user(username, email, password, company):
    """Register a new user"""
    ensure_users_file()
    
    if user_exists(username):
        return False, "Username already exists"
    
    if email_exists(email):
        return False, "Email already registered"
    
    # Count current users
    user_count = 0
    try:
        with open(USERS_CSV, 'r') as f:
            user_count = len(f.readlines()) - 1  # Exclude header
    except FileNotFoundError:
        pass
    
    if user_count >= 50:
        return False, "Registration limit reached (50 users max)"
    
    # Add new user
    try:
        with open(USERS_CSV, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([
                username,
                email,
                hash_password(password),
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                company
            ])
        return True, "Registration successful! You can now login."
    except Exception as e:
        return False, f"Error during registration: {str(e)}"

def verify_login(username, password):
    """Verify user credentials"""
    ensure_users_file()
    password_hash = hash_password(password)
    
    try:
        with open(USERS_CSV, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row and row.get('username') == username:
                    if row.get('password_hash') == password_hash:
                        return True, row
                    else:
                        return False, None
        return False, None
    except FileNotFoundError:
        return False, None

def get_user_count():
    """Get total number of registered users"""
    ensure_users_file()
    try:
        with open(USERS_CSV, 'r') as f:
            return len(f.readlines()) - 1  # Exclude header
    except FileNotFoundError:
        return 0
