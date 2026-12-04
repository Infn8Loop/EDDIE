# TTS-Friendly Narration Rules

The lore generator produces narration suitable for screen readers and voice synthesis. These rules apply to every document.

## Formatting constraints

- **No parenthetical meta-notes** in parentheses like (pause) or (echoes)—voice synthesis reads these aloud, confusing the listener.
- **Clean markdown without special symbols**—avoid decorative dividers, emoji, or stylized punctuation that may not render consistently across text-to-speech engines.
- **End active turns with a prompt**—each encounter section concludes with "What do you do next?" to guide player input after narration.

## Voice-ready phrasing

- Write dialogue and narration as plain sentences without symbolic interruptions or stage directions in parentheses.
- Describe sounds and atmosphere through words (e.g., "wind howls" instead of *(wind blows)*).
- Use consistent capitalization for proper nouns; avoid alternating casing that may confuse TTS pitch modulation.

## Pitfall example to avoid

Don't write: "The dragon breathes fire! (pause for dramatic effect)"
Do write: "The dragon breathes fire. What do you do next?"

Voice synthesizers read parenthetical text literally. Readers expect clean prose without embedded meta-instructions.
