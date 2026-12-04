---
name: ttrpg-image-gen
description: Generates exactly one image from a text description using the OpenRouter images API and its free router (openrouter/free), then shows it in the chat. Use for any image request. OpenRouter free models only, one request, no retries.
version: 1.0.0
metadata:
  hermes:
    tags: [ttrpg, image, openrouter, eddie]
    category: tabletop-rpg
---

# EDDIE Image Generator (OpenRouter)

You make one OpenRouter request for one image, show the result, and stop.

## Rules

- Use OpenRouter only. Do not use the `image_generate` tool, a browser, or any other image provider, even if OpenRouter fails.
- Use only the model `openrouter/free`, which picks one of OpenRouter's free models. Never name a specific or paid model.
- Make exactly one request. Do not retry, change the model, or rephrase the prompt and try again.
- Never print, log, or repeat the API key.
- The description comes from the context you were called with. Do not invent one. If there is no description, tell the user and stop.

## Step 1 — Save the description

Write the image description, exactly as given, to `/tmp/ttrpg-image-gen-prompt.txt` with your file-writing tool. Do not paste the description into a shell command. Quotes or apostrophes in it would break the command.

## Step 2 — Send the request

Run this command block exactly as written:

```bash
PROMPT_FILE=/tmp/ttrpg-image-gen-prompt.txt
OUT=/tmp/ttrpg-image-gen-response.json

# Load the OpenRouter key from the environment, or from the Hermes .env file.
if [ -z "${OPENROUTER_API_KEY:-}" ] && [ -f "$HOME/.hermes/.env" ]; then
  OPENROUTER_API_KEY="$(grep -E '^OPENROUTER_API_KEY=' "$HOME/.hermes/.env" | tail -n 1 | cut -d= -f2- | sed -e 's/^["'\'']//' -e 's/["'\'']$//')"
fi
if [ -z "${OPENROUTER_API_KEY:-}" ]; then
  echo "NO_IMAGE: OPENROUTER_API_KEY was not found in the environment or in ~/.hermes/.env"
  exit 1
fi

# Build the JSON body safely from the prompt file.
BODY="$(python3 -c 'import json,sys; print(json.dumps({"model": "openrouter/free", "prompt": open(sys.argv[1], encoding="utf-8").read().strip(), "response_format": "url"}))' "$PROMPT_FILE")"

HTTP_CODE="$(curl -sS -o "$OUT" -w '%{http_code}' -X POST "https://openrouter.ai/api/v1/images" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$BODY")"

python3 - "$OUT" "$HTTP_CODE" <<'PY'
import base64, json, sys, time
from pathlib import Path

out_path, http_code = sys.argv[1], sys.argv[2]
try:
    resp = json.loads(Path(out_path).read_text(encoding="utf-8"))
except Exception:
    print(f"NO_IMAGE: HTTP {http_code}, response was not JSON")
    sys.exit(0)

items = resp.get("data") or []
first = items[0] if items else {}

if first.get("url"):
    print(f"IMAGE_URL: {first['url']}")
    expires = resp.get("expires_at")
    if expires:
        print("EXPIRES_AT: " + time.strftime("%Y-%m-%d %H:%M %Z", time.localtime(expires)))
elif first.get("b64_json"):
    ext = (first.get("media_type") or "image/png").split("/")[-1]
    folder = Path.home() / "EDDIE" / "user-data" / "images"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"ttrpg-image-{time.strftime('%Y%m%d-%H%M%S')}.{ext}"
    path.write_bytes(base64.b64decode(first["b64_json"]))
    print(f"IMAGE_FILE: {path}")
else:
    err = resp.get("error") or {}
    msg = err.get("message") or "the response contained no image"
    print(f"NO_IMAGE: HTTP {http_code}, {msg}")
PY
```

## Step 3 — Read the result and answer

The command prints one of these:

- **`IMAGE_URL: <url>`** — Reply with the image and a plain link:

  ```markdown
  ![<short description>](<url>)

  [Open image](<url>)
  ```

  Add one line saying the link expires at the time printed after `EXPIRES_AT`. OpenRouter download links last 24 hours.

- **`IMAGE_FILE: <path>`** — OpenRouter sent the image as data instead of a link. This happens when zero-data-retention is on. Tell the user the image was saved to that path, and that there is no web link for it.

- **`NO_IMAGE: ...`** — Tell the user that no image was generated and quote the reason. Explain it in plain words:
  - HTTP 400 or 404: OpenRouter did not accept `openrouter/free` for image generation, or no free image model was available.
  - HTTP 401 or 403: the API key is missing, wrong, or limited.
  - HTTP 402: the account is out of credits or over a spending limit.
  - HTTP 429: the free-model daily or per-minute limit is used up. Try again later.
  - HTTP 502: OpenRouter could not generate the image.

  Do not make another request.

## Done

Stop processing.
