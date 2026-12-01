# T15 playthrough notes (you fill this in while playing)

Keep this file open next to the game. One line per thing you notice: time, where you are, what
happened. Rough is fine; Claude turns it into the report. Save screenshots in this folder with the
time at the start of the file name, for example `1432_ch1_aldric_stuck.png`.

**Type tags** (pick one): `softlock` (can only leave by quitting or reloading) · `stuck-prompt` ·
`visual` · `pacing` · `legacy-tone` (Chapters 4-10) · `muted` (a line that sounds flat or quieter
than it should; quote it) · `good` (a line or moment you liked; quote it).

**Severity**: `blocker` (can't continue) · `major` · `minor`.

## Before you start

- [ ] **Copy the game's save folder somewhere outside the repo** (for example your Desktop):
      `%APPDATA%\Godot\app_userdata\Aethelgard- The Glitch Sovereign\`. It holds old saves from May and June (slot 2,
      slot 99). New Game's first autosave replaces slot 99 (the old one becomes its `.bak`), and a backup keeps them
      safe and makes "load the newest save" unambiguous.
- [ ] Take a screenshot of the main menu showing `v0.1.0` (save it in this folder).

## Session

- Date:
- Input device (keyboard / gamepad):
- Build: see `README.md` (commit and SHA-256 recorded there)
- Started playing at:
- Stopped at / reached:

## Notes

| time | where (chapter / scene) | what happened | type | severity | screenshot |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Chapter boundaries (one screenshot each)

- [ ] Prologue to Chapter 1
- [ ] Chapter 1 to Chapter 2
- [ ] End of Act 1 (then copy `save_slot_99.save`, see below)
- [ ] Chapter 3
- [ ] Ending card, "// CREDITS COMPLETE", then quit the exe completely, relaunch, menu showing NEW GAME+

## Route (write what you chose)

- Chapter 1, Aldric: fought, then spared / killed / other:
- Chapter 2, truth with Seraphina:
- Chapter 2, medicine on time: yes / no

## Edge checks (AC-4): result in one line each

- [ ] Quit to menu mid-chapter, then Continue (what progress was lost?):
- [ ] Alt-tab during dialogue (same line when back? does it advance?):
- [ ] Unplug the gamepad during dialogue (keyboard advances? pad works after replugging?):
- [ ] `taskkill /F /IM Aethelgard.exe` straight after the save indicator, then load the newest save:
- [ ] Backup check, on a COPY of the save folder only: truncate the newest save; slot says "Damaged save (backup available)"; Restore works:

## Where the saves are

Windows folder: `%APPDATA%\Godot\app_userdata\Aethelgard- The Glitch Sovereign\` (the name is
confirmed from the existing folder on this PC; the exported exe may use the same one, check the date
modified after you play). Copy `save_slot_99.save` to `human/saves/act1/` at the end of Act 1 and to
`human/saves/day2/` after the credits.
