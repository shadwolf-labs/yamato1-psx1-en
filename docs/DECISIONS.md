# Decisions taken without the user

Decisions made while working unattended, each with how to reverse it. Decisions the user made are recorded in
docs/PLAN.md.

| Date | Decision | Why | How to reverse |
|---|---|---|---|
| 2026-11-27 | Emulators, BIOS, ffmpeg and Ghidra are used from ../Space Griffon/tools/ext, not copied | saves ~2 GB; the user allowed either | copy that folder to tools/ext and set YM_EXT (tools/paths.py) |
| 2026-11-27 | PCSX-Redux runs use the US BIOS (SCPH1001) | Redux hangs on the Sony logo with SCPH1000; the kanji font is the same | `--bios` option of tools/redux.py |
