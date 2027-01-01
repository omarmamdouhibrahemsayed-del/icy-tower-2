# Icy Tower - Deluxe Sound Edition

A Python arcade platformer prototype: jump between procedurally placed platforms,
climb as high as possible, and hear synthesized retro-style sound effects.

## Features

- Keyboard movement and jumping
- Randomly positioned platforms with increasing floor numbers
- Procedurally generated sound effects
- Pygame-rendered graphics and gameplay

## Architecture highlights

- `main.py` contains the player and platform models, sound generation, and game loop.
- Platform placement and sound waveforms are generated at runtime.
- Runtime and test dependencies are listed in `requirements.txt`.

## Quick start (Windows PowerShell)

Requires Python 3.10 or later.

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python .\main.py
```

## Tests

```powershell
.\.venv\Scripts\Activate.ps1
pytest -q
```

## Controls

| Action | Keys |
| --- | --- |
| Move | Left / Right arrows |
| Jump | Space / Up arrow |

## Screenshots

Add a gameplay screenshot or short GIF here once one is available.

## License

No license is currently declared. Confirm the rights to all code and assets before
adding a license or redistributing a packaged build.
