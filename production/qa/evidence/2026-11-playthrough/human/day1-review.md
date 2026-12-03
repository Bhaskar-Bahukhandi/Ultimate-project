# T15 day 1: review of the screen recording (2026-12-02)

Story Y1-P0-T15. Build: the release exe from `797e479` (see `README.md`). Inputs: the 16½-minute screen recording
(kept outside the repo, SHA-256 in `README.md`), `day1-console.log`, and the saves in `saves/day1/`. The player took no
notes, so this review is the record; `notes.md` holds the short version.

**Method.** The recording was cut into one frame every 2 s (494 frames). Eight reviewers each read about 2 minutes of
frames in full and listed what they saw; a second, sceptical reviewer re-checked each list against the frames and
dropped what did not hold. Five investigators traced the console errors and the "where do I go" question into the
code, read-only, and a second engineer tried to refute each finding. A last pass merged everything into one list.
27 agents in all; nothing in the repo was changed. Frame `fNNNN` is second 2×NNNN of the video. The 53 key frames are
in `day1-frames/` and five working files from the review (zooms, a contact sheet, the exe's PCK listing) in
`day1-frames/review/`; any other frame cited here can be regenerated from the recording with the command in `README.md`.
Code citations are as of `bbe616d` (game code unchanged since `797e479`). Proposed fixes and regression checks below are
unrun.

## Where the player got stuck

**Softlock: no.** The goal was unclear; progress was possible.

- **Last story beat:** North bridge choice, 10:20-10:26 (f0310-f0312). The player picked 'If I can't fix it, at least keep everyone off it.', which sets ch1_bridge_evacuated (north_field.dlg:114). Bran replied, the objective 'Stop Aldric.' appeared at 10:27 (f0314), and the game moved to the open-world Oakhaven Region at 10:30. Every later beat in the recording is optional: side quest, forage fights, lore, overworld travel. The session ends at 16:26 in the pause menu, on the overworld next to the OAKHAVEN gate (f0490, f0493). The newest save, save_slot_0, was written 27 s after the recording stopped: overworld at about (516, 742), Lv 2, HP 124/124, ch1_tutorial_knight_defeated, ch1_knight_spared and ch1_knight_killed all false.
- **What the game expected next:** The game expects the player to find the 'Knight's Arena' gate (node TutorialKnightGate). It sits at world (2800, 500), in the far north-east of the Dark Forest (HUD zone 'Oakhaven Forest (Lv 3)') of oakhaven_region.tscn. The player stands on it, presses F, fights Aldric (called 'Tutorial Knight' on the map and backlog, Rec. Lv 5), then makes the kill / spare / purge decision (aldric.dlg:50-57). No story flag gates the gate. It is created on every region load (oakhaven_region.gd:78, :542-572), and _enter_boss_arena checks only ch1_tutorial_knight_defeated and shows a warning when the player is below Lv 3 (oakhaven_region.gd:1072-1096).
- **Why it was unclear:** Several things stack up. (1) The objective 'Stop Aldric.' has no arrow, distance, place or hint. Breadcrumb step 9 has hint "" and no scene/target_node (progression_breadcrumb.gd:115-121). Its comment says the boss node moves, but that does not apply: TutorialKnightGate is a fixed, named node. (2) Nothing in the world is called 'Aldric'. The gate says 'Knight's Arena', and the [M] map and pause backlog say 'Tutorial Knight' (world_map_ui.gd:17, pause_screen.gd:741-742). (3) The player has never met Aldric. He is introduced only by the child after the sword is returned (oakhaven_village.dlg:55-58), which did not happen, and otherwise only in Kaelen's line 'The bridge, or Aldric's trail?', where all three answers are about the bridge (north_field.dlg:108-123). (4) The only region NPC hint, Guard Alaric's second line, says 'the knight at the bridge' (oakhaven_region.gd:46), which points away from the forest. The tester heard only his first line. (5) The bright ACTIVE QUESTS panel sits over the bottom 14 px of the small 11-px objective, where an arrow row would go. It kept saying 'Speak with Apothecary Iris' after the player had already done that, so it pulled them back to Iris and the herb patch (10:58-14:20). (6) The forest is flat placeholder green with no landmarks, and the gate label shows only when it is on camera. In the sampled frames the player passed about 400-500 px south of the gate (signpost at 15:04, east exit at 15:09) without it coming into view. (7) On the overworld the locked IRONHOLD and FRACTURED WASTES nodes show only 'Locked'. The player spent about 72 s (15:12-16:24) visiting them and resting. They returned to the OAKHAVEN node, stood on it without entering, then opened the pause menu.

**Steps to continue from the last save:**

1. Load save_slot_0, the manual save after the recording. You are on the overworld at about (516, 742), just south-east of the green OAKHAVEN gate box labelled 'Rec. Lv 1', which is partly visible at the top of f0490. If you load the slot 99 autosave instead, you start at Wasteland Outpost: walk back west along the road past Roadside Camp to the OAKHAVEN gate.
2. Walk up and left (W+A), about 170 px left and 260 px up, onto the OAKHAVEN gate box and press F. The '[F] Enter' prompt is partly covered by the gate's icon square, so it reads '[F] En?r' (I40). Alternative: press M, select Oakhaven with A/D if it is not already selected, then press F.
3. In the Oakhaven Region (you arrive near the village; the default spawn is about (1050, 1250)), head east through the Eastern Fields into the forest. The HUD zone label changes to 'Oakhaven Forest (Lv 3)'. Then go north to the top-right corner of the forest at about (2800, 500). That is about 200 px east and 400 px north of the 'Glitched Signpost' lore item you read at 15:04, and about 500 px north of the yellow 'To Overworld ->' bar on the east edge. Do not step on that bar: it is a walk-in exit and puts you back on the overworld, which is what happened at 15:09-15:12.
4. Find two brown pillars under the label 'Knight's Arena / [F] Enter / Rec. Lv 5'. Stand on them and press F. At Lv 2 a SYSTEM warning appears, then 'Proceed anyway?' with 'Enter the Arena' focused after a 0.5 s grace period. Confirm with Enter or a mouse click, not Space: Space does nothing on choice panels (dialogue_manager.gd:833-836; ui_accept is Enter/KP Enter only, project.godot:65-70).
5. Advance the intro lines with Space or Enter, then fight. If you die, the fight restarts in place with no game over (ch1_tutorial_knight.gd:1150-1185). The pause menu (Esc, Assets tab) shows Health Potion x4 with 'Use' (f0493). Whether a Lv 2 character can realistically win against the Rec. Lv 5 knight was not assessed.
6. At the decision after the win, focus starts on option 1, 'End it, now...', which kills him. Press the Down arrow once to focus 'Hold him down. His life isn't mine to decide, not here.' and press Enter, or click that option with the mouse. Do not hover it with the mouse and then press Enter: hovering does not move keyboard focus, so Enter would confirm option 1. This sets ch1_knight_spared (aldric.dlg:56, :94) and, via 'after', ch1_tutorial_knight_defeated (aldric.dlg:126). The game then continues to the shrine.

**Evidence:** frames f0310-f0312 (bridge choice; all options are about the bridge); frame f0314 ('Stop Aldric.' first shown, no arrow row); frames f0330, f0371, f0415 (Memory Herb tracker stuck on 'Speak with Apothecary Iris' after talking to Iris); frames f0452, f0455 (Glitched Signpost at 15:04; 'To Overworld' exit at 15:09-15:11; no Knight's Arena label on screen); frames f0465-f0469, f0480-f0482 (locked IRONHOLD and FRACTURED WASTES nodes); frames f0489-f0491 (back at the OAKHAVEN node, not entering; quest panel over the bottom of 'Stop Aldric.'); frame f0493 (pause menu at 16:26; recording ends); day1-frames/review/sheet_880_922.jpg (1 fps route 14:40-15:21); AethelgardPrototype/scripts/ui/progression_breadcrumb.gd:115-121 (step 9 has no target and no hint); AethelgardPrototype/scripts/regions/oakhaven_region.gd:542-572 (TutorialKnightGate at (2800,500)), :1072-1096 (_enter_boss_arena), :46 (Guard Alaric's 'knight at the bridge' line); AethelgardPrototype/dialogue/ch1/aldric.dlg:50-57 (decision options, kill first); AethelgardPrototype/scripts/dialogue_manager.gd:700-701, :833-836 and project.godot:65-70 (focus on option 1; Space blocked on choices); saves/day1/save_slot_0.save (overworld (515.87, 742.48); knight flags false; quest step 0)

## Route status

Act 1 route: fight Aldric then spare him, tell Seraphina the truth, bring the medicine on time.

Done (Chapter 1 up to the bridge):
- Crash site, Elara meeting (cautious; elara_bond_wary), Broken Mile (ROOT ACCESS refused, guardian fought), Oakhaven stew, afternoon talks.
- North field: sluice walled off (ch1_sluice_isolated), boar fought and won.
- North bridge: evacuated (ch1_bridge_evacuated).
- Level 2, 2 deaths, the optional Memory Herb Delivery side quest stuck at step 0.

Not done:
- Fight Aldric, then spare him. This is the next beat and is still fully open: ch1_tutorial_knight_defeated, ch1_knight_spared and ch1_knight_killed are all false. Enter the Knight's Arena gate at (2800,500) in the north-east Dark Forest of the Oakhaven Region. After the win, choose option 2, 'Hold him down...'. Option 1, which kill, is focused by default, so use the Down arrow and Enter, or click.
- Rest of Chapter 1 (shrine onward), up to ch1_complete.
- Tell Seraphina the truth: Chapter 2 in Ironhold (scripts/chapter2/ch2_seraphina_choice.gd). Ironhold is locked until Chapter 2 (game_manager.gd:100-104), and the tester confirmed it was locked at 15:30.
- Bring the medicine on time: Chapter 2. This is Healer Rem's timed convoy quest in Ironhold (ironhold_city.dlg:92-116; flags ch2_medicine_early/_on_time/_late). It is not the Oakhaven 'Memory Herb Delivery' quest, where Iris also talks about brewing 'medicine'. Whether the tester confused the two is unknown.

None of the Act 1 route goals were reached in this session.

## Issues (one merged list)

42 issues: 1 blocker, 13 major, 28 minor. Every entry survived the second check;
entries that the checkers refuted are not listed. Severity: blocker = the player cannot continue (here: cannot
tell how to); major = clearly broken or confusing; minor = cosmetic or small.

### I1. blocker · unclear-goal · 10:27-16:26 · Oakhaven Region and overworld (objective 'Stop Aldric.')

The only main-story pointer after the bridge choice is the small breadcrumb 'Stop Aldric.' It has no arrow, distance, place or hint. The actual target is a 'Knight's Arena' gate in the far north-east of the Dark Forest, and nothing on screen connects that gate to 'Aldric'. The map and pause backlog call him 'Tutorial Knight', and the only NPC hint (Guard Alaric's second line) says the knight is 'at the bridge'. The player toured the village, did the side quest, walked about 400-500 px south of the gate, left through the east exit, visited the locked overworld nodes and stopped. Guard Alaric's name, one letter from Aldric, was flagged too, but the video shows no confusion caused by it (S6-12 and S8-12 refuted it, S7-16 confirmed it).

- **Cause:** progression_breadcrumb.gd:115-121: step 9 has hint "" and no scene/target_node, so no arrow is drawn. The comment says the boss node moves, but TutorialKnightGate is fixed at (2800,500) (oakhaven_region.gd:542-572). Naming is inconsistent: the gate reads 'Knight's Arena' (oakhaven_region.gd:567), the map reads 'Tutorial Knight' (world_map_ui.gd:17), and the backlog reads 'Defeat the Tutorial Knight' (pause_screen.gd:741-742). Aldric is introduced only in lost_sword_found (oakhaven_village.dlg:55-58), which plays after the sword is returned; the player had not returned it. transition_to_bridge plays no guidance line (ch1_oakhaven_village.gd:707-723). There is no overworld leg pointing back to Oakhaven. Not a softlock.
- **Fix touches protected area:** Story progression guidance (the T05-approved breadcrumb table and its tests); no flags change. Any naming or hint text change also needs narrative approval (dialogue text).
- **Frames:** `f0314`, `f0330`, `f0452`, `f0455`, `f0465`, `f0489`, `f0490` (also cited: f0481; regenerate from the recording, see `README.md`)

### I2. major · visual · 00:00-16:26 · Whole session

Every character, enemy, NPC, tileset, prop, decal and dialogue portrait renders as the ColorRect or letter-tile fallback. It is consistent and drawn as designed, so it is the intended fallback, not broken sprites. The cost to readability is real. Nothing looks like a plane for 'Find the plane'. Lines mention a sword and a bow that cannot be seen. Oakhaven Fields and Forest are featureless flat green with no landmarks or edges, which hurts navigation (f0337-f0342, f0435-f0440). There is an unlabelled purple zone (f0379-f0385). The accepted Oakhaven production baseline does not show in the exe or in the editor.

- **Cause:** This is a content state, not an export bug. Commit abcf40c (2026-10-04) removed the art and its .import files from the repo and moved them to Desktop/Aethelgard sprite archive. The production character sheets never existed. The exe's PCK holds only two textures, icon.svg and smoke_boot.png (day1-frames/review/pck_listing.txt). AssetManager is export-safe (asset_manager.gd:1117-1131) and falls back as designed. Portraits and other legacy slots fall back silently (asset_manager.gd:455-459), which is why there is no warning for the grey 'K' portrait. AGENTS.md:49, 62-63 still describe the archived art as accepted or locked baselines in the repo.
- **Fix touches protected area:** Art import, plus the accepted region baselines and the locked V3 props/decals baseline, if art is restored. Restoring also needs a decision on Git LFS (repo-hygiene.md:27).
- **Frames:** `f0000`, `f0031`, `f0110`, `f0337` (also cited: f0050, f0150, f0379, f0433; regenerate from the recording, see `README.md`)

### I3. major · ui · 00:00-15:06 · Crash site, Oakhaven Village, Elara's house, Oakhaven Region

World-space text stacks into unreadable blocks. Examples: two '[F] Look' prompts with different capitalisation (f0001); name labels merging ('KaeElara', 'BraKaelen'); the two-line '[F] Interact / [Tab] Data Vision' prompt drawn over the 'Kaelen' and NPC name labels; Data Vision IDs struck through by other text; the 'Apothecary' sign covered by the shopkeeper square ('Apo   cary'); the player's label left visible under the choice menu; the cyan lore '[F] Inspect' prompt drawn on the cyan player. The prompt never names its target (only its verb and colour change: yellow Interact, green Talk), so with Child/Mother or Tull/Wenna side by side it is unclear who F will act on. Villagers do not block the player, and NPCs are usually drawn over him with no consistent order.

- **Cause:** The prompt Label sits at (-30,-50) on the player and the name label at (-30,-40) (player_topdown.gd:201-243), so the overlap is built into the layout. Village NPCs are Area2D talk targets with no body, by design (ch1_oakhaven_village.gd _spawn_npc/_bind_talk; oakhaven_village.tscn:163). There is no Y-sort. PlayerLabel is not hidden during dialogue (elara_house.tscn:166-172). The lore prompt is cyan, font size 7 (oakhaven_region.gd:518-519).
- **Fix touches protected area:** none
- **Frames:** `f0001`, `f0111`, `f0141` (also cited: f0122, f0143, f0196, f0206, f0230, f0326, f0451; regenerate from the recording, see `README.md`)

### I4. major · ui · 00:00-16:26 · Crash site, Oakhaven Village HUD, Oakhaven Region HUD

HUD elements collide with each other and with world labels. Crash site: world labels slide under the translucent objective panel. Story village: the quest tracker or breadcrumb is drawn on top of 'Location: Oakhaven Village' and 'Glitch: x%', with a faint '[Hold Tab to skip]' as a fourth layer. The controls hint starts at x=0 and overprints the 'Lv.1' label, the level is shown twice, and a 'WAS' stub pokes out beside the dialogue box. Region: the ACTIVE QUESTS panel covers the bottom 14 px of the 'Stop Aldric.' box, where an arrow row would sit, and hides NPC labels and lore toasts. Objective text stays legible when zoomed, but the optional side quest is the dominant instruction on screen.

