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
