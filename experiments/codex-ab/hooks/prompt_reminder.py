"""UserPromptSubmit hook: put the request-reading rule next to every user message."""
import json, sys

json.load(sys.stdin)
context = (
    "A request stands for a situation the user wants to reach. Work that situation out from what they have said and shown "
    "in this conversation before you choose what to build, fix, or answer. A complaint points at something the user "
    "watched happen: find it in the output, logs, or recordings, and check your change against what they described. "
    "A defect you already know about is the fix only if it accounts for what they saw."
)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": context}}))
