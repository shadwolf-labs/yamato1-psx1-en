# Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar (PS1, Japan, SLPS-01900) - English translation notes

Translation only (not a port), done the same way as the PC Engine Yamato (../Uchuu Senkan Yamato).
Original disc: `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan).bin/.cue` - one MODE2 track, read-only, never modified.
md5 of .bin: 946e26166319fe14db27ac784ebba119. Game is © Bandai 1999 (title screen).

## Test tools (checked 2026-11-27)
- PCSX-Redux, headless: `python -I tools/redux.py PLAN.lua captures/NAME [--state X.sstate] [--disc X.cue] [--bios us]`.
  Plans (tools/redux/plans/*.lua, format in tools/redux/drive.lua): press buttons, `shot` (PNG), `dump` (RAM + VRAM),
  `peek` (print memory), `state` (save state, gzip, loads in the Redux GUI), `bp` (breakpoint log; set
  `YM_REDUX_ARGS="-interpreter -debugger"`). About 4x real time.
  - Redux + Japanese BIOS SCPH1000 hangs on the Sony logo. Use `--bios us` (SCPH1001) in Redux; the font is the
    same in every BIOS. DuckStation uses SCPH1000 and boots fine.
  - Checked: boot to title (180 s), NEW GAME into the first scene, save state at 30 s reloaded with identical
    memory at $8016919C, breakpoints fire (exec and read).
  - States: captures/newgame/title.sstate (title screen), n08 (prologue captions), n20, n40 (first bridge scene).
- DuckStation (GUI, window opens): `powershell -File tools\ds_run.ps1 -Out captures\X -Steps "wait:50","shot:t50"`
  (copied from Space Griffon; keys in tools\ds_keys.ps1). Checked: boots with SCPH1000, opening movie plays.
- Shared installs in ../Space Griffon/tools/ext (pcsx-redux, duckstation + BIOS, ffmpeg, ghidra_12.1.4 with
  ghidra_psx_ldr, JDK). Paths in tools/paths.py.
- Whisper: ../SubtitleEdit-Windows-x64/SpeechToText/Purfview-Faster-Whisper-XXL/faster-whisper-xxl.exe, model
  large-v2, `--language Japanese --vad_filter False --compute_type float32` (float16 crashes on this GPU).
- Python: tools run with `python -X utf8 -I` (Japanese output). Pillow is only visible without -I (tools/sheet.py).

## Disc
- SYSTEM.CNF boots SLPS_019.00 (PS-X EXE, loads at $8010E800, entry $8017C70C).
- The program opens every file BY NAME (`\DATA00.DAT` .. `\DATA13.DAT`, `\A\A3.STR` ..., table at program
  offset $7CD72), so a rebuilt disc may move files.
- Files inside the DATxx archives are addressed as (archive number u32, sector u16, sector count u16) followed by
  the developer's file name (`j:\sound\se_a01.vb`). These entries sit in tables in DATA00/02/03/05/12, the program
  and inside scene scripts. tools/msgscan.py and the snippets in docs/progress.md list them.
- 45 STR movies (not 60): A3 A8 B2 B3 B6 B7_1 B12 B14 B16 C2 C8_1 C8_2 C21 C22 C24D E8 E12 E19 F5F F9 F10 F13 F17
  F18C F22 G3 G5 G10 G11_1-4 G15 G16 G16B G18 G19 G20 G23_1-3, OPEN00, END00, WARP, LOGO. 320x224, 15 fps, MDEC +
  XA 37.8 kHz mono. LOGO.STR is plain 2048-byte sectors (no sound). ZZZZ3MIN.BIN = 27 MB padding at the end.
- work/disc = every file extracted (STR/XA as raw 2352-byte sectors, ffmpeg's psxstr reads them).

## Text records (corrected 2026-11-27; the old notes had the fields shifted by 2)
Each character is a 16-byte record, little-endian:

    +0 u16 flags   $01 character, $11 character starting a new line, $31 new line after a WAIT (the game
                   waits for a button; it does NOT clear the box), $FFFF = end of message (4 bytes: FFFF 0000)
    +2 u16 Shift-JIS code
    +4 s16 x, +6 s16 y   pixel position inside the box (16 px steps; 24 px line spacing in the prologue crawl)
    +8 u8 u, +9 u8 v     filled in AT RUN TIME with the glyph's cell in the font cache (0 on disc)
    +10 u16 $3A67        always (CLUT/texture page; $3A66 in 20 records)
    +12 u16 w, +14 u16 h always 15, 15

- tools/msgscan.py: 4,949 messages / 172,766 character records; 4,167 different messages with 158,514 characters.
  DATA05 4,193 messages (story, bridge, battle talk), DATA00 690 (menus/system/battle), DATA03 27, DATA02 26,
  DATA12 13. Longest message 569 records (Starsha's message, 31 lines).
- Lines are up to 18 characters (x 0..272). A box with a portrait shows 4 lines of ~14 characters; the box is a
  4-line window that scrolls up as lines are added (checked in the emulator).
- "Many lines have a katakana twin": NOT confirmed. Only 26 different messages are katakana-only (the Analyzer's
  robot voice, e.g. ジツニ、キレイデス。). The old line-based count double-counted.
- Location/date captions in scenes (西暦2119年8月21日, 冥王星宙域S−16, 地球連合第32日本艦隊) are PICTURES, not text.
  The title menu (NEW GAME/LOAD GAME/OPTION) and Yes/No are already English pictures.

## How a message is drawn
- $80123xxx reads the message (breakpoint on a read of the record); $80124514 walks the records;
  $80124BF0(sjis, &record+8) draws one character:
  - Font cache: 144 cells (16 x 9 grid) of 16x15 pixels, 4-bit, in VRAM at x=960.. (halfword units), y=row*15.
    Table at $801F8D28: per cell {u16 sjis, u16 use count}. A code already in the cache is reused (count+1).
  - New code: $80168A8C -> BIOS Krom2RawAdd ($8016919C, B(51h)) gives the 16x15 1-bit glyph, $80124960 makes it
    4-bit, LoadImage to the cell. u/v of the cell are written into the record (+8/+9).
- So the font is keyed by a 16-bit code. Plan: codes below $8140 are never valid Shift-JIS; an English code
  = two ASCII letters (e.g. $4865 "He"), and a small hook in front of Krom2RawAdd builds that 16x15 cell from
  an 8-pixel-wide font. Same idea as the PC Engine narrow font (2 letters per 16-px cell): about 36 letters per
  full line, ~28 with a portrait. Spaces at pair boundaries cost nothing (records carry their own x).
  Cache size (144) vs. two boxes on screen: watch it when testing.

## Where the text is in memory
- Scene scripts (`scn_a01.dat` ...): 254 of them start at sector boundaries in DATA05 (first word = size, then
  bytecode $0B09 ...). They are listed by name in a master table (DATA03 $15BCC) and referenced from other scripts.
- The script is loaded whole into a heap block and messages are read in place: scn_a01 (DATA05 $9000, $D048
  bytes) sits at $8003283C during the prologue; message 1 at $8003C8F8 = script + $A0BC.
- Messages are found through a table of offsets (relative to the script start) placed before them
  (e.g. 22 entries at DATA05 $13074). 2,696 of DATA05's messages were matched to such a table; the other 1,497
  are in scripts whose header my scanner does not recognise yet (to map in milestone 2).
- Heap ($80147A9C allocates; globals $80194860 limit, $80194868 top, $8019486C first block; block header 12 bytes:
  next, previous, size in words with bit 31 = in use). It grows upwards from $80010000; the limit is $8010E740.
  In the first scenes the top is at $8004C000-$8006C000, i.e. ~650 KB never used. Battles not measured yet.

## Building a translated disc (milestones 1-3, checked 2026-11-27)
    python -X utf8 -I tools/catalog.py        # work/catalog.json: every message (id = file:offset)
    python -X utf8 -I tools/build.py NAME     # script/en/*.json -> test_NAME/Yamato_NAME.cue (~40 s)
    python -X utf8 tools/export_script.py     # script/Yamato_script.xlsx (not in git: holds the Japanese)
- build.py: word-wraps English (28 letters per line, 36 in wide boxes; "|" = wait for button, "
" = new line,
  a wait is added every 4 lines), places each message in place or after the end of its file with its pointer
  changed (all 4,193 DATA05 messages, DATA02 and DATA12 have exactly one pointer; 321 menu messages in
  DATA00/DATA03 have none and must fit in place), rebuilds the archives (dat05.py: pieces re-laid out, every
  (archive, sector, count) reference in every file updated), patches the program (exepatch.py) and writes the
  disc (build_disc.py: files that grew go into the ZZZZ3MIN.BIN padding, directory updated, EDC/ECC rebuilt).
- Program patch: 16 KB loaded at $8010A800 (EXE header base lowered, heap shortened to end there);
  $80168A8C (Krom2RawAdd wrapper) jumps to our GLYPH: codes below $8140 = two ASCII letters drawn from the
  8x15 font (tools/font8.py, DejaVu Sans Mono Bold).
- DATA05 map (tools/refs.py): 524 referenced pieces, no overlaps, 3 unreferenced sectors.
- A script file = size word + bytecode, then a resource table (archive, sector, count, name); our moved
  messages go after the last non-zero byte.

## Scene jumps (test discs only, milestone 4)
- Scene scripts are loaded by a script command (function $8011B2BC): malloc(s3 bytes) at $8011B480, then
  loader $8014C40C(buffer, file-table entry $8018AD70 + s4*24, sector s5, bytes s3). CdIntToPos = $8016BB68.
- Test builds replace that malloc call with JUMPHOOK: if the 16-bit number at $8010E7FC is not 0 and the scene
  being loaded is scn_a01 (only NEW GAME loads it), s5/s3 are taken from a table of all 513 scn_* files
  (sorted by name: docs/scenes.md). build.py --start scn_xxx stores the number on the disc; a Gameshark code
  `8010E7FC 00NN` can set it in any emulator. Release builds (--release) leave this out.
- Checked (test_m4b, Redux): NEW GAME goes straight into scn_a03.
- R3000 load delay: the instruction right after a load sees the OLD register value (real hardware and Redux).
  tools/mipsasm.py now refuses code that uses a register in the slot after loading it.

## Pictures with Japanese text (milestone 5)
- .vrm files = chunk lists loaded into video memory (tools/vrm.py: $1B image x,y,w,h,offset; $1C palette
  row,colours,offset; $16 separator). Images may be 4- or 8-bit; check by decoding both ways.
- Title (DATA00 sector 1782, menu\TAITORU.vrm): subtitle 遥かなる星イスカンダル = 120x24 at rows 224-247 of the
  8-bit image at VRAM (2,260), drawn as six 4-row shimmer slices at screen (137,90) (tools/titlelogo.py).
- Title credit (tools/titlecredit.py, exepatch CREDHOOK): the game's sprite routine adds commands with
  AddPrim $8016924C (call at $80157C08). When the command is the subtitle's first slice (u4 v228 clut $39D1),
  we upload a 208x12 4-bit bitmap + palette to VRAM (768,480)/(768,496) with LoadImage $80166094 and add a
  textured quad at screen (56,207). Two copies of the quad, used in turn (double-buffered lists).
- Prologue captions (DATA11 sector 241, pro\A01A.vrm, 8-bit 216x224 image at VRAM (640,256)): 5 lines, each a
  box with its own palette; background/letter indices differ per line (tools/captions.py SHEETS).
- Checked (test_m5c): title subtitle + credit; all five prologue captions in English, fading as before.

## Glyph cache limit (found 2026-11-27, scene a06)
- The 144-cell cache only frees a code when the message that uses it is closed. Japanese reuses kana, but a long
  English message in 2-letter mode can need 150+ different codes: the extra letters came out as garbage.
- build.py: a message with more than PAIR_LIMIT (60) different pair codes is written one letter per record
  (code = letter, space; 8 px apart, drawn 8 px wide): under 100 codes possible. 169 messages so far.
  Checked (test_rvB2): Starsha's 13-wait message in scn_a06 clean to the end.
- Empty lines get one blank record (keeps the line / wait marker).

## Memory check with chapters A-D in English (test_rvC1, 2026-11-27)
- DATA05 grew from 7,090 to 7,646 sectors. Largest script: scn_b08d 90 KB -> 145 KB.
- During scn_b08d (jump 21): heap top $80065BCC (limit $8010A740: ~660 KB free); highest heap byte ever written
  $800D60A8 (from the opening movie): ~209 KB at the top never used. Battles still to measure.

## Room for English (estimate)
- Text is 2.5 MB of the 8.6 MB of scripts (29%). Each script's last sector has ~1 KB spare on average.
- With 2 letters per record, English needs about as many records as the Japanese (typical 2-3 English letters
  per Japanese character), perhaps +10-40% in places.
- Memory: fine in the scenes measured (650 KB free). Disc: longer scripts can be appended at the end of their
  script (repointing the message table) and DATA05 rebuilt with all (archive, sector, count) references updated;
  the disc can be rebuilt because files are found by name. To confirm in milestones 2-3.

## Voices (survey in work/audio/SUMMARY.md, Japanese transcripts work/audio/*/NAME.ja.srt)
- 17 movies have speech, 5.6 min in all: A8 C8_1 C22 E8 E19 F5F F13 G10 G11_2 G11_3 G11_4 G15 G16B G18 G19 G20
  G23_1 (G15, G19, G11_3, G11_4, G23_1 are the long ones, 36-50 s of speech each). B14 has only a shout ("Wow!").
