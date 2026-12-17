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

## 2026-11-27 night (unattended) - chapters B and C

**Finished**
- Group 1 approved by the user (DuckStation). ePSXe on this PC is unconfigured and crashes with any disc.
- Chapters B and C translated (1,384 of 4,949 messages now in English; lint clean).
- tools/tm.py (show untranslated, copy identical lines, merge batches, stats); scene-check plan
  tools/redux/plans/scene.lua (jump number via memory poke, one disc for many scenes).
- Fixed the glyph-cache overflow in long messages (one letter per record above 60 different pairs).

**Learned** - see NOTES.md "Glyph cache limit".

**Didn't work** - pair-only layout for long messages (garbage letters in Starsha's message).

**Needs the user** - nothing new.

**Next step** - chapters D-H, remaining captions (e.g. 旧東京地下・地球艦隊司令部 in scn_a06), menus, movies.

## 2026-11-27/28 night (unattended) - whole script, disc space, menus

**Finished**
- Every message in the game is in English: 4,949 of 4,949 (chapters D-H, death lines, enemy cries, scans,
  all menus and system messages). Lint clean (it now also flags menu lines too long for their space).
- Disc space: with everything translated DATA05 grew past the spare space. build.py now reuses free space
  inside each scene file (old spots of moved messages); DATA05 7090 -> 7723 sectors, everything fits.
- DATA00 (menus, read often) keeps its original size and place: menu wording tightened to fit
  (tools/fitcheck.py). When it moved to the end of the disc the title appeared ~3 s later.
- Menu columns: "{@N}" in the English puts the next word at pixel N (options screen On/Off, Fast/Slow).
- Checked on screen (Redux, test_rvH4): Korsak scene (h03f), Dessler (h10c), options menu, load screen
  messages, Yes/No box, auto-fire tutorial (b01d).

**Learned**
- The bridge command menus (クルー移動/手動砲撃/自動砲撃, weapon list, 選択/決定/設定追加) are pictures:
  pro\SC00c.vrm (DATA11 sector 3479) image 1 at video memory (384,256). Not the font, not font0.fnt.
- font\font0.fnt is a 16x14 4-bit font (877 glyphs) loaded at $80010018; not used by the bridge menus
  (inverting it changed nothing there). What uses it is still unknown.
- Joined menu pieces (name + "is in intensive care") start at x=0 and are placed after the previous piece.

**Didn't work** - finding the menu text through font calls / LoadImage / memory search: it is a texture.

**Needs the user** - nothing yet.

**Next step** - survey all .vrm pictures for Japanese text, then redraw them in English (bridge menus first).

## 2026-11-28 early morning (unattended, continued) - text inside pictures

**Finished** (test disc test_rvH7, checked in Redux)
- Bridge menus in English: weapon list / auto fire (SC00c), steering (sc00d), warp (SC00e) - tools/uitext.py.
  Seen on screen in the auto-fire and warp tutorials.
- Ground combat legends (Select / Clear / All, Up/Down) and soldier classes (menu01) in English; the legend
  pieces were measured with a ruler test disc. Not yet seen on screen in English.
- More scene captions: Next day / Earth Command Medical Center, Central Underground Garden, Days later: Earth
  Command HQ, Pluto, Pluto Front Base + Gamilas Galactic Invasion Force (split over two images), Planet Balan,
  Balan North Pole, Gamilas Galactic Invasion Supply Base, 12 days after leaving Iscandar / Rainbow Star Cluster,
  76 days later / Octopus Star Cluster, ring-menu hint. Seen on screen: b06, g49, d44.
- Survey tools: tools/vrmsurvey.py (all pictures), tools/capfind.py (caption boxes), tools/fitcheck.py.

**Decisions** - SC98 legend word order is forced by the game's pieces: "All Select / All Select Clear".

**Still Japanese / open**
- scn_g49 captions "同・32日後 / バラン星宙域" and "同・36日後 / ウルジア海峡 / マグネトロン・ウェーブ要塞跡": the
  caption sheet is assembled in video memory from several files (sc61a/b/d, x 610-640 at y 256+); work out which
  file supplies which part (VRAM dump captures/g49d/d017.vram, state st017).
- SC98: vertical "を押しながら" and "選択ワク" (need the party-selection screen to see them).
- Crew profile cards pmap\H00-H14 (not yet seen on screen); scn_a06 caption; a04a.
- Full 12-weapon list in a real battle (tutorial shows only 7; only 7 names in the texture).
- Movie subtitles (M8/M9) and XA voice messages (M10) not started.

