
import os
import fitz
import streamlit as st
from groq import Groq

st.set_page_config(
    page_title="CivicForm AI",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f5f8fc;
}
.hero {
    background: linear-gradient(120deg, #123c69, #176b55);
    padding: 28px;
    border-radius: 15px;
    color: white;
}
.hero h1, .hero p {
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>📄 CivicForm AI</h1>
<p>Your Smart Government Paperwork Assistant</p>
<p>Understand forms. Prepare documents. Apply with confidence.</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.subheader("Upload Your Government Form")

uploaded_file = st.file_uploader(
    "Upload PDF document",
    type=["pdf"]
)

pasted_text = st.text_area(
    "Or paste your form text here",
    height=150,
    placeholder="Paste government form instructions..."
)

language = st.selectbox(
    "Select explanation language",
    ["English", "Simple Urdu", "Roman Urdu"]
)

task = st.selectbox(
    "Choose what you need",
    [
        "Complete Form Analysis",
        "Explain the Form",
        "Required Documents Checklist",
        "Step-by-Step Guidance",
        "Check Missing Information"
    ]
)

def extract_pdf_text(file):
    document = fitz.open(
        stream=file.getvalue(),
        filetype="pdf"
    )
    return "\n".join(page.get_text() for page in document)

def analyze_form(form_text, language, task):
    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    prompt = f"""
You are CivicForm AI, a government paperwork assistant
designed for citizens in Pakistan.

User task: {task}
Response language: {language}

Analyze the provided form.

Rules:
- Explain complicated instructions in simple language.
- Identify required information and documents mentioned in the form.
- Provide clear step-by-step guidance where requested.
- Highlight potentially missing fields.
- Never invent government rules, fees, deadlines or requirements.
- Clearly mention when official verification is needed.
- Do not request actual CNIC numbers or passwords.
- Use headings and bullet points.

FORM CONTENT:
{form_text[:18000]}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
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

if st.button("✨ Analyze My Form", type="primary"):
    if not os.environ.get("GROQ_API_KEY"):
        st.error("Groq API key is missing.")
    else:
        form_text = pasted_text.strip()

        if uploaded_file:
            try:
                form_text += "\n" + extract_pdf_text(uploaded_file)
            except Exception:
                st.error("Unable to read this PDF. Please try another file.")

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

                st.success("Analysis completed!")
                st.subheader("Your AI Guidance")
                st.markdown(result)

                st.download_button(
                    "Download Analysis",
                    data=result,
                    file_name="CivicForm_Analysis.txt",
                    mime="text/plain"
                )

            except Exception as error:
                st.error(f"AI analysis failed: {error}")

st.divider()

st.subheader("Why CivicForm AI?")
st.write("""
- Understand complicated government forms.
- Get document preparation guidance.
- Receive step-by-step instructions.
- Identify potentially missing information.
""")

st.caption(
    "CivicForm AI provides informational assistance. "
    "Always verify official requirements with the relevant authority."
)
