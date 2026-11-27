import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from pathlib import Path

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("GEMINI_API_KEY")

# Constants
MAX_LENGTH = 10000

# Page configuration
st.set_page_config(
    page_title="AI Code Explainer",
    page_icon="",
    layout="centered"
)

# Initialize AI client
api_key = os.getenv("GEMINI_API_KEY")

# Custom UI

st.markdown("""
<style>
.stApp {
    background-color: #f8fafc;
    color: #1e293b;
}

.main-title {
    text-align: center;
    color: #4f46e5 !important;
    font-size: 42px;
    font-weight: 700;
}

.subtitle {
    text-align: center;
    color: #64748b !important;
    font-size: 18px;
}

.stApp p,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp li {
    color: #1e293b;
}

[data-testid="stWidgetLabel"] p {
    color: #334155 !important;
    font-weight: 600;
}

.stTextArea textarea {
    background-color: #ffffff !important;
    color: #1e293b !important;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
}

.stButton button {
    background-color: #4f46e5 !important;
    color: #ffffff !important;
    border-radius: 10px;
    height: 48px;
    font-weight: 600;
}

.stButton button:hover {
    background-color: #4338ca !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li {
    color: #334155 !important;
}

[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: #4f46e5 !important;
}
</style>
""", unsafe_allow_html=True)


# Heading
st.markdown(
    '<h1 class="main-title"> AI Code Explainer</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Understand code in simple language</p>',
    unsafe_allow_html=True
)

st.divider()

# Language selector
language = st.selectbox(
    "Select Programming Language",
    ["Python", "JavaScript", "Java"]
)

# Code input
code = st.text_area(
    "Paste your code here",
    height=280,
    placeholder="Paste your code..."
)

# Character count
st.caption(f"Characters: {len(code)} / {MAX_LENGTH}")

# Explain button
if st.button("✨ Explain Code", use_container_width=True):

    # Check empty input
    if not code.strip():
        st.warning(
            "Please paste some code before clicking Explain Code."
        )

    # Check length
    elif len(code) > MAX_LENGTH:
        st.error(
            f"Your code is too long. "
            f"Please enter less than {MAX_LENGTH} characters."
        )

    # Check API key
    elif not api_key:
        st.error(
            "API key is missing. Please add GEMINI_API_KEY "
            "to your .env file."
        )

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
You are an expert programming tutor.

Analyze the following {language} code and explain it
in simple language for a beginner.

Return your answer using these sections:

### 1. Purpose
Explain what the code does overall.

### 2. Main Steps
Explain the important steps in order.

### 3. Potential Errors or Risks
Identify possible syntax errors, logical errors,
edge cases, security risks, or performance issues.

If there are no obvious issues, say:
"No obvious errors or risks found from static inspection."

Important:
- Do not execute the code.
- Do not invent errors.
- Explain only what can be inferred from the code.
- Keep the explanation clear and beginner-friendly.

Code:
```{language.lower()}
{code}
```
"""

            with st.spinner("AI is analyzing your code..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

            explanation = response.text

            if explanation:
                st.success("Explanation generated successfully!")

                st.markdown(explanation)

            else:
                st.warning(
                    "The AI returned an empty response. "
                    "Please try again."
                )

        except Exception as error:
            st.error("AI API Error")
            st.write(type(error).__name__)
            st.code(str(error))
