"""Image upload, preview and result (owner: Jasper Lim).

Starter file with the agreed interface (team guide, page 4).
Jasper replaces the TODO part with the real upload UI.
"""
import streamlit as st

from image_validation import validate_image  # noqa: F401  (used by the real UI)


def render_upload_section(roll_id: str) -> None:
    """Show the uploader for the selected roll and display the validation result."""
    # TODO (Jasper): st.file_uploader, getvalue(), validate_image(), preview and result
    st.write(f"Selected roll: {roll_id}")
    st.info("Image upload coming soon (Jasper).")
