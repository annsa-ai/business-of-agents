# Gathering every place a fact is stated

Do this by hand, topic by topic, and write what you find to `.business/facts.md`.

1. **List the files.** Every text file in the repo (Markdown, text, HTML, JSON, YAML, CSV, and code that holds visible copy), hidden folders included (`.claude`, `.cursor`, agent notes), and `.business/sources/`. Skip `node_modules`, build output and `.git`. Never open secret or settings files: `.env*`, `*.pem`, `*.key`, anything named `secret`, `credential` or `token`, and `settings*.json`. Say how many you read.
2. **Search each topic.** Use `grep -rn -i` with the words for each topic:
   - name: the business name and its spellings
   - tagline and positioning: "for ", "helps", "the only"
   - price: `$`, "a month", "per month", "/month", plan names
   - customer: "for ", "customers", "clients", who it's for
   - launch dates and timelines: month names, years, "launch"
   - decisions and owners: "decided", "we don't", "only", names of people
3. **Date each line.** The date written next to it if there is one; otherwise the file's last change (`git log -1 --format=%cs -- <file>`); otherwise `undated`. A copied doc's header (`modified:`) wins over the file date.
4. **Write it down** in `.business/facts.md`: for each topic, every line found, newest first, as `<date> · <file>:<line> · <the line>`. If a topic has hundreds of lines, do it again one topic at a time.