- **Cause:** Each element is placed independently: the per-scene TopBar/RightInfo (oakhaven_village.tscn:398), the breadcrumb (layer 85, offsets -312..-12 x 10..60, progression_breadcrumb.gd:459-468) and the quest tracker (layer 90, -402..-18 x 46..214, side_quest_manager.gd:547-558). The controls hint has no left margin.
- **Fix touches protected area:** none
- **Frames:** `f0110`, `f0220`, `f0314`, `f0490` (also cited: f0008, f0124, f0196, f0375; regenerate from the recording, see `README.md`)

### I5. major · camera · 01:16-10:18 · Elara meeting, Elara's house, village green alarm, north field, north bridge

Story conversations are staged with their subject or speakers off-screen. At 01:16 a '???' speaker says 'Don't turn around' while the labelled Elara is already standing in front of Kaelen. The stew scene plays with Kaelen at the door, about 360 px from Elara, and with no bowl or seat. The alarm lines were written for inside the house ('Lantern's by the door') but play on the open green, under a 'Farmer' speaker tag that matches no label. At the north field the camera centres 90 units north of the boar, which sits under the opaque dialogue box (y 574-654 against a box at 565-745) while the player is asked what to do about it. Elara speaks from about 800 px away. Bran speaks at the bridge from about 1,200 px away.

- **Cause:** Positions in ch1_oakhaven_village.gd: the player is placed at NORTH_FIELD_POS+(0,-90), CorruptedBoar is at (1440,1400), Elara is retargeted to (700,900) and Bran to (560,840). _run_north_field plays the alarm wherever the player is standing. ch1_elara_house.gd starts the stew 0.6 s after load, with the player still at the spawn point (320,312).
- **Fix touches protected area:** Story progression (staging only; no flags or dialogue nodes change)
- **Frames:** `f0038`, `f0258` (also cited: f0146, f0234, f0243, f0262, f0305; regenerate from the recording, see `README.md`)

### I6. major · unclear-goal · 03:40-04:40 · Oakhaven Village (objective 'Go to Elara's house')

The objective is visible for about 1 s, then 20 s of dialogue hides it. Elara is moved to her door off-screen with no walk-off, so to the player she just vanishes. The only direction cue is an 11-px arrow and distance line in the corner tracker. Because the door is on the far side of the house from where the player stands, the straight-line arrow points into the roof. The player walked from 33 m out to 73 m away and took about 32 s to cover 33 m (f0121-f0140).

