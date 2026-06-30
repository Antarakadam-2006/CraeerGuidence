import streamlit as st
from openai import OpenAI
from PyPDF2 import PdfReader

# Configure Groq (using OpenAI-compatible client)
client = OpenAI(
    api_key=st.secrets["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

# Helper function
def ask_ai(prompt):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# Page Configuration
st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)

# Sidebar Navigation
st.sidebar.image("https://img.icons8.com/fluency/96/rocket.png", width=60)
st.sidebar.title("CareerPilot AI")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigate",
    ["🏠 Home", "📄 Resume Analyzer", "🗺️ Career Roadmap", "🎤 Interview Practice"]
)

# HOME PAGE
if page == "🏠 Home":
    st.markdown("""
        <style>
        .hero {
            background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
            padding: 60px;
            border-radius: 20px;
            text-align: center;
            color: white;
            margin-bottom: 30px;
        }
        .hero h1 { font-size: 3rem; margin-bottom: 10px; }
        .hero p { font-size: 1.2rem; color: #a0aec0; }
        .feature-box {
            background: #1a1a2e;
            border: 1px solid #0f3460;
            border-radius: 15px;
            padding: 25px;
            text-align: center;
            color: white;
            height: 100%;
        }
        .feature-box h3 { color: #e94560; }
        </style>
        <div class="hero">
            <h1>🚀 CareerPilot AI</h1>
            <p>Your personal AI-powered career advisor</p>
            <p>Analyze resumes · Build roadmaps · Ace interviews</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="feature-box">
            <h3>📄 Resume Analyzer</h3>
            <p>Upload your resume and get ATS score, skill gaps, strengths and improvement tips instantly.</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="feature-box">
            <h3>🗺️ Career Roadmap</h3>
            <p>Enter your dream job and get a personalized 6-month roadmap with courses and projects.</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="feature-box">
            <h3>🎤 Interview Practice</h3>
            <p>Get role-specific technical, HR and scenario based interview questions to prepare better.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
        <div style='text-align:center; color:#a0aec0; font-size:0.9rem;'>
            Built with Groq AI · Made for students and job seekers
        </div>
    """, unsafe_allow_html=True)

# RESUME ANALYZER
elif page == "📄 Resume Analyzer":
    st.title("📄 Resume Analyzer")
    st.write("Upload your resume and our AI will analyze it completely.")
    st.markdown("---")

    uploaded_file = st.file_uploader("Upload your Resume (PDF only)", type=["pdf"])

    if uploaded_file is not None:
        reader = PdfReader(uploaded_file)
        resume_text = ""
        for pdf_page in reader.pages:
            text = pdf_page.extract_text()
            if text:
                resume_text += text

        st.success("✅ Resume uploaded successfully!")

        if st.button("🔍 Analyze My Resume", use_container_width=True):
            with st.spinner("Analyzing your resume..."):
                try:
                    prompt = f"""
                    You are an expert resume reviewer and career coach.
                    Analyze this resume and give a detailed report with these sections:
                    1. ATS Score (out of 100) with reason
                    2. Skills Found
                    3. Key Strengths
                    4. Weaknesses / Areas to Improve
                    5. Missing Skills for modern jobs
                    6. Specific Suggestions to Improve Resume
                    7. Suggested Projects to add
                    8. 5 Likely Interview Questions based on this resume
                    Resume:
                    {resume_text}
                    """
                    result = ask_ai(prompt)
                    st.markdown("### 📊 Analysis Report")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")

# CAREER ROADMAP
elif page == "🗺️ Career Roadmap":
    st.title("🗺️ Career Roadmap Generator")
    st.write("Tell us your dream job and we'll build your personalized path to get there.")
    st.markdown("---")

    dream_job = st.text_input("💼 What is your dream job?", placeholder="e.g. Data Scientist, Web Developer, AI Engineer...")
    current_level = st.selectbox("📚 Your current level", ["High School Student", "College Student", "Fresh Graduate", "Working Professional"])

    if st.button("🚀 Generate My Roadmap", use_container_width=True):
        if dream_job:
            with st.spinner("Building your personalized roadmap..."):
                try:
                    prompt = f"""
                    You are a career coach. Create a detailed 6-month roadmap for someone who wants to become a {dream_job}.
                    Current level: {current_level}
                    Include:
                    1. Month-wise plan (Month 1 to Month 6)
                    2. Skills to learn each month
                    3. Best free and paid courses or resources
                    4. Hands-on projects to build
                    5. Certifications to get
                    6. How to prepare for interviews
                    """
                    result = ask_ai(prompt)
                    st.markdown("### 🗺️ Your Personalized Roadmap")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter your dream job first!")

# INTERVIEW PRACTICE
elif page == "🎤 Interview Practice":
    st.title("🎤 Interview Practice")
    st.write("Get interview questions tailored to your target role.")
    st.markdown("---")

    interview_role = st.text_input("💼 Which role are you interviewing for?", placeholder="e.g. Software Engineer, Data Analyst...")
    experience = st.selectbox("📊 Experience level", ["Fresher", "1-2 years", "3-5 years", "5+ years"])

    if st.button("🎯 Generate Interview Questions", use_container_width=True):
        if interview_role:
            with st.spinner("Generating questions..."):
                try:
                    prompt = f"""
                    Generate 15 interview questions for a {interview_role} role.
                    Experience level: {experience}
                    Include:
                    - 6 Technical Questions
                    - 5 HR and Behavioral Questions
                    - 4 Scenario Based Questions
                    For each question give a short tip on how to answer it.
                    """
                    result = ask_ai(prompt)
                    st.markdown("### 🎤 Your Interview Questions")
                    st.markdown(result)
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please enter the job role first!")