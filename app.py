
import os
import fitz
import streamlit as st
from groq import Groq

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CivicForm AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f4f7fb;
}

[data-testid="stSidebar"] {
    background: #102b46;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    color: #ffffff;
    padding: 12px 0;
}

.brand span {
    color: #37cbb0;
}

.sidebar-note {
    color: #b9cbd9;
    font-size: 13px;
    line-height: 1.6;
}

.hero {
    background: linear-gradient(120deg, #102b46, #176b75);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    font-weight: 800;
}

.hero p {
    color: #e1f2f1;
    font-size: 15px;
}

.section-title {
    color: #173b5d;
    font-size: 22px;
    font-weight: 700;
    margin: 20px 0 12px 0;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e5ebf2;
    min-height: 125px;
}

.metric-card h3 {
    color: #173b5d;
    font-size: 16px;
}

.metric-card p {
    color: #64748b;
    font-size: 13px;
}

.feature-card {
    background: white;
    border: 1px solid #e5ebf2;
    border-radius: 14px;
    padding: 20px;
    min-height: 145px;
}

.feature-card h4 {
    color: #173b5d;
}

.feature-card p {
    color: #64748b;
    font-size: 13px;
}

.stButton > button {
    background: #137c76;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 45px;
}

.stButton > button:hover {
    background: #0d625e;
    color: white;
    border: none;
}

.stDownloadButton > button {
    background: #173b5d;
    color: white;
    border-radius: 9px;
}

[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #159b91;
    border-radius: 13px;
    padding: 15px;
}

.result-box {
    background: white;
    border: 1px solid #e5ebf2;
    padding: 22px;
    border-radius: 14px;
}

.footer {
    text-align: center;
    color: #8291a4;
    padding: 25px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------

if "analysis" not in st.session_state:
    st.session_state.analysis = ""

if "analysis_count" not in st.session_state:
    st.session_state.analysis_count = 0

# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="brand">CivicForm<span> AI</span> 📄</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-note">Your Smart Government Paperwork Assistant</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["Dashboard", "AI Form Assistant", "About CivicForm AI"]
    )

    st.divider()

    st.markdown("### Supported Languages")
    st.markdown("English")
    st.markdown("Simple Urdu")
    st.markdown("Roman Urdu")

    st.divider()

    st.markdown(
        '<div class="sidebar-note">Making government paperwork easier for everyone in Pakistan.</div>',
        unsafe_allow_html=True
    )

# ---------------- PDF EXTRACTION ----------------

def extract_pdf_text(file):

    document = fitz.open(
        stream=file.getvalue(),
        filetype="pdf"
    )

    return "\n".join(
        page.get_text() for page in document
    )

# ---------------- GROQ AI ----------------

def analyze_form(form_text, language, task):

    api_key = st.secrets.get("GROQ_API_KEY") or os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("Groq API key is missing.")

    client = Groq(api_key=api_key)

    prompt = f"""
You are CivicForm AI, an intelligent government paperwork
assistant designed for citizens in Pakistan.

USER TASK: {task}

RESPONSE LANGUAGE: {language}

Analyze the provided government form.

Requirements:

1. Explain complicated instructions in simple language.
2. Identify information requested in the form.
3. Generate a document checklist using only available evidence.
4. Provide step-by-step guidance where relevant.
5. Identify fields that may be incomplete.
6. Never invent official rules, fees or deadlines.
7. Clearly mention when official verification is necessary.
8. Never request actual CNIC numbers or passwords.
9. Use professional headings and bullet points.

FORM CONTENT:

{form_text[:18000]}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are CivicForm AI, a reliable and careful government paperwork assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CivicForm AI 👋</h1>
        <p>Your intelligent assistant for understanding
        government forms and simplifying paperwork.</p>
        <p>Upload a form, understand its requirements,
        and get step-by-step guidance.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Your Workspace</div>',
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="metric-card">
            <h3>📄 Smart Document Analysis</h3>
            <p>Understand complicated government forms using AI.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
            <h3>📋 Document Checklist</h3>
            <p>Identify the documents and information requested.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
            <h3>🌐 Multilingual Support</h3>
            <p>Get explanations in English, Urdu and Roman Urdu.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">How CivicForm AI Works</div>',
        unsafe_allow_html=True
    )

    f1, f2, f3 = st.columns(3)

    with f1:
        st.markdown("""
        <div class="feature-card">
            <h4>01. Upload</h4>
            <p>Upload your government PDF form or paste its text.</p>
        </div>
        """, unsafe_allow_html=True)

    with f2:
        st.markdown("""
        <div class="feature-card">
            <h4>02. Analyze</h4>
            <p>Our AI analyzes instructions and identifies requirements.</p>
        </div>
        """, unsafe_allow_html=True)

    with f3:
        st.markdown("""
        <div class="feature-card">
            <h4>03. Understand</h4>
            <p>Receive simple explanations and helpful guidance.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    if st.button("🚀 Start Analyzing Your Form", use_container_width=True):
        st.session_state.page_navigation = "AI Form Assistant"
        st.rerun()

# ---------------- AI ASSISTANT ----------------

elif page == "AI Form Assistant":

    st.markdown('<div class="section-title">AI Form Assistant</div>',
                unsafe_allow_html=True)

    st.write(
        "Upload your form or paste its content to receive personalized guidance."
    )

    uploaded_file = st.file_uploader(
        "Upload Government Form (PDF)",
        type=["pdf"]
    )

    pasted_text = st.text_area(
        "Or paste form text here",
        height=160,
        placeholder="Paste your government form instructions..."
    )

    col1, col2 = st.columns(2)

    with col1:
        language = st.selectbox(
            "Explanation Language",
            ["English", "Simple Urdu", "Roman Urdu"]
        )

    with col2:
        task = st.selectbox(
            "Select AI Service",
            [
                "Complete Form Analysis",
                "Explain the Form",
                "Required Documents Checklist",
                "Step-by-Step Guidance",
                "Check Missing Information"
            ]
        )

    if st.button("✨ Analyze My Form", use_container_width=True):

        form_text = pasted_text.strip()

        if uploaded_file:

            try:
                pdf_text = extract_pdf_text(uploaded_file)
                form_text += "\n" + pdf_text

            except Exception:
                st.error("Unable to read this PDF.")
                form_text = ""

        if not form_text.strip():

            st.warning("Please upload a PDF or paste form text.")

        else:

            try:

                with st.spinner("CivicForm AI is analyzing your form..."):

                    result = analyze_form(
                        form_text,
                        language,
                        task
                    )

                st.session_state.analysis = result
                st.session_state.analysis_count += 1

                st.success("Your form analysis is complete!")

            except Exception as e:

                st.error(f"Analysis failed: {e}")

    if st.session_state.analysis:

        st.divider()

        st.markdown(
            '<div class="section-title">Your AI Generated Guidance</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="result-box">',
            unsafe_allow_html=True
        )

        st.markdown(st.session_state.analysis)

        st.markdown('</div>', unsafe_allow_html=True)

        st.write("")

        st.download_button(
            "⬇ Download Analysis Report",
            data=st.session_state.analysis,
            file_name="CivicForm_AI_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

# ---------------- ABOUT ----------------

elif page == "About CivicForm AI":

    st.markdown('<div class="section-title">About CivicForm AI</div>',
                unsafe_allow_html=True)

    st.write("""
    CivicForm AI is an AI-powered government paperwork assistant
    designed to help Pakistani citizens understand complicated
    forms and application requirements.

    **Our Mission**

    Make government paperwork simpler, clearer and more accessible.

    **Our Core Features**

    - AI-powered PDF analysis
    - Multilingual form explanations
    - Document requirement checklists
    - Step-by-step application guidance
    - Missing information identification

    **Technology Stack**

    - Python
    - Streamlit
    - Groq AI
    - PyMuPDF

    **Important Disclaimer**

    CivicForm AI provides informational assistance only.
    Users should verify official requirements with the relevant authority.
    """)

# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    CivicForm AI | Simplifying Government Paperwork for Pakistan
    <br>
    Powered by Groq AI
</div>
""", unsafe_allow_html=True)
