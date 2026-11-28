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

## Decisions (made by the user 2026-11-27)

1. **English font:** narrow 8-px letters, two per character cell.
2. **Movie subtitles:** drawn by the game during playback (not re-encoded video).
3. **Names:** Japanese names (Kodai, Okita, Yuki, Shima, Sanada, Tokugawa, Gamilas, Yamato, Wave-Motion Gun),
   Star Blazers wording for lines; Dessler and Cosmo DNA as before.
4. **Analyzer's katakana (robot) lines:** ALL CAPS.
5. **Title screen:** keep the ヤマト logo; the purple line becomes "The Faraway Planet Iscandar"; add
   "Translation by shadwolf-labs".
6. **Songs (OPEN00, END00):** no subtitles over the music and no song-title caption.
7. **Memory-card save name:** translate (if it fits).

## Release
- Public repository: https://github.com/shadwolf-labs/yamato1-psx1-en (user, 2026-11-28). Publish only when the user says so.
