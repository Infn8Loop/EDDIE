#!/usr/bin/env bash
# Generate one image with OpenRouter using Recraft V4.1 Flash V2. One request, no retries.
# Usage: generate_image.sh /tmp/ttrpg-image-gen-prompt.txt
# Prints IMAGE_URL / IMAGE_FILE on success, or NO_IMAGE plus a FINAL stop line on failure.

MODEL="recraft/recraft-v4.1-flash-v2"
PROMPT_FILE="${1:-/tmp/ttrpg-image-gen-prompt.txt}"
OUT=/tmp/ttrpg-image-gen-response.json

stop() {
  echo "NO_IMAGE: $1"
  echo "FINAL: This result is final. Do not send another request, do not change the model, router, endpoint, or prompt, and do not edit this script. Report this error to the user and stop."
  exit 1
}

[ -s "$PROMPT_FILE" ] || stop "the prompt file $PROMPT_FILE is missing or empty"

# Load the OpenRouter key from the environment, or from the Hermes .env file.
if [ -z "${OPENROUTER_API_KEY:-}" ] && [ -f "$HOME/.hermes/.env" ]; then
  OPENROUTER_API_KEY="$(grep -E '^OPENROUTER_API_KEY=' "$HOME/.hermes/.env" | tail -n 1 | cut -d= -f2- | sed -e 's/^["'\'']//' -e 's/["'\'']$//')"
fi
[ -n "${OPENROUTER_API_KEY:-}" ] || stop "OPENROUTER_API_KEY was not found in the environment or in ~/.hermes/.env"

# Build the JSON body safely from the prompt file.
BODY="$(python3 -c 'import json,sys; print(json.dumps({"model": sys.argv[2], "prompt": open(sys.argv[1], encoding="utf-8").read().strip(), "response_format": "url"}))' "$PROMPT_FILE" "$MODEL")"

HTTP_CODE="$(curl -sS -o "$OUT" -w '%{http_code}' -X POST "https://openrouter.ai/api/v1/images" \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$BODY")" || stop "the request to OpenRouter could not be sent (network error)"

RESULT="$(python3 - "$OUT" "$HTTP_CODE" <<'PY'
import base64, json, sys, time
from pathlib import Path

out_path, http_code = sys.argv[1], sys.argv[2]
try:
    resp = json.loads(Path(out_path).read_text(encoding="utf-8"))
except Exception:
    print(f"ERR HTTP {http_code}, the response was not JSON")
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
    print(f"ERR HTTP {http_code}, {msg}")
PY
)"

case "$RESULT" in
  ERR\ *) stop "${RESULT#ERR }" ;;
  *) echo "$RESULT" ;;
esac
