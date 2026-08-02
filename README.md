# 🐦 Flappy Bird (Python + Pygame)

A classic Flappy Bird clone built with **Pygame** — tap or press space to flap, dodge the pipes, and beat your high score.

## Overview

Fly your bird through gaps in green pipes without hitting the ground, the ceiling, or a pipe. Simple, addictive, and built entirely with Python and Pygame — no external assets required, everything is drawn with shapes.

## Features

- 🎮 Smooth physics-based flight (gravity + flap impulse)
- 🌀 Bird tilts based on velocity for a nice visual effect
- 🟩 Procedurally generated pipes with randomized gap positions
- ☁️ Gently drifting background clouds
- 🏆 Live score counter and high score tracking (per session)
- 🖱️ Controls via keyboard (Space/Up) or mouse click
- 🔁 Restart instantly after game over
- 🎨 Fully custom-drawn graphics (bird, pipes, clouds, ground) — no image assets needed

## Controls

| Action | Key / Input |
|---|---|
| Start game | `SPACE`, `UP arrow`, or mouse click |
| Flap | `SPACE`, `UP arrow`, or mouse click |
| Restart (after game over) | `R` |
| Quit | `ESC` or close window |

## Tech Stack

- **Python 3**
- **Pygame**

## Project Structure

```
flapping_bird_game/
└── flappy_bird.py     # Entire game: bird physics, pipes, rendering, game loop
```


### Run the Game

```bash
python flappy_bird.py
```

## Game Mechanics

- **Gravity**: `0.5` — constantly pulls the bird down
- **Flap strength**: `-8.5` — upward velocity applied on each flap
- **Pipe speed**: `3` px/frame — how fast pipes scroll left
- **Pipe gap**: `160` px — vertical space between top and bottom pipes
- **Pipe frequency**: every `1400` ms, a new pipe spawns
- **Window size**: `400 x 600`
- **FPS**: `60`

Feel free to tweak these constants at the top of `flappy_bird.py` to change the difficulty.
