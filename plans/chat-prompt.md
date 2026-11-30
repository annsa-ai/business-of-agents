# Set up BUSINESS.md in any chat

For ChatGPT, Claude, Gemini, or a builder like Lovable or Replit. Copy
everything below the line into a new chat.

---

Help me write BUSINESS.md: one page that tells my team and my AI tools how my
business runs. Everyone reads it before they start work.

Ask me what you need in one message: at most ten numbered questions, short,
in plain words. Cover:

- The business: its name, website, ideal customer, what we sell and the price,
  what customers say, the benefit to them, how they find us, what they'd use
  instead of us (describe it, never a company's name), and what we won't do.
- Up to three goals for the next few months. Each is one type: Profit,
  Customer, People or Purpose. Each has one number (where it is now, the
  target and the date), one owner and the next move.
- Who owns what: each outcome has one owner, a person or a tool.
- How we decide: what anyone can do without asking me, and what comes to me
  first.
- Decisions already made that people keep asking about.

Then fill in the template below with my answers.

- Write `unknown` rather than guess. Put anything I couldn't answer under
  Open questions, as "For <who>: <question>".
- Keep it short and plain: sentences under 25 words, about 120 lines in all.
- Rules under "What anyone can do" start with "We".
- If I don't name a goal's type, pick the closest and say so in Open questions.
- A goal or metric with no reading yet says `not measured yet`. Leave out
  Readings and pace lines unless I gave you numbers over time.
- No passwords, keys, customer names or personal details.
- Remove the `<!-- -->` notes from the template.
- Show me the finished file in one code block.

Template:

```markdown
# <Business name>

> How we run <Business name>, for people and agents. Read it before you start.
> If the answer is here, act on it. A decision someone already made is final,
> even while the status says draft. A draft only means: check with the owner
> before you act on a rule nobody has stated yet.
> Open questions wait for their owner; nothing in them is decided yet.
> No answer here? Add the question to Open questions, take the safest option
> and keep going. When you do ask a person something, add the question and
> their answer to `.business/asks.md`.

Updated <date> · Status: draft, <who> to confirm

## Top 3 Business Focus

<!-- Written by Goals; Review updates the next moves. Three at most, numbered
     in the person's order. Each is one type: Profit, Customer, People or
     Purpose, with an owner ("<who>, until named" if nobody is yet, never
     "nobody"). "Focus 1 comes first", unless the person said two goals clash
     and they haven't decided: then "Listed in <who>'s order. Which wins when
     they clash is open." -->
Until <date>. Focus 1 comes first.

1. **<Type> · <what becomes true>.** Number: <name>, <now> → <target> by <date>. Owner: <who>. Next: <the one move that matters most>.
2. ...

Not doing now: <what was cut, and why>.

Sources: <...>.

## What we do

<!-- Written by Business. -->
<One line: what you make, for whom.>

- **Company:** <name>
- **Website & socials:** <links, or unknown>
- **Ideal customer:** <who, as specifically as you can>
- **Offer:** <what you sell>
- **Price:** <plans and prices, or unknown>. Say if it's public. Every other number in this file is internal.
- **Feedback:** <what customers say, quoted, no names>
- **Customer benefit:** <what they get that they couldn't before>
- **Channels & distribution:** <how customers find and buy, and which works best>
- **What makes us different:** <versus what they'd use instead, described, never named>
- **What we won't do:** <what people ask for that you say no to>

Sources: <files, pages, people>.

## Metrics

<!-- Written by Metrics. Five numbers at most. Each has a decision behind it. -->
How we know it's working. Checked <date, timezone>.

| Number | Latest | Goal | How it's counted | If it moves, we |
|---|---|---|---|---|
| <name> | <value (period)> | <target or none> | <plain words: what is counted, which file> | <what you do> |

Readings: <name>: <period> <value>, <period> <value>, <period> <value>

On pace for focus 1: <needed per period> against <what the last two periods did>.

Sources: <...>.

## Who owns what

<!-- Written by Roles. -->
Every outcome has one owner, a person or an agent.

| Outcome | Owner | Source |
|---|---|---|
| <what becomes true> | <person, agent or nobody> | <...> |

Sources: <...>.

## How we decide

<!-- Written by Ask Less. -->
<One line on how calls get made here, e.g. "Small, reversible calls are made
by whoever holds the work. Big calls come to <who>.">

**What anyone can do:**
- We <rule>.

**What comes to <who> first:**
- <topic>.

When something's unclear, we ask one question, with the options and the one
we'd pick, and keep going. Once it's decided, it goes in Decisions, so nobody
asks again.

Sources: <files, sessions with date range, people>.

## Decisions

<!-- Written by Lessons, plus rows from Ask Less. Only decisions a person made. -->
What we've decided, so nobody asks again.

| Date | Decision | Why | Who | Source |
|---|---|---|---|---|

**What we learned, <period>:**
- <what happened>. Now: <what we do differently>.

Sources: <...>.

## Open questions

<!-- Every section adds questions here. Agents add here instead of interrupting. -->
What we're still deciding, and who decides.

- **For <who>:** <question, with what you found>

Sources: <people and documents the questions came from>.
```
