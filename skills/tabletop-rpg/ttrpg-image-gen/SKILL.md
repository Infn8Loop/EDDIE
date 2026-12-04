---
name: ttrpg-image-gen
description: Generates exactly one image from a text description with Hermes' image_generate tool, which is configured to use OpenRouter with a Recraft model. Use for any image request. One call, no retries.
version: 2.0.0
metadata:
  hermes:
    tags: [ttrpg, image, openrouter, eddie]
    category: tabletop-rpg
---

# EDDIE Image Generator

You call the `image_generate` tool once, show the result, and stop.

## Rules

- Use only the `image_generate` tool. Do not use `curl`, scripts, a browser, or any other way to make an image.
- Call it exactly once per image request. Do not retry, rephrase the prompt, or call it again after an error.
- Do not read, print, or ask for any API key. The tool handles the key.
- Do not try to choose or change the model. The model is set in the Hermes configuration.
- The description comes from the context you were called with. Do not invent one. If there is no description, tell the user and stop.

## Step 1 — Generate the image

Call `image_generate` once with:

- the description, exactly as given
- `aspect_ratio`: `landscape`, unless the description asks for a portrait or square image

## Step 2 — Report the result

- **The tool returned an image:** Reply with one short line describing the image, followed by the image reference exactly as the tool returned it, so the chat shows the image. Do not paste local file paths (such as `/home/...` or `file://...`) as links, because nobody else in the chat can open them.
- **The tool returned an error:** Tell the user no image was generated, and quote the error. Do not call the tool again.

## Done

Stop processing.