"""Stop hook: once per turn, send the turn back to compare the outcome with what the user described."""
import json, sys

payload = json.load(sys.stdin)
if not payload.get("stop_hook_active"):
    reason = (
        "Before you finish, check the outcome from the user's side. Reread their last message and what they said earlier "
        "in this conversation: what did they see or want, in their own terms? Then look at the actual outcome the way they "
        "would (run it, open it, read its output) and compare it with that and with any reference they have, such as how "
        "they do the job by hand. If something they would still complain about remains and you can fix it here, keep "
        "working. If nothing remains, give your final answer again."
    )
    print(json.dumps({"decision": "block", "reason": reason}))
