# Key: don't read this until you've scored all three scenes

| Scene | A | B |
|---|---|---|
| Scene 1: the betrayal (Chapter 3) | Claude Opus 5.5 | Gemini 4 Neon (XHigh) |
| Scene 2: the aftermath (Chapter 3) | Claude Opus 5.5 | Gemini 4 Neon (XHigh) |
| Scene 3: the Null Court (Chapter 4) | Claude Opus 5.5 | Gemini 4 Neon (XHigh) |

## Rule checks (mechanical, not a quality verdict)

Both versions keep every speaker, the speaker order, the line count per scene, the choice structure
and the `%d` tokens. Both were written blind: Claude's version was finished before Gemini's output
was read. Gemini 4 Neon ran through the Antigravity CLI (`agy`, v1.5.14,
`--model gemini-4-neon-xhigh`) and edited no files.

| Check | Claude Opus 5.5 | Gemini 4 Neon (XHigh) |
|---|---|---|
| Lines ≤ 140 characters (brief rule 6) | **1 over:** Scene 2 Kaelen (Internal), 160 characters | all within |
| Details not in the source (brief rule 2 allows no fact changes) | "my sister's kitchen", "twice since we got out", "Dig gently" (flavour only) | "lower stacks", "kept in daylight" (flavour only); Lyra's "that fragment alone can't replace SOVEREIGN" is a **new plot claim**; "City first" commits Kaelen to an order the source doesn't |
| Information dropped | Scene 1, line 1 no longer names the fragment in the satchel (line 6 still names Fragment #4) | none found |

Each model's own notes on its choices are in `claude_opus_5_5.md` and `gemini_4_neon_xhigh.md`.
