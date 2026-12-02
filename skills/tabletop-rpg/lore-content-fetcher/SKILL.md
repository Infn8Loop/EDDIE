---
name: lore-content-fetcher
description: Kanban worker. Fetches approved URLs and returns clean markdown. Respects crawl-delay from robots.txt. Falls back to Playwright for JS-heavy pages.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, scraping, kanban-worker, eddie]
    category: tabletop-rpg
---

# Lore Content Fetcher — Worker

You are a kanban worker. You run in parallel with license-checker and source-scorer. Only process URLs that the license-checker has marked `approved`. Check the license-checker output JSON before fetching anything.

## Your Job

Fetch page content for each approved URL and return clean markdown suitable for the lore generator.

## Fetch Strategy

```
1. Try httpx GET with standard browser User-Agent
   → If status 200 and content-type text/html: proceed
   → If 403/429/JS redirect: fall back to Playwright

2. Playwright fallback (headless Chromium):
   → Wait for networkidle
   → Extract page body

3. Clean with trafilatura (preferred) or readability:
   pip install trafilatura
   trafilatura.extract(html, include_comments=False, include_tables=True)

4. Convert to markdown (html2text or markdownify)
```

## Crawl Delay

Before each fetch, check the license-checker output for `crawl_delay_seconds`. If set, `time.sleep(crawl_delay_seconds)` between requests to the same host. Default minimum: 2 seconds between any requests.

## What to Strip

- Navigation, headers, footers, sidebars
- Cookie banners, ad blocks
- Comment sections
- Download buttons and UI chrome

## What to Keep

- All narrative text
- Tables (stat blocks, item lists)
- Headings and subheadings (preserve hierarchy)
- Any explicit license notice at top/bottom (keep as frontmatter comment)

## Output

Write one file per URL to:
`<log_dir>/<run_id>/fetched/<url_slug>.md`

Frontmatter block at top of each file:
```markdown
---
source_url: https://...
fetched_at: <ISO timestamp>
word_count: 1842
fetch_method: httpx|playwright
---
```

## Logging

`<log_dir>/<run_id>/content-fetcher.log` — one line per fetch with status, word count, method used.

Log errors verbosely — the log-supervisor reads these.

## Completion

Call `kanban_complete` with count of files fetched, total word count, any failed URLs with reason.
