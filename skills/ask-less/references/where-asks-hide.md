# Where repeated questions hide

Agents' repeated questions leave traces in the project. Read these, never an agent's chat history, past sessions or memory.

## The asks log: `.business/asks.md`

Agents add a line here each time they have to ask a person something, as the note at the top of BUSINESS.md tells them:

`- 2026-11-14 · <who was asked> · <the question> → <the answer, or "waiting">`

Create the file with a one-line header if it's missing. It's in `.business/`, so it stays out of the repo. Count each topic: the same decision asked twice, in any words, is a repeat.

## The project's history

| Where | What a repeat looks like | How to read it |
|---|---|---|
| Agent rule files (AGENTS.md, CLAUDE.md, `.cursor/rules/`) | Each rule added is a question that got answered, often after it came up more than once | `git log -p -- AGENTS.md CLAUDE.md .cursor/rules` |
| Commits | Reverts, "fix again", "as discussed", the same file fixed twice in a week | `git log --since="8 weeks ago" --format="%ad %s" --date=short` |
| Code comments | `TODO: ask`, "check with", "not sure if" | `grep -rn -i "todo.*ask\|check with\|not sure if"` |
| Notes and decision docs | "Agreed", "decided", a FAQ, meeting notes | Read the folders the person names, or `docs/`, `notes/` |
| BUSINESS.md history | An Open question that came back after being answered | `git log -p -- BUSINESS.md` |

## With the person's yes

| Where | What a repeat looks like |
|---|---|
| GitHub pull request reviews | The same comment on different pull requests ("where's the test?") |
| GitHub issues and discussions | A question asked in more than one issue |
| Connected chat, email or tracker | The same question to the founder in different threads |

These hold other people's words: read only, quote without names, and hide personal details.

## Always

- Never read `~/.claude/projects/`, `~/.codex/sessions/` or any agent's memory folder.
- Read only; change nothing in these sources.
- Hide keys, passwords, emails and phone numbers before anything is written.
