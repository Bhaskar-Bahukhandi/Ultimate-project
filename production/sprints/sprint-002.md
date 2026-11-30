# Sprint 002 — 2026-12-01 to 2026-12-14 (Y1-P0 Stabilize: exit)

> **Backlog source:** `production/plan/_source/Y1-P0.json`. **Carryover sprint:** by user decision (2026-11-30,
> "Short exit sprint"), Sprint 002 holds only the two Sprint 001 Must Haves that did not close (T15, S16). No new
> work is pulled in: S16 plans Phase 1, and Sprint 003 is the first Phase 1 sprint. Dates chosen by the user
> (2026-11-30, "1-14 Dec": two weeks, for coursework or slack, same work, more room).
> **Milestone:** none defined (`production/milestones/` absent) — planning against the Y1-P0 exit criteria.
> **Risk register:** none (`production/risk-register/` absent) — risks assessed from the sprint contents only.
> **Story files:** T15 has one (`In Progress`); S16 has none yet (plan-source entry), as in Sprint 001.
> **PR-SPRINT (producer, 2026-11-30): CONCERNS** — the play-slip risk was understated (the 22 Nov Chapters 4–10
> pass was also missed), T15's Chapter 3-to-credits day was underestimated (no one has fought Chapters 4–10 end to
> end), the 7 Dec check was too late, the CI exit criteria were assumed, and Definition-of-Done rows were
> unestimated. User chose **"Apply its fixes"**: all five are applied below.
> **CI rule (user decision 2026-11-30, "Local logs stand in"):** while the GitHub account is billing-locked, full-suite
> logs on the pinned Godot 4.6.3 stand in for Phase 0 exit criteria 2–3 ("bot reaches the credits in CI", "CI green")
> and for merging this branch to `main`, with the user's approval each time. S16 carries "CI running again" as an
> explicit open item.
> **QA plan:** run `/qa-plan sprint` before T15 day 1 (user decision 2026-11-30).

## Sprint Goal
Close Phase 0: a human plays the exported build from New Game to the credits with no open softlock, and the Phase 0
review is done with the Phase 1 sprint goal drafted.

## Capacity
Same block model as Sprint 001: Block A (primary, 4 h) Mon–Sat, Block B (secondary, 3 h) every day; Sundays' Block A
is the weekly integration playthrough.

- Calendar: Tue 1 Dec – Mon 14 Dec 2026 = 14 days = **26 block-days** nominal (12 Block A + 14 Block B)
- **Planned availability is deliberately lower** (user: "for coursework or slack"). The sprint commits
  **10.5–11 block-days**:
  - T15: **3.5–4** (Act 1 1, Chapter 3 to the credits 1.5–2, report and exit checks 1)
  - S16: **1**
  - `/qa-plan sprint` **0.5** and the Definition-of-Done close-out (merge approval with local logs) **0.5**
  - Softlock-fix reserve: **5**, used only for softlocks T15 finds, **including the rebuild at a clean commit and the
    replay past the fix** for each one
- Buffer: the rest (~15 nominal block-days) is uncommitted. It is not to be filled with new stories; S16 decides what
  Phase 1 takes on.

## Tasks

### Must Have (Critical Path)
None new. Both Must Haves are carryover (below).

### Should Have
None.

### Nice to Have
None.

## Carryover from Previous Sprint
| Task | Reason | New Estimate |
|------|--------|-------------|
| Y1-P0-T15 Phase 0 exit: a human plays New Game to the credits (exported build) — Must Have, **In Progress** | Three human-play slots went unused in Sprint 001: the Chapters 4–10 pass (Day 0035, 22 Nov; no evidence it happened) and T15's play days (27, 28 Nov). The release exe was built 30 Nov at clean commit `797e479` (Godot 4.6.3, RELEASE OK, evidence in `production/qa/evidence/2026-11-playthrough/human/`), so AC-1's build is done; AC-2 to AC-7 are not started | **3.5–4 days**: Act 1 on keyboard (1); Chapter 3 to the credits on a gamepad plus the NEW GAME+ relaunch and the AC-4 edge checks (1.5–2; the bot does not fight Chapters 4–10, T14a Out of Scope, so these fights are played end to end for the first time); report, softlock fixes, `/smoke-check`, `/gate-check` (1). Fixes beyond that, with their rebuild and replay, draw on the 5-day reserve |
| Y1-P0-S16 Review Phase 0 and plan the spine — Must Have, Ready | Depends on T15's report | **1 day**: `/milestone-review`, `/retrospective` (Sprints 001 and 002), the risk register, the Phase 1 sprint goal draft → `production/milestones/y1-p0-review.md`; records the CI open item and any T15 carryover |
| Y1-P0-S07 Playtest Act 1 for fun and fix the worst pacing problems — Should Have, backlog | Not started in Sprint 001 | **Not carried: returned to the Y1-P0 backlog for S16** (user decision: only T15 + S16). T15's Act 1 notes (pacing, `muted` lines) are its first input; S16 decides whether it becomes a Phase 1 story |
| Y1-P0-S11 Catalogue every Act 1 cutscene and timeline needs — Should Have, backlog | Not started | **Not carried: returned to backlog for S16** |
| Y1-P0-S09 Write side arc 04, Iron Owes (quests 19-24) — Nice to Have, backlog | Not started | **Not carried: returned to backlog for S16** |
| Y1-P0-S10 Start the Chapter 3 rewrite into .dlg — Nice to Have, backlog | Not started | **Not carried: returned to backlog for S16.** Any rewrite follows the 2026-11-29 voice-guide §0 decision (clarity, directness, energy; beat the original or keep it) |
| Y1-P0-S12 Lay the groundwork for the art bible — Nice to Have, backlog | Not started | **Not carried: returned to backlog for S16** |
| Y1-P0-S15 Inventory the audio Act 1 uses today — Nice to Have, backlog | Not started | **Not carried: returned to backlog for S16** |

