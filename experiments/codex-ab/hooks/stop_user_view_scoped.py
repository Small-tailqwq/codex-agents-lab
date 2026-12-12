"""Stop hook: stop_user_view.py, with the list split into what the user asked about (fix) and other problems (report)."""
import json, sys

payload = json.load(sys.stdin)
if not payload.get("stop_hook_active"):
    reason = (
        "Before you finish, set aside your own explanation of the problem and look at the result as the user would. "
        "Run or open the thing they were talking about and read its whole output, including the numbers you did not set "
        "out to change. Compare each of them with any reference the user left, such as their own recordings or earlier "
        "results. List everything there the user would still be unhappy with, then sort the list in two. Items that belong "
        "to what the user asked for or complained about: fix them here and check again. Items that are a different "
        "problem: leave the code as it is and report them. Then give your final answer as a complete reply that keeps the "
        "verdicts and findings from your earlier draft that still hold."
    )
    print(json.dumps({"decision": "block", "reason": reason}))
