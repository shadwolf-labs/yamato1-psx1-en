# Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar (PlayStation) — English Translation

An English fan translation of *Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar* (宇宙戦艦ヤマト 遥かなる星イスカンダル,
Bandai, 1999, SLPS-01900) for the Sony PlayStation, by **shadwolf-labs**.

**Current version: 1.0.2** (29 November 2026). Download it from [Releases](../../releases/latest).

## Screenshots

![Starsha's message subtitled on the title screen](screenshots/title_starsha.png)
![A movie with English subtitles](screenshots/movie_subtitles.png)

![In-game dialogue](screenshots/dialogue.png)
![The auto-fire weapon menu](screenshots/bridge_menu.png)
![A crew profile card from the attract demo](screenshots/crew_card.png)

## Translated

- All dialogue in every chapter, the bridge, battle and ground-combat messages, enemy scans and crew lines
- Menus: options, save/load, sick bay, repairs, damage reports, star-map area messages, tutorials
- Bridge command menus, weapon list and ground-combat legends (redrawn pictures), the ground-combat
  party list (crew names and soldier types)
- Scene captions (dates and places) and the crew profile cards in the attract demo
- Title subtitle "The Faraway Planet Iscandar" and credit line
- English subtitles for all 17 voiced movies and for Starsha's message on the title screen
  (songs are not subtitled)

Names follow the Japanese original (Kodai, Okita, Gamilas ...); Dessler and the "Cosmo DNA" follow the
Star Blazers dub.

## Patching

There is one patch for each Redump dump of the game; each translates that version.

| Your copy (Redump) | Patch |
|---|---|
| `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan).bin` (original release, SLPS-01900) | `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan) [English 1.0.2].xdelta` |
| `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan) (Rev 1).bin` (Rev 1, SLPS-01900 / SLPS-03234) | `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan) (Rev 1) [English 1.0.2].xdelta` |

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

- Two small hints on the ground-combat map screen ("while holding", "selection frame") may still be in Japanese.
- The weapon menu of the late-game battles (all 12 weapons) has not been seen on screen yet; its names are
  translated.
- After you finish the game, the title screen plays a random crew "answering machine" message instead of
  Starsha's; one of the eight was checked on screen, the others use the same subtitles system.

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

- **1.0.2** (2026-11-29): the ground-combat party list (crew names and soldier types) is in English; the
  rifleman soldier type is now "Sniper", as in the game's own English label; "Cosmo Gunner" no longer cut off.
- **1.0.1** (2026-11-28): the wave motion gun countdown in the C8_1 movie shows each number as it is spoken.
- **1.0** (2026-11-28): first release.
