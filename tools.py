import subprocess
from langchain_core.tools import tool

@tool
def read_python_file(file_path: str) -> str:
    """Reads the content of a Python file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

@tool
def rewrite_python_file(file_path: str, new_code: str) -> str:
    """Overwrites a Python file with the new fixed code."""
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_code)
        return f"Success: File {file_path} rewritten successfully."
    except Exception as e:
        return f"Error writing file: {str(e)}"

@tool
def run_pytest(test_file_path: str) -> dict:
    """Runs the test suite via pytest and returns the logs."""
    result = subprocess.run(
        ["pytest", test_file_path, "-v"], 
        capture_output=True, 
        text=True
    )
    return {
        "success": result.returncode == 0,
        "logs": result.stdout + result.stderr
    }