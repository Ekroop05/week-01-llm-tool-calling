
import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors

from tools import lookup_order_status


# ==========================================
# 1. INITIALIZATION
# ==========================================

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env!")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# ==========================================
# 2. DEFINE TOOL SCHEMA
# ==========================================

order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the current shipping status of an order using its order ID.",
    parameters_json_schema={
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The unique order ID, for example A123."
            }
        },
        "required": ["order_id"]
    }
)

tool = types.Tool(
    function_declarations=[order_tool]
)


# ==========================================
# 3. API REQUEST WITH RETRY
# ==========================================

def generate_with_retry(contents, config, max_retries=3):

    for attempt in range(max_retries):

        try:
            return client.models.generate_content(
                model=MODEL,
                contents=contents,
                config=config
            )

        except errors.ServerError as e:

            if attempt == max_retries - 1:
                raise

            wait_time = 2 ** (attempt + 1)

            print(
                f"\nGemini server temporarily unavailable."
                f"\nRetrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)


# ==========================================
# 4. USER QUERY
# ==========================================

user_prompt = "What product did I order under ID A124?"

print("\nUSER:", user_prompt)


# ==========================================
# 5. SEND REQUEST TO GEMINI
# ==========================================

response = generate_with_retry(
    contents=user_prompt,
    config=types.GenerateContentConfig(
        tools=[tool]
    )
)

print("\n========== RAW GEMINI RESPONSE ==========")

print(
    response.model_dump_json(
        indent=2,
        exclude_none=True
    )
)


# ==========================================
# 6. CHECK FOR FUNCTION CALLS
# ==========================================

function_calls = response.function_calls

if not function_calls:

    print("\n========== FINAL AI RESPONSE ==========")
    print(response.text or "Gemini returned no text.")
    raise SystemExit


# ==========================================
# 7. EXECUTE PYTHON TOOL
# ==========================================

function_response_parts = []

for function_call in function_calls:

    print("\n========== TOOL EXECUTION ==========")

    print("Function:", function_call.name)
    print("Arguments:", function_call.args)

    if function_call.name == "lookup_order_status":

        result = lookup_order_status(
            **function_call.args
        )

    else:
        raise ValueError(
            f"Unknown function: {function_call.name}"
        )

    print("\nPython Function Result:")
    print(result)

    # Convert Python result into Gemini function response
    function_response_part = types.Part.from_function_response(
        name=function_call.name,
        response={
            "result": result
        }
    )

    function_response_parts.append(function_response_part)


# ==========================================
# 8. PREPARE CONVERSATION HISTORY
# ==========================================

# Original user message
user_content = types.Content(
    role="user",
    parts=[
        types.Part.from_text(text=user_prompt)
    ]
)

# Gemini's original function-call response
model_content = response.candidates[0].content

# Python tool results
tool_response_content = types.Content(
    role="user",
    parts=function_response_parts
)


# ==========================================
# 9. SEND TOOL RESULT BACK TO GEMINI
# ==========================================

print("\n========== SENDING TOOL RESULT TO GEMINI ==========")

final_response = generate_with_retry(
    contents=[
        user_content,
        model_content,
        tool_response_content
    ],
    config=types.GenerateContentConfig(
        tools=[tool]
    )
)


# ==========================================
# 10. FINAL ANSWER
# ==========================================

print("\n========== FINAL AI RESPONSE ==========")

print(final_response.text or "Gemini returned no text.")
