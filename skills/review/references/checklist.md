# The BUSINESS.md checklist

Go through every line below before you save BUSINESS.md or say a section is done. A failure is fixed or the line is dropped, never softened.

**The privacy pass comes first and is never skipped.** Do sections 1 to 3 item by item, every time, even for a one-line change. Then say in your reply, in one line, what you checked: "Privacy: repo is public (LICENSE); no keys, passwords, emails, phone numbers or names next to money; revenue and counts written as private." A run that can't show this line isn't done.

## 1. Is the repo public?

- Look for a LICENSE or LICENCE file at the repo root: public.
- Otherwise run `git remote -v`. No remote, or the file isn't in a git repo: private.
- With a remote, ask the person. With their yes, `gh repo view --json visibility -q .visibility` says PUBLIC or PRIVATE, if `gh` is set up. Until you know, treat it as public.

Say which it is, and why, before you check anything else.

## 2. Private details (always)

None of these may appear anywhere in BUSINESS.md, public repo or not:
- An API key or token (text like `sk_live_…`, `ghp_…`, `xoxb-…`, `AKIA…`, a long `eyJ…` string, "Bearer …").
- A password, or a line like "password: …".
- An email address, unless it's a test address at example.com, .invalid, .test or .example.
- A phone number, unless it's an obvious test number such as +61 400 000 000.
- A person's or company's name next to an amount of money ("Acme paid $4,000", "$900 owed by Jo").

## 3. Money in a public repo

In a public repo, the Price line is the only line that may hold an amount of money. Revenue, income, profit, sales, monthly recurring revenue and any amount with $, £, € or a currency code read `private` everywhere else, and so do customer counts. Prices already on the public site, or on the project's own pricing page, may be written as they are.

## 4. Shape

- The note at the top says "How we run …, for people and agents. Read it before you start."
- The seven sections, in this order: Top 3 Business Focus, What we do, Metrics, Who owns what, How we decide, Decisions, Open questions. No other sections.
- Every section ends with a `Sources:` line, Open questions included, unless it says `Not written yet.`
- Under 120 lines in all.

## 5. Each section

- **Top 3 Business Focus:** three items at most, numbered in the person's order. Each starts `**Profit · …**`, `**Customer · …**`, `**People · …**` or `**Purpose · …**` and has `Owner:` with a real owner (`<who>, until named` if nobody is set; never "nobody"). "Focus 1 comes first" only if the person said which wins; if they said two goals clash and they haven't decided, write "Listed in <who>'s order. Which wins when they clash is open."
- **Metrics:** five rows at most.
- **Who owns what:** eight rows at most.
- **How we decide:** twelve rules at most. Each rule under "What anyone can do" starts "We".
- **Decisions:** eight rows at most, and three "What we learned" bullets at most.
- **Open questions:** seven at most, each starting `- **For <who>:**`.

## 6. Plain words

- Sentences under 25 words. Bullets under 35 words. Table cells under 20 words.
- "We", never "I" or "my", outside quotes.
- No commands, file paths or file names outside a `Sources:` line (AGENTS.md, CLAUDE.md, README.md and BUSINESS.md may be named). No backticks in the text.
- No commit ids or other long hex codes in the text.
- None of these words: hotfix, UTC, PR, diff, repo, config, sandbox, commit, README (outside Sources), playbook, round, foundation, hard rule, bet, north star, cohort, vanity, MRR, ARR, KPI, net new, "To refresh:". Say it plainly instead: "test", "settings", "change".
- Citations only in Sources lines: no "(AGENTS.md)" or "(notes p1, p2)" after a rule, and no question numbers like p1 anywhere.
- No notes about this run ("couldn't read", "in this session").
- A bullet lists three things at most. Split a longer list into its own lines.
- No sums or workings in the text ("14 at $249, 2 at $279…"). A money mismatch is one plain open question.
- The "On pace" line says only what's needed and what the last two periods did.
- No pointers to other sections ("see Open questions"): say the fact once, where it belongs.
