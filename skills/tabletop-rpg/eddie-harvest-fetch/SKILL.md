---
name: eddie-harvest-fetch
description: Downloads page text for URLs listed in a run's approved.txt. Refuses any URL not approved by a human. Writes one markdown file per page.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, scraping, eddie]
    category: tabletop-rpg
---

# EDDIE Harvest — Fetch

## Input

`<run_dir>/approved.txt` — one URL per line, written by a human after reviewing `license-record.json`.

If `approved.txt` is missing or empty, stop and tell the user. Do not fetch anything.

## Rules

- Fetch only URLs that appear in `approved.txt`. Do not follow links from the page.
- Skip any URL whose path is in `robots_disallow_match` in `license-record.json`, and log why.
- Skip any URL with no matching entry in `license-record.json`.
- Use one plain HTTP GET with a normal User-Agent. No browser automation in this version.
- Wait 2 seconds between requests to the same host.
- Never fetch `/download/` routes or any file that is not an HTML page.

## Output

For each URL, write `<run_dir>/fetched/<url-slug>.md`:

```markdown
---
source_url: https://...
fetched_at: <ISO timestamp>
word_count: 1842
---

<page text, headings preserved, navigation and cookie banners removed>
```

Keep narrative text, tables, and headings. Remove navigation, headers, footers, and comments.

## Logging

Append one line per URL to `<run_dir>/fetch.log`: `ISO-time | URL | OK word_count=N` or `ERROR: reason`.

## Done

Report: files written, URLs skipped (with reason), URLs failed (with reason).
