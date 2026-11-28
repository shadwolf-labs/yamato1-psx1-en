# Progress

## 2026-11-27 - Setup and investigation (no translation or patching yet)

**Finished**
- Tools checked on this disc: PCSX-Redux headless runs (screenshots, RAM/VRAM dumps, memory reads, save states
  that reload with identical memory, breakpoints); DuckStation boots it; ffmpeg reads the movies; Whisper
  transcribed all movie and XA audio; Ghidra 12 + PS loader present (not needed yet).
- Investigation written up in NOTES.md: text record format (corrected), pages/lines, font cache, where scripts
  load in memory, heap, file references, voices, movie subtitle options.
- docs/PLAN.md (milestones + 7 decisions), CLAUDE.md, this file, docs/DECISIONS.md, REVIEW_LOG.md, git repo.

**Learned**
- Every character is a 16-byte record; $11 = new line, $31 = new page. The game caches glyphs by 16-bit code, so
  English can be added as 2-letter cells with a small hook at the BIOS font call.
- Scene scripts (254, scn_*.dat in DATA05) load whole into the heap; messages found through offset tables.
- Files are opened by name, so the disc can be rebuilt with bigger files.
- 17 movies have speech (5.6 min), OPEN00/END00 are songs, XA files are short character voice messages (1.9 min).
- NOTES.md's "katakana twin for many lines" was wrong (26 katakana-only messages).

**Didn't work**
- PCSX-Redux with the Japanese BIOS (SCPH1000) stays on the Sony logo; the US BIOS works (same font).
- Redux's Lua has no gzip writer; states are written raw and gzipped by tools/redux.py.
- `python -I` hides Pillow; tools/sheet.py is run without -I.

**Needs the user** - nothing (the 7 decisions were answered the same day; see docs/PLAN.md).

**Next step** - Milestone 1: disc rebuild tool, checked to play identically to the original.

## 2026-11-27 (later) - Milestones 1-5 and chapter A

**Finished**
- M1 disc builder (moved files go into the padding file; EDC/ECC rebuilt); identical rebuild = original md5.
- M2 English font (2 letters per cell, hook at the BIOS font call, 16 KB reserved below the program).
- M3 catalogue of all 4,949 messages, build pipeline (messages moved + repointed, archives repacked, every
  reference fixed), spreadsheet export, lint tool.
- M4 scene jumps on test discs (--start / cheat 8010E7FC 00NN), docs/scenes.md.
- M5 title subtitle "The Faraway Planet / ISCANDAR", credit line, prologue + Mars picture captions.
- Chapter A translated (scn_a01-a07, a09: 127 messages); checked in Redux up to the Mars scene.
- Review disc for group 1 (a01 + a02; game order is a01 -> a02 -> ... -> a03): test_review1.

**Learned**
- Wait flag $31 = wait for a button, the 4-line box scrolls (does not clear).
- R3000 load delay slot bit us once; the assembler now refuses such code.
- Some scene files are referenced under two names (scn_a02 = viewface.dat); catalogue prefers scn_ names.
- Scene captions sit below row 224 of the scene backgrounds (pro/sc*.vrm), one quad per caption.

**Didn't work**
- First jump hook (load delay), first caption attempt (sprites only as wide as the Japanese; line 5 inverted).

**Needs the user** - review group 1 (REVIEW_LOG.md). Check the credit line isn't cut off at the bottom on a TV.

**Next step** - Check chapter A scenes a04-a09 in the emulator (jump discs), then the remaining picture
captions (list from tools/capscan.py), movie-subtitle prototype (C22), chapter B translation.
