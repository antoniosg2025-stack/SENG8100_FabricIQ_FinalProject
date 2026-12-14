"""FabricIQ - main Streamlit app (owner: Antonio Sainz, setup and integration).

Run with:  python -m streamlit run app.py
"""
import streamlit as st

from roll_registration import render_roll_section
from image_upload import render_upload_section

st.set_page_config(page_title="FabricIQ", layout="centered")
st.title("FabricIQ - Fabric Image Check")
st.caption("Register or select a fabric roll, upload a photo and check if the image is suitable for future inspection.")

st.header("1. Fabric roll")
roll_id = render_roll_section()

st.header("2. Fabric image")
if roll_id:
    render_upload_section(roll_id)
else:
    st.info("Select or register a roll first.")
