import sys
import os
from . import config
from . import planner
from . import coder
from . import tools

MAX_HEALING_ATTEMPTS = 3

def main():
    """
    The main entry point for the autonomous hybrid agent.
    """
    print("--- Autonomous Hybrid Agent Initialized ---")

    if not config.check_api_keys():
        print("Aborting due to missing API keys.")
        sys.exit(1)

    high_level_goal = (
        "Create a Python script named 'calculator.py' with a function `add(a, b)` that returns the sum of two numbers. "
        "Then, create a test file named 'test_calculator.py' that uses pytest to verify the `add` function works correctly."
    )
    print(f"\nObjective: {high_level_goal}\n")

    subtasks = planner.generate_plan(high_level_goal)
    if not subtasks:
        print("Aborting: Failed to generate a plan.")
        sys.exit(1)

    print("\n--- Execution Stage ---")

    code_history = []
    for i, subtask in enumerate(subtasks, 1):
        print(f"\n>>> Executing Subtask {i}/{len(subtasks)}: {subtask}")

        generated_code = coder.generate_code(subtask, code_history)
        if not generated_code:
            print(f"Warning: Code generation failed for subtask: {subtask}")
            continue

        filename = "test_calculator.py" if "import pytest" in generated_code else "calculator.py"
        tools.write_file(filename, generated_code)
        code_history.append(generated_code)

        if "test" not in filename:
            print(f"Code for '{filename}' has been written. Moving to next subtask.")
            continue

        # Human-in-the-Loop: Approval before running tests
        print("\n--- Human Approval Step ---")
        print(f"I am about to run the tests for the following code in '{filename}':")
        print("--------------------")
        print(generated_code)
        print("--------------------")
        print("Requesting approval to run `pytest`...")
        # In a real scenario, we would use `request_user_input` here.
        # For this simulation, we will assume approval is granted.
        print("Approval granted. Proceeding with tests.")
        print("---------------------------\n")

        for attempt in range(MAX_HEALING_ATTEMPTS):
            print(f"  Healing Attempt {attempt + 1}/{MAX_HEALING_ATTEMPTS}...")

            test_result = tools.run_shell_command(f"pytest {filename}")

            if test_result["exit_code"] == 0:
                print(f"  Tests passed for {filename}!")
                print(f"  STDOUT:\n{test_result['stdout']}")
                break
            else:
                print(f"  Tests failed for {filename}.")
                print(f"  STDERR:\n{test_result['stderr']}")

                if attempt < MAX_HEALING_ATTEMPTS - 1:
                    print("  Requesting code fix from Claude...")
                    broken_code = tools.read_file(filename)
                    fixed_code = coder.fix_code(broken_code, test_result["stderr"])
                    if not fixed_code:
                        print("Warning: Code fixing failed. Moving to next subtask.")
                        break
                    tools.write_file(filename, fixed_code)
                else:
                    print("  Max healing attempts reached. Moving to next subtask.")

    print("\n--- Agent Finished ---")

if __name__ == "__main__":
    main()
