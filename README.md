# Data-incident investigation: a guided Python project

Status: `incident_tools.py` returns the synthetic INC001 fixture and raises
`KeyError` for unknown incident IDs. `test_incident_tools.py` checks both cases
offline. Tool argument validation and the API round trip are still to come.
No live API request has been made.

Run the offline tests from this directory:

```sh
.venv/bin/python -m pytest -v
```

## Step 1: environment setup

A local `.venv` has been created using Python 3.14.4.
From this directory, run:

```sh
source .venv/bin/activate
python -m pip install -r requirements.txt
python -c 'import sys, openai, pytest; print(sys.executable); print("openai", openai.__version__); print("pytest", pytest.__version__)'
```

`requirements.txt` lists the official OpenAI SDK and pytest. Installation
downloads packages but makes no model request. Versions are initially unpinned;
we can record the installed versions after verifying the environment.

The SDK will later read `OPENAI_API_KEY` from the process environment.
No key is needed for fixture development or offline tests. Do not put keys in
source files, terminal output, chat, or version control. This project does not
load `.env` files; their ignore rules are a precaution if Git is added later.

## Learning sequence

1. Set up the environment, then pause for an understanding check.
2. Implement `get_incident_details(incident_id)` in `incident_tools.py` together.
3. Add offline pytest tests for the fixture, unknown IDs, and invalid tool arguments.
4. Define a tool schema and implement the Responses API round trip in `investigate.py`.
5. Run a live demonstration only as a separate explicit action.

The planned data flow is: prompt and schema → model tool request → Python
validation and allowlisted function → tool result → final model explanation.
Python executes the function. The model requests it.

All fixture data will be explicitly labelled synthetic. Incident `INC001`
concerns order `O102`, with two successful payment records: distinct record IDs
and the same provider transaction reference. These duplicate records do not
prove that two actual charges occurred.

The implementation will validate the tool name and arguments, execute only an
explicitly allowlisted function, return results using the function call's
`call_id`, print a readable trace without secrets, and enforce a finite limit.
Offline tests will not contact OpenAI. The milestone remains incomplete until
a real tool-calling round trip succeeds and the learner can explain each step.

## Official references

- [Python SDK setup and Responses API quickstart](https://developers.openai.com/api/docs/quickstart)
- [Function calling](https://developers.openai.com/api/docs/guides/function-calling)
