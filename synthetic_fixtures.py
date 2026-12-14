"""Synthetic practice data; no real customer or payment data."""

# Each incident ID points to its initial alert and related order.
INCIDENTS = {
    "INC001": {
        "synthetic": True,
        "incident_id": "INC001",
        "order_id": "O102",
        "alert": "Multiple successful payment records detected for this order.",
    },

    "INC002": {
        "synthetic": True,
        "incident_id": "INC002",
        "order_id": "O103",
        "alert": "Payment record is pending despite a received success notification.",
    },
}

# Synthetic payment records, grouped by order ID.
PAYMENT_RECORDS = {
    "O102": [
        {
            "record_id": "PAY001",
            "status": "successful",
            "provider_transaction_reference": "SYNTH-TXN-102",
        },
        {
            "record_id": "PAY002",
            "status": "successful",
            "provider_transaction_reference": "SYNTH-TXN-102",
        },
    ],

    "O103": [
        {
            "record_id": "PAY003",
            "status": "pending",
            "provider_transaction_reference": "SYNTH-TXN-103",
        },
    ],
}

# Synthetic processing logs, grouped by order ID.
PIPELINE_LOGS = {
    "O102": [
        {
            "log_id": "LOG001",
            "processed_at": "2026-09-01T10:00:00Z",
            "event_id": "EVT102",
            "action": "payment_record_inserted",
            "record_id": "PAY001",
        },
        {
            "log_id": "LOG002",
            "processed_at": "2026-09-01T10:00:01Z",
            "event_id": "EVT102",
            "action": "queue_acknowledgement_timeout",
        },
        {
            "log_id": "LOG003",
            "processed_at": "2026-09-01T10:00:30Z",
            "event_id": "EVT102",
            "action": "payment_record_inserted",
            "record_id": "PAY002",
        },
    ],

    "O103": [
        {
            "log_id": "LOG004",
            "processed_at": "2026-09-01T11:00:11Z",
            "event_id": "EVT103-B",
            "event_occurred_at": "2026-09-01T11:00:10Z",
            "action": "payment_status_updated",
            "record_id": "PAY003",
            "status_written": "successful",
        },
        {
            "log_id": "LOG005",
            "processed_at": "2026-09-01T11:00:20Z",
            "event_id": "EVT103-A",
            "event_occurred_at": "2026-09-01T11:00:00Z",
            "action": "payment_status_updated",
            "record_id": "PAY003",
            "status_written": "pending",
        },
    ],
}