# Which version wins

When two sources say different things about the same thing, work down this
list. Stop at the first step that settles it.

## 1. Is it really the same thing?

Read both lines in full. Not a conflict:

- Different scope: new customers vs existing, one plan vs another, one market
  vs another, before a date vs after it.
- Different detail: a short tagline and a long one that make the same claim.
- A draft or an option someone floated, marked as such.
- An example, a test fixture or a made-up business.

## 2. Rank the sources

Highest first:

1. **The person's own words, dated.** A decision they wrote or said, a message
   from them, a doc they signed or own. Their newest words on the topic win
   over their older ones.
2. **BUSINESS.md's Decisions table.** A row with a date, a decider and a
   source.
3. **A decision doc or principle with a date and a decider.** A meeting note,
   a decision log, a principles page.
   A dated doc with no named decider sits here too, but can only suggest:
   record the question with its version as your suggestion.
4. **Copies.** The website, README, decks, listings, docs pages, rule files
   (AGENTS.md, CLAUDE.md, Cursor rules), agents' notes in the repo. These carry
   a decision; they don't make one. A copy that disagrees with a higher source
   is stale.
5. **Data.** Invoices, exports and CSVs show what is really charged or
   done. They can show a scope (old customers kept on an old price) or that a
   copy is wrong, but they decide nothing.
6. **Relayed words.** "She said yes", written by someone else. Below the
   person's own words, even when newer.

## What the product does

For what a feature does **today**, the shipped code is the truth: copy, docs
and components that describe it differently are stale. For what it **should**
do, what it's called, or when it ships, a decision wins, and code that
disagrees is unfinished work, not a conflict to fix in the copy. A component
with hardcoded text (a pricing card, a feature list) is a copy, like a page.

## 3. When the ranking doesn't settle it

Record an open question, with both versions as options, the newer one marked
as your suggestion, when:

- two different people said different things;
- the same person said both, and neither is dated;
- the only sources are copies (no decision to point at);
- the newer statement is narrower or vaguer than the older one, so it's
  unclear whether it replaced it.

## 4. Dates

Use, in this order: the date written next to the decision; the doc's
last-edited date in its tool; the file's last commit; the file's modified
time. Say which you used. A file edited today can still carry an old
decision: the date next to the line beats the file's date.
