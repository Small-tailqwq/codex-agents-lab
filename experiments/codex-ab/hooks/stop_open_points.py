"""Stop hook: send the turn back once when the final answer leaves points open.

Reads the Stop payload on stdin. When the last assistant message contains open-ended wording,
prints a block decision whose reason becomes the next prompt. Runs at most once per turn.
"""
import json, re, sys

OPEN = re.compile("不足以|证据不足|待证|待验证|待复测|待核实|仍需|还需|需要单独|需要实测|需实测|无法判断|无法确认|无法直接|未证实|未验证|尚不能|缺少验证|有待")

payload = json.load(sys.stdin)
message = payload.get("last_assistant_message") or ""
found = sorted(set(OPEN.findall(message)))
if found and not payload.get("stop_hook_active"):
    reason = (
        "Your answer leaves points open (" + ", ".join(found) + "). Go through each open point. "
        "If the deciding evidence can be produced in this session by running, measuring, or reproducing, produce it now. "
        "Then give the full answer again with a verdict on every point and the number that decides it. "
        "Keep a point open only when its evidence cannot be obtained here, and name what is missing."
    )
    sys.stdout.reconfigure(encoding="utf-8")
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))