**Next step** - finish the g49 captions, then the movie subtitle prototype (C22).

## 2026-11-28 morning (unattended, after the usage reset)

**Finished** (test disc test_rvH9)
- scn_g49 captions in English ("32 days later / Balan Region", "36 days later / Urujia Strait / Ruins of the
  Magnetron Fortress"): the game stores each caption block as vertical slices one above the other; checked on screen.
- Movie subtitles (milestone 8, and the text for 9): tools/moviesubs.py draws subtitles into the movie pictures
  (white letters, black outline, bottom of the picture), timed by frame. English for all 17 voiced movies in
  script/movies_en.json (135 subtitles), timed from the transcripts by tools/movietime.py -> script/movies.json.
  Proven on screen with test lines on the opening movie (appear/disappear on time, two lines, playback normal);
  now on in every build (YM_MOVIESUBS=0 to leave out). Game boots and plays the opening normally with it.

**Checked** - all 17 voiced movies played in Redux with their subtitles (tools/redux/plans/movie.lua plays any
movie at boot; one frame per subtitle looked at): every line shows while its scene/speaker is on screen.

**Needs the user (listen)** - transcripts are Whisper's; these look doubtful from the pictures:
- G11_4 line 2 "Starsha, goodbye..." - checked by the user by ear (2026-11-28): correct.
- G19 41-60 s: "Final targeting confirmed.", the second "Dessler Gun, fire!" (Dessler looks shocked) and
  "Energy 130%, ready to fire!" (shown over the Yamato). The survey already marked this stretch unreliable.

**Still open** - scn_a06 caption (旧東京地下・地球艦隊司令部 / 作戦司令室) and a04a: their pictures not found yet;
SC98 vertical text; profile cards; XA voice messages; full weapon list in a real battle.

- Release tooling: tools/release.py makes the xdelta patch (8.2 MB) and checks it reproduces the disc
  (work/release/, not in git). Not yet tried in an outside patcher (Delta Patcher / Rom Patcher JS).

**Next step** - XA voice messages (where do ALL.STR clips play?), open picture items, try the patch in an
outside patcher, README for the release.

## 2026-11-28 midday - pictures, crew cards, title voice

**Finished** (test disc test_rvH16, all checked in Redux)
- Captions: scn_a04 "7 days later" (七日後); scn_a06 "Under Old Tokyo: Earth Fleet HQ / Operations Room" (pieces
  stored mirrored and upside down).
- Crew profile cards in the attract demo (leave the title alone ~70 s): all 12 bios in English (tools/cards.py,
  script/cards_en.json).
- Starsha's message on the title screen is subtitled (10 lines, in time with her voice): it plays by itself when
  the title appears. Same mechanism ready for the 8 answering-machine clips (ALL.STR) - subtitles written.
- Code block below the program raised to 24 KB (DECISIONS.md).

**Not yet seen / open**
- Answering-machine clips (ALL.STR): the title script plays one at random under a condition I haven't found:
  not on the second or third title loop (checked to 620 s idle), not by holding or pressing START. Possibly after
  clearing the game (save flag). Subtitles are written and show automatically if one plays on the title.
- SC98 ground-combat hints "を押しながら" (vertical) and "選択ワク": need the party-selection screen on screen.
- Weapon list: only 7 names exist as pictures; the other 5 weapons need a late-game battle to check.

**Next step** - catch an ALL.STR clip (idle through two title loops with the breakpoint), SC98 hints, release.

## 2026-11-28 evening - v1.0 for both versions

- Rev 1 translated properly (not via the original): build with YM_VER=rev1; checked on screen (title, Starsha,
  prologue captions, a06/g49 captions, weapon menu, f15/f20 changed lines, Korsak, G10 movie, crew cards).
- A Rev 1 demo run once dropped back to the title after Ota's card; not reproducible (same disc ran fully twice,
  and with each subtitle hook switched off). It happened with 4 emulators + a build running at once.
- Release 1.0: tools/release.py per version; both patches tested in Delta Patcher 3.1.6 (patched discs identical
  to the builds). Original-release build unchanged by the Rev 1 work (same MD5).


## 2026-11-28: release 1.0.1
- Finished: the C8_1 countdown is now six timed subtitles ("5..." to "Fire!", timed from word timestamps);
  movies_en.json accepts [[seconds, text], ...] for lines that must be split at exact times. No other countdowns
  exist in the movies. Published 1.0.1 for both dumps; both patches applied in Delta Patcher 3.1.6 give the
  tested discs.
