# Asteroids

A small, playable Asteroids game built with Python and Pygame. The project adds scoring, multiple lives, respawning, particle explosions, accelerated ship movement, screen wrapping, selectable weapons, irregular asteroids, a triangular ship hitbox, shield and speed pickups, and a starfield background.

## Requirements

- Linux with a graphical desktop session (X11 or Wayland)
- Python 3.13 (managed by `uv`)
- [`uv`](https://docs.astral.sh/uv/)

On Debian or Ubuntu, install `uv` using its official installation instructions, then install Python 3.13:

```bash
uv python install 3.13
```

## Get and run the game

### Download a ZIP

1. On the repository page, choose **Code → Download ZIP**.
2. Extract it and open a terminal in the extracted project folder.
3. Create the environment, install the pinned dependencies, and launch the game:

```bash
uv sync
uv run main.py
```

### Clone with Git

Replace the repository URL below with the public URL for this project:

```bash
git clone <repository-url>
cd <repository-folder>
uv python install 3.13
uv sync
uv run main.py
```

`uv sync` reads `pyproject.toml` and `uv.lock`, creates `.venv`, and installs the project dependencies. The game pins Pygame 2.6.1. Python 3.13 is specified because the project's Pygame version has a compatible prebuilt Linux wheel for that interpreter; using Python 3.14 may try to build Pygame from source and require SDL development packages.

If Pygame cannot open a window, run from a desktop session rather than a text-only SSH/TTY session and check that your display environment is available.

## Controls

| Input | Action |
| --- | --- |
| W / Up | Accelerate forward |
| S / Down | Reverse thrust |
| A / Left, D / Right | Rotate |
| Space | Fire |
| Q | Cycle weapons |
| 1-4 | Select Pulse, Spread, Rapid, or Heavy |
| R | Restart after game over |
| Escape | Exit |

## Feature walkthrough

1. **Scoring - `Game` in `main.py`:** awards points based on the size of each asteroid destroyed and displays the total in the HUD.
2. **Lives and respawning - `Game`, `Player`, `constants.py`:** starts with three lives, waits briefly before respawning, then grants temporary invulnerability.
3. **Explosions - `Particle` and `spawn_explosion()` in `effects.py`:** creates brief particle bursts with varied directions, speeds, and fading colors.
4. **Acceleration - `Player.update()` in `player.py`:** applies thrust, reverse thrust, a maximum speed, and drag using frame-time (`dt`).
5. **Screen wrapping - `CircleShape` in `circleshape.py`:** carries moving entities across opposite edges; collision checks also account for the screen seam.
6. **Background - `assets/space_background.bmp`:** a bundled starfield image loaded relative to `main.py` and drawn behind the sprites.
7. **Weapon types - `WeaponSpec` in `weapons.py`, `Player`, and `Shot`:** Pulse fires one balanced shot, Spread fires three angles, Rapid has a short cooldown, and Heavy shots can hit two asteroids.
8. **Irregular asteroids - `Asteroid` in `asteroid.py`:** generates and rotates a varied polygon outline; collision uses the asteroid's enclosing circle for efficiency.
9. **Triangular ship hitbox - `Player.triangle()` and `Player.collides_with()`:** tests the visible triangle against circular asteroids and pickups.
10. **Shield pickup - `PowerUp`, `Player`, and `Game`:** temporarily protects the ship and destroys an asteroid that reaches it.
11. **Speed pickup - `PowerUp`, `Player`, and `Game`:** temporarily increases acceleration and maximum speed.

Asteroid destruction has a 16% chance to drop a shield or speed pickup. Both effects last eight seconds; uncollected pickups expire after fourteen seconds.

## Design overview

`Game` coordinates sprite groups, the frame loop, collisions, scoring, lives, pickups, and the HUD. Entities own their local behavior: `Player` handles steering, firing, and temporary effects; `Asteroid` handles its shape and splitting; `Shot`, `PowerUp`, and `Particle` handle movement and lifetime. `CircleShape` provides shared position, velocity, wrapping, and circular collision behavior.

This keeps interactions understandable: `Player` creates shots from weapon data, while `Game` decides what a hit means. Movement and timers use `dt`, keeping the game behavior consistent across frame rates.

## Main files

- `main.py` - game controller, collision outcomes, scoring, lives, HUD, and restart.
- `player.py` - ship geometry, movement, weapons, and power-up timers.
- `asteroid.py` / `asteroidfield.py` - irregular asteroids, splitting, and spawning.
- `circleshape.py` - shared sprite movement, wrapping, and circular collision.
- `weapons.py` / `shot.py` - weapon specifications and projectiles.
- `effects.py` / `powerup.py` - explosion particles and collectible effects.
- `constants.py` - screen dimensions and gameplay tuning values.
