# Plan

Each milestone ends with something you can see in the emulator (a test disc plus save states or jumps).
Test discs are always new copies; the original .bin/.cue is never changed.

## Milestones

1. **Rebuilt disc that is identical in play.** A tool that rebuilds the disc image from the extracted files
   (same layout first). Proof: boots to the first scene; screenshots match the original; DuckStation and Redux.
2. **First English message.** The narrow English font (2 letters per 16-px cell, built in front of the BIOS
   font call). Proof: "Enemy fleet confirmed!" in the first bridge scene, screenshot + check that the Japanese
   messages around it still draw correctly.
3. **Script tools.** Read every message (all script header variants, DATA00 menus), write
   script/Yamato_script.xlsx (Japanese, English, where used), and write longer English back (text moved to the
   end of its script, pointers updated, DATA05 repacked, all disc references fixed). Proof: whole first scene
   (scn_a01) in English on a test disc.
4. **Scene jumps.** Save states or a jump tool that opens each scene directly (list of all 254 scene scripts
   in play order). Proof: you open any scene from a list.
5. **Title screen and prologue pictures.** "Translation by shadwolf-labs" on the title screen, English
   subtitle line on the logo (per decision 5), the prologue's date/location captions in English.
6. **Story scenes in batches** (chapter by chapter). You review two scenes at a time; all pending changes for a
   group are reviewed together; feedback goes into REVIEW_LOG.md.
7. **Menus, system, battle messages, name labels and other pictures with Japanese text.**
8. **Movie subtitles, prototype.** One short movie (C22, 2 lines) with English subtitles drawn during playback
   (decision 2). Proof: recording + screenshots, timing check against the voice.
9. **All 17 voiced movies subtitled**, transcripts checked by ear and timed.
10. **In-game voice messages** (XA/ALL.STR, STAR.STR) subtitled.
11. **Whole-game checks**: memory peaks (battles, movies), font cache limits, play-through of every scene,
    real-hardware rules (no emulator-only behaviour, memory and timing limits respected).
12. **Release**: xdelta patch against the Redump .bin, README, public GitHub repo under shadwolf-labs.

## Decisions I need from you (with my recommendation)

1. **English font size.**
   a) Narrow 8-px letters, two per character cell: ~28 letters per line next to a portrait, ~36 without.
   b) Full-width 16-px letters using the console's own font: only ~14 letters per line - far too short.
   c) Proportional (variable width) letters: nicer, but needs much more code and many more font cells.
   *Recommend a)* - proven on the PC Engine version, readable, fits the boxes.
2. **Movie subtitles.**
   a) Drawn by the game during playback (sharp, exact timing, video untouched).
   b) Burned into re-encoded video (no code, but blurrier picture and text).
   *Recommend a)*, falling back to b) only for a movie where a) can't work.
3. **Names: Japanese or Star Blazers?** (Dessler and "Cosmo DNA" already fixed.)
   Kodai / Derek Wildstar, Okita / Captain Avatar, Yuki / Nova, Shima / Mark Venture, Sanada / Sandor,
   Tokugawa / Orion, Gamilas / Gamilon, Yamato / Argo, Wave-Motion Gun.
   *Recommend Japanese names (as in your PC Engine release) with Star Blazers wording for lines*, keeping
   Dessler and Cosmo DNA as you asked.
4. **The Analyzer's katakana (robot) lines** (26 messages): plain English or ALL CAPS to show the robot voice?
   *Recommend ALL CAPS* - the only cheap way to mark the different voice.
5. **Title screen.** The logo already has "SPACE BATTLE SHIP YAMATO" in small English; only the purple line
   遥かなる星イスカンダル is Japanese. a) Keep the big ヤマト logo, replace the purple line with
   "Iscandar, the Faraway Star" (or your wording), add the credit line. b) Redraw the whole logo in English.
   *Recommend a)* - keeps the original art, smaller risk.
6. **Opening and ending songs.** Your rule says no lyric subtitles; OK to leave OPEN00/END00 with no text and
   no "song title" caption? *Recommend yes* (as on the PC Engine).
7. **Memory-card save name** (Japanese title shown in the console's memory-card screen): translate? *Recommend
   yes*, if it fits in the same space.
