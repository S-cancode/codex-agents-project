# Offline tests: call our Python function directly, without using a model.
from datetime import datetime

import pytest

from incident_tools import get_incident_details, get_payment_records, get_pipeline_logs


# Pytest discovers functions whose names start with test_.
def test_known_incident_returns_synthetic_details():
    # Store the returned dictionary so we can check its contents.
    details = get_incident_details("INC001")

    # assert fails the test if its condition is false. "is True" checks a boolean.
    assert details["synthetic"] is True
    assert details["incident_id"] == "INC001"
    assert details["order_id"] == "O102"
    assert details["alert"] == "Multiple successful payment records detected for this order."

    # The alert gives us a starting point, not payment evidence or a diagnosis.
    assert "payment_records" not in details
    assert "evidence_note" not in details


def test_payment_records_returns_synthetic_evidence_for_order():
    # Use the separate evidence tool with an ORDER ID, not an incident ID.
    details = get_payment_records("O102")
    assert details["synthetic"] is True
    assert details["order_id"] == "O102"
    assert "evidence_note" not in details

    # Extract the list. [0] selects its first record; [1] selects its second.
    payments = details["payment_records"]
    assert len(payments) == 2
    # Verify the important evidence: different record IDs, one shared transaction.
    assert payments[0]["record_id"] != payments[1]["record_id"]
    assert payments[0]["status"] == "successful"
    assert payments[1]["status"] == "successful"
    assert payments[0]["provider_transaction_reference"] == "SYNTH-TXN-102"
    assert payments[1]["provider_transaction_reference"] == "SYNTH-TXN-102"


def test_pipeline_logs_returns_synthetic_evidence_for_order():
    details = get_pipeline_logs("O102")
    assert details["synthetic"] is True
    assert details["order_id"] == "O102"

    # Verify the evidence sequence, without testing a model's diagnosis.
    logs = details["pipeline_logs"]
    assert len(logs) == 3
    assert [log["log_id"] for log in logs] == ["LOG001", "LOG002", "LOG003"]
    assert all(log["event_id"] == "EVT102" for log in logs)
    assert logs[0]["action"] == "payment_record_inserted"
    assert logs[0]["record_id"] == "PAY001"
    assert logs[1]["action"] == "queue_acknowledgement_timeout"
    assert logs[2]["action"] == "payment_record_inserted"
    assert logs[2]["record_id"] == "PAY002"


def test_second_incident_links_to_its_own_payment_and_logs():
    # Follow the identifiers through all three tools, as the agent should.
    incident = get_incident_details("INC002")
    assert incident["synthetic"] is True
    assert incident["incident_id"] == "INC002"
    assert incident["order_id"] == "O103"
    assert "payment_records" not in incident
    assert "evidence_note" not in incident

    payments = get_payment_records(incident["order_id"])
    history = get_pipeline_logs(incident["order_id"])
    assert payments["synthetic"] is True
    assert history["synthetic"] is True
    assert payments["order_id"] == history["order_id"] == "O103"
    assert len(payments["payment_records"]) == 1
    payment = payments["payment_records"][0]
    assert payment["record_id"] == "PAY003"
    assert payment["status"] == "pending"

    logs = history["pipeline_logs"]
    assert len(logs) == 2
    first, second = logs
    assert first["log_id"] == "LOG004"
    assert second["log_id"] == "LOG005"
    assert first["record_id"] == second["record_id"] == payment["record_id"]
    assert first["event_id"] == "EVT103-B"
    assert second["event_id"] == "EVT103-A"
    assert first["status_written"] == "successful"
    assert second["status_written"] == payment["status"]

    # Parse timestamps as dates: event order differs from processing order.
    # This checks fixture evidence, not whether a model diagnoses it correctly.
    assert datetime.fromisoformat(first["timestamp"]) < datetime.fromisoformat(second["timestamp"])
    assert datetime.fromisoformat(first["event_occurred_at"]) > datetime.fromisoformat(second["event_occurred_at"])


def test_unknown_incident_raises_key_error():
    # This test EXPECTS KeyError. No error (or the wrong type) makes the test fail.
    # "as error" captures the exception so we can inspect it afterwards.
    with pytest.raises(KeyError) as error:
        get_incident_details("INC999")

    # .args contains values passed to KeyError. The comma makes a one-item tuple.
    assert error.value.args == ("INC999",)
