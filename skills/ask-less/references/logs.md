# Reading past sessions by hand

Past Claude Code sessions live in `~/.claude/projects/<folder>/` as `.jsonl` files, one folder per project (the project path with `/` turned into `-`). Codex keeps sessions in `~/.codex/sessions/`, and each file's first line names its folder.

1. **List first, read nothing.** Show the person the folder names and how many session files each holds (`ls`, and a count of files from the last 14 days). Ask: "May I read these past Claude Code and Codex sessions on this computer?" Read nothing until they say yes. Nobody there to say yes: skip this and record an open question.
2. **Only this project.** Read the folder that matches this project exactly, plus its worktrees. Other folders: ask which belong to this business first.
3. **Find the asks.** In the last 14 days, find the times an agent asked the person something and waited (a question to the person, or an ask-user tool call), and the person's next reply. Search with `grep` for `?` in the assistant's messages and for ask-user tool calls, then read around each hit.
4. **Hide private details before you write or show anything.** Replace keys, tokens, passwords, email addresses, phone numbers and long hex ids with `[redacted]`.
5. **Write** each ask to `~/.ask-less/asks.jsonl`, outside any repo: one line each, with `id`, `question`, `time` and `next_message`. Offer to delete the folder when you're done.

No sessions on this computer (Cursor, or a cloud agent): ask the person to paste a week of their agents' questions and their replies, and read that the same way.
