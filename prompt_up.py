import streamlit as st
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# ---- Page Config ----
st.set_page_config(
    page_title="HmsGPT",
    page_icon="🤖",
    layout="centered"
)

# ---- Colorful Modern CSS ----
st.markdown(
    """
    <style>
        /* Background gradient */
        body {
            background: linear-gradient(135deg, #0f172a, #1e293b);
        }

        /* Main container */
        .block-container {
            max-width: 720px;
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* Glass card */
        .card {
            background: rgba(255,255,255,0.06);
            backdrop-filter: blur(14px);
            border-radius: 18px;
            padding: 22px;
            border: 1px solid rgba(255,255,255,0.12);
            box-shadow: 0 10px 30px rgba(0,0,0,0.35);
        }

        /* Title gradient */
        .title {
            font-size: 40px;
            font-weight: 800;
            text-align: center;
            background: linear-gradient(90deg,#22c55e,#06b6d4,#3b82f6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 6px;
        }

        .subtitle {
            text-align: center;
            color: #cbd5f5;
            font-size: 15px;
            margin-bottom: 20px;
        }

        /* Textarea */
        textarea {
            border-radius: 12px !important;
            border: 1px solid #334155 !important;
            background: #020617 !important;
            color: #e2e8f0 !important;
        }

        /* Button */
        .stButton>button {
            width: 100%;
            border-radius: 12px;
            height: 46px;
            font-weight: 600;
            font-size: 16px;
            background: linear-gradient(90deg,#22c55e,#06b6d4);
            color: white;
            border: none;
            transition: 0.25s;
        }

        .stButton>button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 18px rgba(0,0,0,0.3);
        }

        /* Summary box */
        .summary-box {
            background: rgba(15,23,42,0.8);
            border: 1px solid #334155;
            border-radius: 14px;
            padding: 16px;
            color: #e2e8f0;
        }

        /* Footer */
        .footer {
            text-align:center;
            margin-top:30px;
            color:#94a3b8;
            font-size:13px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---- Header ----
st.markdown('<div class="title">🤖 HmsGPT</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Colorful AI Text Summarizer powered by Groq</div>', unsafe_allow_html=True)

# ---- Card Start ----
# st.markdown('<div class="card">', unsafe_allow_html=True)

# ---- Model ----
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY")
)

# ---- Input ----
user_input = st.text_area(
    "Enter text to summarize",
    height=200,
    placeholder="Paste your article, notes, or content here..."
)

# ---- Button ----
summarize_clicked = st.button("✨ Generate Answer")

# ---- Session ----
if "summary" not in st.session_state:
    st.session_state.summary = ""

# ---- Action ----
if summarize_clicked:
    if not user_input.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("AI is generating text..."):
            result = llm.invoke(user_input)
            st.session_state.summary = result.content

# ---- Output ----
if st.session_state.summary:
    st.markdown("### Summary")
    st.markdown(f'<div class="summary-box">{st.session_state.summary}</div>', unsafe_allow_html=True)

# ---- Card End ----
st.markdown('</div>', unsafe_allow_html=True)

# ---- Footer ----
st.markdown('<div class="footer">Built with ❤️ using Streamlit + Groq</div>', unsafe_allow_html=True)
