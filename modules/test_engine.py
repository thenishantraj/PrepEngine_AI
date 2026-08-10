import streamlit as st
import time
from modules.ai_generator import generate_question, evaluate_answer
from modules.pdf_exporter import generate_pdf_report
from database import get_connection

# Define the exhaustive Subject & Topic matrix
TOPIC_MATRIX = {
    "Core CS": [
        "Operating Systems",
        "Computer Networks",
        "DBMS & SQL (Query Optimization, EXPLAIN plans)",
        "DBMS & SQL (Indexing, B-Trees)",
        "DBMS & SQL (ACID, Transactions)"
    ],
    "Languages & Frameworks": [
        "Python (Asyncio, Generators, Decorators)",
        "C++ (Memory, STL)",
        "Java (Collections, Multithreading)",
        "FastAPI",
        "Django & DRF",
        "REST APIs Design"
    ],
    "System Design": [
        "LLD (SOLID principles, OOP patterns)",
        "HLD (Microservices, Kafka, Message Queues)",
        "HLD (Caching, Load Balancers, Distributed Systems)"
    ],
    "AI / ML Spectrum": [
        "Machine Learning (Algorithms, Trees)",
        "Deep Learning & CNNs",
        "NLP & Tokenization",
        "LLMs & RAG",
        "LoRA Fine-Tuning & Quantization",
        "Vector DBs",
        "Agentic AI (CrewAI, Multi-agent)"
    ],
    "DSA": [
        "Arrays & Strings",
        "Linked Lists",
        "Stacks & Queues",
        "Trees & Graphs",
        "Dynamic Programming",
        "Advanced CP (Centroid Decomposition, Segment Trees)",
        "Topics 1 to 40 Combined Assessment"
    ],
    "Mass Recruiter & Company Specific": [
        "TCS NQT",
        "Product SDE (FAANG/Unicorn)",
        "GATE CS Mock",
        "Behavioral (STAR Method)",
        "Resume Cross-Questioning (Simulated)"
    ]
}

def save_test_result(user_id, filters, question_data, user_answer, eval_data, duration):
    conn = get_connection()
    c = conn.cursor()
    score = eval_data.get('score_out_of_10', 0)
    
    c.execute('''
        INSERT INTO tests_history (user_id, filters, score, total_marks, duration)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, filters, score, 10, duration))
    
    test_id = c.lastrowid
    
    c.execute('''
        INSERT INTO test_details (test_id, question, user_answer, correct_answer, feedback, score_breakdown, time_spent)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (test_id, question_data.get('question_text', ''), user_answer, question_data.get('ideal_answer_outline', ''), 
          eval_data.get('feedback', ''), score, duration))
    
    conn.commit()
    conn.close()
    return test_id

def test_setup_ui():
    st.header("Configure Your Assessment")
    
    with st.form("test_config"):
        subject = st.selectbox("Select Subject Domain", list(TOPIC_MATRIX.keys()))
        topic = st.selectbox("Select Specific Topic", TOPIC_MATRIX[subject])
        company = st.text_input("Target Company / Level (e.g., Google, TCS, Startup, GATE)", value="TCS")
        
        start_btn = st.form_submit_button("Generate & Start Test")
        
        if start_btn:
            with st.spinner(f"Gemini is synthesizing a unique question for {company}..."):
                role = st.session_state.get('role', 'Software Engineer')
                q_data = generate_question(subject, topic, role, company)
                st.session_state['current_q'] = q_data
                st.session_state['test_filters'] = f"{subject} - {topic} - {company}"
                st.session_state['test_start_time'] = time.time()
                st.session_state['current_page'] = 'test_active'
                st.rerun()

def active_test_ui():
    st.header("Live Assessment")
    q_data = st.session_state.get('current_q')
    
    if not q_data:
        st.error("No question found.")
        return
        
    st.markdown(f"### {q_data.get('question_text', '')}")
    st.info(f"Type: {q_data.get('question_type', 'Theory').upper()}")
    
    user_answer = st.text_area("Your Answer / Code", height=300, placeholder="Write your response here...")
    
    if st.button("Submit Answer", type="primary"):
        duration = round(time.time() - st.session_state['test_start_time'], 2)
        
        with st.spinner("AI is evaluating your response..."):
            eval_data = evaluate_answer(q_data.get('question_text', ''), user_answer, q_data.get('ideal_answer_outline', ''))
            
            test_id = save_test_result(st.session_state['user_id'], st.session_state['test_filters'], 
                             q_data, user_answer, eval_data, f"{duration}s")
            
            st.session_state['last_eval'] = eval_data
            st.session_state['last_test_id'] = test_id
            st.session_state['current_page'] = 'test_results'
            st.rerun()

def test_results_ui():
    st.header("Evaluation Results")
    eval_data = st.session_state.get('last_eval', {})
    
    score = eval_data.get('score_out_of_10', 0)
    st.metric("Score", f"{score}/10")
    
    st.subheader("Feedback")
    st.write(eval_data.get('feedback', 'No feedback'))
    
    st.subheader("Recommendations")
    st.write(eval_data.get('recommendations', 'None'))
    
    test_id = st.session_state.get('last_test_id', 0)
    if test_id:
        report_data = {
            "Test ID": test_id,
            "Filters": st.session_state.get('test_filters', ''),
            "Score": f"{score}/10",
            "Feedback": eval_data.get('feedback', 'No feedback'),
            "Recommendations": eval_data.get('recommendations', 'None')
        }
        try:
            pdf_path = generate_pdf_report(test_id, report_data)
            with open(pdf_path, "rb") as pdf_file:
                st.download_button(
                    label="📥 Download PDF Report",
                    data=pdf_file,
                    file_name=f"prepengine_report_{test_id}.pdf",
                    mime="application/pdf",
                )
        except Exception as e:
            st.error(f"Error generating PDF: {e}")
            
    st.write("") # Spacer
    if st.button("Return to Dashboard", type="primary"):
        st.session_state['current_page'] = 'landing'
        st.rerun()
