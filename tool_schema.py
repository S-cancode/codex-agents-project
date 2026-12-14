# Handwritten tool schema for our manual Responses API approach.
# This describes the tool; it does not execute it or contact a model.
# sdk_integration.py generates its own schema and does not read this file.
INCIDENT_TOOL = {
    "type": "function",
    # The name a model would use when requesting this tool.
    "name": "get_incident_details",
    # Explain what the tool provides so the model can decide when to request it.
    "description": (
        "Retrieve synthetic incident details and related "
        "payment records using an incident ID."
    ),
    # Describe the requested arguments, not the data returned by the function.
    "parameters": {
        "type": "object",
        # The only defined argument is incident_id, and its value must be text.
        "properties": {
            "incident_id": {"type": "string"}
        },
        # Defining a property alone does not make it mandatory; required does.
        "required": ["incident_id"],
        # Reject fields other than the ones listed in properties.
        "additionalProperties": False,
    },
    # Ask the API to enforce this schema when generating tool arguments.
    # Our manual dispatcher also validates requests before executing a function.
    "strict": True,
}
