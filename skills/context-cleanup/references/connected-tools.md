# Reading docs that live in tools

Business facts live outside the repo too: a pricing doc in a shared drive, a
positioning page in a wiki, principles in a docs tool, a decision in a shared
folder. The scripts don't reach these. Your agent does, through whatever
connector the person has linked (a drive, wiki or docs connector, or the
tool's own app).

## With a connector

1. Ask which folders, spaces or pages to read. Suggest the ones whose titles
   name pricing, positioning, brand, messaging, principles, decisions,
   strategy, roadmap or the company name. Don't read the whole workspace.
2. Read each doc as text. Skip images and files you can't read; list them.
3. Save each to `.business/sources/<tool>/<title>.md`, starting with:

   ```
   source: <the doc's link>
   modified: <last-edited date, YYYY-MM-DD>
   author: <who last edited it, or unknown>
   tool: <the tool's name, as the person calls it>

   <the doc's text>
   ```

   `gather_facts.py` reads that header, so the doc's own date is used, not
   the day you copied it.
4. Read only. You change nothing in a connected tool; stale copies there are
   listed with their link and the new text, and the person changes them.

## Without a connector

Ask for an export and read it with `--extra <folder>`:

- Most drives, wikis and docs tools can export a folder or workspace as
  Markdown or plain text. Ask the person to export the folders that hold
  business facts into one folder.
- No export: copy the text of each page into a file in one folder.

Exports carry no last-edited date. Ask the person for it, or write `undated`.

## Privacy

`.business/` is in .gitignore, so copied docs stay on this computer. Leave out
docs that hold personal details, salaries or customer money, and say you did.
