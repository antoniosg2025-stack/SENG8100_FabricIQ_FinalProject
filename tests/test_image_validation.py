"""In-memory tests for FabricIQ image quality validation."""

from io import BytesIO
from unittest.mock import patch

import cv2
import numpy as np
import pytest
from PIL import Image, ImageFilter

from image_validation import BLUR_THRESHOLD, validate_image


def checkerboard(width=256, height=256, mode="RGB"):
    """Create alternating 8-pixel squares with brightness 48 and 208."""
    y, x = np.indices((height, width))
    pixels = ((x // 8 + y // 8) % 2) * 160 + 48
    return Image.fromarray(pixels.astype("uint8")).convert(mode)


def encode(image, image_format="PNG"):
    """Return encoded image bytes without writing a file."""
    buffer = BytesIO()
    image.save(buffer, format=image_format)
    return buffer.getvalue()


def assert_basic_rejection(result, message):
    assert result["accepted"] is False
    assert result["blur_score"] is None
    assert message in " ".join(result["errors"]).lower()


@pytest.mark.parametrize("image_format", ["PNG", "JPEG"])
def test_sharp_image_is_accepted(image_format):
    result = validate_image(encode(checkerboard(), image_format))

    assert result["accepted"] is True
    assert result["errors"] == []
    assert result["format"] == image_format
    assert (result["width"], result["height"]) == (256, 256)
    assert type(result["blur_score"]) is float
    assert result["blur_score"] >= BLUR_THRESHOLD


def test_blurry_image_prompts_retake():
    blurred = checkerboard().filter(ImageFilter.GaussianBlur(6))
    result = validate_image(encode(blurred))

    assert result["accepted"] is False
    assert type(result["blur_score"]) is float
    assert result["blur_score"] < BLUR_THRESHOLD
    message = " ".join(result["errors"]).lower()
    assert "blurry" in message
    assert "retake" in message


def test_low_resolution_reports_both_dimensions():
    result = validate_image(encode(checkerboard(128, 128)))

    assert_basic_rejection(result, "width")
    assert "height" in " ".join(result["errors"]).lower()


@pytest.mark.parametrize("width, height, dimension", [
    (223, 256, "width"),
    (256, 223, "height"),
])
def test_one_dimension_below_minimum_is_rejected(width, height, dimension):
    result = validate_image(encode(checkerboard(width, height)))

    assert_basic_rejection(result, dimension)
    assert "224" in " ".join(result["errors"])


def test_exact_minimum_size_is_accepted():
    result = validate_image(encode(checkerboard(224, 224)))

    assert result["accepted"] is True
    assert result["errors"] == []
    assert (result["width"], result["height"]) == (224, 224)


def test_corrupted_bytes_are_rejected():
    result = validate_image(b"not a valid image")
    assert_basic_rejection(result, "could not be read")


def test_truncated_png_pixel_data_is_rejected():
    png = encode(checkerboard())
    result = validate_image(png[:len(png) // 2])

    # The header is readable, but the pixel data is incomplete.
    assert result["format"] == "PNG"
    assert (result["width"], result["height"]) == (256, 256)
    assert_basic_rejection(result, "complete image")


def test_empty_bytes_prompt_upload():
    result = validate_image(b"")
    assert_basic_rejection(result, "upload an image")


@pytest.mark.parametrize("image_format", ["GIF", "BMP"])
def test_unsupported_format_is_rejected(image_format):
    result = validate_image(encode(checkerboard(), image_format))

    assert result["format"] == image_format
    assert_basic_rejection(result, "unsupported image format")


@pytest.mark.parametrize("mode", ["L", "RGBA"], ids=["grayscale", "RGBA"])
def test_sharp_png_color_modes_are_accepted(mode):
    result = validate_image(encode(checkerboard(mode=mode)))

    assert result["accepted"] is True
    assert result["errors"] == []
    assert result["blur_score"] >= BLUR_THRESHOLD


def test_result_has_exactly_six_agreed_keys():
    result = validate_image(encode(checkerboard()))
    assert set(result) == {
        "accepted", "errors", "width", "height", "format", "blur_score"
    }


@pytest.mark.parametrize("target", ["PIL.Image.open", "PIL.PngImagePlugin.PngImageFile.load"])
def test_memory_error_requests_smaller_image(target):
    data = encode(checkerboard())
    with patch(target, side_effect=MemoryError):
        result = validate_image(data)

    assert_basic_rejection(result, "smaller image")
    assert set(result) == {
        "accepted", "errors", "width", "height", "format", "blur_score"
    }


@pytest.mark.parametrize("mode", ["RGBA", "LA", "P"])
def test_fully_transparent_png_skips_sharpness(mode):
    image = checkerboard(mode=mode)
    if mode == "P":
        image.info["transparency"] = bytes(256)
    else:
        image.putalpha(0)

    with patch("image_validation.cv2.Laplacian") as laplacian:
        result = validate_image(encode(image))

    laplacian.assert_not_called()
    assert_basic_rejection(result, "completely transparent")


def test_partially_transparent_png_is_accepted():
    image = checkerboard(mode="RGBA")
    image.putalpha(128)
    result = validate_image(encode(image))

    assert result["accepted"] is True
    assert result["errors"] == []
    assert result["blur_score"] >= BLUR_THRESHOLD


def test_opencv_failure_returns_sharpness_error():
    data = encode(checkerboard())
    with patch("image_validation.cv2.Laplacian", side_effect=cv2.error("test")):
        result = validate_image(data)

    assert result["accepted"] is False
    assert result["blur_score"] is None
    assert "sharpness" in " ".join(result["errors"]).lower()


@pytest.mark.parametrize("score, accepted", [(99.99, False), (100.0, True)])
def test_blur_threshold_boundary(score, accepted):
    assert BLUR_THRESHOLD == 100.0
    data = encode(checkerboard())
    with patch("image_validation.cv2.Laplacian") as laplacian:
        laplacian.return_value.var.return_value = score
        result = validate_image(data)

    assert result["blur_score"] == score
    assert result["accepted"] is accepted
    if accepted:
        assert result["errors"] == []
    else:
        assert "blurry" in " ".join(result["errors"]).lower()
