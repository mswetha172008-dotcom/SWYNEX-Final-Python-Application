import json
import os

DATA_FILE = "tasks.json"


def load_tasks():
    """Load saved tasks from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Could not read saved tasks. Starting with an empty list.")
        return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(tasks, f, indent=2)
    except OSError as e:
        print(f"Error saving tasks: {e}")
