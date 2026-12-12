"""Stop hook: once per turn, make the model list what the user would still be unhappy with in the full output."""
import json, sys

payload = json.load(sys.stdin)
if not payload.get("stop_hook_active"):
    reason = (
        "Before you finish, set aside your own explanation of the problem and look at the result as the user would. "
        "Run or open the thing they were talking about and read its whole output, including the numbers you did not set "
        "out to change. Compare each of them with any reference the user left, such as their own recordings or earlier "
        "results. List everything there the user would still be unhappy with. If the list has anything you can fix here, "
        "fix it and check again. Then give your final answer."
    )
    print(json.dumps({"decision": "block", "reason": reason}))