- Review discs: YM_REVIEW=1 tools/build.py NAME plays all 17 subtitled movies in a row in place of the opening
  (tools/review.py; works in any emulator). The user reviewed every movie this way and approved them.
  work/duckstation is a project copy of DuckStation with rewind (Backspace), fast-forward (Tab), pause (Space).
- Learned: the movie player needs the exact frame count of the file (one more and it plays the movie again);
  start a movie only after the game's CD-ready check and buffer setup. A read-only .bin makes Delta Patcher
  write "<name>PATCHED.bin" (the test script now clears read-only).
- Next: nothing pending; known limitations are in README.md.

## 2026-11-29: research on the three open items
- Answering-machine clips: they play on the title instead of Starsha's message once the game has been finished
  (flag set by the chapter G controller after the last scenes). Seen working with subtitles (Mamoru's clip).
- Weapon list: the 7-name picture is only the tutorial's; real battles list all 12 weapons + "All guns" as
  ordinary text, already translated. Not yet seen on screen in a real battle.
- New find: the ground-combat party screen's crew/class list was still Japanese (a second font, not in the
  text catalogue). Now English (tools/hbcnames.py), checked on screen in test_hbc2. "Cosmo Gunner" label no longer
  clipped. Not released yet: needs 1.0.2 (both versions) when the user agrees.
- SC98 hints (を押しながら, 選択ワク): on the screen after the party screen; can't be reached by a jump (party can't
  be picked out of context). Needs a real playthrough to a ground battle, or a save from the user.
- Next: user decides on 1.0.2; SC98 hints wording once seen.

