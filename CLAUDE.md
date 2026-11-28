# Yamato PSX translation - project guide

English fan translation of the Japanese PlayStation game *Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar*
(SLPS-01900). Translation only, not a port: it stays a PlayStation game, released as an xdelta patch.
Done the same way as the finished PC Engine Yamato (../Uchuu Senkan Yamato: NOTES.md, README.md, REVIEW_LOG.md).

## The user
- Not a programmer. Plain English, no jargon unless explained. Short reports; say clearly what you need from them.
- Decisions: give the options, what each means for the game, and a recommendation with reasons.
- Never claim something works without proof: check in the emulator (screenshots, recordings, memory checks),
  say how it was checked, and what is confirmed vs assumed.
- Ask before deleting or discarding anything, except: once a new test disc is confirmed good, delete the older
  test discs (test_*/) it replaces (user's rule, 2026-11-27).

## Ground rules
- Never modify the original .bin/.cue. Every test disc is a new copy.
- Only translation-related changes to the game.
- Must work on a real PlayStation: no emulator-only tricks; respect timing and memory limits.
- Wording: follow the Star Blazers dub where a scene matches it. Dessler stays Dessler; the radiation remover is
  "Cosmo DNA". Japanese names (Kodai, Okita, Gamilas ...); ask about other recurring names. All decisions: docs/PLAN.md.
- "Translation by shadwolf-labs" on the title screen.
- Subtitle all voiced speech (movies and in-game voice), not song lyrics. If our text overlaps the game's own
  captions, put a black box behind ours rather than moving it.
- Whole script in script/Yamato_script.xlsx (Japanese, English, where it's used).
- Git: user shadwolf-labs, email 344594856+shadwolf-labs@users.noreply.github.com. Commit after each working step.
  Disc files and anything extracted from them (work/, extracted/, captures/, test discs, states) stay out of git.
- Release: xdelta patch against the standard Redump .bin, public GitHub repo under shadwolf-labs.
- Reviews: at most two scenes at a time; a whole group's pending changes reviewed together; save states/jumps
  for each scene; log feedback in REVIEW_LOG.md.

## Every task
- At the end of every task, update docs/progress.md (finished, learned, didn't work, next step) without being asked.
- Working unattended: don't stop to ask. Take the option most consistent with docs/PLAN.md and the user's
  decisions, log it in docs/DECISIONS.md with how to reverse it, note anything only the user can decide in
  docs/progress.md, and move on.

## Folder layout
- `NOTES.md` - technical findings (formats, addresses, how things work). Read first.
- `docs/PLAN.md` milestones and open decisions; `docs/progress.md`; `docs/DECISIONS.md`; `REVIEW_LOG.md`.
- `tools/` - our tools (Python 3 + Lua). `tools/paths.py` says where the emulators etc. are
  (shared from ../Space Griffon/tools/ext). `tools/redux.py` + `tools/redux/` scripted PCSX-Redux runs;
  `tools/ds_run.ps1` DuckStation runs; `tools/msgscan.py` text records; `tools/heapwalk.py` memory heap.
- `script/` - the translation script (xlsx). `docs/` - plan and logs.
- Not in git: `work/disc` (all disc files), `work/audio` (movie/XA audio, Japanese transcripts, SUMMARY.md),
  `extracted/`, `captures/` (screenshots, dumps, save states), test discs.
- Run Python as `python -X utf8 -I tools/X.py` (Japanese output). Redux needs `--bios us` (JP BIOS hangs in Redux).
