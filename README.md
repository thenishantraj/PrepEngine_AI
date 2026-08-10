# 🚀 PrepEngine AI - Enterprise-Level Placement & Adaptive Testing SaaS

**PrepEngine AI** is a production-ready, interactive AI placement and adaptive testing SaaS platform. Powered by Google's Gemini 2.5 Flash and Google Search Grounding, it synthesizes unique, highly-challenging, real-time interview questions precisely benchmarked for specific target companies (FAANG, Indian MNCs, Startups, GATE). 

The platform features an ultra-slick, modern glassmorphism UI, granular subject-topic filtering, deep performance analytics, and automated PDF report generation.

## ✨ Features
- **🧠 Dynamic AI Question Synthesis:** Generates completely unseen theoretical, scenario-based, and coding logic questions via Gemini API.
- **🌐 Real-Time Google Search Grounding:** Leverages Google Search directly inside the LLM prompt to pull real-world constraints, exact patterns asked by companies, and recent tech interview trends.
- **📚 Exhaustive Topic Matrix:** Deep hierarchical filter system covering:
  - Core CS (OS, Networking, DBMS)
  - Languages & Frameworks (Python, C++, Java, Django, FastAPI)
  - System Design (LLD, HLD, Distributed Systems)
  - AI/ML Spectrum (LLMs, RAG, LoRA, Agentic AI)
  - DSA (Arrays to CP Topics)
  - Mass Recruiter & Company Specific Mock Rounds
- **📊 Deep Analytics Dashboard:** Interactive Plotly charts tracking score progression over time, history logs, and time-spent analysis.
- **📄 Instant PDF Reporting:** One-click download of a detailed PDF report containing the test summary, ideal answers, and personalized AI feedback using `fpdf2`.
- **🔐 Secure Authentication:** Local SQLite session management with `bcrypt` password hashing.
- **🌓 High-Contrast Accessible UI:** Beautifully crafted Streamlit frontend with custom CSS for 100% readability across Light/Dark modes.

## 🛠️ Tech Stack
- **Frontend / Framework:** [Streamlit](https://streamlit.io/)
- **AI Engine:** Google Gemini API (`gemini-2.5-flash`) via `google-genai` SDK
- **Database:** SQLite3
- **Data Viz:** Pandas & Plotly Express
- **PDF Export:** fpdf2
- **Authentication:** bcrypt

## 🚀 Quick Start (Local Deployment)

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/PrepEngine-AI.git
cd PrepEngine-AI
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Rename the `.env.example` file to `.env` and add your Gemini API Key:
```env
GEMINI_API_KEY=your_actual_gemini_api_key_here
```

### 5. Run the Application
```bash
streamlit run app.py
```
The app will automatically initialize the `prepengine.db` SQLite database and open in your browser at `http://localhost:8501`.

## ☁️ Deploying to Streamlit Community Cloud
1. Push this repository to your GitHub account.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Click **Deploy an App** and select your repository and `app.py` as the main file path.
4. Under **Advanced Settings**, paste your `GEMINI_API_KEY` into the Secrets section.
5. Click **Deploy!**

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page.

## 📝 License
This project is [MIT](LICENSE) licensed.
