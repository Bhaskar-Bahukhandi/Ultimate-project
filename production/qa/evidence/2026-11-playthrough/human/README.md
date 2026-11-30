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

## AC map

| story AC | evidence | status |
|---|---|---|
| AC-1 exported build | table above, `build/` | met for the build; a live menu screenshot from the play session is still to add |
| AC-2 Act 1 (keyboard) | `notes.md`, chapter screenshots, `saves/act1/` | pending |
| AC-3 Chapter 3 to credits (gamepad) | ending-card and credits screenshots, NEW GAME+ screenshot, `saves/day2/` | pending |
| AC-4 edge checks | `notes.md` edge-check lines | pending |
| AC-5 report | `production/qa/playtest-2026-11-phase0.md` | pending |
| AC-6 softlocks fixed | fix commits, fail-then-pass logs | pending (none known yet) |
| AC-7 exit checks | smoke-check report, suite log in this folder, gate-check report | pending |
