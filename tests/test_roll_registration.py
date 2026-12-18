"""US1A acceptance tests. Every write goes to a temporary directory."""
import pytest
from streamlit.testing.v1 import AppTest

import roll_registration as rolls


@pytest.fixture(autouse=True)
def csv_path(tmp_path, monkeypatch):
    path = tmp_path / "data" / "fabric_rolls.csv"
    monkeypatch.setattr(rolls, "CSV_PATH", path)
    return path


def test_empty_storage(csv_path):
    assert rolls.list_rolls() == []
    assert csv_path.read_text() == "roll_id,fabric_type,color\n"


def test_save_and_read_back(csv_path):
    assert rolls.register_roll(" roll-001 ", " Cotton ", " White ")[0]
    assert rolls.list_rolls() == [
        {"roll_id": "ROLL-001", "fabric_type": "Cotton", "color": "White"}
    ]
    assert rolls.register_roll("B", "Coton, lin", "Écru")[0]
    assert rolls.list_rolls()[1]["fabric_type"] == "Coton, lin"
    assert rolls.list_rolls()[1]["color"] == "Écru"


def test_duplicate_keeps_original(csv_path):
    assert rolls.register_roll("ROLL-001", "Cotton", "White")[0]
    before = csv_path.read_bytes()
    saved, message = rolls.register_roll(" roll-001 ", "Silk", "Blue")
    assert not saved and "already exists" in message
    assert csv_path.read_bytes() == before


@pytest.mark.parametrize("index,label", list(enumerate(["Roll ID", "Fabric type", "Colour"])))
def test_required_fields(index, label):
    fields = ["A", "Cotton", "White"]
    fields[index] = "  "
    saved, message = rolls.register_roll(*fields)
    assert not saved and label in message
    assert rolls.list_rolls() == []


def test_header_without_newline(csv_path):
    csv_path.parent.mkdir()
    csv_path.write_text("roll_id,fabric_type,color")
    assert rolls.register_roll("A", "Linen", "Blue")[0]
    assert rolls.list_rolls()[0]["roll_id"] == "A"


def test_preserve_bad_csv(csv_path):
    csv_path.parent.mkdir()
    csv_path.write_text("wrong,columns\n")
    assert not rolls.register_roll("A", "Cotton", "White")[0]
    assert csv_path.read_text() == "wrong,columns\n"


def test_streamlit_selection():
    script = """
import streamlit as st
from roll_registration import render_roll_section
st.session_state["returned"] = render_roll_section()
"""
    app = AppTest.from_string(script).run()
    assert not app.exception and app.info
    assert app.session_state["returned"] is None
    for name in ("roll-001", "roll-002"):
        for widget, value in zip(app.text_input, [name, "Cotton", "White"]):
            widget.set_value(value)
        app.button[0].click().run()
        assert not app.exception and app.success
        assert app.session_state["returned"] == name.upper()
    app.button[0].click().run()
    assert app.error and len(rolls.list_rolls()) == 2
    fresh = AppTest.from_string(script).run()
    assert fresh.session_state["returned"] is None
    fresh.selectbox[0].select("ROLL-001").run()
    assert fresh.session_state["returned"] == "ROLL-001"
    fresh.selectbox[0].select("ROLL-002").run()
    assert fresh.session_state["returned"] == "ROLL-002"
