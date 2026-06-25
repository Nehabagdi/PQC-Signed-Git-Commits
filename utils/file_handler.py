import os
import json
from pathlib import Path


def read_file(filepath):
    """Read file contents."""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None


def write_file(filepath, content):
    """Write content to file."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error writing file: {e}")
        return False


def read_binary_file(filepath):
    """Read binary file contents."""
    try:
        with open(filepath, 'rb') as f:
            return f.read()
    except FileNotFoundError:
        return None
    except Exception as e:
        print(f"Error reading binary file: {e}")
        return None


def write_binary_file(filepath, content):
    """Write binary content to file."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'wb') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"Error writing binary file: {e}")
        return False


def file_exists(filepath):
    """Check if file exists."""
    return os.path.exists(filepath)


def get_project_root():
    """Get project root directory."""
    return Path(__file__).parent.parent
