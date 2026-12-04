---
name: ttrpg-image-gen
description: Generates exactly one image from a text description by running this skill's script, which calls the OpenRouter images API with Recraft V4.1 Flash V2. Use for any image request. One request, no retries, no other providers.
version: 1.2.0
metadata:
  hermes:
    tags: [ttrpg, image, openrouter, eddie]
    category: tabletop-rpg
---

# EDDIE Image Generator (OpenRouter, Recraft)

You run one script once, report its result, and stop. The script makes the request. You do not build, change, or repeat the request yourself.

## Rules

- Run `${HERMES_SKILL_DIR}/scripts/generate_image.sh` exactly once per image request.
- Do not run `curl` yourself, and do not edit the script.
- Do not use the `image_generate` tool, a browser, or any other image provider or OpenRouter model.
- If the script prints `NO_IMAGE`, the attempt is over. Do not try to fix it.
- The description comes from the context you were called with. Do not invent one. If there is no description, tell the user and stop.

## Step 1 — Save the description

Write the image description, exactly as given, to `/tmp/ttrpg-image-gen-prompt.txt` with your file-writing tool. Do not paste the description into a shell command.

## Step 2 — Run the script once

```bash
bash "${HERMES_SKILL_DIR}/scripts/generate_image.sh" /tmp/ttrpg-image-gen-prompt.txt
```

## Step 3 — Report the result

- **`IMAGE_URL: <url>`** — Reply with the image and a plain link:

  ```markdown
  ![<short description>](<url>)

  [Open image](<url>)
  ```

  Add one line saying the link expires at the time printed after `EXPIRES_AT`.

- **`IMAGE_FILE: <path>`** — Tell the user the image was saved to that path, and that there is no web link for it.

- **`NO_IMAGE: ...`** — Tell the user no image was generated, and quote the reason. Then follow the `FINAL:` line the script prints: stop.

## Done

Stop processing.
