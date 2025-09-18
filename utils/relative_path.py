import sys
from pathlib import Path

def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', Path(__file__).parent.parent)  # Handle PyInstaller's temporary folder
    return str(Path(base_path) / relative_path)