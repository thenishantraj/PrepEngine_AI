import streamlit as st

def show_landing(is_authenticated=True):
    st.markdown("""
        <div style='text-align: center; padding: 2rem;'>
            <h1 style='font-size: 3rem; background: -webkit-linear-gradient(#4F46E5, #10B981); -webkit-background-clip: text; -webkit-text-fill-color: transparent;'>
                PrepEngine AI Dashboard
            </h1>
            <p style='font-size: 1.2rem; color: gray;'>
                Master your skills with dynamically generated, real-world interview questions powered by Gemini AI.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("🧠 Adaptive Testing Engine")
        st.write("AI generates unseen questions customized to your target role.")
    with col2:
        st.success("📊 Deep Analytics")
        st.write("Track your progress across subjects, topics, and companies.")
    with col3:
        st.warning("💼 Resume Defense")
        st.write("Upload your resume and get cross-questioned exactly like a real interview.")
        
    st.divider()
    
    if is_authenticated:
        if st.button("🚀 Start New Test", type="primary", use_container_width=True):
            st.session_state['current_page'] = 'test_setup'
            st.rerun()
    else:
        if st.button("Login / Register to Get Started 🚀", type="primary", use_container_width=True):
            st.session_state['show_auth'] = True
            st.rerun()
