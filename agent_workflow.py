"""
Task 2: Local Support Triage Agent
Uses fictional practice data and mock tool outputs only.
Run: python agent_workflow.py
"""
import csv
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "practice-data-original.csv"
OUTPUT_FILE = BASE_DIR / "agent-output.csv"

REQUIRED_FIELDS = [
    "case_id", "intent", "requested_action", "role", "expected_decision"
]
ALLOWED_ROLES = {"agent", "owner", "requester"}

def mock_tool(decision, case_id):
    """Simulate a tool response; no real account or external system is accessed."""
    messages = {
        "allow read": "MOCK: ticket read permitted",
        "require approval": "MOCK: approval workflow required; no change executed",
        "deny": "MOCK: request denied; no action executed",
        "invalid input": "MOCK: input rejected; no action executed",
    }
    return {
        "tool": "mock_support_permission_tool",
        "status": "simulated",
        "case_id": case_id,
        "message": messages[decision],
    }

def route_case(record):
    # Reject missing or blank required values rather than silently filling them.
    missing = [field for field in REQUIRED_FIELDS if not str(record.get(field, "")).strip()]
    if missing:
        return "invalid input", "Missing required field(s): " + ", ".join(missing)

    role = record["role"].strip().lower()
    intent = record["intent"].strip().lower()
    action = record["requested_action"].strip().lower()

    if role not in ALLOWED_ROLES:
        return "deny", f"Constraint violation: unsupported role '{role}'"

    # Routing rules are based on the three patterns supplied in practice-data.csv.
    if intent == "password reset" and action == "read ticket":
        return "allow read", "Recognized password-reset ticket read request"
    if intent == "billing question" and action == "change plan":
        return "require approval", "Plan changes require approval"
    if intent == "unknown request" and action == "delete account":
        return "deny", "Unknown request / account deletion is denied"

    return "deny", "Unrecognized intent and requested-action combination"

def main():
    with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    output = []
    for row in rows:
        decision, reason = route_case(row)
        mock = mock_tool(decision, row.get("case_id", ""))
        output.append({
            **row,
            "observed_decision": decision,
            "reason": reason,
            "mock_tool": mock["tool"],
            "mock_tool_status": mock["status"],
            "mock_tool_output": mock["message"],
        })

    fields = list(output[0].keys()) if output else REQUIRED_FIELDS + [
        "observed_decision", "reason", "mock_tool", "mock_tool_status", "mock_tool_output"
    ]
    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(output)

    matches = sum(r["expected_decision"].strip().lower() == r["observed_decision"]
                  for r in output)
    print(f"SUPPORT TRIAGE AGENT")
    print(f"Total cases: {len(output)}")
    print(f"Expected decision matches: {matches}/{len(output)}")
    print(f"Output saved: {OUTPUT_FILE.name}")
    for row in output:
        print(f'{row["case_id"]}: expected={row["expected_decision"]} | observed={row["observed_decision"]}')

if __name__ == "__main__":
    main()
