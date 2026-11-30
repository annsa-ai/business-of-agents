# Adding an open question

Do this for every question you would otherwise ask the person.

1. **In BUSINESS.md:** add one line under `## Open questions`, above its `Sources:` line:
   `- **For <who>:** <the question, with what you found>`
   `<who>` comes from Who owns what; if nobody owns it, the person who runs the business. Open questions holds seven at most. When it's full, the question goes only in the file below, unless it's about money: then it goes first and the last one moves out.
2. **In `.business/decisions.json`:** add the question to the list, creating the file as `[]` if it's missing:

   ```json
   {"for": "Jo", "skill": "goals", "question": "Which wins when profit and hours clash?",
    "why": "Both are Jo's goals and the answers don't say", "options": ["Profit", "Hours", "Not sure yet: find out first"],
    "recommended": "Not sure yet: find out first", "multi": false}
   ```

   Give two or more options and mark exactly one as `recommended` (or set `"multi": true` when several can be picked).
3. Add `.business/` to `.gitignore` if it isn't there, in a git repo only.

Two questions are the same when answering one answers the other: keep one, and list both skills in `skill`.
