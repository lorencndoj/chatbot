import anthropic
from . import config

def generate_code(subtask: str, code_history: list[str] = None) -> str:
    """
    Uses the Claude model to generate Python code for a given subtask.

    Args:
        subtask: The specific task to generate code for.
        code_history: A list of previous code snippets for context.
    """
    print(f"--- Coder: Contacting Claude to generate code for subtask: '{subtask}' ---")

    try:
        client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)
    except Exception as e:
        print(f"Error initializing Anthropic client: {e}")
        return ""

    # Build the prompt
    system_prompt = "You are an expert Python programmer. Your task is to write clean, efficient, and correct Python code to solve the given subtask. Return only the raw code, without any explanations, introductions, or markdown formatting."

    messages = []
    if code_history:
        # For now, just include the last piece of code for context
        messages.append({"role": "system", "content": f"Here is the previous code for context:\n\n```python\n{code_history[-1]}\n```"})

    messages.append({"role": "user", "content": subtask})

    try:
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=4096,
            system=system_prompt,
            messages=messages
        )

        code = response.content[0].text
        print(f"--- Coder: Code generated successfully. ---")
        return code

    except Exception as e:
        print(f"An error occurred while communicating with Claude: {e}")
        return ""

def fix_code(original_code: str, error_message: str) -> str:
    """
    Uses the Claude model to fix a piece of code based on an error message.
    """
    print(f"--- Coder: Contacting Claude to fix code. ---")

    try:
        client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)
    except Exception as e:
        print(f"Error initializing Anthropic client: {e}")
        return ""

    system_prompt = "You are an expert Python debugger. Your task is to fix the given code based on the provided error message. Return only the raw, corrected code, without any explanations, introductions, or markdown formatting."

    prompt = f"""\
The following Python code failed with an error.

Original Code:
```python
{original_code}
```

Error Message:
```
{error_message}
```

Please provide the corrected code.
"""

    try:
        response = client.messages.create(
            model="claude-3-opus-20240229", # Use a more powerful model for fixing
            max_tokens=4096,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )

        fixed_code = response.content[0].text
        print(f"--- Coder: Code fix generated successfully. ---")
        return fixed_code

    except Exception as e:
        print(f"An error occurred while communicating with Claude: {e}")
        return ""

if __name__ == '__main__':
    # Simple test case
    if config.check_api_keys():
        task = "Create a function that adds two numbers."
        generated_code = generate_code(task)
        print("\n--- Generated Code ---")
        print(generated_code)

        buggy_code = "def add(a, b):\n  return a + b + 1"
        error = "AssertionError: 2 + 3 should be 5, but was 6"
        fixed_code = fix_code(buggy_code, error)
        print("\n--- Fixed Code ---")
        print(fixed_code)
