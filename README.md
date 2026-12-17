# RE: STRIKE: Post Jam

![RE: STRIKE: Post Jam cover showing two pixel-art characters in a corridor](docs/images/restrike-itch-cover.png)

RE: STRIKE is a side-scrolling action platformer originally made for [Bullet Hell Jam 2022](https://bigal25.itch.io/restrike). Run, jump, and dash into enemies with a sword attack. The itch.io post-jam page lists the project as canceled.

The original RE: STRIKE jam submission placed #206 overall and #123 in Visuals. Bullet Hell Jam 2022 had 294 entries; this result is based on 6 ratings. [Results](https://itch.io/jam/bullet-hell-jam-2022/rate/1501479)

[Post-jam Windows build on itch.io](https://bigal25.itch.io/re-strike-post-jam)

This repository preserves the supplied post-jam source snapshot. Its exact match to the Windows build is unverified.

## Run from source

Run these commands with Python 3 from the repository root.

```sh
python3 -m pip install -r requirements.txt
python3 RESTRIKE.py
```

## Controls

| Input | Action |
| --- | --- |
| A / D | Move left / right |
| W | Jump |
| Left mouse button | Drag and release to launch a sword attack |
| Right mouse button | Hold to look toward the cursor |
| R | Return to the starting position |
| F | Toggle fullscreen |
| Esc | Quit |

A long, straight-down attack drag can crash this archived version.

## Source layout

- `RESTRIKE.py` runs combat, movement, rendering, and the level editor. `spritesheet.py`, `particles.py`, and `text.py` support rendering.
- `options.txt` holds the game settings. The included settings enable the level editor.
- `levels/` contains the three saved maps. `assets/` contains the sprite maps, artwork, font, audio, and unused development assets.

Press **E** to toggle the editor. In editor mode, **1**, **2**, and **3** load levels, and **8**, **9**, and **0** save over the corresponding level files.

## Credits

- Programming by TheRayvenn, art by Cre, and music and sound effects by EngarrafAudio. [Post-jam credits on itch.io](https://bigal25.itch.io/re-strike-post-jam)
- m5x7 font by Daniel Linssen. [Font page](https://managore.itch.io/m5x7)
