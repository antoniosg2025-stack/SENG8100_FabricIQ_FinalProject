"""FabricIQ US1A – local roll storage and selection."""
import csv
from pathlib import Path
from threading import RLock

import streamlit as st

CSV_PATH = Path(__file__).resolve().parent / "data" / "fabric_rolls.csv"
FIELDS = ["roll_id", "fabric_type", "color"]
# Keep the duplicate check and append together across local Streamlit sessions.
_LOCK = RLock()


def list_rolls() -> list[dict]:
    """Initialize missing storage and reload the current rolls on every call."""
    with _LOCK:
        CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
        if not CSV_PATH.exists() or CSV_PATH.stat().st_size == 0:
            with CSV_PATH.open("w", encoding="utf-8", newline="") as file:
                csv.DictWriter(file, fieldnames=FIELDS).writeheader()

        with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file, strict=True)
            if reader.fieldnames != FIELDS:
                raise ValueError("Expected CSV columns roll_id,fabric_type,color.")
            rolls = []
            for row in reader:
                if None in row or any(not (row[key] or "").strip() for key in FIELDS):
                    raise ValueError(f"Check roll data on CSV line {reader.line_num}.")
                rolls.append(row)
            return rolls


def register_roll(roll_id: str, fabric_type: str, color: str) -> tuple[bool, str]:
    """Save one complete roll. IDs ignore case and surrounding spaces."""
    roll_id = roll_id.strip().upper()
    values = [roll_id, fabric_type.strip(), color.strip()]
    labels = ["Roll ID", "Fabric type", "Colour"]
    missing = [label for label, value in zip(labels, values) if not value]
    if missing:
        return False, "Required fields: " + ", ".join(missing)

    with _LOCK:
        try:
            if any(row["roll_id"].strip().upper() == roll_id for row in list_rolls()):
                return False, "That Roll ID already exists. Select it below."
            # A CSV saved by another editor may lack its final line break.
            with CSV_PATH.open("rb") as file:
                file.seek(-1, 2)
                needs_newline = file.read(1) not in (b"\r", b"\n")
            with CSV_PATH.open("a", encoding="utf-8", newline="") as file:
                if needs_newline:
                    file.write("\n")
                csv.DictWriter(file, fieldnames=FIELDS).writerow(dict(zip(FIELDS, values)))
        except (OSError, csv.Error, ValueError):
            return False, "Could not save. Check the roll CSV format and write permissions."
    return True, "Roll registered and selected."


def render_roll_section() -> str | None:
    """Return the active roll ID for the upload section."""
    with st.form("register_roll"):
        roll_id = st.text_input("Roll ID", placeholder="ROLL-001")
        fabric_type = st.text_input("Fabric type", placeholder="Cotton")
        color = st.text_input("Colour", placeholder="White")
        submitted = st.form_submit_button("Register roll")

    key = "fabric_selected_roll"
    if submitted:
        saved, message = register_roll(roll_id, fabric_type, color)
        if saved:
            st.session_state[key] = roll_id.strip().upper()
            st.success(message)
        else:
            st.error(message)

    try:
        rolls = list_rolls()
    except (OSError, csv.Error, ValueError):
        st.error("Unable to read data/fabric_rolls.csv. Check its format and permissions.")
        return None
    if not rolls:
        st.info("No saved rolls yet. Register a roll to start.")
        return None

    by_id = {row["roll_id"]: row for row in rolls}
    selected = st.selectbox("Select a saved roll", list(by_id), index=None, key=key)
    if selected is not None:
        row = by_id[selected]
        st.text(f"Roll ID: {selected}  |  {row['fabric_type']}  |  {row['color']}")
    return selected
