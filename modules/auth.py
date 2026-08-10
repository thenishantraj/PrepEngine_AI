import streamlit as st
import bcrypt
from database import get_connection

def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(password, hashed):
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def login_user(username, password):
    conn = get_connection()
    c = conn.cursor()
    c.execute('SELECT id, password_hash FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    conn.close()
    if row and check_password(password, row[1]):
        return row[0]
    return None

def register_user(username, password, target_role, preferred_companies):
    conn = get_connection()
    c = conn.cursor()
    try:
        c.execute('INSERT INTO users (username, password_hash, target_role, preferred_companies) VALUES (?, ?, ?, ?)',
                  (username, hash_password(password), target_role, preferred_companies))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()

def auth_ui():
    st.title("Welcome to PrepEngine AI 🚀")
    st.write("Your Enterprise-Level AI Placement & Adaptive Testing SaaS")
    
    tab1, tab2 = st.tabs(["Login", "Register"])
    
    with tab1:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submit = st.form_submit_button("Login")
            
            if submit:
                user_id = login_user(username, password)
                if user_id:
                    st.session_state['user_id'] = user_id
                    st.session_state['username'] = username
                    st.success("Logged in successfully!")
                    st.rerun()
                else:
                    st.error("Invalid credentials.")
                    
    with tab2:
        with st.form("register_form"):
            new_username = st.text_input("New Username")
            new_password = st.text_input("New Password", type="password")
            role = st.text_input("Target Role (e.g., SDE, Data Scientist)")
            companies = st.text_input("Preferred Companies (e.g., Google, TCS)")
            reg_submit = st.form_submit_button("Register")
            
            if reg_submit:
                if register_user(new_username, new_password, role, companies):
                    st.success("Registration successful! Please login.")
                else:
                    st.error("Username already exists or error occurred.")
