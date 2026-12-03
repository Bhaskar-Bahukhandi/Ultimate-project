# Evidence: T15 human playthrough (story Y1-P0-T15)

Story: `production/epics/y1-p0-stabilize/story-t15-human-playthrough.md` · started 2026-11-30.
This folder holds the human playthrough's evidence. The bot's evidence from T14b is one level up.

## Build (AC-1)

Built once on 2026-11-30, the exe played for both play sessions. A rebuild after any day-3 fix gets its
own row here.

| field | value |
|---|---|
| command | `powershell -File tools/export_windows.ps1` from `AethelgardPrototype/`, exit code **0**, "RELEASE OK: booted, ignored --debug-tour, exited cleanly" |
| commit | `797e479` (branch `fix/phase0-playthrough-blockers`) |
| working tree clean at build | yes: `git status --porcelain` empty before and after the export |
| build time | 2026-11-30 10:41:47 to 10:42:16 +05:30; exe written 10:42:07 |
| Godot version | 4.6.3.stable.official.7d41c59c4 (pinned, `tools/pinned_godot.ps1`) |
| exe | `exports/windows/Aethelgard.exe`, 106,782,152 bytes, resources embedded (no separate `.pck`) |
| SHA-256 | `72fccdf33fa9a5e1a562f5ddc094498461080fa734015880df2415d1f56180f6` (`build/Aethelgard.exe.sha256`) |
| `export.log` | `build/export.log`: 0 lines containing "error"; scripts/debug files packed: 0 |
| `smoke.log` | `build/smoke.log`: 12 s boot with a real renderer and an isolated `user://`, clean exit; one Godot exit warning, "ObjectDB instances leaked at exit", which the script does not count as a failure |
| menu screenshot showing 0.1.0 | `build/smoke_boot.png`: frames at 6.0 s and 11.9 s show the main menu (NEW GAME, LOAD GAME, OPTIONS, CREDITS, QUIT) with "v0.1.0" bottom right. This is the smoke boot's own capture, not a live play screenshot; take one from the menu when you start playing as well. |

## Day 1 session, 2026-12-02 (partial: Chapter 1 up to the north bridge)

Played on the exe above, keyboard, about 07:17 to 07:36. No notes were taken during play; the record is a screen
recording plus the console log, reviewed frame by frame afterwards. Outcome: no softlock, but the player could not tell
where to go after the north bridge ("Stop Aldric." has no arrow or hint; I1) and stopped there. 42 issues in all.

| item | where | note |
|---|---|---|
| screen recording | **outside the repo**: `Desktop\Aethelgard-playtest-recordings\2026-12-02_t15_day1.mp4` | Snipping Tool recording of the exe window (live viewport, not headless). 987.2 s, 1278×754, 30 fps, 160,711,998 bytes, SHA-256 `84247af22ec3982715e3d961261695c0f135560bb8db8ff1b815b78e33e99a89`. Kept out of git: GitHub refuses files over 100 MB. Starts at the crash site, about 2 minutes into play |
| key frames | `day1-frames/fNNNN.jpg` (53 frames, 2.2 MB) | Frames of the recording, so live-viewport images of the exported exe. `fNNNN` = second 2×NNNN of the video |
| review working files | `day1-frames/review/` | Zooms and a contact sheet used by the review, the exe's PCK listing and the two read-only probe scripts that produced it |
| console log | `day1-console.log` | The exe's stdout for the whole run, pasted from the PowerShell window, verbatim. 26 `flash_tween` ERROR lines, 3 `[ENCOUNTER] Safety reset` warnings, the exit-time ObjectDB leak warning |
| saves | `saves/day1/` | `save_slot_0.save` (Load screen "Slot 1", manual save, 07:36:48), `save_slot_99.save` (Autosave, 07:35:42) and its `.bak` (07:35:14). Byte-identical to the game's own files at copy time. Chapter 1, level 2, knight flags all false |
| review | `day1-review.md` | Where the player got stuck and how to continue, the 42 issues with causes in code, the 17-step fix plan, five code investigations with their second checks, gaps |
| short notes | `notes.md` | Session, the 42-row notes table, route so far |

To regenerate any frame the review cites but this folder does not keep (ffmpeg 9.1 was used):
`ffmpeg -i 2026-12-02_t15_day1.mp4 -vf "fps=1/2" -q:v 3 -start_number 0 f%04d.jpg`.

## AC map

| story AC | evidence | status |
|---|---|---|
| AC-1 exported build | table above, `build/` | met for the build; a live menu screenshot from the play session is still to add (the day-1 recording starts after the menu) |
| AC-2 Act 1 (keyboard) | `notes.md`, chapter screenshots, `saves/act1/` | in progress: day 1 reached the north bridge in Chapter 1 (`day1-review.md`, `saves/day1/`); Aldric, the rest of Chapter 1 and Chapter 2 still to play |
| AC-3 Chapter 3 to credits (gamepad) | ending-card and credits screenshots, NEW GAME+ screenshot, `saves/day2/` | pending |
| AC-4 edge checks | `notes.md` edge-check lines | pending |
| AC-5 report | `production/qa/playtest-2026-11-phase0.md` | pending |
| AC-6 softlocks fixed | fix commits, fail-then-pass logs | pending (no softlock found on day 1; I1 is an unclear goal, logged as a blocker-severity issue) |
| AC-7 exit checks | smoke-check report, suite log in this folder, gate-check report | pending |
