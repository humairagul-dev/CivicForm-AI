
import os
import fitz
import streamlit as st
from groq import Groq

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="CivicForm AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>
.stApp {
    background-color: #f3f6fb;
}

[data-testid="stSidebar"] {
    background-color: #102a43;
}

[data-testid="stSidebar"] * {
    color: white;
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
    font-size: 36px;
    font-weight: 700;
}

.feature-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #dce5ef;
    min-height: 165px;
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
    background-color: #117c78;
    color: white;
    border-radius: 9px;
    border: none;
}

.stButton button:hover {
    background-color: #0d625f;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ================= SIDEBAR NAVIGATION =================

with st.sidebar:

    st.markdown("# 📄 CivicForm AI")
    st.caption("Smart Government Paperwork Assistant")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "AI Form Assistant",
            "About CivicForm AI"
        ]
    )

    st.divider()

    st.markdown("### Our Mission")
    st.write(
        "Making government paperwork easier "
        "and understandable for everyone."
    )

    st.caption("Powered by Groq AI")


# ================= HELPER FUNCTIONS =================

def get_api_key():

    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        key = ""

    if not key:
        key = os.getenv("GROQ_API_KEY", "")

    return key


def extract_pdf_text(uploaded_file):

    document = fitz.open(
        stream=uploaded_file.getvalue(),
        filetype="pdf"
    )

    text = "\n".join(
        page.get_text() for page in document
    )

    return text


def analyze_form(form_text, language, task):

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "Groq API key missing. Please configure Streamlit Secrets."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
You are CivicForm AI, an intelligent government
paperwork assistant designed for citizens in Pakistan.

USER TASK: {task}

RESPONSE LANGUAGE: {language}

Analyze the provided government form.

Instructions:
1. Explain complicated instructions in simple language.
2. Identify information requested from the applicant.
3. Identify documents explicitly mentioned in the form.
4. Provide step-by-step guidance where relevant.
5. Highlight blank or potentially missing information.
6. Never invent government rules, fees, deadlines or requirements.
7. Clearly mention when official verification is required.
8. Do not ask users to share actual CNIC numbers or passwords.
9. Use clear headings and bullet points.

FORM CONTENT:

{form_text[:18000]}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a careful, accurate and helpful "
                    "government paperwork assistant."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=3000
    )

    return response.choices[0].message.content


# ================= DASHBOARD PAGE =================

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

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📄 Form Analysis</h3>
            <p>Understand government forms in simple language.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>📋 Document Checklist</h3>
            <p>Identify documents mentioned in your form.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>🧭 Step-by-Step Guidance</h3>
            <p>Get guidance on completing your application.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.subheader("How CivicForm AI Works")

    step1, step2, step3 = st.columns(3)

    with step1:
        st.markdown("### 01. Upload")
        st.write("Upload a PDF or paste government form text.")

    with step2:
        st.markdown("### 02. Analyze")
        st.write("Select your preferred language and AI assistance.")

    with step3:
        st.markdown("### 03. Understand")
        st.write("Receive explanations and document guidance.")

    st.divider()

    st.subheader("Why Choose CivicForm AI?")

    st.markdown("""
    - Simple explanations of complicated forms.
    - English, Simple Urdu and Roman Urdu support.
    - Required document identification.
    - Step-by-step application guidance.
    - Missing information detection.
    - Downloadable AI analysis reports.
    """)

    st.info(
        "Select AI Form Assistant from the sidebar "
        "to start analyzing your government form."
    )


# ================= AI FORM ASSISTANT PAGE =================

elif page == "AI Form Assistant":

    st.markdown("""
    <div class="hero">
        <h1>AI Form Assistant</h1>
        <p>Upload your government form and receive intelligent guidance.</p>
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
        placeholder="Paste government form instructions here..."
    )

    col1, col2 = st.columns(2)

    with col1:
        language = st.selectbox(
            "Select Explanation Language",
            ["English", "Simple Urdu", "Roman Urdu"]
        )

    with col2:
        task = st.selectbox(
            "Choose AI Assistance",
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
                extracted_text = extract_pdf_text(uploaded_file)

                if not extracted_text.strip():
                    st.error(
                        "No readable text found. "
                        "Scanned image-only PDFs are not supported yet."
                    )
                    st.stop()

                form_text += "\n" + extracted_text

            except Exception as error:
                st.error(f"Unable to read PDF: {error}")
                st.stop()

        if not form_text.strip():
            st.warning(
                "Please upload a PDF or paste your form text first."
            )
            st.stop()

        try:

            with st.spinner(
                "CivicForm AI is analyzing your form..."
            ):

                result = analyze_form(
                    form_text,
                    language,
                    task
                )

            st.success("Analysis completed successfully!")

            st.subheader("Your AI Guidance")

            st.markdown(result)

            st.download_button(
                label="⬇️ Download Analysis",
                data=result,
                file_name="CivicForm_Analysis.txt",
                mime="text/plain"
            )

        except Exception as error:

            st.error(f"AI analysis failed: {error}")

    st.divider()

    st.caption(
        "For scanned image-only PDFs, copy the text "
        "or use a text-based PDF."
    )


# ================= ABOUT PAGE =================

elif page == "About CivicForm AI":

    st.markdown("""
    <div class="hero">
        <h1>About CivicForm AI</h1>
        <p>Making government paperwork simple and accessible.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("The Problem")

    st.write("""
    Many citizens struggle with complicated government forms,
    difficult instructions and understanding required documents.
    This creates confusion and makes application processes harder.
    """)

    st.subheader("Our Solution")

    st.write("""
    CivicForm AI is an AI-powered paperwork assistant that helps
    citizens understand government forms in simple language.

    Users can upload a PDF or paste form instructions and receive
    explanations, document checklists and step-by-step guidance.
    """)

    st.subheader("Technology Stack")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("### Python")
        st.caption("Programming Language")

    with c2:
        st.markdown("### Streamlit")
        st.caption("User Interface")

    with c3:
        st.markdown("### Groq API")
        st.caption("AI Processing")

    with c4:
        st.markdown("### PyMuPDF")
        st.caption("PDF Extraction")

    st.divider()

    st.subheader("Core Features")

    st.markdown("""
    - AI-powered government form analysis.
    - English, Simple Urdu and Roman Urdu support.
    - Required document identification.
    - Step-by-step application guidance.
    - Missing information detection.
    - Downloadable analysis reports.
    """)

    st.subheader("Our Mission")

    st.write(
        "To make government paperwork easier, "
        "more understandable and accessible for citizens in Pakistan."
    )


# ================= FOOTER =================

st.divider()

st.caption(
    "© 2026 CivicForm AI | Smart Government Paperwork Assistant"
)

st.caption(
    "Informational assistance only. Always verify official "
    "requirements with the relevant government authority."
)
