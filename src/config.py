import os
import sys
from dotenv import load_dotenv

# Load environment variables from a .env file at the project root
# This assumes the script is run from the project root.
load_dotenv()

# Get API keys from environment variables
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

def check_api_keys():
    """Checks if both API keys are set."""
    keys_are_valid = True
    if not ANTHROPIC_API_KEY or ANTHROPIC_API_KEY == "YOUR_ANTHROPIC_API_KEY":
        print("ERROR: ANTHROPIC_API_KEY is not set in your .env file.", file=sys.stderr)
        keys_are_valid = False

    if not GOOGLE_API_KEY or GOOGLE_API_KEY == "YOUR_GOOGLE_API_KEY":
        print("ERROR: GOOGLE_API_KEY is not set in your .env file.", file=sys.stderr)
        keys_are_valid = False

    if not keys_are_valid:
        print("Please create or update the .env file in the project root.", file=sys.stderr)

    return keys_are_valid
