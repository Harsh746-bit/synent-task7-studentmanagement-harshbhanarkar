"""
============================================================
                DATABASE MODULE
============================================================

Description:
Handles reading and writing student data.

Developer : Harsh Bhanarkar
Internship: Synent Technologies

============================================================
"""

import json
from pathlib import Path

# Get the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Path to data/students.json
DATA_FILE = BASE_DIR / "data" / "students.json"


def load_students():
    """Load students from JSON file."""

    # Create the file if it doesn't exist
    if not DATA_FILE.exists():
        DATA_FILE.parent.mkdir(exist_ok=True)
        DATA_FILE.write_text("[]")

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_students(students):
    """Save students to JSON file."""

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)