# Brief: character voice rewrite of three scenes (Aethelgard: The Glitch Sovereign)

Aethelgard is a 2D RPG. A programmer, Kaelen, survives the crash of Flight 707 into a world run by
SOVEREIGN, an AI whose value system he helped write and can't fully remember. Playtesting said the
dialogue reads as robotic, lifeless and AI-written, and the NPCs aren't memorable. The story and
progression are good. **Your job is wording only:** make these three scenes sound like real,
distinct people talking, so the player would remember them, without changing the premise.

Files in this folder:
- `SCENES.md`: the three scenes to rewrite (Chapters 3 and 4, early Act 2).
- `VOICE_GUIDE.md`: the project's voice guide. It's binding. Read §1, §2, the Kaelen and Elara
  cards in §3.1, the forward cards in §3.3 (Lyra Sen, Kaelthas Marr, SOVEREIGN), the machine card
  in §3.4, and §4.1. Its Act 1 examples show the register.
- `cast_excerpt.md`: canon cast notes.

## Hard rules

1. Same speakers, same order. One line in, one line out. You may merge two consecutive lines by the
   same speaker, but say so in the notes. No new speakers, no removed speakers.
2. No fact or beat changes. Kaelthas steals Fragment #4 and runs for the Archive exit; Elara
   distrusted him; Kaelen wrote "Optimize. Stabilize. Control." and doesn't fully remember it; Lyra
   expects Kaelthas back. In the Null Court, the deleted citizens are remembered, not alive; SOVEREIGN
   calls the deletions mercy; the fifth fragment opens only for someone who doesn't take it by force;
   two fragments remain, one with a city that lies to protect its children, one in "the truth beneath
   your own name".
3. The choice keeps its 3 options, the same intents (preserve / release now / bargain with
   SOVEREIGN) and the same order. The three Kaelen lines after it answer those options in order.
   Option text is in Kaelen's voice.
4. `SYSTEM` / `System` lines are machine labels (§3.4). You may tighten them, but keep the `%d`
   tokens and the facts.
5. `Echo Mirror` has no voice card. It is the Null Court's collective witness voice. Give it a voice
   that fits; don't rename it.
6. Each line has at most ~140 characters (two dialogue-box lines). Stage directions inside a line,
   like `*slamming fist into the wall*`, are allowed but not required.
7. Write in English, in the same `Speaker: text` format.

## What good looks like

Use the voice guide's checklist (§4.2). If you cover the speaker names, you can still tell who's
talking. Feelings leak through habits and objects rather than being named. At least one line in
each scene answers sideways. Nobody states the theme. Kaelthas is exact and corrects the word.
Lyra labels her uncertainty. SOVEREIGN is calm, gives evidence before conclusions and never
shouts. Elara is dry and short, and her anger comes out as formal sentences without contractions.

## Output

Print only this, with no preamble:

1. `## Scene 1`, `## Scene 2`, `## Scene 3`, each followed by a fenced code block with the rewritten
   lines (choice block included, in the same `?` / `-` format).
2. `## Notes`: at most 6 bullets on what you changed and why, including any merged lines.
