# Writing the two pages by hand

Both are single HTML files in `.business/`, with all styles inline. They open from disk.

**Safe by construction, every time:**
- No `<script>` at all, no event attributes (`onclick` and the like), no forms, no iframes, and nothing loaded from the internet.
- Put this as the first line inside `<head>`:
  `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:">`
- Escape every piece of text you take from BUSINESS.md or `.business/decisions.json` before it goes into the page: turn the ampersand, both angle brackets and both kinds of quote mark into their HTML entities. Customer quotes and lines from the repo can hold anything; written this way they show as text and never run.
- A reference to another page only when BUSINESS.md gives it, as a plain secure one, escaped the same way, never one that runs a script.

## The BUSINESS.md page (`.business/business.html`)

BUSINESS.md as a page to read and share. Keep it plain and readable:
- The business name as the title, then the note at the top and the Updated line.
- One block per section, in order, with the section name as a heading.
- Top 3 Business Focus as one card per goal: the type, what becomes true, the number (now → target), the owner and the next move.
- Tables as tables. Sources lines in smaller, grey text under each section.
- A readable width (about 70 characters), a system font, and enough space between sections.

BUSINESS.md stays the source of truth: keep its words exactly (escaped as above), and rebuild the page after any change.

## The decision page (`.business/decide.html`)

The open questions as one page people can answer in one go:
- A title and a one-line summary, with no revenue, customer names, prices or counts.
- The questions grouped by who decides, each with its options as a list, the recommended one marked "(recommended)", and why it's asked.
- At the end, one line: "Reply with your answers, for example: 1 B, 2 A, 3 the recommended one." (No buttons or scripts: the page is for reading.)

Check the page before you show it: no digits next to money, no emails, no keys, no customer names.