## Day plan and checkpoints
| When | Work |
|---|---|
| Before T15 day 1 | `/qa-plan sprint` |
| **Checkpoint: by Fri 4 Dec** | T15 day 1 done: Act 1 on keyboard, the Act 1 autosave copied |
| **Checkpoint: by Wed 9 Dec** | T15 day 2 done: Chapter 3 to the TRUE ENDING card on a gamepad, NEW GAME+ after a relaunch, AC-4 edge checks. **If missed, S16 records T15 as carryover** instead of waiting for it |
| 10–13 Dec | T15 day 3: `/playtest-report`, softlock fixes from the reserve (each with the user's OK, then a rebuild and a replay), `/smoke-check`, `/gate-check`, `/story-done` |
| By Mon 14 Dec | S16: milestone review, retro, Phase 1 goal draft |

## Risks
| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| The play sessions slip again (coursework; three human-play slots went unused in Sprint 001: 22, 27 and 28 Nov) | **High** | High | Two-week window; the exe is already built; two dated checkpoints (4 Dec, 9 Dec) with a pre-agreed fallback (S16 records T15 as carryover) instead of a silent slide to the sprint end |
| Legacy Chapters 4–10 hide a softlock: the bot does not fight there, and no human has played them end to end | **High** | High | 5-day softlock-fix reserve that includes rebuild and replay; root-cause fixes with a fail-then-pass regression check (T15 AC-6); protected-area fixes need the user's OK |
| GitHub CI cannot run (account billing lock since ~22 Nov) | High (current) | Medium | CI rule above: local 4.6.3 suite logs stand in for exit criteria 2–3 and for the merge, with the user's approval; S16 carries "CI running again" explicitly. `/gate-check` gives its own verdict; the plan does not presume it |
| Act 1 voice text reads muted after the 2026-11-29 §0 decision | Medium | Low | `muted` tag in `notes.md`; fixes are logged, not done in this sprint (T15 Out of Scope: non-softlock fixes) |
| Gamepad not available on day 2 | Low | Medium | Keyboard is accepted for the route; the gamepad edge check is then recorded as not run |

## Dependencies on External Factors
- The user's play time (T15 is "you play").
- A gamepad for T15 day 2 and the unplug edge check.
- GitHub account billing, for CI (Phase 0 exit criteria 2–3; covered meanwhile by the CI rule).

## Definition of Done for this Sprint
- [ ] All Must Have tasks completed (T15, S16)
- [ ] All tasks pass acceptance criteria (T15 AC-1 to AC-7; S16's evidence `production/milestones/y1-p0-review.md`)
- [ ] QA plan exists (`production/qa/qa-plan-sprint-002-[date].md`, from `/qa-plan sprint`, run before T15 day 1)
- [ ] All Logic/Integration stories have passing unit/integration tests (T15: full suite including the bot, log in `human/`)
- [ ] Smoke check passed (`/smoke-check sprint`)
- [ ] QA sign-off report: APPROVED or APPROVED WITH CONDITIONS (`/team-qa sprint`), or marked N/A with a reason by the QA plan
- [ ] No S1 or S2 bugs in delivered features
- [ ] Design documents updated for any deviations
- [ ] Code reviewed and merged: any softlock fix gets `/code-review`; the merge to `main` follows the CI rule (user-approved, local suite logs attached)
