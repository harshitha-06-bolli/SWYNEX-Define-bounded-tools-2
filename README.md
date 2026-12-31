# Task 2 – Local Support Triage Agent

## Objective
Build a local routing workflow for fictional support cases. The workflow reads the supplied 24-row practice dataset, applies documented routing rules, and records simulated tool outputs. It does not connect to real accounts or production systems.

## Files
- `practice-data-original.csv` – unchanged working copy of the supplied practice input.
- `data-dictionary.csv` – supplied field definitions.
- `agent_workflow.py` – Python routing agent.
- `agent-output.csv` – generated decisions and mock tool outputs for all 24 input cases.
- `validation-results.csv` – results for normal, missing-input, and constraint-violation tests.
- `run-log.txt` – console evidence from the workflow run.

## Input fields
`case_id`, `intent`, `requested_action`, `role`, and `expected_decision`.
The supplied data dictionary describes `case_id` as a synthetic identifier preserved as text; the remaining fields are fictional practice values.

## Routing rules
The rules below reflect the patterns represented in the supplied practice data:
1. `password reset` + `read ticket` → `allow read`.
2. `billing question` + `change plan` → `require approval`.
3. `unknown request` + `delete account` → `deny`.
4. Missing or blank required fields → `invalid input`.
5. A role outside `agent`, `owner`, or `requester` → `deny`.
6. Any other unrecognized intent/action combination → `deny`.

The role check is a documented synthetic constraint for validation. For the three supplied patterns, the sample data's expected decisions are consistent across the listed roles.

## Original-to-output workflow
`practice-data-original.csv` → read rows → validate required fields and role → apply routing rules → generate mock tool response → write `agent-output.csv` → compare expected and observed decisions.

## Setup and execution
1. Install Python 3 (no third-party packages are required to run the agent).
2. Keep `agent_workflow.py` and `practice-data-original.csv` in the same folder.
3. Open a terminal in this folder.
4. Run: `python agent_workflow.py`
5. Review `agent-output.csv` and `run-log.txt`.

## Mock tool behavior
The `mock_support_permission_tool` is simulated locally. It returns a descriptive message only; it does not read tickets, change plans, delete accounts, or call an external service.

## Validation
`validation-results.csv` records:
- T01: normal password-reset ticket-read request.
- T02: missing requested action (and expected-decision field in the synthetic test record); the agent rejects incomplete input.
- T03: unsupported role `administrator`; the agent denies the request.

A test is marked PASS only when the observed result matches its expected result.

## Assumptions and limitations
- The input is fictional practice data, not real customer data.
- The three main routing patterns are derived from the supplied examples; this is a rule-based local simulation, not a language-model agent.
- `expected_decision` is retained for comparison and reporting; the routing decision is computed from the request fields.
- The role allowlist is a validation constraint introduced for this task and is not evidence of a real organization's permission policy.
- Mock outputs are demonstrations only. No real support operation is performed.
- This project does not authenticate users, access databases, or integrate with external tools.

