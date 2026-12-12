# Where repeated questions hide

Agents' repeated questions leave traces in the project. Read these, never an agent's chat history, past sessions or memory.

## The asks log: `.business/asks.md`

This log exists only if the person said yes to keeping it. Then agents add a line each time they have to ask a person something, as the note at the top of BUSINESS.md tells them:

`- 2026-11-14 · <who was asked> · <the question> → <the answer, or "waiting">`

Never create it without that yes. It's in `.business/`, so it stays out of the repo. Count each topic: the same decision asked twice, in any words, is a repeat.

## The project's history

| Where | What a repeat looks like | How to read it |
|---|---|---|
| Agent rule files (the instruction files agents read before they start) | Each rule added is a question that got answered, often after it came up more than once | The git history of each agent rule file |
| Commits | Reverts, "fix again", "as discussed", the same file fixed twice in a week | Commit titles and dates from the last 8 weeks |
| Code comments | `TODO: ask`, "check with", "not sure if" | Search the code for those phrases |
| Notes and decision docs | "Agreed", "decided", a FAQ, meeting notes | Read the folders the person names, or `docs/`, `notes/` |
| BUSINESS.md history | An Open question that came back after being answered | BUSINESS.md's git history |

## With the person's yes

| Where | What a repeat looks like |
|---|---|
| GitHub pull request reviews | The same comment on different pull requests ("where's the test?") |
| GitHub issues and discussions | A question asked in more than one issue |

These hold other people's words: read only, quote without names, and hide personal details.

## Always

- Never read anything outside the project: no home folder, no agent tool's own folders, memory, chat or email.
- Read only; change nothing in these sources.
- Hide secrets, emails and phone numbers before anything is written.
