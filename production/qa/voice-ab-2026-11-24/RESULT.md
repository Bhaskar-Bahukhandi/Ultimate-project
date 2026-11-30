# Result: blind voice test, Claude Opus 5.5 vs Gemini 4 Neon (XHigh)

Set up 2026-11-24; scored by the user and decided 2026-11-29.

## What was tested

Both models rewrote the same three legacy scenes (Chapter 3 betrayal, Chapter 3 aftermath, Chapter 4
Null Court) from the same brief (`kit/BRIEF.md`), voice guide and cast notes. Gemini ran through the
Antigravity CLI (`agy` v1.5.14, `--model gemini-4-neon-xhigh`). Claude's version was finished before
Gemini's output was read. The A/B order per scene was a coin flip (`_reveal/KEY.md`).

## Scores (user)

| Scene | Pick | A was | Original vs rewrites |
|---|---|---|---|
| 1. The betrayal | A | Claude | **original preferred over both** |
| 2. The aftermath | tie | Claude | **original preferred over both** |
| 3. The Null Court | A | Claude | not stated |

Model result: Claude 2, Gemini 0, tie 1.

## Limits

- **Position bias not ruled out.** The coin landed on Claude-as-A in all three scenes (a 1-in-8
  chance), so Claude's version was always read first.
- **Three scenes is a small sample.** This does not show that either model is generally better at
  dialogue.
- Mechanical rule checks (line length, invented details) are in `_reveal/KEY.md`. Each version
  broke one brief rule.

## Finding and decision

The main finding is not about the model. In Scenes 1 and 2, the user preferred the original text over
both rewrites. Asked why, the user said the originals had **clarity, directness and energy**: "the
originals felt more alive". Both rewrites followed a voice guide that pushed towards subtext,
understatement and sideways answers, and that made the text quieter.

**Decision (user, 2026-11-29):** `AethelgardPrototype/story/VOICE_GUIDE.md` gains §0, "Alive first:
clarity, directness, energy", which ranks above the rest of the guide:
- lines are clear on first read
- big moments are said out loud
- shouting and emphasis are allowed
- a rewrite must beat the original, or the original stays
- characters are distinct, not clever

T3 and T4 and checklist items 4–5 are now for quiet scenes only. The theme-stating ban gets a
peak-of-scene exception. Checklist item 0 compares the original and the rewrite aloud.

## Consequences

- **Chapters 3–10:** a light pass under §0. Fix only lines that are truly robotic (for example, the
  maxim chains in Chapters 7–8) and keep the energy that's already there. The test rewrites in this
  folder are not applied to the game.
- **Act 1:** the voice pass (`5762013`, `5291c4c`) used the old guide. Lines the user finds muted
  during the T15 playthrough are noted and pushed back towards the louder version.
