# Apply pasted answers

Read this when someone pastes text that starts "Your decisions, answers". Do it now or in a later session.

1. Each line reads `Q1 · <question> → <answer>`. Match it to the open question by its words, not only its id. If an answer could fit two questions, ask which.
2. Update the section the question came from. If the answer means a line outside BUSINESS.md should change too (an AGENTS.md command, a stale price on the site), show that line and the new text, and change it only after the person confirms in this chat.
3. Remove the question from Open questions and from `.business/decisions.json`. If Open questions now holds fewer than seven, move the next question from `decisions.json` up. Change the status line once a section has nothing open.
4. If AGENTS.md (or CLAUDE.md, GEMINI.md, Copilot's file) doesn't point to BUSINESS.md and no setup answer below covers it, offer the line from the Business skill's "Point agents at BUSINESS.md" step (`<skills folder>/business/SKILL.md`). Add it only after the person says yes.
5. An answer to a setup question is the person's yes to that change only: add the BUSINESS.md line to the agent files they picked, and, on a yes to the asks log, the logging sentence from Ask Less to the note at the top of BUSINESS.md. "Not now" or "No" changes nothing.
6. Rebuild the page: write `.business/business.html` again, as `<skills folder>/review/references/pages.md` says.

Done when every pasted answer is applied or has a question back to the person, and Open questions holds only what is still open.
