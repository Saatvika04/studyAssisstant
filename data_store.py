import json
import os


def load_json(file_path, default=None):
    """Load JSON data from file_path or return a default value."""
    if default is None:
        default = {}

    if not os.path.exists(file_path):
        return default

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return default


def save_json(file_path, data):
    """Save JSON data with readable formatting."""
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)
