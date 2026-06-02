import os
import subprocess
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
APP_PATH = os.path.join(PROJECT_ROOT, "app.py")

current_env = os.environ.copy()

command = [
    "powershell.exe",
    "-Command",
    f"python -m streamlit run '{APP_PATH}'"
]

print(f"Lansam aplicatia web din: {APP_PATH}")

subprocess.run(
    command,
    stdout=sys.stdout,
    stderr=sys.stderr,
    env=current_env
)