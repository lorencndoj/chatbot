import google.generativeai as genai
import json
from . import config

def generate_plan(high_level_goal: str) -> list[str]:
    """
    Uses the Gemini Flash model to break down a high-level goal into a list of subtasks.
    """
    print("--- Planner: Contacting Gemini Flash to generate a plan. ---")

    # Configure the generative AI client
    try:
        genai.configure(api_key=config.GOOGLE_API_KEY)
        model = genai.GenerativeModel('gemini-1.5-flash')
    except Exception as e:
        print(f"Error configuring Gemini client: {e}")
        return []

    # Create a structured prompt
    prompt = f"""\
You are an expert project planner. Your job is to break down a high-level user goal into a series of small, concrete, and actionable subtasks.
Return the plan as a JSON object with a single key "subtasks" which contains a list of strings.

High-level goal: "{high_level_goal}"

Example:
High-level goal: "Create a simple flask server with a /health endpoint."
{{
    "subtasks": [
        "Create a new directory for the project.",
        "Set up a Python virtual environment.",
        "Install Flask.",
        "Create a file named app.py.",
        "In app.py, import Flask and create a basic app instance.",
        "Add a '/health' route that returns a JSON object with a 'status: ok' message.",
        "Create a requirements.txt file.",
        "Create a simple test file to verify the /health endpoint."
    ]
}}

Now, generate the plan for the given high-level goal.
"""

    try:
        response = model.generate_content(prompt)

        # Clean the response to extract the JSON part
        cleaned_response = response.text.strip().replace("```json", "").replace("```", "").strip()

        # Parse the JSON response
        plan = json.loads(cleaned_response)
        subtasks = plan.get("subtasks", [])

        print("--- Planner: Plan generated successfully. ---")
        for i, task in enumerate(subtasks, 1):
            print(f"  {i}. {task}")

        return subtasks

    except json.JSONDecodeError:
        print(f"Error: Failed to decode JSON from Gemini's response.")
        print(f"Raw response:\n{response.text}")
        return []
    except Exception as e:
        print(f"An error occurred while communicating with Gemini: {e}")
        return []

if __name__ == '__main__':
    # Simple test case
    if config.check_api_keys():
        goal = "Create a python script that reads 'data.txt' and writes its content to 'output.txt' in uppercase."
        generate_plan(goal)
