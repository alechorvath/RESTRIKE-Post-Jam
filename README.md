# RE: STRIKE: Post Jam

![RE: STRIKE: Post Jam cover showing two pixel-art characters in a corridor](docs/images/restrike-itch-cover.png)

RE: STRIKE is a side-scrolling action platformer originally made for Bullet Hell Jam 2022. Run, jump, and dash into enemies with a sword attack. The [post-jam page on itch.io](https://bigal25.itch.io/re-strike-post-jam) lists the project as canceled and offers a Windows download. This repository contains the source files from the supplied archive.

## Run from source

Run these commands with Python 3 from the repository root.

```sh
python3 -m pip install -r requirements.txt
python3 RESTRIKE.py
```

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

## Source and levels

- `RESTRIKE.py` runs combat, movement, rendering, and the level editor. `spritesheet.py`, `particles.py`, and `text.py` support rendering.
- `options.txt` holds the game settings and enables the editor in this snapshot. Press **E** to toggle the editor. In editor mode, **1**, **2**, and **3** load levels, and **8**, **9**, and **0** save over the corresponding level files.
- `levels/` contains the three saved maps. `assets/` contains the sprite maps, artwork, font, audio, and unused development assets.

## Credits

- Programming by TheRayvenn, art by Cre, and music and sound effects by EngarrafAudio. [Post-jam credits on itch.io](https://bigal25.itch.io/re-strike-post-jam)
- m5x7 font by Daniel Linssen. [Font page](https://managore.itch.io/m5x7)
