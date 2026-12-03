---
name: eddie-harvest-license
description: Records license and robots.txt facts for each URL in a run's input list, for the human review report. Does not block fetching.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, lore, legal, eddie]
    category: tabletop-rpg
---

# EDDIE Harvest — License Record

You record facts. You do not judge them.

## Input

`<run_dir>/input-urls.txt` — one URL per line, written by the orchestrator. Only these URLs are processed.

## Steps (per URL)

1. Fetch `<scheme>://<host>/robots.txt` once per host.
2. Note whether the URL's path matches any `Disallow:` rule that applies to `*` or to a generic bot. Record the matching rule text, or `none`.
3. Fetch the page. Copy, verbatim, every license, copyright, or reuse notice you find (Creative Commons badge, OGL text, "all rights reserved", "no AI training" wording). Record the page's own URL for each notice.
4. If no notice is found, record `"license_text": null`. Do not guess a license.
5. Do not download product files, PDFs, or archives. Page text only.

## Output

Write `<run_dir>/license-record.json`, one object per URL:

```json
{
  "url": "https://...",
  "robots_disallow_match": null,
  "license_text": "verbatim notice or null",
  "license_source_url": "https://...",
  "checked_at": "<ISO timestamp>"
}
```

robots_disallow_match is the matching Disallow: line, or null if none matched.
Write only license-record.json and license.log. Do not create any other files, and do not touch fetched/.
If the page or robots.txt fails to load, record the fields you couldn't check as null, and log the error.
Do not add a verdict, score, or recommendation field.

## Limits

- Max 20 URLs per run. Stop and write what you have if exceeded.
- Wait 2 seconds between requests to the same host.
- Never bypass a robots.txt rule or a login wall.

## Logging

Append one line per URL to `<run_dir>/license.log`: `ISO-time | URL | OK or ERROR: reason`.

## Done

Report: count of URLs recorded, count with license_text: null, and count with a robots match. Then stop. 
