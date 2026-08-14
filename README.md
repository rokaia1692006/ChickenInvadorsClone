# Chicken Invaders Clone

A shooter game built with Pygame Zero.

## Features

- Smooth gameplay: arrow keys to move, `SPACE` to shoot
- Enemy chickens that move and throw eggs
- Laser combat: shoot chickens to score points
- Background music and sound effects
- Win and lose conditions: victory when all chickens are defeated; game over when player health reaches zero
- Score and lives system
- Pause menu and main menu

## Installation

### Prerequisites

- Python 3.11+
- `pip`

### Setup

1. Clone or download the project.
2. Change to the project directory:


3. (Optional) Create and activate a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

4. Install required packages:

```bash
pip install pygame-zero pygame
```

5. Install `ffmpeg` if you need to convert audio files.

## Running the game

```bash
python main.py
```

Or, with a virtual environment:

```bash
./venv/bin/python main.py
```

## Controls

- Left/Right: move
- Up/Down: move
- `SPACE`: shoot
- `ESC`: pause/resume
- Mouse: click UI buttons

## Gameplay

- Objective: defeat all chickens while avoiding eggs and collecting bonuses.
- Score increases when chickens are defeated. Collectible legs grant points.
- The player has a limited number of lives.

## Project structure

```
game/
├── main.py
├── classes/
├── ui/
├── images/
├── sounds/
└── README.md
```

## Audio

Sound files are stored in the `sounds/` directory. Background music is handled by the `music` module.

## Converting audio files

Use the included script to convert MP3 files to OGG if needed:

```bash
./venv/bin/python convert_mp3_to_ogg.py sounds/splat.mp3
```