- Songs (no lyric subtitles): OPEN00 (opening theme), END00 (ending "Makka na Scarf").
- No Japanese captions burned into the movies (sampled one frame per 5 s).
- XA/ALL.STR: 8 channels, one 5-15 s voice clip each = character voice messages (Analyzer, Mamoru, Yuki, Okita,
  Starsha ...). XA/STAR.STR: 1 channel, 67 s, Starsha's message to Earth (1 audio sector in 16; the rest is data,
  probably the game's own text/animation stream). 1.9 min of in-game voice in all. Where they play: to find.
- Whisper mishears names (五代=古代, サラダ=真田, 起きた=沖田, 進む=進); transcripts need checking by ear.

## Subtitling movies: options
1. Draw subtitles during playback (recommended): hook the game's movie player and draw our text, timed by the
   movie's own frame counter (no drift). Sharp text, video untouched. Needs the player code found (next step)
   and CPU/VRAM room checked during playback.
2. Re-encode the movie frames with the text burned in (e.g. jPSXdec's frame replace). No code, but every changed
   frame must fit the same disc space, so text and picture get blurrier; 17 movies to re-encode.
3. Mix: 1 for all, 2 only for a movie where 1 proves impossible.

## Open questions
- Script header variants (the 1,497 unmatched DATA05 messages), DATA00 menu text layout and where it is loaded.
- Peak heap use in battles / the movie player; how STAR.STR and ALL.STR are played and whether the game shows text.
- The movie player code and its spare CPU time.

## Disc space (2026-11-27)
- With every story scene in English, DATA05 would grow 7090 -> 8178 sectors and DATA02 by 2 sectors. A grown file
  moves whole into ZZZZ3MIN.BIN (13500 sectors), so DATA02 (10283) + DATA05 didn't fit.
- Fix in build.py: free space inside each script (old spot of a message that moved, unused space after a message
  that shrank; every message has exactly one pointer, checked) is reused for grown messages, smallest fitting hole
  first, before anything goes after the script. DATA05 now 7723 sectors; DATA02 stays 10283 (scn_hd08 line shortened
  by a few letters to keep its piece at 5 sectors). Rule: DATA02 must not grow, or it no longer fits with DATA05.
- Verified on screen in Redux (test_rvH1): scn_h03f (Korsak), scn_h10c (Dessler).

## Text inside pictures (2026-11-28)
- tools/vrmsurvey.py FOLDER OUT: contact sheets of every distinct .vrm image (4-bit grey view) to spot Japanese.
  Folders: menu, space (planets, no text), pro (scenes + bridge menus), battle, model, pmap, effe.
- Bridge command menus are 4-bit textures at video memory (384,256): pro\SC00c.vrm (weapons/auto fire),
  sc00d.vrm image 2 (steering), SC00e.vrm (warp). White (15) letters on transparent (0); each label is a sprite.
  Ground combat: pro\SC98.vrm image 2 (legends), menu\menu01.vrm (soldier classes). tools/uitext.py redraws them.
- The game cuts some labels into pieces: SC98 [選択][・][解除] = x 99-128 / 129-142 / 143-170 plus [全]
  (156-171, y 192-203); "select/deselect" = 選択+・+解除, "select all / deselect all" = 全+選択+・+全+選択+解除.
  Measured with a ruler test disc (hex digit per 16-pixel cell + ticks every 4 px drawn into the texture).
- Captions below row 224 of 8-bit pictures: tools/capfind.py lists all 26 boxes (box 16, letters 15 or 0).
  sc20 has two boxes side by side; sc32's second caption runs into the next image (x512 -> x640), so it is
  rendered once and cut (captions.SPLITS); SC52 is dark letters (16) on a grey box (17).
- pmap\H00-H14.vrm image 1 (448,256): crew profile cards (sketch + 4-6 lines of Japanese bio). Loaded by
  scn_b01b/b01c/d17/d57/e09/f29/g30/g48 and a table in DATA04, but not seen on screen yet (not in b01b).
- The bridge menus are not drawn with the BIOS font or font\font0.fnt (16x14 4-bit, 877 glyphs, loaded at
  $80010018; inverting it changed nothing on the bridge). What uses font0 is unknown.

## Movie subtitles (2026-11-28) - tools/moviesubs.py
- Movie player $80146574: 24-bit MDEC frames (320x224, buffers at VRAM x 0 / 480 units, y 8), decoded in 16-pixel
  strips; a DMA callback uploads each strip with LoadImage (`jal` at $80146C98, rect at sp+0x10, pixels a1,
  48 bytes per row). Main loop per frame: ... DrawSync, `jal $8014A61C` at $8014685C, PutDispEnv, VSync.
  0x234($gp) = file number of the movie (index in the program's 24-byte file table: DATA00..13, A3 = 14 ...
  C22 = 27, OPEN00 = 58), 0x238($gp) = its frame count, 0x230($gp) = end flag.
- Text can't be drawn with the GPU (24-bit picture), so it is written into the strip pixels before each upload,
  from a 320x32 2-bit mask (white letters + black outline) rendered when the subtitle changes.
- Verified (Redux): test lines on OPEN00 appear/disappear on time, two lines, outline, playback unaffected.
- Bug met: unaligned word read of the 2nd movie's list (address error -> hang). Lists are now .align 2.
- Any movie can be checked without playing to it: tools/redux/plans/movie.lua (YM_MOVIE = file number,
  YM_FRAMES = length) overwrites the opening movie's number/length ($gp = $80194618: +0x234/+0x238) just before
  it starts. Checked this way: C22 (27) and G10 (43), subtitles in step with the speakers.

## Release patch (2026-11-28) - tools/release.py
- Builds the disc without test hooks, makes an xdelta3-compatible VCDIFF patch (tools/vcdiff.py, from the PC Engine
  project) and checks it by applying it to the original. 16-sector windows; a window whose data moved takes its
  source from where that data was on the original; blanked areas copy from an all-zero area. 8.2 MB.
- Original .bin md5 946e26166319fe14db27ac784ebba119 (the file in this folder; compare with Redump before release).
- Crew profile cards (attract demo, ~200-330 s after boot with no input): pmap\H00-H11 (DATA01), one per crew
  member; bio = two blocks shown by two sprites (line starts / line endings). tools/cards.py redraws block 1 in
  English and erases the rest. H12X holds Sado's and the Analyzer's cards (whole lines, left-aligned).
  Card palette: grey ramp drawn additively, 15 = black (nothing), 14 = brightest.
- Starsha's message (XA\STAR.STR) plays over the title screen by itself (title.dat command 45 00 1D); the attract
  demo starts when it ends. title.dat also plays a random ALL.STR clip (channel 0-7, lengths table at 0x1E0).

## Title-screen voice subtitles (2026-11-28) - tools/moviesubs.py
- Script command 0x45 = play XA voice (handler $8014C0E4; command table at $8018B3B0, entry 0x45 at $8018B4C4):
  45 00 FILE LEN CH (mode 0 = start; bytes >= $80 are variables). title.dat: 45 00 1D (STAR.STR, Starsha) when
  the title appears; 45 00 1E a6 a7 = ALL.STR random channel a7 (0-7) with length a6 from the table at +0x1E0.
- VOICEHOOK (pointer swapped in the command table) picks the subtitle list (key 29 = STAR, 100 + n = ALL.STR
  channel n) and switches TITLEON on; TITLESUB (called from the title credit hook, once per title frame; the title
  runs at 30 frames a second, so a subtitle tick every 2 frames) renders with the movie renderer (centre 128),
  converts the 2-bit mask to a 4-bit 256x32 texture at video memory (832,480), palette (768,497), and adds a sprite
  at screen (32,4) in the title's front drawing-list entry (credit hook entry + 4; -4 is the back).
- The code block below the program is now 24 KB (heap 8 KB smaller).
- Weapon menu: only 7 names exist as pictures (SC00c); the other weapons of the 12 must be drawn another way
  (font0.fnt?). Needs a late-game battle to check.

## Rev 1 (2026-11-28)
- Redump: (Japan) (Rev 1), also SLPS-03234. Built with YM_VER=rev1 (tools/paths.py): its own extracted files
  (work/disc_rev1), catalogue (work/catalog_rev1.json) and program addresses (tools/reloc.py: rev0 code address
  -> Rev 1 by matching 16 instructions with address fields masked; 98% of the code is the same, shifted).
- Rev 1 program loads at $8010DF00 (rev0 $8010E800); gp $80194654 (rev0 $80194618); movie number at gp+0x238.
  Jump-number address for test discs $8010DEFC; title menu input accepted a few seconds later (YM_T0=134).
- Text: Rev 1 fixes typos (犯し->侵し, なるしょう->なるでしょう, 森サン->雪サン in the Analyzer's farewell, page break in
  Sanada's f15 line), adds an order in scn_f20 and a new file hbc_warn.dat (DATA13, ground-combat SELECT tip),
  blanks the scn_Z* death-cry files, renames scn_p00 to sc41c. English for Rev 1-only lines: script/en_rev1.json;
  all other lines take the English of the same Japanese text (tools/build.py load_en_rev1).
- Pictures: all identical to rev0 except A01A.vrm (prologue caption, 2119 -> 2199); tools address pictures by
  original-release position, translated with refs.locate().

## Open items researched (2026-11-29)
- Answering-machine clips (ALL.STR): title.dat (DATA00 sector 0) +0x144 `09 01 03 00 00000800 -> 0x1F0` = call
  Starsha's block if flag group 3 bit 0x80000 is clear, +0x150 the same with 01 = call the random ALL.STR block
  (0x204) if set. Script command 09 MODE GROUP POLARITY MASK TARGET tests the global flags at $80194AE0 + 4*group
  (MODE 0 jump, 1 call; POLARITY 0 = bit clear); command 07 OP GROUP 00 VALUE: OP 3 OR / 4 AND / 5 XOR on the same
  table (OP 0-2 per object at $801E1568, 6-8 at $801E1548). The only script setting group 3 bit 0x80000 is
  lm08scn.dat (DATA03 sector 70, +0x298C), the chapter G controller, in its last block after the final scenes =
  game cleared. So after the ending the title plays a random crew message instead of Starsha's. Verified: with the
  bit forced on, the title played ALL channel 2 (Mamoru) with its English subtitles.
- Weapon list: pro\SC00c.vrm (7 names as pictures) is loaded only by scn_b01d (bridge tutorial). Real battles:
  main.dat -> sail.dat -> m01.dat -> fire_at.dat / fire_mn.dat, whose weapon list is ordinary text records
  (12 weapons + 全砲門 "All guns"), all in the catalogue and translated. Not seen on screen in a real battle yet.
- Ground-combat party screen (hbc_sel.dat, DATA03 sector 0): the crew/class list is 17 record lists drawn with
  fontont0.fnt (records with flags 0: code = font0 byte offset / 4, glyph = code / 28, loaded at $80010018;
  routine $80124514, glyph upload $801247FC). Table of 17 file offsets at +0x3DB4 (Rev 1 +0x3E78). Not in the text
  catalogue. tools/hbcnames.py rewrites them as English pair records (flags 1, the font hook draws them) in the
  same space. Verified on screen (scrolling list, all 17 entries).
- Test discs: YM_EXTRAJUMP="arc:sector:count,..." adds jump targets in other archives after the 513 scenes
  (514 = hbc_sel with "3:0:9"). Entering the party screen this way shows it but party members cannot be chosen,
  the party itself can't be picked. The SC98 hints are in the ground-combat tutorial scn_b15a (jump 33):
  を押しながら = three vertical pieces laid side by side (overlapping ~4 px), 選択ワク before "Up/Down".

## Real space battles and the font0 lists (2026-11-29)
- Reaching a battle on a test disc: lm00scn.dat (DATA03 sector 35, chapter A/B controller) runs each step as
  `10 00 9e 00 ENTRY` (ENTRY = offset of an (arc, sector, count, name) entry in lm00scn), `1d 02 9e 00` (load),
  `0e 00 00 00 MODE` (run): MODE 0 = scene (scn_*), 2 = battle (st_* = battle setup script), 1 = after-battle
  (end_*). st_b08 = the first real battle (after scn_b08; entry 42e8). build.py YM_BATTLE=42e8 copies that block
  to the start of lm00scn; YM_EXTRAJUMP="3:35:10" makes jump 514 run lm00scn, i.e. NEW GAME -> the battle.
  It asks "Starting the steering tutorial? Yes/No" first (UP + CIRCLE = No). Running st_b08 as a scene only plays
  the battle's intro. main.dat is code (an overlay), not a script: jumping to it crashes.
- In a real battle the bridge menus are NOT the tutorial's pictures (SC00c etc.): seat panels, ring sub-menus,
  weapon list, repair, production, crew move, star-map info and fighter formations are font0 record lists
  (flags 0, code = font0 offset / 4) inside the battle overlays in DATA00 (fire_mn/at, repair, change, cm,
  navi_at0-8 / navi_wp0-8, icu, bt_sally, product, cmove, unlock, op_fire, m00-m17 ...): 981 lists, 258 distinct
  strings. Not in the catalogue, so all still Japanese in release 1.0.2. tools/font0.py decodes them (glyph table
  transcribed from font0.fnt; glyph 555 = "cm") -> work/font0_lists.txt. hbc_sel's 17 lists (DATA03) are done.

## Battle screens in English (2026-11-29) - tools/battleui.py, script/battleui_en.json
- Each font0 list is split into pieces (runs on one line); each piece is looked up in battleui_en.json and
  written as English pair records (flags 1/0x11, like hbcnames). Letters the 8-px font lacks (▶ ∞ α Ω β, the
  two button icons) stay font0 records. Pair records (16 px per 2 letters) work with the game's own centring
  of seat labels and name plates.
- Lists are reached through u32 file offsets in tables next to them (one pointer each; product.dat has one
  stray match in picture data, ignored). Lists with no pointer (repair/product counters, all of unlock.dat,
  a stale copy) must fit in place.
- Files must not change size: a test with grown navi files sat on a black screen after "Now Loading". All
  movable lists are repacked into their own old space + the zero tail up to the file's sector count, identical
  lists stored once (the 280 copies of the empty star-map panel). Every file now fits.
- Widths measured on screen: seat tab 12 letters, crew plate (name/title) ~21, ring sub-menu 12, weapon /
  repair list 11 (the cursor arrow covers a 12th), weapon description 20, "Ammo/ Dmg/ Cond/" labels 5,
  star-map panel 17 centred; its "label number" rows are right-aligned to x 134 (panel edge), the picture
  ends at x 64.
- Test discs: YM_BATTLE=b08 + YM_EXTRAJUMP="3:35:10", jump 514, title menu YM_T0=145 (Rev 1: 150 and
  YM_JUMPADDR=0x8010DEFC), then UP + CIRCLE ("No" to the steering tutorial); the battle appears ~15 s later.
  tools/redux/plans/keys.lua drives menus from a save state (YM_KEYS). The ring remembers the last crew member.
- The steering tutorial's prompt and Steer Ship's MOVE / ABOVE / BELOW / NAVIGATION are English pictures already.
- Not reachable in the first battle (greyed out): Move Crew, production, sick-bay treatment, fighter orders.

## Reaching the later battle screens for real (2026-11-29, debugger)
- Method: Redux with -debugger, breakpoint on the script dispatcher $801110A0 (a0 = script object, a1 = command)
  while a menu opens, then keep only the commands inside the menu file (found in a RAM dump by its bytes). This
  shows exactly which test greys an item. keys.lua: "bp ADDR MAX [reg]", "poke", "or", "dump".
- Script tests: cmd 09 = global flags $80194AE0+4*g; cmd 28 = table $801E1548+4*g; cmd 08 = per-object table
  $801E1568+4*(g + object index at object+4); cmd 0d = game variable $80196EF0+2*n; cmd 0c = script variable.
- $801E1548 word 0 in the first (tutorial) battle = 0x87FFF000: bit 31 hides Kato's "Launch", bits 0x1000..
  0x4000000 (one per crew, Okita 0x1000, Kodai 0x2000 ... Kato 0x800000, Sado 0x1000000) grey that person's
  Move Crew. Writing 0 unlocks both.
- Crew table $801E4CA0, 16 bytes each (Kodai first): +0 seat, +2 state, +4 HP, +6 max HP. Seats 0-14 are the
  posts in cm.dat order; 0x0F Ground Team, 0x10 Launched, 0x11 In Treatment, 0x12 Event (the ring shows the word).
- Treatment (m12) is enabled when game variable 3 ($80196EF6, patients) != 0; the patient list (icu.dat, cmd
  0x54 mode 1) reads a bit mask per crew at $801E8376.
- Fighter orders: "Attack" needs bit 0x2000 in the fighter group's object flags (Black Tigers $801E1644, Cosmo
  Zero $801E16E4 in this state). L1/L2 switch between fighter view and Yamato view.
- op_fire.dat = the weapon name under the aiming display of Manual Fire.
- Seen on screen this way: Launch, Black Tiger launch lines, fighter orders, all formation names, Nearest Foe /
  Pick Target (both fighter files), Cosmo Zero launch and orders, the four status words, Move Crew with "Move ▶"
  titles, Treatment patient list and its question, the aiming label. (Production was seen earlier via YM_SWAP.)

- Title crew messages: tools/redux/plans/allclip.lua patches the title script in memory (random range 8 -> 1, length
  table slot 0 = length of YM_CLIP, play command channel = YM_CLIP) and keeps the cleared bit set. All 8 checked.

## Ending staff credits (END00, 2026-11-30)
- END00 (file 59, 2804 frames) has the staff credits burned in (the earlier "no captions in movies" sampling
  missed them): 0-80 s brush-stroke cards (staff, then the voice cast with character names), 81-168 s a
  scrolling list at 1.533 px per frame (11.5 px per 7.5 frames), last line gone by frame ~2525.
- English: script/credits_en.json [start s, end s, English] (Japanese beside it in work/credits_ja.json); movietime.py adds it to movies.json with
  the "[box]" prefix. moviesubs: text starting with byte 1 + half width gets every undrawn mask pixel in the
  text's rows (from one row above) and width set to black (BOXHW/BOXY0, after the outline pass).
- Scroll timing: a line at y in the stitched scroll (median of the 2-per-second frames, frame i = t*2) is at
  screen row y + 4 - (f/7.5 - 161) * 11.5 at movie frame f (checked against 3 frames, within 4 px). English
  shows from row 175 (just above the box) until the next group gets there.
- Code block now 26 KB (RESERVE 0x6800). Size check: exepatch's assert counts the .space buffers (MASK, TBUF);
  trailing zeros are not free room.
- movie.lua: YM_POKEFROM=1200 was needed on the 26 KB test disc (the opening started before frame 2330);
  YM_SHOTSTEP sets the screenshot interval.

## Text speed "Fast" re-lays out messages (found 2026-12-16 from a player's video)
- Options "Text speed": Slow (default) scrolls the 4-line box at a wait; Fast clears the box instead, and the
  routine that does it ($80123F00, loop $80123FD0) frees the shown glyphs, then REWRITES x/y of every remaining
  record of the message: x = 16 per record, y = 16 per line (flag 0x10 starts a line). Japanese and our pair
  records are 16 px apart anyway, so only one-letter-per-record messages (8 px) broke: letters 16 px apart, no
  spaces, lines cut by the box (442 messages with waits in 222 files in 1.1.3). Also a pair message with a
  skipped "  " record or "{@N}" columns would shift (3 such messages).
- Fix (exepatch): $8012401C lw v0,0x20(sp) -> lhu v0,0x22(sp); $80124024 sw v0,4(a3) -> sh v0,6(a3): the game
  sets only y, our x stays. Checked in Redux with Fast: scn_b08d (Okita) and scn_a06 (Starsha) clean; Slow unchanged.
- Test plan tools/redux/plans/optscene.lua: change title options (default: Text speed -> Fast), then a scene jump.
  Test everything text-related with BOTH text speeds.
