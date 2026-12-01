# Decisions taken without the user

Decisions made while working unattended, each with how to reverse it. Decisions the user made are recorded in
docs/PLAN.md.

| Date | Decision | Why | How to reverse |
|---|---|---|---|
| 2026-11-27 | Emulators, BIOS, ffmpeg and Ghidra are used from ../Space Griffon/tools/ext, not copied | saves ~2 GB; the user allowed either | copy that folder to tools/ext and set YM_EXT (tools/paths.py) |
| 2026-11-27 | PCSX-Redux runs use the US BIOS (SCPH1001) | Redux hangs on the Sony logo with SCPH1000; the kanji font is the same | `--bios` option of tools/redux.py |
| 2026-11-27 | The script spreadsheet and work/catalog.json stay out of git; the English is kept in script/en/<file>.json (keyed by offset) | they contain the game's Japanese text (extracted from the disc); the PC Engine repo did the same | remove `/script/*.xlsx` from .gitignore |
| 2026-11-27 | 16 KB reserved for our code/font below the program (heap shortened) | the top ~230 KB of the heap was never used in the scenes measured; to re-check in battles (milestone 11) | RESERVE in tools/exepatch.py |
| 2026-11-27 | English line length: 28 letters (36 in wide boxes); a wait for the button is inserted every 4 lines | matches the boxes seen in the emulator | MAXLINES / widths in tools/build.py |
| 2026-11-27 | Prologue "バカめ" translated as "Nuts!" | it is the Star Blazers dub's line for this scene | script/en/scn_a01.json |
| 2026-11-27 | Scene jumps: test discs carry a hook + table; NEW GAME starts the scene given by --start (or a cheat code) | works in DuckStation, Redux and on hardware, survives rebuilds, no per-build save states needed; left out of release builds | build.py --release / remove `jump` in exepatch.build |
| 2026-11-27 | Prologue date caption says 2199 (the Japanese caption says 2119) | the game's own English caption in the same shot says 2199 (also the series' year); two different dates on screen would look like our mistake | tools/captions.py line 1 |
| 2026-11-27 | Title subtitle drawn as two lines "The Faraway Planet" / "ISCANDAR" | the strip is only 120x24 pixels | tools/titlelogo.py LINES |
| 2026-11-27 | Credit line placed below OPTION (screen rows 207-218) | the only free area on the title; to check on a TV that the bottom rows are visible | SX/SY in tools/titlecredit.py |
| 2026-11-27 | Long messages (more than 60 different letter pairs) use one letter per record | the game's 144-cell glyph cache overflowed in Starsha's message (garbage letters); 60 leaves room for a second box | PAIR_LIMIT in tools/build.py |
| 2026-11-27 | Names: Schulz, Gantz, Hiss, Sakezo Sado, Jiro, Aiko, Ota; "Leader Dessler" for デスラー総統; "Reflex Gun/reflex satellites" for 反射衛星砲; "Sea of Megiddo" | Japanese names per decision 3; "Leader"/"Reflex" are the dub's terms | edit script/en/*.json (tools/tm.py helps find them) |
| 2026-11-27 | Tutorial buttons written as words: Circle, Cross, Triangle, Square, directional buttons, R1/R2/L1/L2 | the font has no button symbols | script/en/scn_b01d, b08*, b15a |
| 2026-11-27 | Dev leftover note in scn_c15 ("no character models for this scene yet") translated literally | translation only; probably never shown | script/en/scn_c15.json |
| 2026-11-28 | Code reserve below the program raised from 16 KB to 24 KB (heap 8 KB smaller; ~209 KB at the top of the heap was never used) | tools/exepatch.py RESERVE back to 0x4000 (then drop the title voice subtitles) |

## 2026-11-29: one name per thing (user: "things named in one spot are named the same at another")
- docs/GLOSSARY.md is the list. Dialogue fixed to it with tools/consistency_fix.py (90 messages): Wave-Motion
  Gun/Engine, Sub gun (was Secondary gun / Sec.), Bow torpedo (was Bow space torpedo / Fore torps), smokestack
  missiles + keel torpedoes (were funnel missiles / bottom torpedoes), combat command seat, Raineck (was also
  Rynec), Aluminart (was also Alminate), Vela (was also Vera); tutorials quote menu names as shown ("Steer Ship",
  "Main Gun 1", "Boost Output", "Warp", "Destination", "Wave-Motion"). Battle menus name the crew by surname.
  Spelling choice Raineck/Aluminart: closer to the katakana; reverse by swapping the FIX lines.
- Short forms only where a box is too small (seat tab, lists), listed in the glossary. unlock.dat (an unused
  stale copy of the weapon screen) keeps its old short names where English could not fit.

## Ending credits (1.1.3)
- 2026-11-30: Ending staff credits (END00, burned into the movie) subtitled in English on a black box, role + name, timed to each brush card and to the scrolling list; staff names romanized from the Japanese (main staff and cast match Japanese Wikipedia; actors' usual spellings); uncertain readings listed in docs/progress.md. Why: user chose "subtitle the whole credits"; box per the overlap rule. Reverse: script/credits_en.json, BOX in tools/moviesubs.py.
- 2026-11-30: Code block below the program 24 KB -> 26 KB (heap 2 KB smaller) for the credit text. Why: the top ~209 KB of the heap is never used (NOTES.md). Reverse: RESERVE in tools/exepatch.py.
