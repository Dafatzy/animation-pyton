from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Lily Bouquet", layout="centered")

st.markdown(
    """
    <style>
        .stApp { background-color: #050505; }
        [data-testid="stImage"] img {
            max-height: 88vh;
            width: auto !important;
            margin: 0 auto;
            display: block;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

gif_path = Path(__file__).with_name("lily_bouquet.gif")
st.image(str(gif_path))
