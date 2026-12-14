"""Roll registration and selection (owner: John Buni).

Starter file with the agreed interface (team guide, page 4).
John replaces the TODO parts with the real CSV logic.
CSV file: data/fabric_rolls.csv with columns roll_id,fabric_type,color
"""
from pathlib import Path

import streamlit as st

CSV_PATH = Path(__file__).parent / "data" / "fabric_rolls.csv"


def list_rolls() -> list[dict]:
    """Return all saved rolls as a list of dicts."""
    # TODO (John): read CSV_PATH with csv.DictReader
    return []


def register_roll(roll_id: str, fabric_type: str, color: str) -> tuple[bool, str]:
    """Save a new roll. Return (success, message)."""
    # TODO (John): validate required fields and duplicates, then append to CSV_PATH
    return False, "Roll registration is not implemented yet."


def render_roll_section() -> str | None:
    """Show the roll form and selector. Return the selected Roll ID or None."""
    # TODO (John): Streamlit form + selectbox
    st.info("Roll registration coming soon (John).")
    return None
