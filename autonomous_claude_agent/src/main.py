import sys
import json
import anthropic
from . import config
from . import tools

# This will be the main orchestrator for our autonomous Claude agent.

MAX_TURNS = 10

def main():
    """The main entry point for the autonomous agent."""
    print("--- Autonomous Claude Agent Initialized ---")

    if not config.check_api_key():
        sys.exit(1)

    client = anthropic.Anthropic(api_key=config.ANTHROPIC_API_KEY)

    # Define the available tools
    available_tools = [
        {
            "name": "google_search",
            "description": "Performs a Google search for a given query and returns the top results.",
            "input_schema": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query."
                    }
                },
                "required": ["query"]
            }
        }
    ]

    # Define the Goal
    high_level_goal = "Find out what the main purpose of the website 'example.com' is."
    print(f"Objective: {high_level_goal}\n")

    # Conversation history
    conversation_history = [{"role": "user", "content": high_level_goal}]

    # Core Orchestrator Loop
    for turn in range(MAX_TURNS):
        print(f"--- Turn {turn + 1}/{MAX_TURNS} ---")

        try:
            response = client.messages.create(
                model="claude-3-haiku-20240307",
                max_tokens=2048,
                messages=conversation_history,
                tools=available_tools,
                tool_choice={"type": "auto"}
            )
        except Exception as e:
            print(f"An error occurred while communicating with Claude: {e}")
            break

        response_message = response.content[-1]
        conversation_history.append({"role": response_message.role, "content": response_message.content})

        if response_message.stop_reason == "tool_use":
            tool_use = next((block for block in response_message.content if block.type == 'tool_use'), None)
            if not tool_use:
                print("Error: Model indicated tool use, but no tool block was found.")
                break

            tool_name = tool_use.name
            tool_input = tool_use.input
            tool_use_id = tool_use.id

            print(f"Claude wants to use the '{tool_name}' tool.")
            print(f"Tool input: {tool_input}")

            if tool_name == "google_search":
                tool_result = tools.google_search(query=tool_input.get("query"))

                # Add the tool result to the conversation history
                conversation_history.append({
                    "role": "user",
                    "content": [
                        {
                            "type": "tool_result",
                            "tool_use_id": tool_use_id,
                            "content": tool_result
                        }
                    ]
                })
            else:
                print(f"Unknown tool: {tool_name}")
                break
        else:
            final_answer = next((block.text for block in response_message.content if block.type == 'text'), None)
            print("\n--- Claude's Final Answer ---")
            print(final_answer)
            print("---------------------------\n")
            print("Goal achieved or agent decided to stop.")
            break

    print("--- Orchestrator Loop Finished ---")

if __name__ == "__main__":
    main()
