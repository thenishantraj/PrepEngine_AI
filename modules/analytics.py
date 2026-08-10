import streamlit as st
import pandas as pd
import plotly.express as px
from database import get_connection

def load_analytics_data(user_id):
    conn = get_connection()
    df = pd.read_sql_query(f"SELECT * FROM tests_history WHERE user_id = {user_id}", conn)
    conn.close()
    return df

def analytics_ui():
    st.header("Performance Analytics 📊")
    
    df = load_analytics_data(st.session_state['user_id'])
    
    if df.empty:
        st.info("No test history found. Take a test to see your analytics!")
        return
        
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Tests Taken", len(df))
    with col2:
        avg_score = df['score'].mean()
        st.metric("Average Score", f"{avg_score:.2f}/10")
        
    st.subheader("Score Progression")
    fig = px.line(df, x='timestamp', y='score', markers=True, title="Score Over Time")
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("Recent Tests")
    st.dataframe(df[['timestamp', 'filters', 'score', 'duration']].tail(5))
