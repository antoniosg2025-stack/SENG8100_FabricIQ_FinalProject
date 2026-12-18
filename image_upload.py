"""Image upload, preview and result UI (owner: Jasper Lim)."""
from io import BytesIO

from PIL import Image, UnidentifiedImageError
import streamlit as st

from image_validation import validate_image


def render_upload_section(roll_id: str) -> None:
    """Show the uploader for the selected roll and display the validation result."""
    st.write(f"Selected roll: {roll_id}")

    roll_state_key = "_image_upload_current_roll"
    generation_state_key = "_image_upload_generation"
    generation = st.session_state.get(generation_state_key, 0)
    if st.session_state.get(roll_state_key) != roll_id:
        generation += 1
        st.session_state[roll_state_key] = roll_id
        st.session_state[generation_state_key] = generation

    uploaded_file = st.file_uploader(
        "Choose a fabric image",
        type=["jpg", "jpeg", "png"],
        key=f"image_upload_{generation}",
    )
    if uploaded_file is None:
        st.info("Upload a JPG, JPEG, or PNG image to check its quality.")
        return

    image_bytes = uploaded_file.getvalue()
    result = validate_image(image_bytes)

    try:
        with Image.open(BytesIO(image_bytes)) as image:
            image.load()
            preview = image.copy()
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        preview = None

    if preview is None:
        st.warning("Preview unavailable because the uploaded file could not be decoded.")
    else:
        st.image(preview, caption=f"Image for roll {roll_id}", use_container_width=True)

    st.write(f"Dimensions: {_display_value(result['width'])} x {_display_value(result['height'])}")
    st.write(f"Format: {_display_value(result['format'])}")
    if result["blur_score"] is not None:
        st.write(f"Sharpness score: {result['blur_score']:.2f}")

    errors = result["errors"]
    if errors:
        st.write("Validation errors:")
        for error in errors:
            st.write(f"- {error}")

    if result["accepted"]:
        st.success("Accepted - Ready for future inspection.")
    else:
        st.error("Rejected - Upload another image.")


def _display_value(value: object) -> str:
    """Render unavailable validation metadata clearly."""
    return "Unavailable" if value is None else str(value)
