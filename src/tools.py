import subprocess

# This file will contain the tools available to the autonomous agent.

# --- MOCK FILE SYSTEM ---
MOCK_FILE_SYSTEM = {
    "welcome.txt": "Hello, world! This is a file in the mock file system."
}
# ------------------------

def google_search(query: str) -> str:
    """Simulates a Google search."""
    print(f"--- TOOL: Executing google_search with query: '{query}' ---")
    if "example.com" in query:
        return """[{"title": "Example Domain", "url": "http://example.com", "snippet": "Example Domain..."}]"""
    else:
        return f"No results found for query: {query}"

def read_file(path: str) -> str:
    """Reads the content of a file from the mock file system."""
    print(f"--- TOOL: Executing read_file on path: '{path}' ---")
    return MOCK_FILE_SYSTEM.get(path, f"Error: File not found at path: {path}")

def write_file(path: str, content: str) -> str:
    """Writes content to a file in the mock file system."""
    print(f"--- TOOL: Executing write_file on path: '{path}' ---")
    MOCK_FILE_SYSTEM[path] = content
    print(f"File '{path}' now contains: '{content[:100]}...'")
    return f"Successfully wrote {len(content)} characters to {path}."

def run_shell_command(command: str) -> dict:
    """
    Executes a shell command and returns its output.

    Returns:
        A dictionary containing stdout, stderr, and the exit_code.
    """
    print(f"--- TOOL: Executing shell command: '{command}' ---")
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30 # Add a timeout for safety
        )
        output = {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "exit_code": result.returncode
        }
        print(f"--- TOOL: Command finished with exit code {result.returncode} ---")
        return output
    except subprocess.TimeoutExpired:
        print("--- TOOL: Command timed out. ---")
        return {
            "stdout": "",
            "stderr": "Error: Command timed out after 30 seconds.",
            "exit_code": -1
        }
    except Exception as e:
        print(f"--- TOOL: An unexpected error occurred: {e} ---")
        return {
            "stdout": "",
            "stderr": f"An unexpected error occurred: {e}",
            "exit_code": -1
        }
