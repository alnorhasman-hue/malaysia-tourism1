import streamlit as st
import os

st.set_page_config(
    page_title="Malaysia Tourist Destination Guide",
    page_icon="🇲🇾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit default header/footer padding so our HTML fills the page
st.markdown(
    """
    <style>
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        .block-container {
            padding-top: 0 !important;
            padding-bottom: 0 !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            display: block;
            border: none;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Load the HTML file
html_path = os.path.join(os.path.dirname(__file__), "index.html")
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# Render full-page HTML via iframe component
st.components.v1.html(html_content, height=4000, scrolling=True)