- **Cause:** Elara is teleported to ELARA_AT_DOOR_POS (ch1_oakhaven_village.gd:213-221). The arrow is 11 px text with the arrow line at 70% alpha and points in a straight line to Doors/ElaraHouseDoor (progression_breadcrumb.gd:494-503, 682).
- **Fix touches protected area:** Story progression (staging of Elara's exit); the tracker change itself touches none.
- **Frames:** `f0110`, `f0130` (also cited: f0121, f0123, f0124, f0137, f0140; regenerate from the recording, see `README.md`)

### I7. major · visual · 06:12-16:26 · Oakhaven Village, Elara's house, Oakhaven Region (top-down player)

Whenever the player starts moving left, the fallback square is drawn about one body width (about 60 screen px) to the left of his real position. The name label stays where it was, and the square snaps back when he stops. This makes him look as if he is inside walls and NPCs (f0191, f0230) and far from a Child whose '[F] Talk' prompt is already showing (f0209). The run lean rotates around the square's corner and can stay frozen into dialogue frames (f0234, f0240). The tilt itself is the intended run animation; the S2 and S3 verifiers refuted it as a defect.

- **Cause:** tween_animator.gd:225 (play_run) sets scale.x = -1 on the ColorRect fallback. Its pivot is the top-left corner, so it mirrors about its left edge, and the ±6° lean (lines 232-251) also turns around that corner. According to the S4 verifier, the centre-pivot fix exists only in the combat branch (player_animation_controller.gd:318-325); I did not re-check that.
- **Fix touches protected area:** none (fallback presentation; AGENTS.md requires the fallback behaviour to keep working)
- **Frames:** `f0191`, `f0209` (also cited: f0186, f0192, f0230, f0234, f0240; regenerate from the recording, see `README.md`)

### I8. major · combat-feel · 08:47-09:59 · North field boar fight (side-view arena)

For about 53 s, the screen shows dozens of 21-39 damage numbers and combos up to '7 HIT x1.50 BRUTAL' that do nothing. The boar is armoured outside its dizzy state, and only three hits landed (about 9:40, 9:50 and 9:59). Its HP bar appears only after real damage, so for the first 50 s there is no progress feedback. The rule (jump its charge, hit it while '* * *' shows after it hits a wall) is never taught; the only text is the generic controls line. This is the root cause of the 73 s fight. It probably fed the tester's sense that combat was 'glitchy'.

- **Cause:** field_boar.gd:167-170: take_damage returns early unless the boar is dizzy. player_combat.gd (around 988-1001) still spawns the damage number, raises the combo, and plays SHARP/BRUTAL, sparks and hitstop on every connect. EnemyBase hides non-boss HP bars until damage lands (enemy_base.gd:1659-1681). The boar has 45 HP.
- **Fix touches protected area:** combat
- **Frames:** `f0270`, `f0277`, `f0278`, `f0282`, `f0290` (also cited: f0274, f0286, f0297; regenerate from the recording, see `README.md`)

### I9. major · visual · 08:48-09:22 · North field boar fight

After each hit, Kaelen's combat rectangle turns solid dark maroon and stays that way until his next attack: about 12-13 s the first time, 4-6 s the second. The maroon is close to the boar's red, so he can read as a second enemy.

- **Cause:** The measured colour (104,5,25) is the blue fallback multiplied by TweenAnimator.play_hurt's red pulse, Color(1.5,0.1,0.1). The hurt tween is probably killed mid-pulse, and only play_attack_combo's fade restores the base colour. What kills it is not verified. This is not the flash_tween error, which is enemy-side.
- **Fix touches protected area:** combat (player combat presentation)
- **Frames:** `f0265`, `f0270`, `f0282` (also cited: f0267, f0269, f0279, f0281; regenerate from the recording, see `README.md`)

### I10. major · ui · 10:57-13:46 · Oakhaven Region village, Apothecary Iris

The potion shop is effectively hidden. Iris says 'Welcome! I sell potions...' and 'Health Potion: restores HP...', but talking to her never opens a shop; both talks fall through to the herb pitch. The shop is a separate trigger about 20 px from her, and the prompt flips between '[F] Talk' and '[F] Shop' over a few pixels of movement. At 10:57-11:05 the player only ever got Talk and left with 200 G and 50/100 HP, then died twice. At 13:30 the same F press opened YE OLDE APOTHECARY instead of the talk. The inventory at 16:26 shows Health Potion x4 (f0493); when those were acquired is not visible.

- **Cause:** The shop trigger is at (935,880) and Iris at (950,900) (oakhaven_region.gd:609). Nearest-area focus picks one of them (oakhaven_region.gd:861-883). Iris's own talk never calls the shop (shop_system.gd:19 sells health_potion).
- **Fix touches protected area:** none
- **Frames:** `f0329`, `f0407` (also cited: f0325, f0331, f0332, f0406, f0412, f0414; regenerate from the recording, see `README.md`)

### I11. major · unclear-goal · 10:58-16:26 · Oakhaven Region HUD, side quest Memory Herb Delivery

The side-quest tracker never moves past 'Memory Herb Delivery (0/3) -> Speak with Apothecary Iris', even though talking to Iris is what starts the quest. An 'Objective: Speak with Apothecary Iris' banner fires at 11:11, after the talk. '(0/3)' counts quest steps, but Iris asks for two herbs. The quest is called 'Memory Herb' but the item is 'Glitch Herb'. Each forage run costs a fight and drops a herb only 30% of the time (one herb from two runs). The large yellow panel became the dominant instruction and pulled the player back to Iris (13:30-13:52) and to the herb patch.

- **Cause:** oakhaven_region.gd:937-949 only calls start_quest and never advance_quest. side_quest_manager.gd:112 defines the steps; :236-237 makes start_quest return early once the quest is active; :430-442 jumps straight to completion; :606 prints the step counter. The 30% drop is at random_encounter_system.gd:199-201. The save has state 2, step 0.
- **Fix touches protected area:** none (side quest); needs a save-compatibility check for saves sitting at step 0
- **Frames:** `f0330`, `f0336`, `f0415`, `f0490`, `f0493` (also cited: f0371, f0375, f0426; regenerate from the recording, see `README.md`)

### I12. major · ui · 11:16-16:08 · Oakhaven Region and overworld

Random-encounter warnings ('~ rustling ~', '!! movement nearby !!', '!!! DANGER !!!') are drawn behind the ACTIVE QUESTS panel and show only as faint ghosts. The 11:16-11:22 warnings came right before the 11:25 ambush death, and the 12:50 DANGER right before the 12:52 fight. The only other cue is a red vignette of at most 8% alpha.

- **Cause:** random_encounter_system.gd:1203-1210 places a 10 px label at (1100,75) on CanvasLayer 90, the same layer as the tracker (side_quest_manager.gd:547), and the tracker panel draws over it.
- **Fix touches protected area:** combat (the file is under scripts/combat; only the label position changes, no encounter logic)
- **Frames:** `f0339`, `f0385` (also cited: f0341, f0386, f0469, f0484; regenerate from the recording, see `README.md`)

### I13. major · combat-feel · 11:25-11:30 · Random ambush arena, Oakhaven Fields

In the ambush, enemies act while the 'AMBUSH! Enemies are stronger! [3 foes - 1.5x rewards]' box is still up and the player cannot move. A rat hit him for 29 at 11:27.3 (HP 50 to 20) with the box showing '[Space]'. Control arrived at about 11:28.5, and he was dead by 11:30, about 4.4 s after the fight started. The third foe was most likely off camera, which ties to the unclamped camera.

- **Cause:** combat_arena.gd:513 awaits DialogueManager.say without pausing the enemies, while player_combat.gd:380-385 blocks all player input during dialogue.
- **Fix touches protected area:** combat
- **Frames:** `f0343`, `f0344`, `f0346` (also cited: f0345; regenerate from the recording, see `README.md`)

### I14. major · combat-feel · 11:25-12:22 · Oakhaven Fields ambush and the 'Beginner herb patch' forage fight

Two deaths in about 45 s of combat, in areas labelled 'Oakhaven Fields (Lv 1)' and 'Beginner herb patch'. Rat hits were 29, 18 and 16, and slimes hit for about 11-12. Each revive puts the player back at 50/100 HP with no healing in between. He went straight back into the same forage at 50 HP (12:14-12:22). He never used HEAL [C], SPELL [Q] or DEF (MP stayed 50/50). Gold from killed slimes was kept, but encounter XP is paid only on victory. 'Too hard' is a judgement call. The concrete drivers are the 50% revive, the input-locked ambush intro (I13) and the hidden potion shop (I10).

- **Cause:** Revive at 50% max HP (player_combat.gd:2084). Rat burrow damage base 18 (corrupted_rat.gd:19). Encounter XP paid only on victory (random_encounter_system.gd:879-886, 905-913). The healing options are not taught.
- **Fix touches protected area:** combat (balance and design decision)
- **Frames:** `f0366`, `f0367` (also cited: f0345, f0360, f0364, f0365, f0371; regenerate from the recording, see `README.md`)

### I15. minor · ui · 00:03-00:07 · Crash site

A hazard warning, 'Danger: the memory scar is pulsing. Step around it.', appears at the moment the first dialogue box opens and is hidden by the box; only its 'D' stays visible. It is gone when the dialogue ends. A magenta block, probably the memory scar, appears at the same moment, and nothing else tells the player it is a hazard.

- **Cause:** Not investigated in code. The warning's display time overlaps the opening dialogue.
- **Fix touches protected area:** none
- **Frames:** `f0001` (also cited: f0002, f0006; regenerate from the recording, see `README.md`)

### I16. minor · camera · 00:22-00:30 · Crash site

The camera stops at the crater's right and bottom limits, but the walkable area extends a little further, so the sprite and its name are clipped by the window ('Kae'). Part of the sprite always stays visible, and the player recovered at once. The S1-3 claim that the exit was hidden was refuted: the '[F] Go east' prompt is on screen (I checked f0009 and f0016).

- **Cause:** Not investigated: the crash-site camera limits are smaller than the walk bounds.
- **Fix touches protected area:** none
- **Frames:** `f0013` (also cited: f0011, f0014; regenerate from the recording, see `README.md`)

### I17. minor · ui · 00:42-15:06 · Crash site, Oakhaven Region

Toasts and banners overlap other HUD elements and outlive scene changes. The 0:42 quest toast repeats the objective word for word, covers '[Hold Tab to skip]' and stays about 1 s into the forest cutscene. In the region, the QUEST DISCOVERED, hint, QUEST STARTED and Objective banners overlap the left edge of the ACTIVE QUESTS panel ('Mem', '-> Sp' hidden). Lore toasts run under the panel and use the red debuff colour for a discovery.

- **Cause:** start_quest queues four banners that play one after another over about 13 s (side_quest_manager.gd:224-245). The lore toast uses spawn_status_indicator with is_buff=false (lore_journal.gd:95).
- **Fix touches protected area:** none
- **Frames:** `f0329`, `f0336`, `f0452` (also cited: f0021, f0333, f0352; regenerate from the recording, see `README.md`)

### I18. minor · visual · 00:46-01:02 · Forest road cutscene, then the first slime fight

Actor scale flips between cutscene and combat. In the cutscene Kaelen is about 126x196 and the slime about 46x30. Two seconds later in combat they are about 32x48 and 48x36, so the height ratio goes from about 6.5:1 to 1.3:1.

- **Cause:** Different fallback sizes per scene: the cutscene uses AssetManager's 128x192 last-resort rect (asset_manager.gd:1743), while the arena builds its own bodies.
- **Fix touches protected area:** none
- **Frames:** `f0030`, `f0031`

### I19. minor · text · 01:02-14:10 · Combat HUD and village HUD

HUD labels are inconsistent or unreadable. The hint says 'K — Parry' while the button reads 'DEF [K]'. The XP bar has no numbers. The same meter is 'Corruption' in combat but 'Glitch' in the village, while ROOT ACCESS help says edits cost 'corruption'. 'RAM: 12/16 GB' is static text that never updates. The Soul bar's label is purple on blue sky and invisible. 'STRIKE 1' slides in clipped as 'TRIKE 1'. The encounter box says '[1 foes]'.

- **Cause:** player_combat.gd:2595-2597 ('Corruption') against ch1_oakhaven_village.gd:749 ('Glitch'), both reading GameManager.glitch_meter. RAM is hard-coded in oakhaven_village.tscn:371. The foe-count text is not pluralised.
- **Fix touches protected area:** combat (label text only in player_combat.gd)
- **Frames:** `f0031`, `f0110`, `f0277` (also cited: f0092, f0271, f0372; regenerate from the recording, see `README.md`)

### I20. minor · ui · 01:10-14:14 · After every fight (story and open-world)

The combat combo HUD ('2 HIT', '3 HIT x1.25 DMG SHARP' and its decay bar) carries over into the cutscene or overworld for about 2-3 s after every fight (01:10, 03:09, 10:00, 12:30, 14:12). The LEVEL 2 popup says '[Press Enter to continue]' but does not hold the game, and stays over the overworld for about 1-1.5 s.

- **Cause:** The GameJuice autoload combo label (game_juice.gd:657) is not reset on scene change; not verified in code. The level-up popup is console.log:98 '[LEVEL UI]'.
- **Fix touches protected area:** none
- **Frames:** `f0035`, `f0095`, `f0300` (also cited: f0375, f0391, f0426; regenerate from the recording, see `README.md`)

### I21. minor · pacing · 01:10-01:12, 03:09-03:11 · Return from the slime and guardian story fights

On return the scene fades in with an empty stage for about 1.7 s. Kaelen and Elara then appear instantly, together with the first post-fight line. This reads like a stalled transition or a restart. It is not a replay: the 2x 'The Wrong Weapon' and 4x 'The Broken Mile' log lines are separate staging segments that share one hard-coded name, and the doubled 'Initializing' lines are flag-gated re-entries after each fight.

- **Cause:** _resume_after_slime_fight (ch1_elara_meeting.gd:217-222) and _resume_after_guardian_fight (ch1_path_to_oakhaven.gd:284-291) place the characters only after _ready's 0.3 s wait, 1.5 s fade and letterbox (elara :50-61, path :60-69). The shared names come from the _beats helpers (ch1_elara_meeting.gd:254, ch1_path_to_oakhaven.gd:314).
- **Fix touches protected area:** Story progression (staging only)
- **Frames:** `f0035`, `f0095` (also cited: f0036, f0096; regenerate from the recording, see `README.md`)

### I22. minor · other · 01:10-14:10 · Every fight (log only)

There are 26 'object does not have any meta values with the key flash_tween' ERROR lines, the only ERROR lines in the log. Nothing visible results: the hit flash plays and colours match the fixed code. The cost is log noise that would hide a real engine error, and two tech-debt entries (TD-013, TD-045) that misdiagnose it.

- **Cause:** enemy_base.gd:923 calls get_meta("flash_tween", null), and in Godot 4 a null default still logs an error. It fires on telegraphs before an enemy's first hit and on that first hit. The test runners fail only on SCRIPT ERROR or Parse Error lines (run_phase0_tests.ps1:147, run_tests.sh:103).
- **Fix touches protected area:** combat
- **Frames:** none kept in the repo (also cited: f0034, f0094; regenerate from the recording, see `README.md`)

### I23. minor · ui · 01:46-10:26 · Every 'CHOOSE YOUR PATH' and ROOT ACCESS panel

Choice panels never say how to confirm, and Space ('SPACE - Continue', '▼ [Space]') does nothing on them; only Enter or a mouse click works. Keyboard focus starts on option 1 and stays there while the mouse hovers another option, and hover and focus share the same bright border, so two options look selected and Enter confirms option 1. For the Aldric decision, option 1 is 'End it...' (kill). Layout problems too: the ROOT ACCESS panel opens over Elara's line, with its help text inside the dialogue area and nameplates ghosting through its translucent title; 'CHOOSE YOUR PATH' is drawn over the player; the 'North field' label is half-hidden. The tester sat 26 s on the sluice choice (08:08-08:34); whether Space presses were being ignored cannot be seen. The S1 verifier confirmed the double highlight and the S3 verifier refuted it. I settled it from code (below).

- **Cause:** dialogue_manager.gd:833-836 swallows jump (Space) while a choice is open. project.godot:65-70 maps ui_accept to Enter and KP Enter only. dialogue_manager.gd:700-701 gives focus to button 0. The hover and focus styles both use border Color(0,0.85,1,1) (:722-736). Hovering does not move focus.
- **Fix touches protected area:** dialogue logic
- **Frames:** `f0059`, `f0310` (also cited: f0054, f0090, f0091, f0248, f0257; regenerate from the recording, see `README.md`)

### I24. minor · pacing · 02:04-04:02 · Elara meeting, Broken Mile, Oakhaven arrival

About 108 of the 122 s in this stretch are dialogue cutscenes over static rectangles, broken only by a 2 s choice, a 4 s panel and a fight of about 5 s. Free control first returns at 4:02. Hold Tab to skip is offered.

- **Cause:** Content and design length; not a defect in code.
- **Fix touches protected area:** Story progression (content)
- **Frames:** `f0075` (also cited: f0062, f0108, f0120; regenerate from the recording, see `README.md`)

### I25. minor · visual · 02:20-10:10 · Broken Mile, Elara's house, north field

Several story props are hard-coded ColorRects, or are not drawn at all, and importing art would not change them. Broken Mile: the tall green 'FlickerTree', the brown 'Cart' and the sliding brown box (the guardian, unnamed until the ROOT ACCESS panel calls it 'Mosswood Guardian'). The tree is drawn over Elara. Kaelen's and Elara's 128-px rects overlap at their 80-px spacing. Data Vision labels float about 130 px off the cart. North field: the boar's overworld block is the CorruptedBoar node relabelled 'North field', so it reads as a place sign, and it stays after the boar is defeated, drawing over Kaelen's label. The sluice, channels and cracked bridge are never drawn. Elara's house keeps a static, unlabelled magenta 'Elara' rect at the table while the real Elara stands on the green.

- **Cause:** ch1_path_to_oakhaven.gd:329, 343, 377 (ColorRects added to CharactersLayer after the characters) and :237-238 (80-px spacing). ch1_oakhaven_village.gd:305 relabels the boar node, which is never hidden after ch1_corrupted_boar_defeated. elara_house.tscn:60-66 defines Elara as a bare ColorRect.
- **Fix touches protected area:** Story progression (staging scripts and scenes)
- **Frames:** `f0087`, `f0241`, `f0300` (also cited: f0072, f0088, f0186, f0215, f0304; regenerate from the recording, see `README.md`)

### I26. minor · camera · 03:04-14:10 · Side-view combat arena

The combat camera has no limits. A grey void shows beside and below the stage, and its size changes as the camera follows the player (left edge at x≈532, 438, 266, 105). On a jump the floor slides from y≈418 to y≈643. On combat entry the actors appear about 90 px above the floor and the view settles about 0.3 s later. The overworld quest panel stays drawn over the arena.

- **Cause:** combat_arena has no Camera2D limit_* settings; only late_game_hazard_trial.gd sets them. The cause of the entry pop is unclear: a spawn fall or a camera settle.
- **Fix touches protected area:** combat
- **Frames:** `f0343` (also cited: f0092, f0093, f0359, f0363, f0389; regenerate from the recording, see `README.md`)

### I27. minor · visual · 03:06-09:59 · Guardian and boar fights

When an enemy HP bar shows, it is drawn over the top of the enemy's body (a dark stripe with a red block over its eyes) rather than above it. This is probably why reviewers thought there was no bar. The Cautious buff text says 'Elara reveals enemy HP bars and weaknesses', but nothing implements it.

- **Cause:** enemy_base.gd:1621-1630 places the bar at y -54/-55 and asks for 40x5. The exact cause is disputed: a fixed offset against a 56-px body, or the ProgressBar rendering about 28 px tall. ChoiceConsequences.tick_party_combat has no caller.
- **Fix touches protected area:** combat
- **Frames:** `f0290`, `day1-frames/review/hpbar_check.png` (also cited: f0297; regenerate from the recording, see `README.md`)

### I28. minor · ui · 03:40-10:06 · Oakhaven Village

Rewards and gold changes happen without any message. Gold goes from 0 to 100 in the village because of a silent top-up to a 100-gold floor, not a fight reward. After the boar, +100 G and +50 XP are added silently after the follow-up dialogue. Story fights skip the results screen by design.

- **Cause:** ch1_oakhaven_village.gd:69-71 (gold floor) and _finish_north_field (silent reward). Story-fight rewards are suppressed by design (combat_arena.gd:91).
- **Fix touches protected area:** none (adds a notification only)
- **Frames:** `f0110`, `f0300` (also cited: f0092, f0303; regenerate from the recording, see `README.md`)

### I29. minor · ui · 04:50-06:46 · Elara's house interior

Inside the house there is no HP, name, gold, location or controls hint; only the tracker shows, plus the XP bar after the stew. The tracker is hidden during the stew but drawn during the inspect conversations, where it covers the skip hint. The objective panel covers the inspectable herb rack. Elara has no name label indoors.

- **Cause:** The HUD is a per-scene node (oakhaven_village.tscn UI/HUD/TopBar), and elara_house.tscn has no HUD node.
- **Fix touches protected area:** none
- **Frames:** `f0172` (also cited: f0145, f0146, f0186, f0192; regenerate from the recording, see `README.md`)

### I30. minor · unclear-goal · 05:40-07:46 · Elara's house and village green

The objective 'Spend the afternoon in Oakhaven. Meet the people here.' has no counter or target, and the player cannot tell that three first-time conversations trigger the alarm. The player spent 06:12-06:46 inside the house, but advanced after about 1 min 40 s outside, so was not stuck here.

- **Cause:** ALARM_AFTER_BEATS = 3 (ch1_oakhaven_village.gd:15). The step has no target and an empty hint (progression_breadcrumb.gd:90-96).
- **Fix touches protected area:** Story progression guidance (breadcrumb text)
- **Frames:** `f0210` (also cited: f0170, f0186, f0222; regenerate from the recording, see `README.md`)

### I31. minor · text · 07:16-07:24 · Village green, Bran

'[DATA VISION SECRET] Recovered: Memory Shard x1, +15 XP' and the 'Guard Post Data Trace' lore are awarded just for talking to Bran. Data Vision was never on, so this misteaches how the mechanic works.

- **Cause:** _discover_guard_post_data_vision_secret runs right after Bran's line and is gated only on ch1_data_vision_unlocked (ch1_oakhaven_village.gd:475-480, 670-684).
- **Fix touches protected area:** Story progression (Chapter 1 reward trigger)
- **Frames:** `f0220` (also cited: f0219, f0222; regenerate from the recording, see `README.md`)

### I32. minor · camera · 08:00-08:02 · Village to north field

After 'Keep up, stranger...' the camera sweeps across the village in about 0.3 s with no visible fade, and the player appears beside the north field marker, which looks like a teleport glitch.

- **Cause:** The 0.5 s fade (ch1_oakhaven_village.gd:528-533) uses a FadeRect ColorRect under the Node2D root, not in a CanvasLayer (oakhaven_village.tscn:592), so it does not cover the view. The teleport does not reset camera smoothing.
- **Fix touches protected area:** Story progression (scene presentation only)
- **Frames:** `f0241` (also cited: f0240; regenerate from the recording, see `README.md`)

### I33. minor · text · 08:08-10:26 · Sluice choice and bridge choice

The bridge prompt asks 'The bridge, or Aldric's trail?', but all three answers are about the bridge, and all lead to 'Stop Aldric.'. This feeds I1. The sluice option 'Edit it. Let the ground as it is now win.' reads ambiguously without commas; S4-14 refuted this and S5-16 kept it as a phrasing nit.

- **Cause:** north_field.dlg:108-123.
- **Fix touches protected area:** Dialogue text (narrative approval)
- **Frames:** `f0310` (also cited: f0244, f0248, f0307; regenerate from the recording, see `README.md`)

### I34. minor · visual · 08:52-13:16 · Combat arena; Oakhaven Fields

Popups pile up. Damage numbers stack ('22' over '28', '39' over '26'), 'SHARP!' and 'FIERCE!' overlap, 'BRUTAL!' covers the player, '+9 G' lands on '22', and '+27 XP' sits on 'TREASURE FOUND!'. At f0288 the stretched player rect sinks about 20 px below the ground surface (landing squash with no ground clamp).

- **Cause:** Not investigated: popups have no stacking offsets, and the landing squash is not clamped to the ground.
- **Fix touches protected area:** combat
- **Frames:** `f0270`, `f0278` (also cited: f0288, f0296, f0387, f0398; regenerate from the recording, see `README.md`)

### I35. minor · ui · 10:02-12:15 · Oakhaven Village and Region HUD

The objective breadcrumb lags behind state changes. After the boar it still read 'Answer the alarm in the north field. 11m away' while the player stood at the field. It disappears and reappears around dialogue and for 1-2 s after each revive, and it was still drawn over the combat HUD at the start of the ambush.

- **Cause:** It refreshes on a 2 s timer and hides only outside EXPLORATION (progression_breadcrumb.gd:444-451, 512-516). ch1_corrupted_boar_defeated is set only after the boar_fight_after dialogue.
- **Fix touches protected area:** none
- **Frames:** `f0301`, `f0367`, `day1-frames/review/amb_03.jpg` (also cited: f0304, f0347; regenerate from the recording, see `README.md`)

### I36. minor · ui · 11:31-12:13 · Death message in the encounter arena

The death summary ('Terminated by', corruption, TIP, 'Reviving...') closes within about 0.3-0.5 s, before it can be read. It closes on a Space press, and Space is also the combat jump key the player is likely still pressing. The last line runs past the box's bottom edge, and the action bar is drawn over the box as it fades. Reviving in the village with no game-over screen is the designed behaviour while corruption is below 100%.

- **Cause:** dialogue_manager.gd:848 advances on jump as well as ui_accept. The auto-advance timer would have allowed about 7 s (dialogue_manager.gd:274-292).
- **Fix touches protected area:** dialogue logic
- **Frames:** `f0346`, `f0366`, `f0367`

### I37. minor · other · 11:33-13:17 · Oakhaven Region (log: 3x '[ENCOUNTER] Safety reset')

The three Safety reset warnings are the two encounter deaths plus the 13:16 'TREASURE FOUND!'. The player saw nothing caused by the stuck flag. Latent risks, inferred from code and not observed: (1) a treasure or NPC-event coroutine clears _in_encounter 1-2 s later without checking whose flag it is, so a farming fight started in that window would stop counting kills and could not be fled, leaving the player stuck in the arena; (2) a corruption-100 game over followed by 'Load Last Save' carries the stale flag. The warning also fires on 23% of random rolls, so it hides real stuck states.

- **Cause:** Encounter mode has no defeat hook (combat_arena.gd:606-609), and _on_death_complete never resets the encounter (player_combat.gd:2071-2112). TREASURE and NPC_EVENT reuse _in_encounter (random_encounter_system.gd:511, 726-729, 787-790). The backstop is at random_encounter_system.gd:418-428.
- **Fix touches protected area:** combat; also the save/load code path (no schema change)
- **Frames:** `f0367` (also cited: f0347, f0398; regenerate from the recording, see `README.md`)

### I38. minor · visual · 12:30-14:00 · Oakhaven Outskirts herb patch

The flat herb-patch tile is drawn over the player sprite and tints it, whether he stands north or south of it.

- **Cause:** Not investigated: the patch's z-index is above the player.
- **Fix touches protected area:** none
- **Frames:** `f0420` (also cited: f0375, f0401, f0418; regenerate from the recording, see `README.md`)

### I39. minor · visual · 14:32-15:40 · Oakhaven Region edges; overworld

The region's south edge is an invisible wall in open grass with no fence or texture change; the player slid along it for about 6 s. The 'To Overworld ->' label is cut off at the east edge. At x>3000 the zone label says 'Oakhaven Fields (Lv 1)' on painted forest. On the overworld, a river strip ends abruptly in open grass.

- **Cause:** _clamp_player keeps the player 20 px inside the map (oakhaven_region.gd:1115-1118). The exit label is at oakhaven_region.gd:812, next to the camera's limit_right. The Dark Forest rect ends at x 3000 while the painting runs to 3200 (oakhaven_region.gd:14).
- **Fix touches protected area:** none
- **Frames:** `f0438`, `f0455` (also cited: f0437, f0454, f0470; regenerate from the recording, see `README.md`)

### I40. minor · text · 15:12-16:22 · Overworld OAKHAVEN node

On the OAKHAVEN node, 'OAKHAVEN' is drawn over a second, smaller 'Oakhaven' label, and the node's icon square covers the prompt so it reads '[F] En?r'. This is the way back into the region, and the player stood on it at 16:16-16:22 without entering. IRONHOLD and FRACTURED WASTES stay readable.

- **Cause:** overworld.gd _create_gate draws a second name label and an icon square over the gate label.
- **Fix touches protected area:** none (label layout only; world-map/free-travel logic untouched)
- **Frames:** `f0489`, `day1-frames/review/crop_oak_913.jpg` (also cited: f0456; regenerate from the recording, see `README.md`)

### I41. minor · unclear-goal · 15:30-16:04 · Overworld: IRONHOLD and FRACTURED WASTES nodes

Locked nodes show only 'Locked' and 'Rec. Lv 5/9'. The reason ('Ironhold is locked until Chapter 2', 'Fractured Wastes is locked until Chapter 3') appears only if the player presses F, and nothing prompts that; the player never pressed it. This cost about a minute of detour away from the goal. The red DANGER zone warnings are shown and are intended open-world design.

- **Cause:** Locked gates drop the '[F] Enter' line (overworld.gd:303). The lock message comes from get_free_travel_lock_message (game_manager.gd:1388).
- **Fix touches protected area:** none (text only; free-travel logic unchanged)
- **Frames:** `f0465` (also cited: f0466, f0480, f0481; regenerate from the recording, see `README.md`)

### I42. minor · other · n/a (build) · Release PCK

Build hygiene: the release exe's PCK contains exports/windows/smoke_boot.png, a smoke-test screenshot from a previous build. No player impact.

- **Cause:** export_presets.cfg:10 does not exclude exports/*, and tools/export_windows.ps1:201 writes smoke_boot.png on every build (export.log:203-204).
- **Fix touches protected area:** none
- **Frames:** none kept in the repo

## Fix plan (proposed, not approved, not run)

Ordered by what unblocks the playthrough first. Anything touching a protected area (AGENTS.md: combat, story
progression, save/load, dialogue logic, art import) needs your explicit approval before it is written. Every fix needs
a rebuild of the exe and, if it fixes a softlock, a check seen failing before the fix (QA plan, AC-6).

1. Point 'Stop Aldric.' at the arena. Give breadcrumb step 9 a per-scene target: TutorialKnightGate in oakhaven_region.tscn, plus an overworld leg to OakhavenGate, since the tester ended up on the overworld. Update chapter1_route_test.gd's 5/6 arrow-count assertions. Align the names: objective versus 'Knight's Arena' (gate label) and 'Tutorial Knight' (map and backlog). Fix Guard Alaric's 'knight at the bridge' line so it names the forest arena. Optionally, add a one-line beat on first arrival with step 9 active.
   - Issues: I1 · protected: story progression (T05-approved breadcrumb table; no flags change) and dialogue logic/text (narrative approval for names and lines) · confidence: high
   - Files: `AethelgardPrototype/scripts/ui/progression_breadcrumb.gd`, `AethelgardPrototype/tests/integration/story/chapter1_route_test.gd`, `AethelgardPrototype/scripts/regions/oakhaven_region.gd`, `AethelgardPrototype/scripts/ui/world_map_ui.gd`, `AethelgardPrototype/scripts/ui/pause_screen.gd`
2. Lay out the top-right HUD as one column that does not overlap: breadcrumb with its arrow row, then the quest tracker below it, and the encounter warning moved out of the tracker rect. Give the story-village Location/Glitch block its own space and add a left margin to the controls hint. Ship this together with fix 1, or the new arrow row lands under the tracker.
   - Issues: I4, I12, I17 · protected: combat (random_encounter_system.gd label position only); otherwise none · confidence: high
   - Files: `AethelgardPrototype/scripts/side_quest_manager.gd`, `AethelgardPrototype/scripts/ui/progression_breadcrumb.gd`, `AethelgardPrototype/scripts/combat/random_encounter_system.gd`, `AethelgardPrototype/scenes/chapter1/oakhaven_village.tscn`
3. Side quest and shop: after the first talk with Iris, advance Memory Herb Delivery to 'Bring 2 Glitch Herbs' and show a herb count (x/2). Align the 'Memory Herb' and 'Glitch Herb' names. Let Iris's talk offer the shop, or separate and name the two prompts so the shop is reachable.
   - Issues: I10, I11 · protected: save/load (compatibility only for saves at step 0; no schema change) · confidence: high
   - Files: `AethelgardPrototype/scripts/regions/oakhaven_region.gd`, `AethelgardPrototype/scripts/side_quest_manager.gd`, `AethelgardPrototype/tests/integration/quests/act1_quests_completable_test.gd`
4. Choice input: accept Space on choice panels, or show an '[Enter] Confirm' hint. Move keyboard focus to the hovered button (on mouse_entered) so hover and Enter agree. Keep the 0.5 s grace period. This protects the Aldric spare choice, where option 1 is kill.
   - Issues: I23, I36 · protected: dialogue logic · confidence: high
   - Files: `AethelgardPrototype/scripts/dialogue_manager.gd`
5. User decision before the next playtest. Either restore the archived art through a controlled import phase, with an explicit restore list that covers portraits and the legacy ASSET_PATHS slots, not only V2/V3 and the tilesets, or record in the T15 notes that the build deliberately runs on placeholders. Either way, update AGENTS.md's art truth state (lines 49, 62-63), and add exports/* to exclude_filter in all three export presets.
   - Issues: I2, I42 · protected: art import (accepted Oakhaven/Ironhold/Fractured Wastes baselines, locked V3 props/decals, Git LFS decision) · confidence: high
   - Files: `AethelgardPrototype/assets/** (restore from Desktop/Aethelgard sprite archive)`, `AethelgardPrototype/AGENTS.md`, `AethelgardPrototype/export_presets.cfg`
6. Pause or hold enemy AI while the encounter intro dialogue is up, because player input is locked during it.
   - Issues: I13, I14 · protected: combat · confidence: high
   - Files: `AethelgardPrototype/scripts/combat/combat_arena.gd`, `AethelgardPrototype/scripts/combat/player_combat.gd`
7. Make a balance and design decision on the open-world death loop: revive HP (currently 50%), rat damage against the 'Lv 1' and 'Beginner' labels, whether XP earned in a lost fight is forfeited, and teaching HEAL [C] and DEF.
   - Issues: I14 · protected: combat · confidence: medium
   - Files: `AethelgardPrototype/scripts/combat/player_combat.gd`, `AethelgardPrototype/scripts/combat/enemies/corrupted_rat.gd`, `AethelgardPrototype/scripts/combat/random_encounter_system.gd`
8. Armoured boar feedback: show no damage number or combo on ignored hits; show a 'blocked/armoured' cue instead, plus a one-line hint to hit it while it is dizzy. Fix the overhead HP bar so it draws above the body, and settle its cause (offset versus ProgressBar minimum height) first.
   - Issues: I8, I27 · protected: combat · confidence: medium
   - Files: `AethelgardPrototype/scripts/combat/player_combat.gd`, `AethelgardPrototype/scripts/combat/enemies/field_boar.gd`, `AethelgardPrototype/scripts/combat/enemy_base.gd`
9. Find what kills TweenAnimator.play_hurt mid-pulse on the player, and restore the base modulate whenever that tween is killed.
   - Issues: I9 · protected: combat (player combat presentation) · confidence: medium
   - Files: `AethelgardPrototype/scripts/effects/tween_animator.gd`, `AethelgardPrototype/scripts/player/player_animation_controller.gd (path not verified)`
10. For ColorRect fallbacks in play_run, set pivot_offset to the rect's centre, or skip the scale.x flip, so walking left does not shift the square one width and the lean turns around the centre. Confirm the fallback still renders, as AGENTS.md requires.
   - Issues: I7 · protected: none (fallback presentation) · confidence: medium
   - Files: `AethelgardPrototype/scripts/effects/tween_animator.gd`
11. Clear combat-only HUD on scene change: reset the GameJuice combo label, and either make the level-up popup modal or dismiss it on exit.
   - Issues: I20 · protected: none · confidence: medium
   - Files: `AethelgardPrototype/scripts/effects/game_juice.gd`
12. Story staging pass (needs approval). Frame the subject of each choice, which means a camera offset so the boar or sluice is not under the dialogue box. Keep speakers on screen. Hide the boar marker after defeat and stop it posing as the 'North field' sign. Place characters before the re-entry fade. Put FadeRect in a CanvasLayer. Have Elara walk to her door. Stage the stew at the table and remove the duplicate Elara rect.
   - Issues: I5, I6, I21, I25, I32 · protected: story progression (staging only; rerun chapter1_route_test T13a and guardian_fight_test C5) · confidence: medium
   - Files: `AethelgardPrototype/scripts/chapter1/ch1_oakhaven_village.gd`, `AethelgardPrototype/scripts/chapter1/ch1_path_to_oakhaven.gd`, `AethelgardPrototype/scripts/chapter1/ch1_elara_meeting.gd`, `AethelgardPrototype/scripts/chapter1/ch1_elara_house.gd`, `AethelgardPrototype/scenes/chapter1/oakhaven_village.tscn`, `AethelgardPrototype/scenes/chapter1/elara_house.tscn`
13. Encounter lifecycle. Move TREASURE and NPC_EVENT onto a generation-guarded event flag so late coroutines cannot clear a newer fight. Abort the encounter on arena exit, preferably at one choke point in combat_arena._exit_tree; first verify Godot 4.6's scene-swap order. Clearing it in load_game is optional defence in depth.
   - Issues: I37 · protected: combat; save/load code path (no schema change) · confidence: high
   - Files: `AethelgardPrototype/scripts/combat/random_encounter_system.gd`, `AethelgardPrototype/scripts/combat/combat_arena.gd`, `AethelgardPrototype/scripts/game_manager.gd`
14. flash_tween: change enemy_base.gd:923 to a has_meta-guarded read, add a Logger-counting regression test (expect 3 errors before the fix, 0 after), and close or correct TD-013 and TD-045. Separately, decide whether the test runners should fail on native ERROR lines, using an allowlist.
   - Issues: I22 · protected: combat · confidence: high
   - Files: `AethelgardPrototype/scripts/combat/enemy_base.gd`, `AethelgardPrototype/tests/integration/combat/guardian_fight_test.gd`, `AethelgardPrototype/tests/suite_limits.txt`, `docs/tech-debt-register.md`
15. World-space label layout. Have the interaction prompt name its target ('[F] Talk: Elara', '[F] Leave'), sit above the name label and use a colour that contrasts with the player. Hide the player label during dialogue. Y-sort actors.
   - Issues: I3 · protected: none · confidence: medium
   - Files: `AethelgardPrototype/scripts/player/player_topdown.gd (path not verified)`, `AethelgardPrototype/scenes/chapter1/elara_house.tscn`, `AethelgardPrototype/scripts/regions/oakhaven_region.gd`
16. Text and label consistency pass:
- Use one name, Corruption or Glitch.
- Make K one name: Parry or DEF.
- Fix the '1 foe' plural.
- Remove or wire up the static RAM stat.
- Add XP numbers.
- Bridge choice answers should mention the trail.
- Gate the Data Vision secret on Data Vision.
- Show the lock reason on locked nodes.
- Fix the OAKHAVEN node label and icon overlap.
- Add a counter to the afternoon objective.
   - Issues: I19, I30, I31, I33, I40, I41 · protected: dialogue text (narrative approval); combat (label text only); story progression (breadcrumb text) · confidence: high
   - Files: `AethelgardPrototype/scripts/combat/player_combat.gd`, `AethelgardPrototype/scenes/chapter1/oakhaven_village.tscn`, `AethelgardPrototype/dialogue/ch1/north_field.dlg`, `AethelgardPrototype/scripts/chapter1/ch1_oakhaven_village.gd`, `AethelgardPrototype/scripts/overworld/overworld.gd`, `AethelgardPrototype/scripts/ui/progression_breadcrumb.gd`
17. Polish batch:
- combat camera limits;
- crash-site camera limits;
- popup stacking and the ground clamp;
- herb-patch draw order;
- a visual boundary and correct zone rects at the region edges;
- the hazard warning shown after the opening dialogue;
- an interior HUD for Elara's house;
- notifications for rewards;
- a faster breadcrumb refresh on state change;
- the death message held longer and not closed by jump;
- matching actor scale between cutscene and combat.
   - Issues: I15, I16, I18, I24, I26, I28, I29, I34, I35, I36, I38, I39 · protected: combat (camera limits, popups); dialogue logic (death message); otherwise none · confidence: medium
   - Files: `AethelgardPrototype/scripts/combat/combat_arena.gd`, `AethelgardPrototype/scripts/regions/oakhaven_region.gd`, `AethelgardPrototype/scripts/ui/progression_breadcrumb.gd`, `AethelgardPrototype/scripts/dialogue_manager.gd`, `AethelgardPrototype/scenes/chapter1/elara_house.tscn`

## Code investigations

### flash_tween (second check: **holds**, high confidence)

- **Summary:** Verified root cause: AethelgardPrototype/scripts/combat/enemy_base.gd:923 calls `sprite.get_meta("flash_tween", null)`. In Godot 4.6.3, a `null` default counts as no default. So when the key is missing, `Object::get_meta` logs this ERROR (core/object/object.cpp:1177), returns null, and the script carries on. The key is missing on any enemy sprite that has not had its first hit flash yet, because `_play_hit_flash` only sets the meta at line 909, after it has already called `_sprite_rest_modulate` at line 901.

When it fires:
- once on every enemy's first hit;
- once per attack telegraph before that first hit, for basic enemies (enemy_base.gd:444);
- twice per telegraph before the first hit for the Broken Mile guardian and the field boar (each calls super, then reads again: broken_mile_guardian.gd:106, field_boar.gd:125).

It only happens on enemies (EnemyBase subclasses). The player and NPCs are not involved.

Player-visible effect: none. The null that comes back after the error takes the same branch the guarded code would. The hit flash still plays, and the sprite returns to its normal colour. Tweens do not stack: the old one is killed at lines 903-906. In a line-for-line replica on Godot 4.6.3, the shipped code and the fixed code produced identical colours.

The automated suite runs this code path, and the error does show up in test logs. It was not caught because the runners only fail on `SCRIPT ERROR|Parse Error` lines. It was already logged as tech debt TD-013 and TD-045, both Low and in the Backlog, and TD-045's proposed fix is wrong.

Minimal fix: one line, using a has_meta guard. It is in combat code, which is a protected area.
- **Root cause:** VERIFIED: AethelgardPrototype/scripts/combat/enemy_base.gd:923 reads `var flash = sprite.get_meta("flash_tween", null)`. In Godot 4.6.3, `Object.get_meta` treats a `null` default the same as no default. It logs `The object does not have any 'meta' values with the key '<k>'` from `get_meta (core/object/object.cpp:1177)`, then returns null. A scratch probe on the pinned Godot_v4.6.3 console exe shows this (P1: returned <null>, 1 error logged, script continued). A has_meta-guarded read logs nothing (P2), and so does a non-null default `get_meta(k, false)` (P5).

The meta is missing until the sprite's first hit flash, for this reason:
- `_play_hit_flash` (enemy_base.gd:897) calls `_sprite_rest_modulate(sprite)` at :901.
- That call reaches :923 before `sprite.set_meta("flash_tween", ...)` at :909.
- So every enemy's first hit logs the error once.

The other callers of `_sprite_rest_modulate` also run before any hit:
- the base telegraph tint, enemy_base.gd:444 (inside `_begin_telegraph`, :415);
- field_boar.gd:125, which runs after `super._begin_telegraph()` at :117;
- broken_mile_guardian.gd:106, which runs after super at :98.

So, before an enemy is first hit:
- a basic enemy logs one error per telegraph;
- the boar and the guardian log two per telegraph.

After the first flash, the meta stays on the sprite (it is never removed), and the errors stop for that enemy. The probe confirms the counts: basic enemy T+1, boar/guardian shape 2T+1, 0 after the first hit, 0 with the fix.

This is not a meta set on a different node, and not a meta removed before the read: the set (:909) and the read (:923) use the same `Sprite` child.

History (verified with git log -S):
- The null-default read was added in 43ebeaf (2026-10-06).
- The extra telegraph reads were added in 449032a (guardian, 2026-11-05) and 3b594ff (boar, 2026-11-06).
- The built commit 797e479 has the same line, and no scripts or scenes changed between 797e479 and HEAD.
- **Player impact:** None visible. Verified in the replica and inferred for the real game.

After logging, get_meta returns null. `flash is Tween` is then false, which is exactly the "no flash running" branch the guarded read would take. So:
- the rest colour is chosen the same way;
- the flash tween is still created at enemy_base.gd:908-912 and plays (replica: peak (5,5,5,1), then back to (1,1,1,1));
- no sprite is left tinted by this;
- tweens do not stack (old tween killed at :903-906).

The only side effect is one retained Tween reference per enemy sprite, which is freed with the sprite. It does not grow per hit.

Frame cost: at most about 15 stdout/file-log lines spread over a fight. This is inferred to be negligible; I did not measure it.

The real cost is log noise. These are the only ERROR lines in the T15 log, and evidence READMEs have repeatedly written them off as known. A real engine error in a fight would be hidden among them.

This error does not explain the tester's "glitches" or the feeling that combat is broken. Look elsewhere for those, for example the `[ENCOUNTER] Safety reset` warnings.
- **Editor vs export:** both
- **Recommended fix:** Option A, after the user explicitly approves the change to combat code. In AethelgardPrototype/scripts/combat/enemy_base.gd:923, change
`var flash = sprite.get_meta("flash_tween", null)`
to
`var flash = sprite.get_meta("flash_tween") if sprite.has_meta("flash_tween") else null`

Add a short comment explaining that a null default still logs an error in Godot 4. Then close TD-013 and TD-045 in docs/tech-debt-register.md, and correct TD-045's proposed fix, which suggests the code that is already there.
- **Regression check:** Recommended check: count the error in the test itself. Add this to AethelgardPrototype/tests/integration/combat/guardian_fight_test.gd and raise its min_checks in tests/suite_limits.txt by 1.

1. Define a Logger subclass in the test. Its `_log_error(function: String, file: String, line: int, code: String, rationale: String, editor_notify: bool, error_type: int, script_backtraces: Array[ScriptBacktrace])` counts calls whose `rationale` contains `'flash_tween'`. I verified this signature works on 4.6.3.
2. Arrange: a fresh arena guardian that has never been hit. Register the counter with `OS.add_logger(counter)`.
3. Act: call `g._begin_telegraph()` once, then `g.take_damage(PLAYER_HIT, arena.player.global_position)`. Then call `OS.remove_logger(counter)`.
4. Assert: `_check(counter.hits == 0, "a fresh enemy's telegraph and first hit log no flash_tween meta error (got %d)")`.

Before the fix, the expected count is 3: 2 telegraph reads (enemy_base.gd:444 plus broken_mile_guardian.gd:106) and 1 first-hit read (:901 to :923). So the check fails. After the fix it is 0.

I watched this mechanism fail and then pass only on the line-for-line replica (flash_tween_rca/probe_out.log: shipped 2T+1 errors, fixed 0). I have not run it against the real enemy_base.gd, because the repo is read-only in this task. Per .claude/rules/test-standards.md, run it against the unfixed code before applying the fix.

Cheap static guard as well: a check (e.g. in test_layout_test or a CI grep step) that `get_meta\([^)]*,\s*null\s*\)` has 0 hits under AethelgardPrototype/scripts. Today it has 1 hit, so it fails before the fix.

Wider follow-up, not part of the minimal fix: make the runners (run_phase0_tests.ps1:147, run_tests.sh:103) also fail on native `^ERROR:` lines, with an allowlist. This would fail today on other known lines, such as 'Lambda capture at index 0 was freed' (production/qa/evidence/2026-10-combat/README.md:39-40), so it needs a decision first.

Manual check: replay the boar fight in a debug build and confirm no flash_tween ERROR lines, that the hit flash is visible, and that the boar returns to its base colour.
- **Second check, corrections:** Every key claim I checked holds. There are only small corrections and one gap:

1. TD-045 is only half wrong. It says the call has "no default", which is wrong (`null` is passed), and it says the error fires "on every enemy finish", which is also wrong: it fires on telegraphs before the first hit and on the first hit. But its proposed fix offers two options: "`get_meta("flash_tween", null)` or a has_meta guard". The second option is the correct fix. Only the first is the code that is already there.

2. Gap: there is a latent second trigger. In `_tween_hurt` (enemy_base.gd:1763-1767), the target falls back to `self` when the enemy has no "Sprite" child. In that case `_play_hit_flash` returns early (:898) and never sets the meta. So `_sprite_rest_modulate(self)` would log the error on EVERY hit, not just the first. That breaks the claim that the errors "stop after the first hit" for such an enemy. It did not fire in T15: every arena body gets a "Sprite" ColorRect (combat_arena.gd:386-388), and the 26 errors fit the first-hit model. The recommended fix covers this path too, because it guards the shared function. The proposed regression test does not cover it.

3. Attribution of the bursts can be firmer than the finding says. ch1_oakhaven_village.gd starts only one fight, the boar (`_hand_off_to_boar_fight`, :542/:561-570, the only change_scene to COMBAT_ARENA). So the 15-error burst in the village part of the log must be the boar arena. Retries reset the count, because the arena respawns a fresh boar with a fresh sprite, and the save shows death_count 2. So 15 is 2×(all telegraphs before a first hit, over all attempts) + (number of fresh boars that were hit). It is not necessarily T=7 in a single attempt.

4. Minor point: a null default counting as no default is long-standing Godot 4 behaviour, not something specific to 4.6.3.

5. The godot.log copy was last modified at 07:34, before the recording ended at 07:36:21. It stops at the last flash_tween ERROR and does not have the exit-time ObjectDB warning. So it is a partial file log, but its sequence matches console.log line for line.
- **Second check, on the fix:** Option A (replace :923 with `sprite.get_meta("flash_tween") if sprite.has_meta("flash_tween") else null`) fixes the root cause. The root cause is a misuse of the Godot API: reading a meta key that may be absent, with a null default that the engine treats as no default. Option A does not just hide the symptom. It returns exactly the same values as today (null when the key is missing, the Tween when it is present), so it changes no tint, timing, damage, state or hitbox. It also fixes the latent `_tween_hurt` self-target path, because the guard sits in the shared helper. It keeps the meta, so the boar_fight_test C1 helper (:199-203, :745-769) is unaffected. Option B (a `false` default) is equivalent but fragile, as the finding says. Option C is cleaner design but not minimal, and it would break the test helper. I agree that pre-seeding the meta with null is not a fix (verified: set_meta(k, null) erases the key).

The fix touches protected combat code (scripts/combat/enemy_base.gd). Under AGENTS.md it needs explicit user approval, even though it does not change behaviour.

The regression test is sound in principle: a Logger counter, an assertion of == 0, and an expected pre-fix count of 3 (2 guardian telegraph reads + 1 first-hit read). Caveats:
- It only fails before the fix if the guardian under test has never been hit. Any earlier take_damage in the same case sets the meta, and the check would pass vacuously.
- Wrap OS.remove_logger so it runs even if the test aborts.
- It does not cover the sprite-less path.
- It has been watched failing only on the replica, not on the real enemy_base.gd, so run it against the unfixed code first.

The static grep guard is a cheap complement. tests/integration/meta/test_layout_test.gd exists and could host it.

Making the runners fail on native ERROR lines is the systemic fix for why this kept being waved through. As the finding says, it needs an allowlist decision first.

Player impact: as claimed, none visible. The null that comes back after the error takes the same branch the guarded read would take, and the old flash tween is still killed at :903-906. The real costs are log noise that hides real errors, and two tech-debt entries that misdiagnose the problem.
- **Open questions:** Which fight caused each burst is inferred, not verified. The console log has no timestamps, and I did not match it against video frames. The '15 in a row, Oakhaven Village' burst fits the boar fight with 7 telegraphs before its first dizzy hit (2T+1=15). The guardian's 3 fits 1 telegraph plus the first hit. The slime's 1 fits a hit before any telegraph. The open-world counts (3, 3, 1) depend on how many enemies, and which types, each encounter had. / Does the user approve a one-line, behaviour-neutral change to protected combat code (scripts/combat/enemy_base.gd:923)? AGENTS.md requires explicit permission. / Should the runners start failing on native `ERROR:` lines (with an allowlist), so this class of bug cannot be waved through again? Today that would also flag other known lines, such as 'Lambda capture ... freed'. / The proposed regression test has not yet been run against the real, unfixed enemy_base.gd. Only the replica was watched failing, because the repo was read-only for this task. / The 'ObjectDB instances leaked at exit' warning (console.log:103) does not appear to be caused by this. The meta holds one Tween per sprite and it is released with the sprite. I did not verify this with --verbose.

### export_art_fallback (second check: **holds**, high confidence)

- **Summary:** This is not an export bug. None of the 14 warned art paths exist in the repo working tree, either as source PNGs or as .import files. The art, with its .import files, was deliberately removed in commit abcf40c (2026-10-04, "Remove temporary art and Mysprites from the repo") and moved to Desktop/Aethelgard sprite archive/. The exe therefore packed only what was there. Its embedded PCK (Godot 4.6.3, pack format 3) holds 461 files and only 2 textures: icon.svg and a stray exports/windows/smoke_boot.png. It has no production_art, generated_v2 or generated_v3 PNGs, only their manifest JSONs. The AssetManager existence and load logic is already export-safe: it checks FileAccess OR ResourceLoader and loads with ResourceLoader first. A headless run of the pinned Godot 4.6.3 against the project folder returned ResourceLoader.exists=false, FileAccess.file_exists=false and .import=false for all 11 probed art paths; the 2 control paths returned true. The editor and project runs therefore fall back to the same ColorRect placeholders. That matches CHANGELOG.md:755-760 ("runs entirely on placeholder shapes until the Pixel Art Engine sprites are imported"). The accepted production baseline art does not show in the exe, or in the editor. Oakhaven's afternoon tileset is the one this session actually hit. The Ironhold and Fractured Wastes production tilesets are also absent from the repo, but the session never reached those regions.
- **Root cause:** The cause is a deliberate content state, not a code or export defect. Commit abcf40c (2026-10-04) deleted 3,869 files. They included every warned V2 sprite sheet, the V2 Oakhaven prototype tileset, both V3 environment atlases and the Oakhaven/Ironhold/Fractured Wastes/Mirror City production tilesets, each with its .import file. They were moved out of the repo to Desktop/Aethelgard sprite archive/. The production character sheets (kaelen_topdown_alpha_sheet.png, kaelen_combat_alpha_sheet.png, fracture_slime_alpha_sheet.png, elara_alpha_sheet.png) and the production prop and decal atlases never existed in git history; they are empty slots documented by READMEs. The last-resort legacy sheets assets/sprites/player/player_topdown_sheet.png and player_combat_sheet.png also never existed. With no .import remap files, ResourceLoader.exists() returns false both in the project and in the export. Every resolver then falls through to the ColorRect fallback. The export filter (all_resources, excluding only docs/art_sources/tests/tools/*.md/scripts/debug) did not drop anything: there was nothing to pack. Minor misleading wording: try_build_v2_enemy and try_build_v2_npc print "failed to load" when the texture is null for any reason, including a missing file. This is why the Slime and Elara warnings say "failed to load" when the files are in fact missing.
- **Player impact:** Every character, NPC and enemy, plus Oakhaven's ground tiles, props and decals, draws as flat ColorRects (verified for one frame, f0150.jpg). Dialogue portraits are grey letter boxes. It does not crash, and the fallback works as designed. Inferred, not verified: with no readable landmarks, characters or region identity, it is harder to spot NPCs, exits and objectives. That plausibly contributes to the tester's "didn't know what to do" report, which should be read with this in mind. The playtest cannot judge Act 1's look or readability as intended. The accepted Oakhaven production baseline is not visible, and Ironhold and Fractured Wastes would not show theirs either.
- **Editor vs export:** both
- **Recommended fix:** Treat this as a known content state, not an export bug: no code or export change will make art appear, because the art is not in the repo. Two decisions belong to the user. First: should the next playtest build run with archived art restored through a controlled import phase (option B, guarded by AGENTS.md:16-20, 49, 61, 63 and the LFS decision at repo-hygiene.md:27), or stay on placeholders until the Pixel Art Engine sprites arrive (option A)? Second: the T15 findings should note that the grey box is intended, so navigation and readability complaints are judged with that in mind. The hygiene items in option D are optional, low-risk, and separate from this decision.
- **Regression check:** If art is restored (B/C): (1) rerun the scratch probe (day1-frames/review/probe_exists.gd) with the pinned Godot 4.6.3 and expect rl=true and import=true for every restored path. (2) Re-export the Windows Desktop preset and run day1-frames/review/pck_list.py on the new exe; expect a .godot/imported/<name>.png-*.ctex and an assets/.../<name>.png.import entry for each restored path. (3) Boot the exe and confirm the console no longer prints the missing or failed-to-load warnings for those slots; the production character-slot warnings remain expected, since those files never existed. (4) Per AGENTS.md, run the fallback checks with set_oakhaven/ironhold/fractured_wastes_force_generated_fallback(true), plus a live-viewport screenshot of Oakhaven saved to production/qa/evidence/. (5) Run git diff --check. If nothing changes (A): a project run from the editor should print the same AssetManager warnings as console.log lines 8-86, which confirms the editor and the export behave the same.
- **Second check, corrections:** I could not refute the core claim. The grey-box world is a deliberate content state, not an export defect. Every cited file, line, commit and number I checked matches. Four corrections or additions:

(1) The finding understates how much art is missing. The 7 console warnings come only from the warn-once V2/V3/production slot resolvers. The legacy ASSET_PATHS table is scanned silently: asset_manager.gd:455-459 runs _scan_availability, which calls ResourceLoader.exists and prints nothing. All 306 res:// entries in that table have no .import file in the working tree. That includes the 22 assets/sprites/portraits files deleted in abcf40c (constants at asset_manager.gd:29-38). This silent path is why the dialogue portrait is a grey 'K' box (f0050, f0150), with no warning in console.log. Option B's suggested subset (V2 sprites, V3 atlases and three region tilesets) would still leave portraits, the Tutorial Knight V2 sheet, other enemies and NPCs, UI and VFX as placeholders. A restore that aims at a readable playtest needs to cover more of the archive, or say plainly what will stay grey.

(2) AGENTS.md's art 'truth state' is stale. Its lines 49 and 62-63 call the Oakhaven, Ironhold and Fractured Wastes baselines accepted and the V3 props/decals the locked 'active baseline'. The art content of AGENTS.md last changed on 2026-10-02 (6468280); 490368b on 2026-10-18 only changed the project path. That is two days before abcf40c archived those files. The finding treats these as protected areas, which is right, but it should also flag the drift. Until AGENTS.md is updated (with the user's approval), agents will keep treating archived art as a protected baseline that is in the repo.

(3) Option D's '.gdignore' alternative is weak. .gitignore:18 ignores AethelgardPrototype/exports/* (the only exception, line 19, is web/offline.html), so an exports/.gdignore would not be tracked unless a '!' exception is added. The exclude_filter route is the robust one. The stray file also comes back on every build: tools/export_windows.ps1:201 writes smoke_boot.png into the output folder on each build, the editor imports it, and the next export packs it.

(4) The editor_vs_export='both' conclusion is stronger than the finding says. The second checkout at C:\dev\Aethelgard, the project path in AGENTS.md (HEAD 490368b), also lacks the art files and their .import files. So there is no other working copy where the editor would show the art. No .tscn or .tres under scenes/ references the removed art, so nothing outside AssetManager is affected either.
- **Second check, on the fix:** The recommendation is correct and aims at the root cause. No code or export-filter change can make art appear, because the art is not in the tree. The real decision is about content: restore the art through a controlled import (B) or keep placeholders and note them in the T15 record (A). Both belong to the user under AGENTS.md:16-20 and the LFS deferral in repo-hygiene.md:27.

What the fix assessment missed:
(a) Option B's scope is too narrow if the goal is a readable playtest. It would not restore the silent ASSET_PATHS slots (portraits, other NPCs and enemies, UI, VFX). The restore list should be stated explicitly, and the playtest notes should still say what stays grey.
(b) Any restore, or a decision to stay on placeholders, should come with an AGENTS.md truth-state update (user approval). Otherwise the 'accepted baseline' and 'locked V3 active baseline' rules keep pointing at files that are not there.
(c) Archived .import files carry uids and .godot/imported dest hashes. Stale orphan .ctex files with matching names are still in the import cache, for example elara_v2_alpha_sheet.png-715014d4....ctex. A restore should run --headless --import and confirm a clean re-import rather than trust the cache.
(d) Option D: use exclude_filter 'exports/*' in all three presets, not a .gdignore, which .gitignore:18 would keep untracked. The hygiene fix is low-risk and independent of the art decision.

For option C, the finding rightly flags that the build cannot be reproduced from git and that the art is easy to commit by accident. Option A has no code risk. The playtest-confound caveat about 'didn't know what to do' is a fair inference, not a proven one.
- **Open questions:** Did the tester know that, since 2026-10-04, the build deliberately runs on placeholder shapes (CHANGELOG.md:755-760)? Should T15's navigation findings be weighted for that? / Should the next playtest build restore the archived temporary art, which needs a controlled import phase and an LFS decision, or wait for the Pixel Art Engine sprites? When is that import planned? / Not verified: I took no editor GUI screenshot. The claim that the editor also shows placeholders rests on the missing files, the headless probe (project runtime resolution, not the editor viewport) and the abcf40c commit note. / Out of scope and not investigated: assets/audio and assets/fonts contain no files, and the PCK has no audio streams. Is all audio procedural by design? / The archived .import files were not inspected. If restored, do their uid and dest paths still match the current project, or will a fresh import be needed?

### encounter_stuck (second check: **holds**, high confidence)

- **Summary:** The three warnings come from two ways an encounter ends without anyone clearing RandomEncounterSystem._in_encounter. Two of them are the two deaths: dying in an encounter fight never clears the flag, and the revival region then sets the state to EXPLORATION. The third is a TREASURE encounter, which raises the flag but never leaves EXPLORATION, so the safety reset fires on the very next frame.

How the warnings map to the video (from code reading plus the order of lines in the log):
- Warning 1 (console.log:90): ambush death at 11:31-11:33.
- Warning 2 (:94): farming-fight death at 12:12.
- Warning 3 (:99): 'TREASURE FOUND!' at 13:16.5.

The safety reset (scripts/combat/random_encounter_system.gd:418-428) clears the flag and the pending farming zone, then returns before any step is counted. It worked as a backstop here. The player saw nothing caused by the flag: no encounter re-triggered at once, no input was lost, no enemies lingered, no fight failed to start. The deaths themselves were combat outcomes: 3 level-boosted rats against a player at 50/100 HP. The flag did not cause them.

The real defects:
1. The defeat path and the load path have no teardown, so the code depends on a per-frame backstop.
2. TREASURE and NPC_EVENT reuse _in_encounter, so the warning fires on 23% of random rolls and is useless as a bug signal.
3. (Inferred, not observed.) The treasure/NPC coroutine clears _in_encounter after a delay without checking which encounter it belongs to. If a farming fight starts inside that window, the new fight's flag is wiped, and the player is soft-locked in the arena: kills are ignored and fleeing fails.
- **Root cause:** Verified by reading the code:

(A) Defeat path. In a random or farming encounter, the arena does not watch for the player's death. Only boss mode connects player.died (scripts/combat/combat_arena.gd:606-609). Arena _victory() returns early in encounter mode (combat_arena.gd:1439-1442).

player_combat.die() goes to _on_death_complete (scripts/combat/player_combat.gd:2042-2068, 2071-2112). That function shows the death message and changes scene to GameManager.get_revival_scene() (scripts/game_manager.gd:1348-1357, which returns oakhaven_region.tscn because ch1_oakhaven_entered is true). Nothing on this path calls RandomEncounterSystem.end_encounter(), _return_to_exploration() or reset(). The only places that clear the flag are random_encounter_system.gd:729, 790, 962, 972 and 1048.

The region's _ready then calls change_state(EXPLORATION) (scripts/regions/oakhaven_region.gd:73) while _in_encounter is still true. The autoload runs with PROCESS_MODE_ALWAYS (:414), so the safety reset at :422-427 fires on its next frame.

The game-over branch of the defeat path leaves the flag set the same way (player_combat.gd:2075-2082). Its 'Load Last Save' button calls load_game (scripts/game_over.gd:112-122), and load_game never resets the encounter system: it only reapplies the rate at game_manager.gd:1662-1663. Only reset_game() calls RandomEncounterSystem.reset() (game_manager.gd:1884-1885).

(B) Non-combat encounter types. _trigger_encounter sets _in_encounter = true (random_encounter_system.gd:511) before it rolls the type (:528-539).

- TREASURE (:688-729) never changes GameManager state. It clears the flag only after 0.3 s per item plus 1.5 s (:720, :726-729).
- NPC_EVENT (:774-790) waits for a dialogue and then 1.0 s. DialogueManager never changes GameManager state: the only writer of current_state is game_manager.gd:665, and dialogue_manager.gd has no change_state call.

So state is EXPLORATION with the flag true, and the reset fires on the next frame every time. ENCOUNTER_TYPE_WEIGHTS (:335-340) gives TREASURE 15 and NPC_EVENT 8 out of 100.

Paths ruled out (verified):
- Victory: _return_to_exploration clears the flag before setting EXPLORATION (:971-974).
- Flee: end_encounter clears it first (:959-967; player_combat.gd:1665-1675).
- Entering a fight: COMBAT is set before the scene change (:638-644), and the arena's _ready sets COMBAT again (combat_arena.gd:283-285).
- Cutscenes: they restore the state they saved (scripts/cutscene/cutscene_manager.gd:136-138, 164-172), and no [CUTSCENE] line appears after the region entry (console.log:75-102).
- **Player impact:** Observed in this session: no player-visible symptom came from the stuck flag itself. Code reading shows why:
- The reset runs on the first EXPLORATION frame and returns before step counting (random_encounter_system.gd:419-428).
- Steps were already zeroed when the encounter started (:512), and the revival spawn lands in the safe village zone.
- The arena scene and its enemies are freed by the scene change.

The video agrees. After each warning, the next fight was an opt-in farming run 20 s, 10 s and 46 s later (11:54, 12:24, 14:02). There was no immediate re-trigger, no fight that failed to start, no lingering enemies and no lost input.

What the player did experience on the defeat path, which is designed behaviour and not caused by the flag:
- The death message.
- Revival at the village entrance, losing their spot by the herb patch.
- HP reset to 50%.
- Losing XP and gold from rats already killed in that fight (paid only on victory, :905-913).

Both deaths were lethal ambush/rat fights: entered at 50/100 HP, 29 damage per hit. That is a balance question for the combat reviewer.

Latent risks (inferred, not observed):
1. Treasure/NPC clobber race. If a farming fight starts within about 1.8-2.1 s of a treasure, or 1 s after an NPC event's dialogue, the old coroutine sets _in_encounter=false inside the arena. Kills then stop counting (:857), victory never fires and flee always fails (:937). The player is stuck until they load or quit. The treasure in this session fired right beside the farming marker, so the window was within reach.
2. Loading mid-encounter, or 'Load Last Save' after a corruption game over, carries the flag into the loaded scene. In a scene that never enters EXPLORATION, kills give no XP or gold (enemy_base.gd:1702-1705) and farming is refused (:551).
3. The warning fires on every TREASURE and NPC_EVENT roll, so it is noise that would hide a real stuck state.
- **Editor vs export:** both
- **Recommended fix:** Option A. Ask for explicit permission first, because it touches protected combat code and the load path.

Minimum changeset:
1. Add RandomEncounterSystem.abort_encounter().
2. Call it in player_combat._on_death_complete before each scene change, and in GameManager.load_game beside clear_transient_metas().
3. Move TREASURE and NPC_EVENT off _in_encounter onto a generation-guarded _event_in_progress, so the coroutines at random_encounter_system.gd:729 and :790 cannot clear a newer encounter.
4. Keep the safety reset as a backstop.

After the fix, a replay of this session's sequence (ambush death, farming death, treasure) should log zero 'Safety reset' lines. Rewards, revival scene, HP-on-revive and death_count must not change.

Design decisions for the owner (unchanged by this fix): whether dying in an encounter should forfeit the XP already earned, and ambush lethality at half HP.
- **Regression check:** Add AethelgardPrototype/tests/integration/combat/encounter_lifecycle_test.gd, using the same pattern as combat_fixes_test.gd: extends SceneTree, _check() helper, a 'RESULT: N passed, M failed' line, and the isolated-user-dir guard. Add an entry for it in tests/suite_limits.txt, because tests/run_tests.sh refuses a *_test.gd with no entry. Run it via tests/run_phase0_tests.ps1 -Script <path>.

Shared probe: connect GameManager.state_changed and, every time new_state == EXPLORATION, record RandomEncounterSystem.is_in_encounter(). The signal is emitted synchronously inside change_state (game_manager.gd:664-667), before the autoload's next _process, so it catches the stuck state that the safety reset would otherwise hide.

(1) Defeat. Call RandomEncounterSystem.start_farming_encounter('oakhaven_outskirts', Vector2(1050,1250), 'res://scenes/regions/oakhaven_region.tscn'), with ch1_oakhaven_entered set so the revival scene is the region. Wait for combat_arena.tscn, then call the arena Player's die(); the death message auto-advances (player_combat.gd:2094). Wait until the current scene is oakhaven_region.tscn plus 2 frames.
- Assert: every probe sample is false.
- Sanity: stats.death_count increased by 1, and the current scene is the revival scene.
- Before the fix this fails, because oakhaven_region.gd:73 enters EXPLORATION while the flag is true.

(2) Load. In the isolated user dir, save in the region, start a farming encounter, then await GameManager.load_game(slot).
- Assert: the probe never sees true.
- Fails before the fix: load_game never clears the flag.

(3) Event clobber. Use a test subclass of random_encounter_system.gd that overrides _roll_encounter_type to return a set type, and overrides _trigger_combat_encounter to only call change_state(COMBAT), with no scene change. On a fresh instance in a non-safe zone:
- Trigger TREASURE, wait 1 frame, trigger COMBAT, then wait 2.5 s.
- Assert: is_in_encounter() is still true.
- Fails before the fix: line 729 clears it.
- This test calls private methods. That is acceptable for a regression check but must be updated if they are renamed.

Manual check on the release export: replay an ambush death, a farming death and a treasure in the Oakhaven fields, then grep the console for 'Safety reset'. Expect 0 lines now; this session had 3.
- **Second check, corrections:** The main claims hold. Code, log order and video agree on them: the two encounter deaths and one TREASURE roll leave _in_encounter true while the state is EXPLORATION, and the backstop at random_encounter_system.gd:418-428 clears it. The player saw no effect from the flag. The corrections below are to secondary claims and to the fix and test design.

1. "Loading mid-encounter from the pause menu" cannot happen in this build. load_game has only two callers: main_menu.gd:362 and game_over.gd:115/121. The pause screen has no Load option. It quits through GameManager.reset_game() (pause_screen.gd:1423), which calls RandomEncounterSystem.reset() (game_manager.gd:1884-1885), so a load from the main menu starts with a clean flag. The only load that carries the stale flag is the corruption-100 game over followed by "Load Last Save". Below 100% corruption, game_over.gd:26-28 auto-revives to the revival scene, and that region's EXPLORATION trips the backstop. Latent risk 2 is therefore much narrower than stated, and fix step (3), the load_game call, is defence in depth rather than root cause. Regression test (2) checks a path no player can reach except through that game over.

2. "No exit except the pause menu" holds only after every enemy is dead. While an enemy is alive, dying is also an exit, because the death path revives the player in the region.

3. Open question answered: full_playthrough_test.gd (tests/integration/playthrough/) never mentions RandomEncounterSystem or is_in_encounter. A search of the whole repo finds only tests/integration/combat/story_fight_table_test.gd:206/226, and it only pokes _enemies_alive. Nothing in tests depends on the timing of the TREASURE/NPC flag.

4. Test (3) is fragile, because whether it passes after the fix depends on design details. It calls _trigger_encounter for COMBAT one frame after a TREASURE. If the fix makes _trigger_encounter (or start_farming_encounter) refuse while _event_in_progress is set, which is a natural choice, the COMBAT start is refused and is_in_encounter() reads false. The test then fails for the wrong reason. Drive the race through start_farming_encounter instead, since that is the only way in: random steps are zeroed and need at least 50 steps x 32 px, so a random trigger cannot happen inside the 2 s window. Decide explicitly whether farming is refused during an event, and assert that outcome.

5. Where to put the abort. Calling abort_encounter in _on_death_complete before each scene change still leaves a reward leak. The scene change is call_deferred, and SceneTransitions.change_scene fades out over half its duration before it swaps scenes (scene_transition_manager.gd:91-111). If a kill lands in that window, the flag is already false, so enemy_base.gd:1702-1705 pays base XP and gold. combat_arena.gd already has an _exit_tree (:340). Aborting there in encounter mode, only when is_in_encounter() is still true, would be one choke point: it covers both death branches, the game over and any future exit. Victory and flee already clear the flag first (:962, :972), so for them it does nothing. This alternative still needs checking: it assumes Godot 4.6 removes the outgoing scene before the new scene's _ready runs (as documented for 4.3+), and that SceneTransitions ends in change_scene_to_packed. I have not verified either.

6. Severity framing. The defeat-path reliance on the backstop is deliberate: see the comment at random_encounter_system.gd:425-426 ("e.g. the player died mid-run") and production/qa/evidence/2026-11-findings/recheck_3.md:26. The real fault is a warning-level log on an expected path plus the TREASURE/NPC coroutine race. With zero observed player impact, Option B plus a quieter death-path message is a proportionate alternative to Option A, which touches more protected combat code.

7. Small line-number drift: die() is at player_combat.gd:2041, and the arena's _ready at combat_arena.gd:283 with change_state at :285. The claims themselves are correct.
- **Second check, on the fix:** Option A goes after the real causes. Its most valuable part is step (4): moving TREASURE and NPC_EVENT off _in_encounter, with a generation guard. That removes 23% of random rolls from the warning and closes the coroutine race at random_encounter_system.gd:729/790, which could clear a newer fight's flag and leave the player stuck in an empty arena.

For the death path, prefer one choke point in combat_arena._exit_tree (:340) over separate call sites in player_combat._on_death_complete. It covers both death branches, the game over and future exits. It also avoids the base-reward leak during the SceneTransitions fade-out, which the before-scene-change placement still has. First verify that Godot 4.6 removes the outgoing scene before the new scene's _ready.

Step (3), clearing the encounter in load_game, is harmless defence only. The only reachable stale-flag load is the corruption-100 game over followed by "Load Last Save"; no pause-menu load exists.

Rewrite regression test (3) so it starts the race through start_farming_encounter, with an explicit assertion about whether farming is allowed during an event. Otherwise it can fail after a correct fix. Tests (1) and (2) would fail before the fix as described. (2) covers a contract that players can barely reach.

Protected areas: random_encounter_system.gd and combat_arena.gd or player_combat.gd are combat code, which AGENTS.md protects, so explicit permission is needed. The load_game edit touches save/load code but not the save schema. Story progression, NG+ and world-map/free-travel are not touched.

With zero observed player impact, Option B (only the event-flag split, plus a quieter death-path message) is a proportionate lower-risk alternative.
- **Open questions:** Mapping the three warnings to two deaths plus one treasure is inferred from the log order plus code that guarantees exactly one warning per encounter death and per treasure. It also requires the ambush fight to log zero flash_tween errors; the rat code and the absence of hit numbers support that, but it is not directly proven. An NPC_EVENT or a second treasure is ruled out only because the count is exactly 3. / The treasure/NPC clobber soft-lock is inferred from code and was not reproduced. Test (3) would confirm it. / Should dying in an encounter forfeit the XP and gold already earned in that fight (random_encounter_system.gd:905-913 pays only on victory)? This is a design decision for the owner. / The tester entered the 11:26 ambush at 50/100 HP and was killed by 29-damage rat hits in about 5 s (zA sheet). That balance question belongs to the combat/balance reviewer. / Whether Godot 4.6's OS.add_logger/Logger API can assert 'no Safety reset warning' directly in a test was not verified; the state_changed probe avoids depending on it. / Not checked: whether full_playthrough_test.gd or the playthrough bot depends on is_in_encounter() staying true across a TREASURE/NPC event. Read it before changing that flag.

### cutscene_repeat (second check: **holds**, high confidence)

- **Summary:** None of the repeats is a replay. All six log entries are different staging segments. They share a title only because each scene's `_beats()` helper gives every cutscene it plays one fixed name ("Chapter 1 - The Wrong Weapon" at scripts/chapter1/ch1_elara_meeting.gd:254 and "Chapter 1 - The Broken Mile" at scripts/chapter1/ch1_path_to_oakhaven.gd:314). That name is only printed to the console (scripts/cutscene/cutscene_manager.gd:146) and never appears on screen.

Wrong Weapon #1 is Kaelen's walk-in (ch1_elara_meeting.gd:199-203). Wrong Weapon #2 is Elara entering from the right during the post-fight `after_slime` dialogue (`do elara_enters`, dialogue/ch1/elara_meeting.dlg:19, handled at ch1_elara_meeting.gd:269-270).

Broken Mile #1 is the walk-in (ch1_path_to_oakhaven.gd:234-240). #2 and #3 are two separate `_walk()` calls with different targets: `_walk(520, 600)` at :245 after `tree_flicker`, and `_walk(600, 680)` at :253 after `data_vision`. They are not one definition fired twice. #4 is `_walk(760, 840)` at :274 in the shared walk to Oakhaven, reached after the post-fight resume.

The video confirms the order and that no content repeats:
- Elara meeting: walk-in f0023-f0024 (0:46-0:48), slime fight f0031-f0034, back at f0035, `after_slime` line "That wasn't…" at f0036 (1:12), Elara sliding in from the right at f0038 (1:16).
- Broken Mile: walk-in f0070 (2:20); walk 1 between f0074 and f0075 (2:28-2:30), with `walk_manifest`, `cart` and `data_vision` dialogue in f0076-f0085; walk 2 between f0085 and f0086 (2:50-2:52); Root Access panel f0090-f0091; guardian fight f0092-f0094; `root_refused` line 117 at f0096 (3:12); no dialogue box at f0097 (walk 3); `rest_stop` at f0098; Oakhaven at f0109 (3:38).

No fix touching story progression is needed. At most, a log-only rename would make QA logs readable.
- **Root cause:** This is not a defect. Both Chapter 1 sequence scripts stage their scenes as several short CutsceneManager runs, each started through a local `_beats()` helper that hard-codes a single scene-wide name. CutsceneManager prints that name on every start and prints only the beat type, never the target (cutscene_manager.gd:146, 193). Separate segments with different targets therefore look identical in the log: "Broken Mile" #2, #3 and #4 all print parallel, character_move x2, camera_move.

The double "[CH1-SEQx] Initializing" lines are intended re-entries. Each story fight changes scene to the combat arena and back (ch1_elara_meeting.gd:247-251, ch1_path_to_oakhaven.gd:304-308, combat_arena.gd:1107-1116), so the scene's `_ready()` runs again. The condition that picks what plays on re-entry is a story flag that the arena's win handler sets (combat_arena.gd:1076-1078 from the STORY_FIGHTS rows at :123 and :155):
- `GameManager.has_flag("ch1_slime_fought")` at ch1_elara_meeting.gd:196 goes to `_resume_after_slime_fight` (:217-225). It has no walk-in and plays `after_slime`.
- `GameManager.has_flag("ch1_guardian_fought")` at ch1_path_to_oakhaven.gd:231 goes to `_resume_after_guardian_fight` (:284-294). It has no walk-in, no panel and no fight, and plays `root_refused` and then `_walk_on_to_oakhaven`.

Nothing is triggered twice:
- Neither scene has trigger areas. The .tscn files contain only the scene script, CinematicCamera, CutsceneManager and ScreenTransition (scenes/chapter1/elara_meeting.tscn:3-6, path_to_oakhaven.tscn:3-6), and `create_trigger` is not used.
- `play_cutscene` refuses to start while another cutscene is playing (cutscene_manager.gd:125-127), and the log has no "Cutscene already playing!" warning. Every Start has its own Finished.
- The signal connections at ch1_path_to_oakhaven.gd:40 and :58 run once per freshly loaded scene instance.
- **Player impact:** None from the repeats themselves. The player never sees the same cutscene twice: each repeated title is a different camera or character segment with different dialogue around it, and the title text is never shown on screen.

What the player does see on returning from each fight is the scene's intro running again: a 1.5 s fade-in from black and the letterbox bars sliding back in over the same forest backdrop (ch1_elara_meeting.gd:50-59, ch1_path_to_oakhaven.gd:60-67). After that, the dialogue resumes at the post-fight node. This can briefly feel like the scene is restarting, but the content does not repeat (f0035-f0036, f0095-f0096).

The real cost is to QA readability. The T15 context lists "The Broken Mile starting 4 times" as a key suspicious line, and the identical beat lists for #2, #3 and #4 make the log look like a loop.
- **Editor vs export:** both
- **Recommended fix:** No gameplay fix. Close the repeated-cutscene item as intended behaviour: post-fight re-entry chosen by the `ch1_slime_fought` / `ch1_guardian_fought` flags, plus separate walk segments that share a title. If the team wants clearer QA logs, the lowest-risk follow-up is the log-only segment rename in `_beats` / `_walk` (option 2). It should be a separate, explicitly approved change because the files are story-progression scripts, even though no story logic changes.
- **Regression check:** If option 2 or 3 is applied:
1. Run tests/integration/story/chapter1_route_test.gd. Its T13a checks cover the resumed meeting: `start` once, `after_slime` once, and no loop with both flags set (around lines 263-271 and 1765-1851).
2. Run tests/integration/combat/guardian_fight_test.gd (C3 and C5: hand-off without root_refused; resume at root_refused with no panel and no arena, also after save and load).
3. Run tests/integration/playthrough/full_playthrough_test.gd (rows 192-197) and tests/integration/project/load_all_test.gd.
4. Run git diff --check.
5. Replay the Ch1 opening in a release export through Oakhaven and confirm two things: the console shows a distinct name for each segment, and the dialogue order is unchanged (start -> slime fight -> after_slime with Elara entering; tree_flicker -> walk -> walk_manifest/cart/data_vision -> walk -> guardian -> fight -> root_refused -> walk -> rest_stop/ridge -> Oakhaven).

Optionally, add a test asserting that each Broken Mile segment name is printed exactly once per run.
- **Second check, corrections:** No material errors. Every cited file and line matches the source, and the release build's game code is unchanged since 797e479: `git log 797e479..HEAD -- scripts scenes dialogue` is empty.

One gap in player_impact. The finding describes the re-entry intro as a fade-in plus the letterbox returning over the same backdrop. It leaves out that the stage is empty during that fade. f0035 and f0095 show the forest fading in with no Kaelen or Elara and no letterbox. In f0036 and f0096 both characters are suddenly in place with the post-fight line up.

The cause is ordering. `_resume_after_slime_fight` (ch1_elara_meeting.gd:217-222) and `_resume_after_guardian_fight` (ch1_path_to_oakhaven.gd:284-291) place the characters only after `_ready` has awaited the 0.3 s timer, the 1.5 s transition_in and enable_letterbox (elara :50-61, path :60-69). On first entry they walk in with character_enter, so this pop-in shows only on re-entry. It is not a replay and does not change the verdict, but together with the repeated fade it is part of why the return can read as a restart.

A small wording note: in f0038 Elara slides in while the '???' line is still on screen. That fits `do elara_enters` coming right after that line (elara_meeting.dlg:18-19).
- **Second check, on the fix:** The recommended no-code close fits the root cause. Nothing replays: the repeated titles come from one hard-coded name per scene's `_beats` helper, and the doubled Initializing lines are flag-gated re-entries after each fight. No fix to story progression is warranted.

Option 2, the log-only rename, is safe. The name is read only by the print at cutscene_manager.gd:146, and no test matches either title. Two cautions:
- Adding a name parameter changes the signatures of `_beats` and `_walk`. That means editing every call site: two `_beats` calls and three `_walk` calls, at :245, :253 and :274. Those files are protected story-progression scripts under AGENTS.md, so the change needs explicit approval.
- Keep the edit away from the resume branches at :196 and :231.

Option 3, logging targets in CutsceneManager, touches a shared system used by every chapter. Gameplay risk is low, but it adds log noise everywhere for a diagnostics gain.

Neither option addresses the one real player-facing re-entry roughness: the full `_ready` intro re-runs (the 1.5 s fade plus the letterbox), and Kaelen and Elara pop in only after it. Making the return read as a continuation would mean placing the characters before the transition_in, or skipping the intro when a resume flag is set. That is a staging change inside story-progression scripts and needs explicit approval. It should still pass the T13a and C5 staging checks, which inspect positions when the first line shows, but that is untested.

The leftover combo HUD (game_juice.gd) is a separate issue and correctly kept out of scope.
- **Open questions:** Outside this topic, seen while checking frames, for another reviewer: the arena's combo counter is still on screen over the story scene after each story fight ('2 HIT' at f0035-f0036 over the Elara meeting, '3 HIT' at f0095 over the Broken Mile). The label is drawn by the GameJuice autoload (AethelgardPrototype/scripts/effects/game_juice.gd:657). I did not check whether it should be reset on scene change. / Outside this topic: in the Broken Mile, the Kaelen and Elara placeholder rectangles overlap almost completely in f0070-f0091 and f0096-f0107. They are staged 80 px apart (ch1_path_to_oakhaven.gd:237-238, 286, 319-320) but the fallback rectangles look wider than that. This may be a placeholder-size or staging issue, not broken art. Not verified. / Does the team want post-fight re-entry to skip the full `_ready` intro (1.5 s fade-in plus letterbox re-enable) so that the return reads as a continuation? That would be a staging change in story-sequence scripts and needs explicit approval. It is not needed to fix anything reported here. / The 2 s frame sampling cannot show which way the walk segments move, and I did not extract denser frames. That f0097 is the 4th 'Broken Mile' walk is inferred from the code order and the missing dialogue box.

### wayfinding_aldric (second check: **holds**, high confidence)

- **Summary:** This is an unclear goal, not a softlock. The Aldric fight is still reachable with the saved flags. It starts at the "Knight's Arena" gate (node TutorialKnightGate). The gate sits at world position (2800, 500) in the far north-east of the Dark Forest in oakhaven_region.tscn, and the player enters it by standing on it and pressing F. No story flag gates it.

The game never says where it is:
- The step-9 objective "Stop Aldric." deliberately has no arrow and no hint.
- The [M] world map and the pause Ticket Backlog call the boss "Tutorial Knight", never "Aldric", and give no position.
- The only region NPC who mentions a knight says "the knight at the bridge", which points the wrong way.
- This player never heard the name "Aldric" except in one line of inner monologue, because the child's sword sub-quest was not finished.

The tester walked through the Dark Forest about 400 px south of the gate, which was off-camera. They read the Glitched Signpost (15:04), then left through the east "To Overworld" exit (15:09-15:12). After that they wandered the overworld: Roadside Camp rest/save at 15:21, a locked Ironhold gate at 15:32, Wasteland Outpost rest/save at about 15:44-15:49. They ended next to the OAKHAVEN gate without going back in.

The objective line sits partly under the ACTIVE QUESTS panel for two reasons. The breadcrumb (CanvasLayer 85, rect y 10-60) and the quest tracker (CanvasLayer 90, rect y 46-214) are both anchored top-right. Their y ranges overlap by 14 px, and the higher layer draws over the breadcrumb. The quest tracker also kept saying "Speak with Apothecary Iris" after the tester had already spoken to Iris (10:57-10:58), and they went back to Iris at about 13:32-13:44.

The route the tester wants (fight Aldric, then spare him) is still open. The choice comes after the fight: pick "Hold him down. His life isn't mine to decide, not here."
- **Root cause:** Verified:
1. The breadcrumb's Chapter 1 step 9 ("Stop Aldric.", progression_breadcrumb.gd:115-121) has no scene/target_node, so no arrow is ever drawn. Chapter 1 entries never carry a hint (AC-4 of story T05).
2. The encounter is not in the story village where aldric.dlg stages it ("Uncle Aldric! You're back!", aldric.dlg:10-26). It is behind a runtime-created gate in the far north-east forest of the separate open-world region (oakhaven_region.gd:542-592, at (2800, 500) on a 3200x2400 map). The gate's label is visible only when it is on camera (zoom 2.2, about 580x330 world units visible).
3. No other channel points there:
   - The world map shows only region markers; Oakhaven lists "Bosses: Tutorial Knight (Lv 5)" (world_map_ui.gd:9-18, 282-314).
   - The pause Ticket Backlog says "Defeat the Tutorial Knight" with no location (pause_screen.gd:741-742).
   - The pause Map tab is a text list (pause_screen.gd:826-856).
   - The region's _ready plays no entry line or tutorial (oakhaven_region.gd:72-90). transition_to_bridge plays none either (ch1_oakhaven_village.gd:707-723).
   - The one region NPC line about a knight points to "the bridge" (oakhaven_region.gd:46).
4. The name "Aldric" is introduced only by the child after the sword is returned (oakhaven_village.dlg:55-58; ch1_child_sword_found is false in the save). The only other mention is Kaelen's inner line "The bridge, or Aldric's trail?" (north_field.dlg:108). So the objective names someone the player has not met, and the in-world label says "Knight's Arena".
5. HUD overlap: the breadcrumb panel spans offsets -312..-12 x 10..60 on layer 85 (progression_breadcrumb.gd:459-468). The quest tracker spans -402..-18 x 46..214 on layer 90 (side_quest_manager.gd:547-558). The quest panel covers the bottom 14 px of the breadcrumb, which is also where the arrow row would sit. The large, bright quest panel is the dominant instruction on screen.
6. Talking to Iris starts the side quest at step 0 and never advances it (oakhaven_region.gd:943-949), so the tracker keeps asking for something already done and draws the player back to Iris.

Inferred: the comment on step 9 says the arrow was left off because "the boss node moves and is created at runtime". That reason does not hold for the region gate. It is a fixed node named TutorialKnightGate under the scene root, and the playthrough test finds it with get_node_or_null("TutorialKnightGate") (full_playthrough_test.gd:967). _cache_scene_target uses the same lookup (progression_breadcrumb.gd:614-625).
- **Player impact:** A first-time player is told "Stop Aldric." with no arrow, location or hint, and has never met Aldric. The game drops them into a second "Oakhaven Village" with different NPCs, where the only knight hint points to the bridge. The large ACTIVE QUESTS panel sits over the small objective and keeps saying "Speak with Apothecary Iris" after that is done. The real target is a small labelled gate at the far north-east of a dark forest, off-camera unless the player walks right up to it. In this session the tester spent about 4.7 minutes in the region, left through the east exit about 400 px south of the gate, and then wandered the overworld for about 5 minutes (Ironhold locked, the Wastes) before stopping. Progress is not blocked, but the Act 1 story stalls for anyone who does not happen to explore the north-east forest. Severity: blocking for a first-time player; nothing is broken in the progression itself.
- **Editor vs export:** both
- **Recommended fix:** Do A, B and C together as one small guidance fix, then D once narrative approves the wording.
- A makes "Stop Aldric." point at the actual TutorialKnightGate in the region, using the existing scene-bound arrow mechanism.
- B makes that line and its arrow fully visible instead of half-covered by the ACTIVE QUESTS panel.
- C stops the most prominent text on screen from sending the player back to Iris.
All three are UI and guidance only. They change no flags, no combat and no save schema. A touches the T05-approved breadcrumb table, so get sign-off first.

For the tester right now, no code change is needed. From the end position (overworld, about (516, 742)):
1. Walk up and left (W+A), about 170 px left and 260 px up, onto the green OAKHAVEN gate box ("OAKHAVEN [F] Enter", "Rec. Lv 1") and press F. Alternatively press M; Oakhaven is preselected, so press F to travel.
2. You arrive in Oakhaven Region at about (1050, 1250), south of the village. Go east about 1750 px through the Eastern Fields into the forest (zone label "Oakhaven Forest (Lv 3)"), then north to about (2800, 500), the top-right of the forest. That is about 200 px east and 400 px north of the Glitched Signpost the tester read, and about 500 px north of the yellow "To Overworld →" east exit bar. Do not step on that bar: it is walk-in and sends you back to the overworld.
3. Walk into the two brown pillars under "Knight's Arena / [F] Enter / Rec. Lv 5" and press F. At Lv 2 a SYSTEM warning appears, then "Proceed anyway?". "Enter the Arena" is preselected; press Space or Enter.
4. Advance the intro with Space and fight. Tab skips the tutorial prompts. Dying restarts the fight in place with no game over.
5. After the win, at the decision pick "Hold him down. His life isn't mine to decide, not here." This sets ch1_knight_spared. Choosing "Cut the directive out..." also keeps him alive: then "Not like this..." routes to spare, while "Purge it" sets ch1_knight_spared and ch1_root_purge. The game then continues to the shrine.

The fight-then-spare route the tester wants is fully available; ch1_knight_spared, ch1_knight_killed and ch1_tutorial_knight_defeated are all false in the save.
- **Regression check:** 1. Automated, in chapter1_route_test.gd:
   - With the S9 flag set (and the ch1_bridge_evacuated variant) and oakhaven_region.tscn current, ProgressionBreadcrumb.has_arrow_target() is true.
   - get_arrow_target() equals TutorialKnightGate.global_position (2800, 500), and get_arrow_text() contains 'away' when the player is at the spawn (1050, 1250).
   - With overworld.tscn current, the arrow text is ''.
   - Update the 5/6 arrow-count assertions.
2. Automated layout check: at 1280x720 with an active side quest, the ObjectivePanel rect and the TrackerPanel rect do not intersect.
3. Quest check: after talking to Iris without herbs, the tracker reads 'Bring 2 Glitch Herbs'.
4. Re-run tests/integration/level/reachability_test.gd (oakhaven_region and overworld gates) and full_playthrough_test.gd through tests/run_phase0_tests.ps1. I have not run them in this read-only review.
5. Human run-and-observe on the release export:
   - Load save_slot_0 (overworld end position) and, using only on-screen guidance, reach the Knight's Arena, fight, and choose spare.
   - Retain screenshots in production/qa/evidence/ of the unobstructed objective plus arrow in the region, the arena gate, and the decision.
   - Confirm ch1_knight_spared and ch1_tutorial_knight_defeated in the next autosave.
- **Second check, corrections:** I could not refute the core conclusion. This is an unclear goal, not a softlock. Every code claim I opened matches:
- The gate is created in _place_boss_gate on every load with no flag check (oakhaven_region.gd:542-592, called from _ready line 78).
- F (physical_keycode 70) on the nearest overlapped area routes type 'boss' to _enter_boss_arena (lines 886-902).
- _enter_boss_arena checks only ch1_tutorial_knight_defeated and level < 3, then loads tutorial_knight_boss.tscn (lines 1072-1096).
- Step 9 resolves from ch1_bridge_evacuated and has no scene or target_node (progression_breadcrumb.gd:115-121).
- The breadcrumb (layer 85, y 10-60) and the tracker (layer 90, y 46-214) overlap at the top right. The overlap shows in f0490.

Corrections, all minor:
1. aldric.dlg does not 'stage it in the village'. Its own header (line 3) says "Scene: the tutorial knight arena (scripts/chapter1/ch1_tutorial_knight.gd)". The lines with the child, "Inside. Now" and "the gate" only suggest a village-gate setting. So this is a narrative/staging mismatch to raise with narrative, not a wrongly wired scene.
2. "Chapter 1 entries never carry a hint (AC-4 of story T05)" cites the wrong source. AC-4 only governs how an empty hint renders. The no-hint rule is the OBJECTIVES header comment (progression_breadcrumb.gd:33-36), and chapter1_route_test.gd:1104 enforces it by asserting hint == "" for every Chapter 1 step.
3. The lore quote is shortened. The full text is "IF YOU CAN READ THIS, YOU ARE TOO FAR FROM THE INTENDED PLAY AREA. RETURN TO DESIGNATED ZONE. — The Administrator" (oakhaven_region.gd:59).
4. Player step 1 says the [M] map has Oakhaven 'preselected'. That holds only for a fresh process. _selected_index (world_map_ui.gd:114) is never reset in open_map (lines 158-165), so if the selection was moved earlier in the session the player must press A/D to select Oakhaven first.
5. In f0490 the words "Stop Aldric." are fully readable. The tracker covers only the lower 14 px of the breadcrumb panel, which is where the arrow row sits (f0304 shows that row at about viewport y 40-56). The harm is the tracker dominating the screen plus a hidden arrow row, not hidden objective text. The finding says this, but 'drawn under' overstates it.

The video route is consistent with what I checked:
- 15:04 signpost, 15:09-15:11 east exit bar, 15:12 black screen.
- 15:13 the player appears beside the OAKHAVEN gate, because the exit returns to REGION_RETURN_POINTS.oakhaven (400,500) (overworld.gd:18, 55-59).
- 15:21 Roadside Camp rest. The .bak timestamp 07:35:14 equals video 15:21.

The claim that the gate was never on camera is still an inference, as the finding itself says.
- **Second check, on the fix:** A, B and C fix real root causes and change no flags, combat or save schema:
- A gives the objective a direction.
- B makes the objective and its arrow row visible.
- C removes the tracker loop that kept pulling the tester back to Iris. The video confirms that loop.

They are also technically sound. TutorialKnightGate is a fixed-position direct child of the region root. _cache_scene_target finds it within one 2 s refresh. f0304 proves scene-bound arrows work in the release export. A needs B, or the new arrow row lands under the tracker's top edge.

Gaps:
1. The fix does not cover where the tester actually stopped. A arrow appears only in oakhaven_region.tscn. The tester ended in the overworld, next to the OAKHAVEN gate, with "Stop Aldric." and no direction. A+B+C would still leave that player stuck once they have left through the walk-in east exit, which is about 400-500 px south of the arena gate. Add an overworld leg: let step 9 carry a per-scene target list (overworld.tscn to OakhavenGate, oakhaven_region.tscn to TutorialKnightGate), or add a short hint or wording once narrative approves. A hint also needs chapter1_route_test.gd:1104 updated.
2. The names do not match: 'Stop Aldric.' versus 'Knight's Arena' on the gate and 'Tutorial Knight' on the map and backlog. Aligning these labels is a cheap text-only change. It needs narrative sign-off but no logic change, and it attacks the 'who is Aldric?' confusion directly.
3. Lower priority: the Iris NPC and the Apothecary shop trigger compete for the same F press (f0407-f0413). Consider this with C.

Risks:
- A changes the T05-approved table and its 5/6 arrow-count tests.
- B needs retained UI screenshots and a resolution check. The same breadcrumb also overlaps 'Location: Oakhaven Village' in the story village HUD (f0314).
- C needs save-compatibility handling, because existing saves sit at step 0.
- Option E (moving the encounter) is correctly flagged as a protected story-progression change.

The tester's step list is accurate: coordinates, F to enter, a level-2 warning with 'Enter the Arena' focused after a 0.5 s grace, Tab to skip the tutorial, retries in place on death, then the spare or purge-to-spare choices. One caveat: on the [M] map, Oakhaven may not be the selected entry.
- **Open questions:** Design intent: aldric.dlg stages Aldric returning to the village gate, but the game uses a forest arena in the open-world region. Which one is canonical, and who approves aligning them (story progression is protected)? / Is adding an arrow (and possibly a hint line) to step 9 within the T05-approved breadcrumb decisions, or does it need a new decision record? / Where the tester went in the forest is inferred, not tracked: 14:26-14:44 looks like the Southern Woods, and 14:58-15:11 the Dark Forest around the signpost (2600,900) and the east exit. They never got within camera range of (2800,500) in any sampled frame (2 s frames plus 1 fps zooms, and a 4 fps colour scan for the label's colour). A brief pass between samples cannot be fully excluded. / Did the tester ever hear Guard Alaric's second line ('the knight at the bridge')? Only his first line is confirmed, at 10:54. / Not assessed: whether a Lv 2 player can realistically beat the Lv 5 knight (the label recommends Lv 5). Retries are unlimited, but difficulty could be a second blocker after the location is found. / No Godot test or build was run in this review (read-only constraint). The gate's reachability rests on the existing reachability test code, not on a run I observed.

## Disagreements the review could not settle, and how they were handled

- Severity of the Aldric wayfinding problem (I1): the S6, S7 and S8 verifiers rated it major, while the wayfinding code investigation called it 'blocking for a first-time player'. I rated it blocker because the session ended there with no lead. It is not a softlock.
- Placeholder art (I2): the S1-S5, S7 and S8 verifiers rated it minor (the intended state, not a build defect). The S6 verifier kept it major because the featureless fields hurt navigation. I used major for the playtest impact and say clearly that it is a content decision, not a bug.
- Village HUD overlaps (I4): S2-4 and S4-2 were confirmed major, but S3-2 was downgraded to minor because the objective text is legible when zoomed 4x. I kept the higher verified value. Whether it materially caused the lostness is unproven.
- Encounter warnings behind the quest panel (I12): S8-3 was confirmed major; S6-3 and S7-5 rated it minor as an optional cue. I kept major. The 11:25 death is better explained by the input-locked intro (I13) and the 50% revive HP.
- Overhead label stacking (I3): S4-4 was adjusted to major; the other segments rated similar items minor. I kept major.
- Choice double highlight: S1-12 confirmed it and S3-12 refuted it as normal focus-versus-hover styling. I settled it from code: the hover and focus styles share the same bright border (dialogue_manager.gd:722-736), focus stays on option 1 (:700-701), and Space is swallowed on choices (:833-836; ui_accept is Enter only, project.godot:65-70). I kept it as I23.
- The wayfinding finding's step 'Enter the Arena ... confirmed with ui_accept or jump (Space)' contradicts the S5 verifier's missed issue that Space is blocked on choices. The code shows Space is blocked, so the player steps use Enter or click.
- Green crosshair cursor: the S1 verifier added it as a missed issue (drawn over dialogue text during keyboard play), and S2-11 refuted it as the deliberate custom cursor (game_manager.gd:2125-2161), which the tester did use. Not settled; I left it out of the issue list as possible polish.
- Tab bound to both dialogue skip and Data Vision: the S2 verifier raised it as a risk, while S4-15 refuted it (data_vision is limited to explore mode, input_service.gd:51; skip runs only while dialogue is visible and not on choices, dialogue_manager.gd:798-819). No conflict was observed, so it is not listed.
- Enemy HP bar cause (I27): the S2 verifier blames the fixed y -54 offset on a 56-px body; the S5 verifier says the backing sits about 15 px above the boar and the ProgressBar renders about 28 px tall instead of 5. Not settled; both agree the bar covers the enemy's top.
- Sluice option wording: S4-14 refuted it (grammatical) and S5-16 kept it as a phrasing nit. I listed it as minor in I33.
- Length of the overworld wander: the wayfinding finding says about 5 minutes; the frames show 15:12-16:24, about 72 s, which matches the S8 verifier.
- Where to put the encounter-teardown fix (I37): the investigation says call abort_encounter in player_combat._on_death_complete; the verifier prefers combat_arena._exit_tree to avoid a base-reward leak during the fade. The verifier also notes that Option B (only the event-flag split) is proportionate given zero observed impact. Not settled.
- S1-3 (exit hidden behind an interaction) was refuted by its verifier. I opened f0009 and f0016: the '[F] Go east' prompt is on screen and the player lapped all the way west, so I agree and dropped it.

## What this review could not see

- Audio was not transcribed (no speech-to-text). Music, SFX and any spoken cues are not reviewed.
- About 2 minutes of play before the recording started are not recorded (playtime 1126 s against a 987 s video, with save_slot_0 written 27 s after the recording stopped). The awakening and plane-crash flags were set off-camera. The last 27 s before save_slot_0 are also unrecorded; that it was a manual save from the pause menu is inferred.
- console.log has no timestamps. Mapping log lines to moments (flash_tween bursts, Safety resets, cutscene starts) relies on order plus code reasoning.
- Frames were sampled every 2 s, with zoomed extractions only around specific moments. Short events between samples, such as whether the Knight's Arena label ever came briefly on camera, cannot be fully excluded.
- Key presses are not visible. Whether the 26 s idle on the sluice choice was Space presses being ignored, or simply thinking, is unknown.
- The tester wrote no notes. Exploring versus being lost is inferred from movement.
- No Godot build, scene load or test was run in this review (read-only). Every proposed fix and regression test is unrun. The reachability_test and full_playthrough_test status for the arena gate was not observed.
- Whether a Lv 2 character can beat the Rec. Lv 5 Tutorial Knight was not assessed.
- Not verified: where the player spawns when entering the Oakhaven Region from the overworld gate (default (1050,1250) unless a return point applies, oakhaven_region.gd:85-88), and whether [M] map Oakhaven is preselected (world_map_ui.gd _selected_index is not reset).
- The editor viewport was not screenshotted. That the editor also shows placeholders rests on the missing files and a headless probe.
- Not determined: when the Health Potion x4 seen at 16:26 were acquired, so it is unclear whether healing items were available during the 11:30 and 12:11 deaths. The 200 to 210 gold source in the lost fight was not checked frame by frame.
- Not investigated in code: the cause of the player maroon tint (which tween kills play_hurt), the GameJuice combo carry-over, the crash-site camera limits, the herb-patch z-order, and the hazard-warning timing.
- Chapter 2 content (Seraphina, the medicine convoy) was not reached, so it is not assessed.
- assets/audio and assets/fonts are empty and the PCK has no audio streams. Whether all audio is procedural by design was not investigated.
- No retained screenshot evidence was written to production/qa/evidence for this review (read-only rule).

## Timeline

| video time | scene | what happened |
|---|---|---|
| 00:00–00:43 | Crash site (top-down grey box) | Inspects 'Fused metal' (SYSTEM TRACE lines). The objective becomes 'Find people. A settlement east...'. Walks east, south and all the way west around the crater, then presses F on '[F] Go east' at 0:40 (f0000-f0021). |
| 00:44–01:11 | Forest road cutscene 'The Wrong Weapon' and first slime fight | Sword-on-belt lines. Kills the slime in 2 hits, HP 100 to 92. First flash_tween error in the log (f0022-f0034). |
| 01:11–02:04 | Elara meeting | Re-entry after the fight with an empty stage, then Elara slides in. At 2:02 the player picks the cautious option 3 (elara_bond_wary) with the mouse (f0035-f0062). |
| 02:04–03:04 | Broken Mile cutscene | Walk-in and walks. Arm choice, Data Vision labels, then the ROOT ACCESS panel; the player clicks 'Don't edit it. Fight.' (f0062-f0091). |
| 03:04–03:38 | Guardian fight, then Broken Mile resume | Kills the guardian in 3 strikes, HP 92 to 78. Empty-stage re-entry, then root_refused and rest_stop dialogue (f0092-f0109). |
| 03:40–04:50 | Oakhaven Village (story scene) | Bran conversation. Objective 'Go to Elara's house'. The player walks the wrong way (33 to 73 m), then finds the door at 4:40 and toggles Data Vision (f0110-f0144). |
| 04:50–06:46 | Elara's house | Stew hub: asks four questions, then '(Just eat.)'. Objective becomes 'Spend the afternoon...'. Inspects the cloak, bandages and foci, steps out and back in, and leaves for good at 6:46 (f0145-f0203). |
| 06:46–07:44 | Village square and green | Talks to Child/Mother, Elara and Bran ('North field first'; Data Vision secret +15 XP), Old Fen, then Tull and Wenna (f0204-f0233). |
| 07:44–08:46 | North field alarm and choices | The alarm fires after the third conversation. 'I'm coming with you.' The camera sweeps to the north field. Sluice choice after about 26 s: wall it off (Glitch 5%). Boar choice: 'Fight it.' (f0234-f0263). |
| 08:47–09:59 | Boar fight (side view) | 73 s fight against an armoured boar. Mostly fake damage numbers; three real hits from about 9:40. HP 78 to 50, and the player stays maroon after each hit. Win (f0264-f0299). |
| 10:00–10:29 | North field, then north bridge | Silent +100 G and +50 XP. Bridge choice: 'keep everyone off it' (ch1_bridge_evacuated). 'Stop Aldric.' appears at 10:27, then a fade (f0300-f0314). |
| 10:30–11:25 | Oakhaven Region: village and fields | Village NPC tour. Talking to Iris starts Memory Herb Delivery at step 0 (10:58); no shop opens. Walks into the fields while the warnings are hidden under the quest panel (f0315-f0342). |
| 11:25–11:33 | Random ambush arena | Hit for 29 during the locked intro, dead at about 11:30 (death 1). Revives in the village at 50/100 HP (f0343-f0347). |
| 11:33–12:22 | Fields, herb patch forage fight | Lore pickup, then the 'Beginner forage' fight. Kills 2 slimes, then a rat kills him at 12:11 (death 2). Revives and goes straight back to the patch (f0347-f0371). |
| 12:24–13:28 | Forage win, fields and purple zone | Wins the forage (Glitch Herb x1). Two memory-fragment lore pickups. 2-foe fight and LEVEL 2 at 13:00 (HP 124). Random 'TREASURE FOUND!' at 13:16 (f0372-f0405). |
| 13:30–14:26 | Iris, herb patch, south to the forest | F opens the apothecary shop instead of the talk, and nothing is bought. Iris repeats the herb pitch and the tracker does not change. Forages again: 'Materials: none this run'. Walks south into Oakhaven Forest (f0406-f0433). |
| 14:28–15:12 | Oakhaven fields, forest and village | Pushes along the invisible south edge, runs through the village, reads the Glitched Signpost (15:04) about 400-500 px south of the off-screen Knight's Arena, and walks into the east 'To Overworld' exit (f0434-f0455). |
| 15:12–16:22 | Overworld | Rests and saves at Roadside Camp (15:20), circles the locked IRONHOLD node (15:30-15:38), rests at Wasteland Outpost (15:48, autosave), reaches the locked FRACTURED WASTES node (16:00), then returns to the OAKHAVEN node and stands on it without entering (f0456-f0491). |
| 16:24–16:26 | Pause menu, Assets tab | Inventory shows Health Potion x4, Glitch Stabilizer x2, Memory Shard x1, Glitch Herb x1. The recording ends. save_slot_0 was written 27 s later (f0492-f0493). |
