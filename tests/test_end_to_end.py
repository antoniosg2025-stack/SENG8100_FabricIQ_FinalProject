"""End-to-end checks of the full app (owner: Antonio Sainz, integration).

Covers the five checks in the team guide: missing roll, valid roll,
valid image, invalid image and image replacement.
"""
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

import roll_registration

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = ROOT / "sample_images"

# Runs the real app.py, replacing only the file picker with a sample file
# chosen by the test (AppTest cannot click a real file picker).
SCRIPT = f"""
import runpy
import streamlit as st

class SampleFile:
    def __init__(self, path):
        self.path = path
    def getvalue(self):
        with open(self.path, "rb") as file:
            return file.read()

sample = st.session_state.get("sample_path")
st.file_uploader = lambda *args, **kwargs: SampleFile(sample) if sample else None
runpy.run_path(r"{ROOT / 'app.py'}")
"""


@pytest.fixture(autouse=True)
def temp_csv(tmp_path, monkeypatch):
    monkeypatch.setattr(roll_registration, "CSV_PATH", tmp_path / "fabric_rolls.csv")


def register(app, roll_id="ROLL-001"):
    for widget, value in zip(app.text_input, [roll_id, "Denim", "Blue"]):
        widget.set_value(value)
    return app.button[0].click().run()


def upload(app, file_name):
    app.session_state["sample_path"] = str(SAMPLES / file_name)
    return app.run()


def test_missing_roll_blocks_upload():
    app = AppTest.from_string(SCRIPT).run()
    assert not app.exception
    assert "Select or register a roll first." in [i.value for i in app.info]


def test_valid_roll_opens_upload_section():
    app = register(AppTest.from_string(SCRIPT).run())
    assert not app.exception
    assert "Roll registered and selected." in [s.value for s in app.success]
    assert any("Upload a JPG" in i.value for i in app.info)


def test_valid_image_is_accepted():
    app = upload(register(AppTest.from_string(SCRIPT).run()), "denim_sharp.png")
    assert not app.exception
    assert any("Accepted" in s.value for s in app.success)
    assert not app.error


@pytest.mark.parametrize("file_name", ["denim_blurred.png", "denim_small.jpg"])
def test_invalid_image_is_rejected(file_name):
    app = upload(register(AppTest.from_string(SCRIPT).run()), file_name)
    assert not app.exception
    assert any("Rejected" in e.value for e in app.error)


def test_replacing_image_updates_result():
    app = upload(register(AppTest.from_string(SCRIPT).run()), "denim_blurred.png")
    assert any("Rejected" in e.value for e in app.error)
    app = upload(app, "denim_sharp.png")
    assert not app.exception
    assert any("Accepted" in s.value for s in app.success)
    assert not any("Rejected" in e.value for e in app.error)
