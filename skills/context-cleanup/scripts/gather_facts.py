#!/usr/bin/env python3
"""Gather every place a business fact is stated, newest first, so conflicts can be read side by side.

    python3 gather_facts.py [ROOT ...] [--extra PATH ...] [--kinds price,launch] [--per-file 12] [--out .business/facts.json]

ROOT defaults to the current folder. --extra adds a file or folder outside the
repo (a memory folder, a decisions folder) with the person's yes. Nothing is
sent anywhere and no file is changed except --out.

For each text file it records the date (last git commit, else the newest date
written in it, else the file's modified time) and pulls out lines about:

  name       the business or product name (from BUSINESS.md's Company line,
             manifests, page titles and top headings)
  tagline    top headings, title and description fields, "tagline:" lines
  price      any line with a currency amount next to a period or plan word
  customer   lines naming who it's for ("for <who>", "ideal customer", ICP)
  (CSV rows count too: billed prices show what is really charged, which can
  reveal a scope, such as old customers kept on an old price.)
  feature    what the product does or includes, in copy, docs or components
  launch     a launch, release or due date
  priority   rankings, roadmaps, P0-P3, "comes first", "not doing"
  decision   lines that settle something: decided, locked, we will, from now
             on, superseded, replaces, no longer, instead of
The agent reads these and judges; the script never decides what conflicts.
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

TEXT = {".md", ".mdx", ".mdc", ".txt", ".csv", ".ts", ".js", ".html", ".htm", ".json", ".yml", ".yaml", ".toml", ".tsx", ".jsx", ".astro", ".vue", ".svelte"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", ".next", ".venv", "venv", "__pycache__", "coverage", ".cache", "vendor"}
MAX_BYTES = 400_000
MAX_LINE = 300

DATE_RES = [
    (re.compile(r"\b(20\d\d)-(\d\d)-(\d\d)\b"), "ymd"),
    (re.compile(r"\b(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (20\d\d)\b"), "dmy"),
]
MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}

PATTERNS = {
    "price": re.compile(r"(?:[$€£¥]|\b(?:USD|AUD|EUR|GBP|NZD|CAD)\s?)\d[\d,.]*k?\b.{0,40}?(?:/|\bper\b|\ba\b|\bmonth|\bmo\b|\byear|\byr\b|\bseat|\buser|\bplan|\btier|\bfree|\bpro\b|\bplus\b)"
                        r"|\b(?:pricing|price|plan|tier)s?\b.{0,40}?(?:[$€£¥]\d|\bfree\b)", re.I),
    "customer": re.compile(r"\b(?:ideal customer|ICP|target (?:customer|audience|market)|built for|made for|designed for|who it'?s for)\b", re.I),
    "decision": re.compile(r"\b(?:decided|decision|locked|we will|we won'?t|from now on|going forward|superseded|supersedes|replaces|replaced by|no longer|instead of|final call|agreed)\b", re.I),
    "launch": re.compile(r"\b(?:launch(?:es|ing|ed)?|release[sd]?|ship(?:s|ping)?|go(?:es)? live|available|coming|due|deadline|ETA|beta|GA)\b.{0,40}?(?:\b20\d\d-\d\d-\d\d\b|\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (?:\d{1,2}|20\d\d)|\bQ[1-4]\b|\bnext (?:week|month|quarter)\b)", re.I),
    "priority": re.compile(r"\b(?:priorit(?:y|ies|ise|ize)|roadmap|top (?:3|three|priority)|P[0-3]\b|first,? then|comes first|now / next / later|this (?:quarter|month|week)'?s? (?:focus|goal)|not doing)\b", re.I),
    "feature": re.compile(r"\b(?:feature|lets you|you can now|now you can|helps you|works with|integrat(?:es|ion) with|supports|includes|comes with)\b", re.I),
    "tagline": re.compile(r"^\s*(?:tagline|slogan|headline|description|title|og:title|og:description)\s*[:=]|\"(?:description|tagline|title)\"\s*:|<title>|<meta[^>]+(?:description|og:title)", re.I),
}
PLACEHOLDER = re.compile(r"<[A-Za-z][\w ,'-]*>")  # template lines like "- **Company:** <name>"
HEADING = re.compile(r"^#\s+\S|<h1[\s>]", re.I)
NAME_FIELDS = re.compile(r"^\s*[-*]?\s*\**(?:company|business name|product name)\**\s*:\**\s*(.+)$|\"name\"\s*:\s*\"([^\"]+)\"", re.I)


def git_date(path):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path.name], cwd=path.parent,
                             capture_output=True, text=True, timeout=10)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip(), "last commit"
    except (OSError, subprocess.TimeoutExpired):
        pass
    return None, None


def written_dates(text):
    found = []
    for rx, kind in DATE_RES:
        for m in rx.finditer(text):
            try:
                if kind == "ymd":
                    d = datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)))
                else:
                    d = datetime(int(m.group(3)), MONTHS[m.group(2)[:3]], int(m.group(1)))
                found.append(d.date().isoformat())
            except ValueError:
                pass
    return found


HEADER = re.compile(r"^(source|modified|author|tool):\s*(.+)$", re.I)


def read_header(text):
    """A copied document (from a drive, a wiki or a docs tool) starts with source:, modified:, author:, tool: lines."""
    head = {}
    for line in text.splitlines()[:6]:
        m = HEADER.match(line.strip())
        if m:
            head[m.group(1).lower()] = m.group(2).strip()
    return head


def file_date(path, text):
    head = read_header(text)
    if head.get("modified"):
        dates = written_dates(head["modified"])
        if dates:
            return dates[0], f"last edited in {head.get('tool', 'its tool')}"
    d, how = git_date(path)
    if d:
        # A file edited today may still carry a newer decision date inside; keep both.
        return d, how
    dates = [x for x in written_dates(text) if x <= datetime.now().date().isoformat()]
    if dates:
        return max(dates), "newest date written in it"
    return datetime.fromtimestamp(path.stat().st_mtime, timezone.utc).date().isoformat(), "file modified time"


def line_date(line):
    dates = written_dates(line)
    return max(dates) if dates else None


NAMES = {".cursorrules", ".windsurfrules", "CLAUDE.md", "AGENTS.md", "GEMINI.md"}


def walk(root):
    if root.is_file():
        yield root
        return
    for p in sorted(root.rglob("*")):
        parts = p.relative_to(root).parts[:-1]
        if any(part in SKIP_DIRS for part in parts):
            continue
        if ".business" in parts and "sources" not in parts:
            continue
        if p.is_file() and (p.suffix.lower() in TEXT or p.name in NAMES) and p.stat().st_size <= MAX_BYTES and not p.name.endswith((".lock", "-lock.json")):
            yield p


def scan(path, base, kinds_wanted=None, per_file=12):
    try:
        text = path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None
    date, how = file_date(path, text)
    facts = []
    per_kind = {}
    seen_heading = False
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or len(line) > MAX_LINE * 3 or PLACEHOLDER.search(line):
            continue
        kinds = [k for k, rx in PATTERNS.items() if rx.search(line)]
        m = NAME_FIELDS.search(line)
        if m and (path.name in ("BUSINESS.md", "package.json", "plugin.json", "marketplace.json", "manifest.json") or "company" in line.lower()):
            kinds.append("name")
        if HEADING.search(line) and n <= 5 and not seen_heading:
            kinds.append("tagline")
            seen_heading = True
        if kinds_wanted:
            kinds = [k for k in kinds if k in kinds_wanted]
        kinds = [k for k in set(kinds) if per_kind.get(k, 0) < per_file]
        for k in kinds:
            per_kind[k] = per_kind.get(k, 0) + 1
        if kinds:
            facts.append({"line": n, "kinds": sorted(set(kinds)), "text": line[:MAX_LINE], "dated": line_date(line)})
    if not facts:
        return None
    try:
        rel = str(path.relative_to(base))
    except ValueError:
        rel = str(path)
    head = read_header(text)
    entry = {"file": rel, "date": date, "date_from": how, "facts": facts}
    if head.get("source"):
        entry["source"] = head["source"]
    if head.get("author"):
        entry["author"] = head["author"]
    return entry


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("roots", nargs="*", default=["."])
    ap.add_argument("--extra", action="append", default=[], help="a file or folder outside the repo, with the person's yes")
    ap.add_argument("--out", default=".business/facts.json")
    ap.add_argument("--kinds", default="", help="only these, comma-separated (e.g. price,launch); one topic at a time on a big repo")
    ap.add_argument("--per-file", type=int, default=12, help="at most this many lines per file per kind (default 12)")
    args = ap.parse_args()

    base = Path(args.roots[0]).resolve()
    wanted = {k.strip() for k in args.kinds.split(",") if k.strip()} or None
    sources = []
    scanned = 0
    for r in [Path(x).expanduser().resolve() for x in args.roots + args.extra]:
        if not r.exists():
            print(f"skipped (missing): {r}", file=sys.stderr)
            continue
        for p in walk(r):
            scanned += 1
            s = scan(p, base, wanted, args.per_file)
            if s:
                sources.append(s)
    sources.sort(key=lambda s: s["date"], reverse=True)

    by_kind = {}
    for s in sources:
        for f in s["facts"]:
            for k in f["kinds"]:
                by_kind[k] = by_kind.get(k, 0) + 1

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"scanned": scanned, "read": len(sources), "counts": by_kind, "sources": sources}, indent=1), encoding="utf-8")
    print(f"scanned {scanned} text files; {len(sources)} have business facts, newest first, in {out}")
    for k in sorted(wanted) if wanted else ("name", "tagline", "price", "customer", "feature", "launch", "priority", "decision"):
        print(f"  {k}: {by_kind.get(k, 0)} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