## 2026-11-29: release 1.0.2
- "Rifleman" -> "Sniper" (the game's own English label says SNIPER): party list, class label, 7 lines in
  scn_b15a / scn_h01b ("rifle" as a weapon unchanged). Party list English in both versions.
- Published 1.0.2 for both dumps; both patches applied in Delta Patcher 3.1.6 give the tested discs
  (rev0 md5 92d07337..., Rev 1 edf35f68...).
- Learned: the Delta Patcher test script can miss Delta Patcher's result message; the patched file itself is the
  proof (hash it). A background check was once stopped by Claude Code for low memory.
- Next: SC98 map-screen hints need a real playthrough to a ground battle (or a user save).

## 2026-11-29: SC98 hints done (not released yet)
- Both hints are in the ground-combat tutorial scene scn_b15a (jump 33): を押しながら in the mini-map lesson
  ([Square] ... [D-pad], ~press 47-52) and 選択ワク before "Up/Down" in the face-icon lesson (~press 60-62).
  English: "hold and push" (three pieces) and "Frame" ("[L1][L2] Frame Up/Down"). Checked on screen (test_gc5).
- Learned: the game overlaps the three vertical pieces by a few pixels; uitext "<text" keeps the last 5 px empty,
  ">text" right-aligns. The earlier "needs a playthrough" note was wrong: SC98 belongs to the tutorial scene.
- Next: user decides on 1.0.3.

## 2026-11-29: real space battle reached on a test disc - battle menus are still Japanese
- Done: a test disc can now start the first real space battle (st_b08) from NEW GAME (build.py YM_BATTLE +
  YM_EXTRAJUMP, see NOTES.md). Seen in the emulator (test_bt4, captures/bt5): the battle runs.
- Found: the battle screens' menus and labels are drawn from hidden font0 lists that our tools never saw:
  seat panels (戦闘指揮席 / 古代進), sub-menus (クルー移動 / 手動砲撃 / 自動砲撃), the full 12-weapon list, repair,
  production, crew move, star-map info, fighter formations. 258 distinct strings (work/font0_lists.txt via
  tools/font0.py). All Japanese in 1.0.2. The "12-weapon menu" open item is part of this.
- Didn't work: jumping straight into main.dat (code, crashes); running st_b08 as a scene (only the intro).
- Next: translate the 258 strings and rewrite the lists as English pair records (as tools/hbcnames.py does),
  which needs each list's pointer and room for longer English; check each screen in the battle. Needs the
  user's go-ahead (scope: a 1.0.3/1.1 release).

## 2026-11-29: battle screens translated (towards 1.1)
- Done: all 258 font0 strings in English (tools/battleui.py), sizes fitted to what the screens show; glossary
  (docs/GLOSSARY.md) and dialogue made consistent (tools/termcheck.py reports differences); movie subtitle
  "Wave-Motion Engine"; script workbook has a "Battle screens" sheet.
- Checked on screen (Redux, test_bt18): crew ring for all 12 crew (seat tab + name/title plate), every crew
  member's sub-menu, Manual Fire and Auto Fire 12-weapon lists with descriptions and Ammo/Dmg/Cond, Repairs
  (counters, Repair Now/Cancel, repair list), Destination with star-map panels (Earth, Mars orbit, Asteroid
  Belt, Open Space), Steer Ship.
- Not seen (greyed out in the first battle): Move Crew, production, treatment, fighter orders/formations;
  translated and sized from the measured limits.
- Didn't work: growing the battle files (black screen); a first star-map layout put "Planets" under the picture.
- Rev 1 checked on screen too (test_r1bt2: crew ring, Pick Weapon list). Release patches 1.1 made for both
  versions; both pass Delta Patcher (patched md5 rev0 81b5d972..., Rev 1 64fd82f8..., identical to the builds).
  work/release/README.txt updated. Old test discs removed (gc5, rvH17, r1a).
- Next: publish 1.1 on GitHub when the user says so (README already says 1.1).

## 1.1 rebuilt with the two address fixes (user: include them and publish)
- scn_h06a "Mr. Tokugawa", scn_d17 "Dr. Sado" are in 1.1. Patched md5: rev0 c1f997a9..., Rev 1 68e007c4...
- Published: https://github.com/shadwolf-labs/yamato1-psx1-en/releases/tag/v1.1 (2026-11-29); downloads match the
  checked patches (md5 compared). Next: nothing open except the later-game battle screens not seen on screen.

## Pending for the next revision (found after 1.1 was published)
- Move Crew screen: "Nambu  is posted" had two spaces (odd-length names): "is posted" now has no leading space and
  even-length names get one in front (battleui POSTED/NAMES_JP).
- Production panel: item names were centred because a line at y 80 made the list look like a star-map panel;
  star panels are now recognised by their count column (x 73, y 40/56). Build List column: "Keel Torp."
  ("左右両舷底部魚雷|solo"), the full "Port & Stbd Torpedo" stays in the main panel.
- Fighter formations: "Line Abreast" (12 letters) is partly covered by the cursor arrow: now "Abreast" /
  "Astern". Move Crew title box: "Move ▶ Pilots' Room" touched the box edge: "To ▶".
- Steering tutorials (scn_b08, scn_b08b) named the modes "Normal Move" / "Turn" / "Evade"; the game's icons
  say MOVE / ROT. / SHIFT (checked on screen): the tutorials now say "Move" / "Rotate" / "Shift".
- How later screens were reached: test-only YM_SWAP="fire_mn=change,fire_at=product" (build.py _swap) makes
  Kodai's Manual/Auto Fire open another battle screen file in the first battle.
- 2026-11-29: every later battle screen now seen for real in the emulator (debugger method, NOTES.md
  "Reaching the later battle screens"); README's known limitation about them can be removed in the next release.
- 2026-11-29: all 8 title-screen crew messages (ALL.STR, played after the game is cleared) seen with every subtitle
  line in order (tools/redux/plans/allclip.lua: forces the cleared bit and the message number; YM_CLIP, YM_STEP).
  README's other known limitation can go too in the next release.

## 1.1.1 published (2026-11-29)
- Built from main (pending fixes + steering tutorial names), both versions pass Delta Patcher (patched md5 rev0
  8516976f..., Rev 1 f365a590...). https://github.com/shadwolf-labs/yamato1-psx1-en/releases/tag/v1.1.1
- README: no known limitations. Nothing outstanding; next step only if the user reports something.
- Clean-up (user OK): test discs, captures (kept the two summary sheets), Rev 1 check disc, old patches (on GitHub)
  and logs deleted (~4 GB). Play/Yamato (English 1.1.1).bin/.cue = the released disc for playing (md5 8516976f...,
  boots to the title in Redux). Kept: originals, work/redump, work/disc*, work/audio, work/movies, work/duckstation.

## 1.1.2 published (2026-11-30)
- Finished: three place captions the caption finder missed (boxes above row 224 of the picture), reported by the
  Game 3 project: pro/sc18.vrm (DATA11 841) "Officer Academy" + "Earth Fleet Command" (scn_a07, same size),
  pro/sc00ze.vrm (DATA11 4495) "144 days later / Milky Way, Orion" (scn_g49). Seen on screen in both scenes.
  A whole-picture scan of every .vrm (box of index 16 with letters 0/15) finds no other untranslated box
  (menu/smap02 "UNKNOWN AREA" is English in the original).
- 1.1.2 both versions: Delta Patcher gives identical discs (rev0 md5 dea2b58a..., Rev 1 aa5454c2...); downloads
  verified. https://github.com/shadwolf-labs/yamato1-psx1-en/releases/tag/v1.1.2. Play/ now holds 1.1.2.
- Learned: captions can sit anywhere in a picture, not only in the hidden rows below 224.
- Not acted on: the Game 2 voice-clip note (for Saraba only).
- Next: nothing pending.

## 1.1.3 published (2026-11-30): ending staff credits in English
- Finished: END00's burned-in credits (17 brush-stroke cards + the scrolling list) subtitled in English on a black
  box (script/credits_en.json; moviesubs "[box]"). Code block 24 -> 26 KB. Checked in Redux: the whole ending on a
  test disc and on the Rev 1 release disc; the first real battle and scn_b08d still run (heap ~500 KB free above
  its top). Delta Patcher: both patches give identical discs (rev0 583ff6d7..., Rev 1 561359dc...); downloads
  verified. https://github.com/shadwolf-labs/yamato1-psx1-en/releases/tag/v1.1.3. Play/ holds 1.1.3.
- Learned: the early movie survey missed END00's credits; exepatch's free room must count the .space buffers.
  Movie test poke window moved (YM_POKEFROM=1200). deltapatcher_test.ps1 hung when the result dialog was closed
  before it was read; it now stops when Delta Patcher exits.
- Names only the user (or a Japanese speaker) can confirm, best-guess readings: Keitora (啓乕), Kazutomo Hara,
  Shinofuji, Hinata, Hiroki Shiroma, Bansui Hirota, Hanma, Tsuyoshi Hondate, Ikiro Tanaka, Mikito Someya,
  Masaaki Kayumi, Yoshiaki Seo, Azumi Nishimura (Japanese in work/credits_ja.json).
- Clean-up (user OK): 1.1.1/1.1.2 patches, test captures, Rev 1 check disc, logs, scratch files deleted.
- Next: nothing pending.

## 2026-12-16: "Text speed: Fast" bug (from a player's YouTube video, screenshots in wth/)
- Found: with Options > Text speed = Fast, the text after each "continue" mark in long messages came out as one
  letter per 16-px cell with no spaces, cut off at the box edge (e.g. Okita in scn_b08d). The game re-lays out
  the rest of a message at 16 px per character when Fast clears the box; our one-letter-per-record messages
  (8 px apart) don't survive that. 442 messages in 222 files were affected in 1.1.3 (all releases since 1.0).
  Slow (the default, used in all earlier tests) was fine. Details in NOTES.md.
- Fixed: two instructions in the game's re-layout (exepatch.py): it now sets only the line height and keeps our
  letter positions. Checked in Redux with Fast: scn_b08d and scn_a06 (Starsha's long message) clean, Rev 1
  scn_b08d clean; Slow unchanged. Test discs test_lng2 (original release) and test_r1lng2 (Rev 1).
- New test plan tools/redux/plans/optscene.lua (sets title options, then jumps to a scene).
- Learned: always test text with both text speeds. Seen but not changed: the last letter of a full 28-letter line
  can sit under the "continue" arrow (e.g. "too." in scn_b08d), same in every version and both speeds.
- Needs the user: OK to publish 1.1.4 (both versions) with this fix.

## 1.1.4 published (2026-12-17): Text speed "Fast" fix
- Both versions built with tools/release.py; Delta Patcher 3.1.6 gives discs identical to the builds (rev0 md5
  bdfa0892..., Rev 1 7d8b3463...). Release disc boots in Redux, options set to Fast, NEW GAME starts.
  https://github.com/shadwolf-labs/yamato1-psx1-en/releases/tag/v1.1.4 (downloads verified by md5).
- Learned: gh release create treats "[...]" in file names as a pattern; upload copies with dotted names.
- Play/ holds 1.1.4 (1.1.3 still there until the user OKs removing it).
- Needs the user: OK to delete Play/ 1.1.3, the 1.1.3 patches in work/release, test_lng2/test_r1lng2, check_rev1.bin
  and the Delta Patcher copies in captures/dp_rev0, dp_rev1 (~3.5 GB).
