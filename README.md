# Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar (PlayStation) — English Translation

An English fan translation of *Uchuu Senkan Yamato: Haruka naru Hoshi Iscandar* (宇宙戦艦ヤマト 遥かなる星イスカンダル,
Bandai, 1999, SLPS-01900) for the Sony PlayStation, by **shadwolf-labs**.

**Status: in testing — not released yet.**

## Translated

- All dialogue in every chapter, the bridge, battle and ground-combat messages, enemy scans and crew lines
- Menus: options, save/load, sick bay, repairs, damage reports, star-map area messages, tutorials
- Bridge command menus, weapon list and ground-combat legends (redrawn pictures)
- Scene captions (dates and places), the crew profile cards in the attract demo
- Title subtitle "The Faraway Planet Iscandar" and credit line
- English subtitles for all 17 voiced movies and Starsha's message on the title screen
  (songs are not subtitled)

Names follow the Japanese original (Kodai, Okita, Gamilas ...); Dessler and the "Cosmo DNA" follow the
Star Blazers dub.

## Patching

Apply the `.xdelta` patch to the **Redump** image `Uchuu Senkan Yamato - Haruka naru Hoshi Iscandar (Japan).bin`
(keep the `.cue`), for example with [Delta Patcher](https://github.com/marco-calautti/DeltaPatcher). The patch
checks that the source file is the right one. The patched game runs on a real PlayStation and in emulators
(tested in PCSX-Redux and DuckStation).

## Building from source

The tools in [`tools/`](tools/) rebuild the translation from your own copy of the game (Python 3, Pillow).
No game data is included in this repository. Put the Redump `.bin`/`.cue` in the project folder, extract the
disc files to `work/disc/`, then `python -X utf8 -I tools/build.py NAME` writes `test_NAME/`, and
`python -X utf8 -I tools/release.py VERSION` makes the patch. [`NOTES.md`](NOTES.md) describes the game's
formats and the techniques used.

## Credits

Translation and hacking: shadwolf-labs.
*Uchuu Senkan Yamato* © Leiji Matsumoto / Tohokushinsha / Bandai Visual / Bandai 1999. This is an unofficial
fan project, not affiliated with the rights holders. Please own the original game.
