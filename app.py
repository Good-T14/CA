"""Streamlit wrapper for CA Reconciliation Studio (static client-side app)."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="CA Reconciliation Studio", layout="wide",
                   initial_sidebar_state="collapsed")
st.markdown("<style>header,footer,#MainMenu{visibility:hidden}"
            ".block-container{padding:0!important;max-width:100%!important}</style>",
            unsafe_allow_html=True)

ROOT = Path(__file__).parent

@st.cache_data
def build_page() -> str:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "src/styles.css").read_text(encoding="utf-8")
    jszip = (ROOT / "vendor/jszip.min.js").read_text(encoding="utf-8")
    app = (ROOT / "src/app.js").read_text(encoding="utf-8")
    html = html.replace('<link rel="stylesheet" href="src/styles.css">', f"<style>{css}</style>")
    html = html.replace('<script src="vendor/jszip.min.js"></script>', f"<script>{jszip}</script>")
    html = html.replace('<script src="src/app.js"></script>', f"<script>{app}</script>")
    return html

components.html(build_page(), height=1400, scrolling=True)
