# Genre Selection Order for Lore Generator

When choosing a genre/style section from the literary styles reference, follow this order to ensure variety while respecting existing lore.

## Priority 1: User-requested genre
- If user explicitly names "urban fantasy" or "grimdark," use the matching section regardless of existing files.

## Priority 2: Genre gap filling
- List the lore output folder and identify which genres/styles from the reference have no representation yet.
- Fill gaps starting with Section 1 (High/Epic) through Section 10 (Science Fantasy).
- When multiple sections are empty, prefer those whose narrative tropes complement rather than duplicate existing stories.

## Priority 3: Rotate styles for batch generation
- For requests like "generate 10 lore files" without genre specification, cycle through all 10 styles in order:
  1. High/Epic → 2. Sword & Sorcery → 3. Grimdark → 4. Gothic → 5. Urban/Contemporary
  → 6. Cozy/Slice-of-Life → 7. Satirical/Comic → 8. Mythic/Folkloric → 9. Weird/New Weird → 10. Science Fantasy/Dying Earth.
- This ensures batch generations cover the full spectrum without clustering similar tones together.

## Priority 4: Revisit completed genres
- After exhausting all 10 styles, you may return to Section 1 if user requests additional content or if the batch size exceeds available unique sections.
- In this case, vary within the genre by changing setting (e.g., "High/Epic Fantasy" but different realm/era) rather than duplicating identical tropes.

## Genre coverage check example
- If lore folder contains 4 files spanning Gothic, Urban, Sword & Sorcery, Grimdark styles:
  - First batch: fill remaining 6 styles from High through Science Fantasy in order.
  - Second batch (if requested): cycle back to start or pick random high-priority sections based on user preference for variety.
