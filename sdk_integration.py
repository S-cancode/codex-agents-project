# This file prepares one SDK agent and prints tool metadata. No Runner call yet.
import json

# Agent holds configuration; function_tool prepares a Python function as a tool.
from agents import Agent, Runner, function_tool
# Reuse our original function without changing the manual dispatcher or tests.
from incident_tools import get_incident_details, get_payment_records, get_pipeline_logs

# Pass the function itself, without calling it. The SDK reads its name, docstring,
# and argument type hints to create tool metadata and an execution wrapper.
# incident_tool is our variable name; the model-facing name is get_incident_details.
incident_tool = function_tool(get_incident_details)

# Prepare the payment lookup function as an SDK tool.
payment_tool = function_tool(get_payment_records)

# Prepare the pipeline logs lookup function as an SDK tool.
pipeline_tool = function_tool(get_pipeline_logs)

# Creating an Agent only configures it. A later Runner call will start execution.
agent = Agent(
    name="Incident investigator",
    model="gpt-4.1-mini",
    # Instructions guide the model's behaviour; naming a tool here does not register it.
    instructions=(
        "Investigate the requested incident using only returned evidence. "
        "First retrieve the incident alert and identifiers. "
        "Use the returned order ID to retrieve both payment records and pipeline logs. "
        "State that the data is synthetic. "
        "When logs contain event times and processing times, compare both "
        "sequences and explain any differences supported by the evidence. "
        "Organise your report into: Observed facts, Likely explanations, "
        "Uncertainty, and Recommended next checks. "
        "Cite payment record IDs and log IDs when supporting your findings. "
        "Clearly distinguish direct observations from inferred explanations. "
        "If evidence is missing or a tool fails, explain the limitation. "
        "Never treat duplicate payment records as proof of two actual charges. "
        "Do not claim you checked a payment provider unless a tool returned "
        "evidence from that provider."
    ),
    # This list registers the prepared tool with this particular agent.
    tools=[incident_tool, payment_tool, pipeline_tool],
)

# These prints are for us to inspect the generated tool, not messages to the model.
# Removing them would not remove the tool or change its registration.
print("Tool name:", incident_tool.name)
print("Description:", incident_tool.description)
# params_json_schema holds the input rules. dumps converts them to JSON text;
# indent=2 adds spacing so the output is easier to read.
print(json.dumps(incident_tool.params_json_schema, indent=2))

# Define how to run the investigation; this does not start it yet.
def run_investigation(incident_id: str):
    result = Runner.run_sync(
        agent,
        f"Investigate {incident_id}",
        max_turns=5,
    )

    # Walk through the events recorded during the completed run.
    for item in result.new_items:
        if item.type == "tool_call_item":
            call = item.raw_item
            print("TOOL REQUEST:", call.name)
            print("ARGUMENTS:", call.arguments)
            print("CALL ID:", call.call_id)

        elif item.type == "tool_call_output_item":
            print("TOOL RESULT FOR:", item.raw_item["call_id"])
            print(json.dumps(item.output, indent=2))

    print("FINAL ANSWER:", result.final_output)

        
    return result
