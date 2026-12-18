"""Image quality validation (owner: Preethi Vasudevan Nair).

Checks format, decoding, minimum dimensions, visibility, and sharpness.
No Streamlit code belongs in this module.
"""
from io import BytesIO

import cv2
import numpy as np
from PIL import Image


MIN_IMAGE_WIDTH = 224
MIN_IMAGE_HEIGHT = 224
BLUR_THRESHOLD = 100.0
SUPPORTED_FORMATS = {"JPEG", "PNG"}


def validate_image(image_bytes: bytes) -> dict:
    """Check format, decoding, dimensions, PNG visibility, and sharpness.

    Return the variance of the grayscale Laplacian as blur_score, or None
    if scoring was skipped or failed. Scores below BLUR_THRESHOLD fail.
    """
    result = {
        "accepted": False,
        "errors": [],
        "width": None,
        "height": None,
        "format": None,
        "blur_score": None,
    }

    if not image_bytes:
        result["errors"].append("Please upload an image file.")
        return result

    try:
        with Image.open(BytesIO(image_bytes)) as image:
            # Pillow detects the format from the file contents, not its name.
            result["format"] = image.format
            result["width"], result["height"] = image.size

            # Force Pillow to decode all image data, not just read its header.
            image.load()

            if result["format"] not in SUPPORTED_FORMATS:
                result["errors"].append(
                    "Unsupported image format. Please upload a JPEG or PNG image."
                )

            if result["width"] < MIN_IMAGE_WIDTH:
                result["errors"].append(
                    f"Image width must be at least {MIN_IMAGE_WIDTH} pixels."
                )

            if result["height"] < MIN_IMAGE_HEIGHT:
                result["errors"].append(
                    f"Image height must be at least {MIN_IMAGE_HEIGHT} pixels."
                )

            if result["errors"]:
                return result

            # RGBA exposes both direct alpha and PNG palette transparency.
            if image.format == "PNG" and image.has_transparency_data:
                image = image.convert("RGBA")
                if image.getchannel("A").getbbox() is None:
                    result["errors"].append(
                        "The image is completely transparent. "
                        "Please upload a visible photograph."
                    )
                    return result

            try:
                gray_array = np.asarray(image.convert("L"))
                score = float(cv2.Laplacian(gray_array, cv2.CV_64F).var())
            except (cv2.error, MemoryError, OSError, TypeError, ValueError):
                result["errors"].append(
                    "Could not check image sharpness. Please try another photo."
                )
                return result

            result["blur_score"] = score
            if score < BLUR_THRESHOLD:
                result["errors"].append(
                    "The image is too blurry. Please retake the photo in focus."
                )
    except MemoryError:
        result["errors"].append(
            "There was not enough memory to read this image. "
            "Please upload a smaller image."
        )
        return result
    except (
        EOFError,
        Image.DecompressionBombError,
        OSError,
        SyntaxError,
        TypeError,
        ValueError,
    ):
        result["errors"].append(
            "This file could not be read as a complete image. "
            "Please try a valid JPEG or PNG."
        )
        return result

    result["accepted"] = not result["errors"]
    return result
