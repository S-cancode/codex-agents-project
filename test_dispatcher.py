# Offline tests: we supply tool requests ourselves; no model is involved.
import pytest

from dispatcher import dispatch_tool


def test_valid_request_returns_incident():
    # Simulate the name and JSON argument text a model could request.
    # Single quotes delimit the Python string; double quotes belong to its JSON.
    result = dispatch_tool(
        "get_incident_details",
        '{"incident_id": "INC001"}',
    )

    # Check the dictionary that came back through the dispatcher.
    assert result["synthetic"] is True
    assert result["incident_id"] == "INC001"
    assert result["order_id"] == "O102"

def test_unknown_incident_returns_error():
    # The tool name is allowed, but INC999 does not exist in our fixture.
    result = dispatch_tool(
        "get_incident_details",
        '{"incident_id": "INC999"}',
    )
    # The dispatcher catches KeyError and returns this error dictionary instead.
    assert result == {"error": "Unknown incident: INC999"}

def test_unknown_tool_is_rejected():
    # EXPECT a ValueError. match checks its message using a regular expression.
    # "unknown_tool" is deliberately invented to exercise the allowlist check.
    with pytest.raises(ValueError, match="Unknown tool"):
        dispatch_tool(
            "unknown_tool",
            '{"incident_id": "INC001"}',
        )

def test_broken_json_is_rejected():
    # The JSON below is deliberately missing the value after the colon.
    # Parsing should fail, and the dispatcher should raise our clear error.
    with pytest.raises(ValueError, match="Arguments must be valid JSON"):
        dispatch_tool(
            "get_incident_details",
            '{"incident_id": }',
        )
