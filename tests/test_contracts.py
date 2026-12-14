"""Integration checks (owner: Antonio): each module keeps the agreed interface."""
import inspect

import image_upload
import image_validation
import roll_registration


def test_roll_registration_interface():
    assert callable(roll_registration.list_rolls)
    assert callable(roll_registration.register_roll)
    assert callable(roll_registration.render_roll_section)
    assert list(inspect.signature(roll_registration.register_roll).parameters) == [
        "roll_id", "fabric_type", "color"]


def test_validate_image_returns_agreed_keys():
    result = image_validation.validate_image(b"not an image")
    assert set(result) == {"accepted", "errors", "width", "height", "format", "blur_score"}
    assert isinstance(result["accepted"], bool)
    assert isinstance(result["errors"], list)


def test_upload_interface():
    assert list(inspect.signature(image_upload.render_upload_section).parameters) == ["roll_id"]
