# Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar (PlayStation) — English Translation

An English fan translation of *Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar* (宇宙戦艦ヤマト 遥かなる星イスカンダル,
Bandai, 1999, SLPS-01900) for the Sony PlayStation, by **shadwolf-labs**.

**Also known as:** Space Battleship Yamato: Distant Star Iscandar, Star Blazers. **Platform:** PlayStation (PS1 / PSX).

**Current version: 1.1.4** (17 December 2026). Download it from [Releases](../../releases/latest).

## Screenshots

![Starsha's message subtitled on the title screen](screenshots/title_starsha.png)
![A movie with English subtitles](screenshots/movie_subtitles.png)

![In-game dialogue](screenshots/dialogue.png)
![The auto-fire weapon menu](screenshots/bridge_menu.png)
![A crew profile card from the attract demo](screenshots/crew_card.png)

## Translated

- All dialogue in every chapter, the bridge, battle and ground-combat messages, enemy scans and crew lines
- Menus: options, save/load, sick bay, repairs, damage reports, star-map area messages, tutorials
- Battle and bridge screens: crew ring and seat panels, all command menus, the 12-weapon list with ammo and
  damage, repairs, production, crew moves, fighter orders and formations, and the star-map data panels
- Tutorial menu pictures and ground-combat legends (redrawn pictures), the ground-combat party list
  (crew names and soldier types)
- Scene captions (dates and places) and the crew profile cards in the attract demo
- Title subtitle "The Faraway Planet Iscandar" and credit line
- English subtitles for all 17 voiced movies and for Starsha's message on the title screen
  (songs are not subtitled)
- The ending's staff credits (drawn into the movie) in English: each card and the scrolling list, on a black box

Names follow the Japanese original (Kodai, Okita, Gamilas ...); Dessler and the "Cosmo DNA" follow the
Star Blazers dub. Every name is the same wherever it appears (dialogue, menus, battle screens); the list is
in [`docs/GLOSSARY.md`](docs/GLOSSARY.md). Small screens use short forms of a few names (e.g. "Combat Cmd.").

## Patching

There is one patch for each Redump dump of the game; each translates that version.

| Your copy (Redump) | Patch |
|---|---|
| `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan).bin` (original release, SLPS-01900) | `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan) [English 1.1.4].xdelta` |
| `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan) (Rev 1).bin` (Rev 1, SLPS-01900 / SLPS-03234) | `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan) (Rev 1) [English 1.1.4].xdelta` |

Apply the patch to the `.bin` with [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher) or another
xdelta patcher, and keep your `.cue` next to the patched `.bin`.
The patch refuses a file that is not the right dump.

Checksums of the `.bin` before patching (Redump):

| Dump | Size | CRC32 | MD5 | SHA-1 |
|---|---|---|---|---|
| (Japan) | 701,912,064 | A9E15BBB | 946e26166319fe14db27ac784ebba119 | e6fff3ba0b6793239d7bacfd8566d9678afba30c |
| (Japan) (Rev 1) | 701,606,304 | 1A89BBD5 | 6a90f1721c6176d42c6a3ac35f5d538d | 0a0ab98b2bebad452d69e93dcfbc80a4ad4933c8 |

After patching: see the release's `README.txt` for the checksums of each patched `.bin`. Both patches were
tested with Delta Patcher 3.1.6.

Rev 1 corrects a few lines of the Japanese script (and the year in the prologue caption) and drops some unused
data; the English is the same in both versions, plus Rev 1's added lines (a ground-combat tip, one extra order
in a battle scene).

The patched game is meant to run on a real PlayStation; it was tested in PCSX-Redux and DuckStation.

## Known limitations

None known. Every screen, menu, movie and voice clip with text has been checked on screen in the emulator.

Reports are welcome in [Issues](../../issues).

## Building from source

The tools in [`tools/`](tools/) rebuild the translation from your own copy of the game (Python 3, Pillow).
No game data is included in this repository. Put the Redump `.bin`/`.cue` in the project folder, extract the
disc files to `work/disc/`, then `python -X utf8 -I tools/build.py NAME` writes `test_NAME/`, and
`python -X utf8 -I tools/release.py VERSION` makes the patch. [`NOTES.md`](NOTES.md) describes the game's
formats and the techniques used.

## Credits

Translation and hacking: shadwolf-labs.
Fonts: DejaVu (see `tools/fonts/LICENSE_DEJAVU`).
*Uchuu Senkan Yamato* © Leiji Matsumoto / Tohokushinsha / Bandai Visual / Bandai 1999. This is an unofficial
fan project, not affiliated with the rights holders. Please own the original game.

## Version history

- **1.1.4** (2026-12-17): with the option "Text speed: Fast", long messages came out garbled after each
  "continue" mark (one letter per wide space, no spaces, lines cut off at the box edge). Fixed; "Slow" was
  never affected. Thanks to the player whose video showed it.
- **1.1.3** (2026-11-30): the staff credits in the ending movie are in English (each brush-stroke card and the
  scrolling list, on a black box over the Japanese). Names are read from the Japanese; a few readings are
  best guesses (no English credits list exists).
- **1.1.2** (2026-11-30): three place captions inside scene pictures were still in Japanese and are now in English:
  "Officer Academy" and "Earth Fleet Command" (the corridor outside the meeting room, start of the game) and
  "144 days later / Milky Way, Orion" (return voyage). Found by the Eiyuu no Kiseki translation, which reuses
  these pictures.
- **1.1.1** (2026-11-29): small fixes found while checking the battle screens that open later in the game: fighter
  formations "Abreast" / "Astern", "To ▶" in the Move Crew title, spacing in "<name> is posted", Production list
  alignment and "Keel Torp." in its build list; the steering tutorials name the modes as the icons do ("Move",
  "Rotate", "Shift"). All later battle screens and all 8 title-screen crew messages have now been checked on
  screen.
- **1.1** (2026-11-29): the battle and bridge screens are in English (crew ring, seat panels, command menus,
  the full weapon list, repairs, production, crew moves, fighter orders, star-map panels: 258 pieces of text
  the earlier versions missed). The two ground-combat map hints are in English ("hold and push",
  "Frame Up/Down"). Names made consistent everywhere (e.g. Wave-Motion Gun, Sub Gun, smokestack missiles,
  Raineck, Aluminart, Vela; tutorials quote the menu names exactly as they appear).
- **1.0.2** (2026-11-29): the ground-combat party list (crew names and soldier types) is in English; the
  rifleman soldier type is now "Sniper", as in the game's own English label; "Cosmo Gunner" no longer cut off.
- **1.0.1** (2026-11-28): the Wave-Motion Gun countdown in the C8_1 movie shows each number as it is spoken.
- **1.0** (2026-11-28): first release.
