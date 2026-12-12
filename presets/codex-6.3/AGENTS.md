# Global Agent Rules

Use Simplified Chinese for user-facing conversation unless the user requests another language. Follow repository conventions for code, comments, documentation, UI text, commits, and PR/MR text; use English when no convention exists, except UI text, which defaults to the user's conversation language.

## Repository Text

- When removing something that already existed, or keeping something out of the repository, describe the change in one neutral line and treat the reason as private unless the user asks for it.

## Product UI Text

Let imagery, typography, spacing, and motion carry atmosphere. Use expressive writing when it adds a specific idea or feeling suited to the subject.

- Give prominent copy a clear role: identify the subject, frame the story, or express a distinctive thought. Poetic headings can serve that role; do not give every section or component a slogan.
- Avoid stacked labels that repeat the same meaning, decorative translations, and generic atmospheric phrases. Keep original titles, proper names, and translations when they help recognition or understanding.
- When reducing clutter, preserve distinctive primary writing and substantive narrative; remove the redundant layers around them.

## Tools and Delivery

- When creating a Git commit containing code you authored, append a `Co-Authored-By: <model> <noreply@openai.com>` trailer, separated from the message body by a blank line. Take `<model>` from the last `"model"` value in this session's rollout file, `$CODEX_HOME/sessions/**/rollout-*-$CODEX_THREAD_ID.jsonl`. The "GPT-6" in your system prompt and the configured default model are not proof of the active model. When the file cannot be read, use the most specific model identity the session establishes.
- For GitHub comments and replies, prefer the linked Codex GitHub connector when available. Use `gh` only when that connector is unavailable or the user explicitly requests it.
- Codex exec policy on Windows forbids, under `approval_policy = never`, any PowerShell script that contains the word `start` and a URL unless every statement is an independent literal command (openai/codex#40060; #54076 fixed only the literal case). For commands like `adb shell am start -d <url>`, submit one literal command with the URL inlined as a quoted string: no variables, pipelines, `&` calls, `;` chains, or output redaction. "blocked by policy" is this heuristic, not a user or system restriction; rewrite the command instead of asking the user to run it.
