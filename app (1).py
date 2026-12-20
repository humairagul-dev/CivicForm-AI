import os
import fitz

import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="CivicForm AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
.stApp {
    background: #f3f6fb;
}
[data-testid="stSidebar"] {
    background: #102a43;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.hero {
    background: linear-gradient(120deg, #102a43, #176b67);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.hero h1, .hero p {
    color: white !important;
}
.hero h1 {
    font-size: 38px;
}
.feature-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e1e8f0;
    min-height: 155px;
    margin-bottom: 12px;
}
.feature-card h3 {
    color: #123c69;
}
.feature-card p {
    color: #526477;
}
.section-title {
    color: #123c69;
    font-weight: 700;
}
.stButton button {
    background: #117c78;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 10px 20px;
}
.stButton button:hover {
    background: #0d625f;
    color: white;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e1e8f0;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION STATE ----------
if "page" not in st.session_state:
    st.session_state.navigation = "Dashboard"

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("# 📄 CivicForm AI")
    st.caption("Smart Government Paperwork Assistant")
    st.divider()

    
    page = st.radio(
        "NAVIGATION",
        ("Dashboard", "AI Form Assistant", "About CivicForm AI"),
        key="navigation"
    )

    st.divider()
    st.markdown("### Our Mission")
    st.divider()
    st.markdown("### Our Mission")
    st.write(
        "Making government paperwork easier "
        "and more understandable for everyone."
    )
    st.caption("Powered by Groq AI")

# ---------- PDF EXTRACTION ----------
def extract_pdf_text(file):
    document = fitz.open(
        stream=file.getvalue(),
        filetype="pdf"
    )
    return "\n".join(page.get_text() for page in document)

# ---------- AI ANALYSIS ----------
def analyze_form(form_text, language, task):

    api_key = st.secrets.get(
        "GROQ_API_KEY",
        os.getenv("GROQ_API_KEY")
    )

    if not api_key:
        raise ValueError("Groq API key is missing.")

    client = Groq(api_key=api_key)

    prompt = f"""
You are CivicForm AI, a government paperwork assistant
designed for citizens in Pakistan.

Task: {task}
Response language: {language}

Analyze the provided form carefully.

Instructions:
- Explain complicated instructions simply.
- Identify information and documents mentioned.
- Give clear step-by-step guidance.
- Highlight blank or potentially missing fields.
- Never invent government rules, fees or deadlines.
- Mention when official verification is required.
- Do not ask users to share actual CNIC numbers or passwords.
- Use clear headings and bullet points.

FORM CONTENT:
{form_text[:18000]}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": "You are a careful and accurate paperwork assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content

# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to CivicForm AI</h1>
        <p>Your Smart Government Paperwork Assistant</p>
        <p>Understand forms. Prepare documents. Apply with confidence.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<h2 class="section-title">Your Paperwork, Simplified</h2>',
        unsafe_allow_html=True
    )

    st.write(
        "CivicForm AI helps citizens understand complicated "
        "government forms through AI-powered guidance."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="feature-card">
            <h3>📄 Form Analysis</h3>
            <p>Understand government forms in simple language.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="feature-card">
            <h3>📋 Document Checklist</h3>
            <p>Identify documents mentioned in your form.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="feature-card">
            <h3>🧭 Step-by-Step Guidance</h3>
            <p>Get guidance on completing your application.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("How It Works")

    a, b, c = st.columns(3)

    a.markdown("### 01. Upload")
    a.write("Upload a text-based PDF or paste form instructions.")

    b.markdown("### 02. Analyze")
    b.write("Select your language and the type of assistance.")

    c.markdown("### 03. Understand")
    c.write("Receive AI-generated explanations and guidance.")

    st.divider()

    st.subheader("Ready to Get Started?")
    st.write("Start analyzing your government paperwork.")

    if st.button("🚀 Open AI Form Assistant"):
    st.session_state.navigation = "AI Form Assistant"
    st.rerun()

# ---------- AI FORM ASSISTANT ----------
elif page == "AI Form Assistant":

    st.markdown("""
    <div class="hero">
        <h1>AI Form Assistant</h1>
        <p>Upload your form and receive intelligent guidance.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Upload Your Government Form")

    uploaded_file = st.file_uploader(
        "Upload a text-based PDF document",
        type=["pdf"]
    )

    pasted_text = st.text_area(
        "Or paste your form text here",
        height=180,
        placeholder="Paste government form instructions..."
    )

    col1, col2 = st.columns(2)

    with col1:
        language = st.selectbox(
            "Explanation Language",
            ["English", "Simple Urdu", "Roman Urdu"]
        )

    with col2:
        task = st.selectbox(
            "Select AI Assistance",
            [
                "Complete Form Analysis",
                "Explain the Form",
                "Required Documents Checklist",
                "Step-by-Step Guidance",
                "Check Missing Information"
            ]
        )

    if st.button("✨ Analyze My Form", type="primary"):

        form_text = pasted_text.strip()

        if uploaded_file:
            try:
                extracted = extract_pdf_text(uploaded_file)
                form_text += "\n" + extracted
            except Exception:
                st.error("Unable to read this PDF.")
                st.stop()

        if not form_text.strip():
            st.warning("Please upload a PDF or paste form text.")
            st.stop()

        try:
            with st.spinner("CivicForm AI is analyzing your form..."):
                result = analyze_form(
                    form_text,
                    language,
                    task
                )

            st.success("Analysis completed successfully!")
            st.subheader("Your AI Guidance")
            st.markdown(result)

            st.download_button(
                "⬇️ Download Analysis",
                data=result,
                file_name="CivicForm_Analysis.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"AI analysis failed: {error}")

    st.info(
        "Note: Scanned image-only PDFs are not supported yet. "
        "Please use text-based PDFs or paste the form text."
    )

# ---------- ABOUT PAGE ----------
elif page == "About CivicForm AI":

    st.markdown("""
    <div class="hero">
        <h1>About CivicForm AI</h1>
        <p>Making government paperwork simpler and accessible.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Our Problem")

    st.write("""
    Many citizens struggle with complicated government forms,
    difficult instructions, and understanding required documents.
    This creates confusion and makes application processes harder.
    """)

    st.subheader("Our Solution")

    st.write("""
    CivicForm AI uses artificial intelligence to explain
    government paperwork in simple language and provide
    document checklists and step-by-step guidance.
    """)

    st.subheader("Technology Stack")

    t1, t2, t3, t4 = st.columns(4)

    t1.metric("Frontend", "Streamlit")
    t2.metric("Language", "Python")
    t3.metric("AI Engine", "Groq API")
    t4.metric("PDF Tool", "PyMuPDF")

    st.subheader("Our Features")

    st.markdown("""
    - AI-powered form analysis
    - English, Simple Urdu and Roman Urdu explanations
    - Required document identification
    - Step-by-step application guidance
    - Missing information detection
    - Downloadable analysis reports
    """)

    st.divider()

    st.caption(
        "CivicForm AI is an informational assistant. "
        "Always verify official requirements with the relevant authority."
    )


# ---------- FOOTER ----------
st.divider()

st.markdown(
    "<center>© 2026 CivicForm AI | Smart Government Paperwork Assistant</center>",
    unsafe_allow_html=True
)
