# Synthetic investigation answer key

For developer review only. Do not include this file in agent
instructions, tool results, or model requests.

## INC001

Expected explanation:
Repeated processing of EVT102, possibly following an acknowledgement
timeout, led to two payment-record inserts.

Supporting evidence:
PAY001 and PAY002 share a transaction reference.
LOG001 and LOG003 record inserts for the same event.
LOG002 records an acknowledgement timeout between them.

Uncertainty:
Retry/redelivery is an inference; its exact mechanism is not confirmed.
Actual provider charge counts are not established.

## INC002

Expected explanation:
An older pending event was processed after a newer success event, overwriting PAY003’s status with pending..

Supporting evidence:
LOG004 and LOG005 show event times, processing times, and status writes
for PAY003. Its current stored status is pending.

Uncertainty:
The reason for delayed processing is not established.
Actual provider charge status has not been independently checked.