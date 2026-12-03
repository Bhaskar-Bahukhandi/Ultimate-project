# T15 playthrough notes (you fill this in while playing)

Keep this file open next to the game. One line per thing you notice: time, where you are, what
happened. Rough is fine; Claude turns it into the report. Save screenshots in this folder with the
time at the start of the file name, for example `1432_ch1_aldric_stuck.png`.

**Type tags** (pick one): `softlock` (can only leave by quitting or reloading) · `stuck-prompt` ·
`unclear-goal` (you can go on, but the game doesn't show you how) · `visual` · `ui` · `text` · `camera` ·
`combat-feel` · `pacing` · `legacy-tone` (Chapters 4-10) · `log` (console only, nothing on screen) · `muted` (a line
that sounds flat or quieter than it should; quote it) · `good` (a line or moment you liked; quote it).
`unclear-goal`, `ui`, `text`, `camera`, `combat-feel` and `log` were added on 2026-12-02 for the day-1 record, which the
first seven tags did not cover.

**Severity**: `blocker` (can't continue) · `major` · `minor`.

## Before you start

- [x] **Copy the game's save folder somewhere outside the repo** (for example your Desktop):
      `%APPDATA%\Godot\app_userdata\Aethelgard- The Glitch Sovereign\`. It holds old saves from May and June (slot 2,
      slot 99). New Game's first autosave replaces slot 99 (the old one becomes its `.bak`), and a backup keeps them
      safe and makes "load the newest save" unambiguous. Done 2026-12-01: `Desktop\Aethelgard-saves-backup-2026-12-01`,
      97 files, hashes of all five save files match the originals.
- [ ] Take a screenshot of the main menu showing `v0.1.0` (save it in this folder). Still to do: the day-1 recording
      starts after the menu.

## Session

### Day 1, 2026-12-02 (Chapter 1 up to the north bridge)

- Date: 2026-12-02
- Input device (keyboard / gamepad): keyboard (some choices clicked with the mouse)
- Build: see `README.md` (commit and SHA-256 recorded there)
- Started playing at: about 07:17 (the screen recording starts at 07:19:53, about 2 minutes in)
- Stopped at / reached: 07:36. Chapter 1, after the north bridge, on the world map next to the OAKHAVEN gate. The Aldric
  fight was not found (I1). Level 2, 2 deaths.
- How this was recorded: no notes were taken during play. Claude wrote the table below from the screen recording and
  the console log (`day1-console.log`), after a frame-by-frame review with a second check of every finding
  (`day1-review.md`). Times are video times (mm:ss from 07:19:53). Frame `fNNNN` is second 2×NNNN of the video; the
  frames named below are in `day1-frames/`. The recording itself is kept outside the repo (see `README.md`).

## Notes

| id | time | where (chapter / scene) | what happened | type | severity | screenshot |
|---|---|---|---|---|---|---|
| I1 | 10:27–16:26 | Ch1, Oakhaven Region and world map | The objective "Stop Aldric." has no arrow, place or hint. Nothing in the world is called Aldric: the gate says "Knight's Arena", the map and backlog say "Tutorial Knight". The only NPC hint (Guard Alaric) says "the knight at the bridge". The gate is in the far north-east of the forest at (2800, 500); the player passed about 400–500 px south of it, left by the east exit and stopped on the world map. Not a softlock. | unclear-goal | blocker | f0314, f0452, f0455, f0490 |
| I2 | whole session | everywhere | Every character, enemy, tile and portrait is a placeholder rectangle. Cause: commit abcf40c (2026-10-04) moved 3,870 art files out of the repo into `Desktop\Aethelgard sprite archive`. The editor looks the same, so this is not an export bug. The flat green fields have no landmarks, which hurts navigation. | visual | major | f0000, f0337 |
| I3 | 00:00–15:06 | crash site, village, region | World labels pile up: the "[F]" prompt sits on top of name labels ("KaeElara"), the prompt never says who or what F acts on, and NPCs are drawn over the player. | ui | major | f0111, f0141 |
| I4 | whole session | HUD | HUD panels overlap: the quest panel covers the bottom of the objective box (where its arrow goes), the controls hint prints over "Lv.1", the tracker covers Location/Glitch in the village. | ui | major | f0110, f0490 |
| I5 | 01:16–10:18 | Elara meeting, stew, alarm, north field, bridge | Conversations are staged with the speaker or the subject off screen. The boar sits under the dialogue box while the player is asked what to do about it; Bran talks from about 1,200 px away; the stew plays at the door with no bowl. | camera | major | f0038, f0258 |
| I6 | 03:40–04:40 | Oakhaven Village, "Go to Elara's house" | The objective shows for about 1 s, then 20 s of dialogue hides it. Elara vanishes instead of walking to her door. The arrow is tiny and points into the roof; the player walked the wrong way for about 30 s. | unclear-goal | major | f0110, f0130 |
| I7 | 06:12–16:26 | top-down scenes | Walking left draws Kaelen's square one body-width to the left of where he really is, so he looks as if he is inside walls and NPCs. | visual | major | f0191, f0209 |
| I8 | 08:47–09:59 | north field, boar fight | For about 50 s, hits show damage numbers and "7 HIT BRUTAL" combos that do nothing: the boar is armoured until it is dizzy, and the game never says so. The fight took 73 s. | combat-feel | major | f0270, f0282 |
| I9 | 08:48–09:22 | boar fight | After being hit, Kaelen stays dark maroon for up to 12 s and looks like a second enemy. | visual | major | f0265, f0270 |
| I10 | 10:57–13:46 | Oakhaven Region, Apothecary Iris | The potion shop is effectively hidden. Talking to Iris never opens it; the shop is a separate trigger 20 px away, and the prompt flips between Talk and Shop. The player left with 50/100 HP and bought nothing, then died twice. | ui | major | f0329, f0407 |
| I11 | 10:58–16:26 | side quest Memory Herb Delivery | The tracker stays on "Speak with Apothecary Iris" after the player had done it. "(0/3)" counts steps, not herbs (Iris wants 2). The quest says "Memory Herb", the item says "Glitch Herb". Herbs drop 30% of the time. It kept pulling the player back to Iris and the herb patch. | unclear-goal | major | f0330, f0415 |
| I12 | 11:16–16:08 | Oakhaven Region | Encounter warnings ("!!! DANGER !!!") are drawn behind the quest panel. An ambush followed one at 11:25. | ui | major | f0339, f0385 |
| I13 | 11:25–11:30 | ambush fight | Enemies attack while the "AMBUSH!" box is up and the player cannot move. A rat hit for 29 before control returned; dead 4.4 s after the fight started. | combat-feel | major | f0344, f0346 |
| I14 | 11:25–12:22 | fields, herb patch | Two deaths in 45 s of fighting in areas labelled "Lv 1" and "Beginner herb patch". Revive puts the player at 50% HP. Heal and defend are never taught. | combat-feel | major | f0346, f0366 |
| I15 | 00:03–00:07 | crash site | The hazard warning "Danger: the memory scar is pulsing" appears under the first dialogue box and is gone when the box closes. | ui | minor | f0001 |
| I16 | 00:22–00:30 | crash site | The camera stops before the walkable edge, so Kaelen is cut off by the window ("Kae"). | camera | minor | f0013 |
| I17 | 00:42–15:06 | crash site, region | Toasts and banners overlap the HUD and stay up into the next scene. Lore discoveries use the red "debuff" colour. | ui | minor | f0336 |
| I18 | 00:46–01:02 | forest road, first slime fight | Kaelen and the slime change size between the cutscene and the fight (height ratio 6.5:1, then 1.3:1). | visual | minor | f0030, f0031 |
| I19 | 01:02–14:10 | combat HUD, village HUD | Labels disagree: "K — Parry" vs "DEF [K]"; the same meter is "Corruption" in fights and "Glitch" in the village; "RAM 12/16 GB" never changes; "[1 foes]"; the XP bar has no numbers. | text | minor | f0031, f0277 |
| I20 | 01:10–14:14 | after every fight | The combo counter stays on screen for 2–3 s after a fight ends. The LEVEL 2 popup says "Press Enter" but does not wait. | ui | minor | f0035 |
| I21 | 01:10, 03:09 | return from the slime and guardian fights | The scene fades back in empty for about 1.7 s, then Kaelen and Elara pop in, which looks like a restart. (The repeated cutscene lines in the log are separate parts of each scene, not replays.) | pacing | minor | f0035, f0095 |
| I22 | 01:10–14:10 | every fight (log only) | 26 × `ERROR ... meta values with the key 'flash_tween'`. Nothing visible; log noise that could hide real errors. Cause: `enemy_base.gd:923`. | log | minor | — |
| I23 | 01:46–10:26 | every choice panel | Space does not pick a choice (only Enter or a click does), and nothing says so. Keyboard focus stays on option 1 while the mouse hovers another, both look selected, and Enter picks option 1. | ui | minor | f0059 |
| I24 | 02:04–04:02 | Elara meeting to Oakhaven | About 108 of 122 s are dialogue over static rectangles before control returns. | pacing | minor | f0075 |
| I25 | 02:20–10:10 | Broken Mile, Elara's house, north field | Story props are flat blocks or missing (cart, a tree drawn over Elara, no sluice or bridge). The boar's block becomes the "North field" sign and stays after the boar is beaten. | visual | minor | f0087 |
| I26 | 03:04–14:10 | combat arena | The combat camera has no limits: grey void beside and below the stage, and actors pop down onto the floor at the start. | camera | minor | f0343 |
| I27 | 03:06–09:59 | guardian and boar fights | Enemy HP bars are drawn over the enemy's head instead of above it. The Cautious buff promises "Elara reveals enemy HP bars and weaknesses"; nothing does that. | visual | minor | f0290 |
| I28 | 03:40–10:06 | Oakhaven Village | Gold and XP change with no message (gold jumps 0 → 100; +100 G and +50 XP after the boar). | ui | minor | f0300 |
| I29 | 04:50–06:46 | Elara's house | No HP, gold or controls hint indoors; the objective panel covers the herb rack; Elara has no name label. | ui | minor | f0172 |
| I30 | 05:40–07:46 | village, "Spend the afternoon" | No counter: nothing says that three conversations start the alarm. | unclear-goal | minor | f0210 |
| I31 | 07:16–07:24 | village green, Bran | A "[DATA VISION SECRET]" reward pops just for talking to Bran, with Data Vision off. | text | minor | f0220 |
| I32 | 08:00–08:02 | village to north field | The fade does not cover the screen, so the camera whips across the village and Kaelen appears at the field: looks like a teleport glitch. | camera | minor | f0241 |
| I33 | 08:08–10:26 | sluice and bridge choices | "The bridge, or Aldric's trail?", but all three answers are about the bridge. | text | minor | f0310 |
| I34 | 08:52–13:16 | combat, fields | Popups stack on each other (damage numbers, "SHARP!"/"FIERCE!", "+9 G" on "22"). The landing squash sinks Kaelen into the floor. | visual | minor | f0278 |
| I35 | 10:02–12:15 | village, region HUD | The objective lags: still "Answer the alarm in the north field. 11m away" after the boar was beaten; it blinks out around dialogue and revives. | ui | minor | f0301 |
| I36 | 11:31–12:13 | death message | The death summary closes in under half a second (jump/Space closes it), and its last line runs off the box. | ui | minor | f0367 |
| I37 | 11:33–13:17 | region (log only) | 3 × `[ENCOUNTER] Safety reset: _in_encounter was stuck true`, from the two deaths and a treasure event. Nothing visible; the game cleans it up. | log | minor | — |
| I38 | 12:30–14:00 | herb patch | The herb patch is drawn over Kaelen and tints him. | visual | minor | f0420 |
| I39 | 14:32–15:40 | region edges, world map | Invisible wall in open grass on the south edge; the "To Overworld" label is cut off; the zone label says "Fields" over painted forest. | visual | minor | f0438 |
| I40 | 15:12–16:22 | world map, OAKHAVEN gate | The gate label is drawn twice and its icon covers the prompt ("[F] En?r"). The player stood on it and did not go in. | text | minor | f0489 |
| I41 | 15:30–16:04 | world map, IRONHOLD and FRACTURED WASTES | Locked gates say only "Locked"; the reason shows only if you press F, and nothing says to. About a minute spent there. | unclear-goal | minor | f0465 |
| I42 | build | release exe | The exe packs an old smoke-test screenshot (`exports/windows/smoke_boot.png`). No player impact. | log | minor | — |

`muted` / `good` lines from day 1: none tagged. Add any you remember (quote them).

## Chapter boundaries (one screenshot each)

- [ ] Prologue to Chapter 1: not captured (it happened in the 2 minutes before the day-1 recording started)
- [ ] Chapter 1 to Chapter 2
- [ ] End of Act 1 (then copy `save_slot_99.save`, see below)
- [ ] Chapter 3
- [ ] Ending card, "// CREDITS COMPLETE", then quit the exe completely, relaunch, menu showing NEW GAME+

## Route (write what you chose)

- Chapter 1, Elara (not a route item; recorded for the report): cautious (`ch1_elara_cautious`)
- Chapter 1, north field: sluice walled off (`ch1_sluice_isolated`), boar fought and beaten, bridge evacuated
  (`ch1_bridge_evacuated`)
- Chapter 1, Aldric: fought, then spared / killed / other: not reached on day 1 (I1)
- Chapter 2, truth with Seraphina:
- Chapter 2, medicine on time: yes / no (this is Healer Rem's convoy in Ironhold, not the Oakhaven herb quest)

## Edge checks (AC-4): result in one line each

- [ ] Quit to menu mid-chapter, then Continue (what progress was lost?):
- [ ] Alt-tab during dialogue (same line when back? does it advance?):
- [ ] Unplug the gamepad during dialogue (keyboard advances? pad works after replugging?):
- [ ] `taskkill /F /IM Aethelgard.exe` straight after the save indicator, then load the newest save:
- [ ] Backup check, on a COPY of the save folder only: truncate the newest save; slot says "Damaged save (backup available)"; Restore works:

## Where the saves are

Windows folder: `%APPDATA%\Godot\app_userdata\Aethelgard- The Glitch Sovereign\` (confirmed on 2026-12-02: the exported
exe writes here). On the Load screen, `save_slot_0` is "Slot 1", `save_slot_1` "Slot 2", `save_slot_2` "Slot 3" (an old
save from May) and `save_slot_99` "Autosave". Day-1 copies are in `saves/day1/`. Copy `save_slot_99.save` to
`human/saves/act1/` at the end of Act 1 and to `human/saves/day2/` after the credits.
