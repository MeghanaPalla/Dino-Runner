# Dino Runner 🦖

A simple 2D Dino Runner game built using Python and Raylib (Pyray).

The player controls a dinosaur that needs to jump over cactus obstacles. The game gets progressively faster as the score increases. The goal is to survive as long as possible and get a high score!

## Features

- Dinosaur running animation.
- Jumping with realistic gravity.
- Randomly appearing cactus obstacles.
- Collision detection and game-over screen.
- Score tracking.
- Increasing game speed as the score increases.
- Moving clouds in the background.
- Background music and jumping sound effects.
- Replay button to restart the game.

## Technologies Used

- Python
- Raylib (Pyray)
- Random module

## Controls

| Key / Action | Function |
|---|---|
| Spacebar | Jump |
| Left mouse click | Restart after game over |

## Project Structure

```text
dino_runnner/
│
├── audio/
│   ├── jump.wav
│   └── music.mp3
│
├── images/
│   ├── dino/
│   ├── cactii/
│   ├── clouds/
│   └── replay.png
│
├── code/
│   └── dino_runner.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MeghanaPalla/Dino-Runner.git
cd Dino-Runner
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Linux / macOS:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install the required library

```bash
pip install raylib
```

### 4. Run the game

```bash
python code/dino_runner.py
```

## Future Improvements

Some ideas for future updates:
- Add more obstacle types.
- Add a high-score system.
- Improve the game background and visuals.