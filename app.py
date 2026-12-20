import streamlit as st
import os
from config import PAGE_TITLE, PAGE_ICON, LAYOUT
from modules.auth import auth_ui
from modules.landing import show_landing
from modules.test_engine import test_setup_ui, active_test_ui, test_results_ui
from modules.analytics import analytics_ui

st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout=LAYOUT)

# Load CSS
try:
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except Exception:
    pass

def main():
    if 'user_id' not in st.session_state:
        if not st.session_state.get('show_auth', False):
            show_landing(is_authenticated=False)
        else:
            auth_ui()
            if st.button("← Back to Home"):
                st.session_state['show_auth'] = False
                st.rerun()
    else:
        # Sidebar navigation
        with st.sidebar:
            st.title(f"Hi, {st.session_state['username']}")
            page = st.radio("Navigation", ["Dashboard", "Take Test", "Analytics"])
            if st.button("Logout"):
                st.session_state.clear()
                st.rerun()
                
        # Simple routing
        if page == "Dashboard":
            if st.session_state.get('current_page') == 'test_setup':
                test_setup_ui()
            elif st.session_state.get('current_page') == 'test_active':
                active_test_ui()
            elif st.session_state.get('current_page') == 'test_results':
                test_results_ui()
            else:
                show_landing()
        elif page == "Take Test":
            st.session_state['current_page'] = 'test_setup'
            test_setup_ui()
        elif page == "Analytics":
            analytics_ui()

if __name__ == "__main__":
    main()
