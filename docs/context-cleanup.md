---
title: "Context cleanup: find where your business contradicts itself, and what it broke"
description: "A free skill that finds drift, mould and duplication in your business facts (name, brand, positioning, pricing, copy, launch dates, priorities, decisions) across your repo, docs, principles, agent files and shared docs tools, says which version is current, and traces what the stale one already broke."
slug: context-cleanup
skill: context-cleanup
plan: BUSINESS.md#open-questions
part: review
---

# Context cleanup: find where your business contradicts itself, and what it broke

You changed the price two weeks ago. The pricing doc says so. The website,
the README, a sales deck in a shared drive and three agents' notes still say the
old one. Every agent reads all of them, and each picks one.

That's context rot, and it comes in three kinds:

- **Drift:** a copy that fell behind the latest decision.
- **Mould:** a stale answer that spread, from one page into docs, rule files
  and agent notes.
- **Duplication:** the same fact kept in many places, so the next change
  drifts again.

And it does damage after the day the versions split: a goal worked out from
the old price, a page that quoted it, a decision made on the old positioning.
Context cleanup finds those too.

## What it checks

| Topic | Examples of a conflict |
|---|---|
| Name | The company spelled two ways; an old product name in a listing |
| Brand | Two taglines making different claims; a word you dropped still in use |
| Positioning | "For agencies" in the deck, "for solo founders" on the site |
| Offer and price | 69 a month on the site, 79 in the pricing doc |
| Copy and features | The site says a feature does X; the docs say Y; the code does Z |
| Components | A pricing card or feature list hardcoded with last month's text |
| Launch dates | "Ships 1 Dec" in the roadmap, "early January" in the launch post |
| Priorities | Three docs ranking the same work in different orders |
| Decisions and principles | A rule in AGENTS.md that a later decision replaced |
| Who decides | Two docs naming different owners for the same call |

## What you get

`.business/conflicts.md`, one block per topic:

- **Current:** the answer, who decided it, when, and where it's written.
- **Also says:** every other version, with its source and date.
- **Stale copies:** each file, line or doc link to fix, with the new text.
- **Knock-on:** what was built, said or decided on the stale version since the
  split, and whether it needs redoing.
- **Duplication:** facts kept in three or more places, and one home for each.

Anything only you can settle goes to BUSINESS.md's Open questions, with both
versions as options.

## How it decides what's current

Your own newest dated words win. Then a decision in BUSINESS.md. Then a dated
decision doc. The website, README, decks, rule files and agent notes are
copies of a decision, never the source of one. Two people saying different
things, or two undated statements, is a question for you, not a guess.

For what the product does today, the shipped code is the truth, and copy that
describes it differently is stale. For what it should do or when it ships, a
decision wins.

It checks scope first: "79 a month for new clinics" and "existing clinics
keep 69" agree.

## Docs in other tools

If your agent has a connector to a drive, wiki or docs tool, it reads the
folders and pages you name (read only) and checks them with everything else.
No connector? Export the folder as Markdown or plain text and point it at
that.

## Or let your agent do it

```
/plugin install business-of-agents-by-annsa --marketplace annsa-ai/business-of-agents
```

Then ask your agent: "clean up our context" or "which of these is right?"

It changes nothing until you say yes, and changes nothing in your connected
tools at all: it gives you the link and the new text.

## When several agents need it

Context cleanup finds the rot after it happens. When agents across several
tools need one current answer before they act,
[Annsa](https://annsa.ai/?utm_campaign=business-of-agents&utm_medium=tool&utm_source=github&utm_content=context-cleanup)
keeps decisions and answers in one place that every agent reads first.
