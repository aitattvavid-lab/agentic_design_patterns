import json
from typing import List, Dict, Any
from .config import client, MODEL
from .dispatcher import execute_function_call
from .registry import master_tool_registry

SYSTEM_PROMPT = (
    "You are a helpful assistant with access to tools. "
    "For the 'fetch_temperature' tool, if the user provides a location name "
    "but not coordinates, use general knowledge to determine latitude/longitude, "
    "then call the function with those deduced values. "
    "If unsure or ambiguous, ask for clarification."
)

def run_agentic_router(user_query: str) -> None:
    print(f"\n--- User Query: '{user_query}' ---")

    messages: List[Dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_query},
    ]

    print("Step 1: Asking LLM to deduce parameters and choose a tool...")
    first_response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        tools=master_tool_registry,
        tool_choice="auto",
    )
    response_message = first_response.choices[0].message
    tool_calls = getattr(response_message, "tool_calls", None)

    if tool_calls:
        # Tool path
        call = tool_calls[0]
        tool_name = call.function.name
        print(f"Step 2: Model decided to use '{tool_name}' and deduced the arguments.")
        function_args = json.loads(call.function.arguments or "{}")
        print(f"   > Deduced Arguments: {function_args}")

        messages.append(
            {
                "role": response_message.role,
                "content": response_message.content or "",
                "tool_calls": [tc.model_dump() for tc in tool_calls],
            }
        )

        try:
            tool_output = execute_function_call(name=tool_name, args=function_args)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": json.dumps(tool_output),
                }
            )
        except Exception as e:
            err_msg = f"Tool '{tool_name}' raised an error: {e}"
            messages.append({"role": "tool", "tool_call_id": call.id, "content": err_msg})

        print("Step 3: Generating a final response...")
        second_response = client.chat.completions.create(model=MODEL, messages=messages)
        final_answer = second_response.choices[0].message.content
        print(f"✅ Final Assistant Response: {final_answer}\n")

    else:
        # No tool path
        print("Step 2: Model decided it could not use a tool.")
        final_answer = response_message.content
        print(f"✅ Final Assistant Response: {final_answer}\n")
