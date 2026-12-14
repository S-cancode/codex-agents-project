# Our manual dispatcher, kept for comparison with the Agents SDK approach.
# json is built into Python and converts between JSON text and Python values.
import json

# Importing the function makes it available here; it does not call it.
from incident_tools import get_incident_details

# Map a permitted tool name (text) to the actual Python function.
# No parentheses after get_incident_details: store the function without running it.
ALLOWED_TOOLS = {
    "get_incident_details": get_incident_details,
}


def dispatch_tool(tool_name: str, arguments_json: str) -> dict:
    # The caller supplies a name and JSON text, such as '{"incident_id": "INC001"}'.
    # Reject unregistered names before parsing arguments or running any tool.
    if tool_name not in ALLOWED_TOOLS:
        raise ValueError("Unknown tool")

    # Try to read JSON text. If parsing succeeds, skip the except block.
    try:
        arguments = json.loads(arguments_json)
    except json.JSONDecodeError:
        # Replace the parsing error with our message; from None hides its traceback
        # when displaying this new error. It does not retry or repair the input.
        raise ValueError("Arguments must be valid JSON") from None
    
    # JSON can describe a number or list too. Require a Python dictionary here.
    # A JSON object is the JSON structure that becomes a dictionary after parsing.
    if not isinstance(arguments, dict):
        raise ValueError("Arguments must be a JSON object")

    # set(dictionary) gets its field names. Require exactly this one field:
    # no missing incident_id and no additional fields.
    if set(arguments) != {"incident_id"}:
        raise ValueError("Arguments must contain only incident_id")

    # Check the field's VALUE is text. "123" is text; 123 is a number.
    # This checks the type; it does not convert the value into text.
    if not isinstance(arguments["incident_id"], str):
        raise ValueError("incident_id must be a string")
    
    # Select the allowed function, then extract the ID to pass into it.
    tool_function = ALLOWED_TOOLS[tool_name]
    incident_id = arguments["incident_id"]

    try:
        # Parentheses execute the selected function; return sends its result back.
        return tool_function(incident_id)
    except KeyError:
        # Our incident function raises KeyError for unknown IDs. Here we turn that
        # into an error dictionary. The f-string inserts the requested ID.
        return {"error": f"Unknown incident: {incident_id}"}
