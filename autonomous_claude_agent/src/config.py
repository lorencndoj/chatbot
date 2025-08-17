import os
from dotenv import load_dotenv

# Load environment variables from a .env file at the project root
dotenv_path = os.path.join(os.path.dirname(__file__), '..', '.env')
load_dotenv(dotenv_path=dotenv_path)

# Get the API key from the environment variables
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

def check_api_key():
    """Checks if the API key is set."""
    if not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY == "YOUR_ANTHROPIC_API_KEY":
        print("ERROR: ANTHROPIC_API_KEY is not set.")
        print("Please create a .env file in the 'autonomous_claude_agent' directory and add your key:")
        print('ANTHROPIC_API_KEY="sk-ant-..."')
        return False
    return True
