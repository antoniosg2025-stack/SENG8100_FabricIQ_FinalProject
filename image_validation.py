"""Image quality validation (owner: Preethi Vasudevan Nair).

Starter file with the agreed interface (team guide, page 4).
Preethi replaces the TODO part with the real checks. No Streamlit in this module.
"""


def validate_image(image_bytes: bytes) -> dict:
    """Check format, decoding, minimum size (224 x 224) and sharpness.

    Returns a dict with: accepted (bool), errors (list[str]), width, height,
    format and blur_score (None when unavailable).
    """
    # TODO (Preethi): Pillow + OpenCV checks
    return {
        "accepted": False,
        "errors": ["Image validation is not implemented yet."],
        "width": None,
        "height": None,
        "format": None,
        "blur_score": None,
    }
