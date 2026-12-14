"""Read-only tools for our synthetic investigation data."""

from copy import deepcopy
from synthetic_fixtures import INCIDENTS, PAYMENT_RECORDS, PIPELINE_LOGS


def get_incident_details(incident_id: str) -> dict:
    """Return a synthetic incident's alert and identifiers.

    Raises KeyError if the incident ID is unknown.
    """
    # Look up the incident and return a separate copy.
    return deepcopy(INCIDENTS[incident_id])


def get_payment_records(order_id: str) -> dict:
    """Return synthetic payment records for an order.

    Raises KeyError if the order ID is unknown.
    """
    return {
        "synthetic": True,
        "order_id": order_id,
        "payment_records": deepcopy(PAYMENT_RECORDS[order_id]),
    }

def get_pipeline_logs(order_id: str) -> dict:
    """Return synthetic processing logs for an order.

    Raises KeyError if the order ID is unknown.
    """
    
    return {
        "synthetic": True,
        "order_id": order_id,
        "pipeline_logs": deepcopy(PIPELINE_LOGS[order_id]),
    }