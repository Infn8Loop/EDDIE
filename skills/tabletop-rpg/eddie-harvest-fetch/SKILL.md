---
name: eddie-harvest-fetch
description: Downloads page text for URLs in a run's input-urls.txt, limited to domains in approved-sites.txt. Respects robots.txt. Writes one markdown file per page and a review report for the run.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, scraping, eddie]
    category: tabletop-rpg
---

# EDDIE Harvest — Fetch

## Input

- `<run_dir>/input-urls.txt` — one URL per line, written by the orchestrator.
- `~/EDDIE/approved-sites.txt` — one domain per line. Only URLs on these domains (or subdomains of them) are fetched.
- `<run_dir>/license-record.json` — written by the license step. Its license text is informational, so it does not decide whether a URL is fetched. You copy it into the review report.

## Rules

- Fetch only URLs whose domain or subdomain matches a line in `~/EDDIE/approved-sites.txt`. Skip the rest and log why.
- Skip any URL whose path is in `robots_disallow_match` in `license-record.json`, and log why.
- Use one plain HTTP GET with a normal User-Agent. No browser automation in this version.
- Wait 2 seconds between requests to the same host.
- Never fetch `/download/` routes or any file that is not an HTML page.

## Output

For each URL that is fetched, write `<run_dir>/fetched/<url-slug>.md`:

```markdown
---
source_url: https://...
fetched_at: <ISO timestamp>
word_count: 1842
---

<page text, headings preserved, navigation and cookie banners removed>
```

Keep narrative text, tables, and headings. Remove navigation, headers, footers, and comments.

Then write `<run_dir>/review-report.md`, with one entry for every URL in `input-urls.txt`, including skipped ones:

- **URL and domain**
- **License notice:** the text from `license-record.json`, quoted verbatim, with its source page. Write "none found" if `license_text` is null. Do not paraphrase.
- **robots.txt:** "allowed", or the disallow rule that matched.
- **Fetch result:** the file name it was saved as, or "skipped" with the reason.

End the report with a count: URLs with a license notice, URLs without one, and URLs skipped.

## Logging

Append one line per URL to `<run_dir>/fetch.log`: `ISO-time | URL | OK word_count=N` or `ERROR: reason`.

## Done

Report: files written, URLs skipped (with reason), URLs failed (with reason), and the path to `review-report.md`.