import streamlit as st
from dotenv import load_dotenv

# Load environment variables from .env (if present)
load_dotenv()

from calc import render_calc_page


# ---------- Page Config ----------
st.set_page_config(
    page_title="영수증 계산",
    layout="centered"
)

# ---------- Global Style ----------
st.markdown(
    """
    <style>
    html, body, [class*="css"]  {
        font-size: 20px;
    }
    h1 {
        font-size: 2.2rem;
    }
    h2 {
        font-size: 1.8rem;
    }
    h3 {
        font-size: 1.5rem;
    }
    button {
        font-size: 1.1rem !important;
        padding: 0.6em 1.2em !important;
    }
    input, label, textarea, select {
        font-size: 1.1rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- App Title ----------
st.title("📄 영수증 계산")
st.caption("영수증을 업로드하여 합계를 계산할 수 있습니다.")

render_calc_page()