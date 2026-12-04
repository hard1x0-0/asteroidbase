# Asteroids

A small, playable Asteroids game built with Python and Pygame. You can download the source and run it from a Linux terminal; the game opens a graphical window.

## Requirements

- Linux with a graphical desktop session (X11 or Wayland)
- Python 3.10 or newer
- `python3-venv`, `python3-pip`, and `unzip`

On Debian or Ubuntu, install the system tools with:

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip unzip
```

## Download and run on Linux

### Option 1: Download the ZIP from GitHub

1. Open the repository on GitHub and select **Code → Download ZIP**.
2. In a terminal, go to the folder where the ZIP was downloaded and extract it:

   ```bash
   unzip asteroidbase-main.zip
   cd asteroidbase-main
   ```

3. Create a virtual environment, install the game, and launch it:

   ```bash
   python3 -m venv .venv
   .venv/bin/python -m pip install --upgrade pip
   .venv/bin/python -m pip install .
   .venv/bin/asteroids
   ```

### Option 2: Clone with Git

```bash
git clone https://github.com/hard1x0-0/asteroidbase.git
cd asteroidbase
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install .
.venv/bin/asteroids
```

To run it directly without installing the command-line entry point, use `.venv/bin/python main.py` from the project directory.

If Pygame fails to open a window, make sure you are running in a desktop session rather than a text-only SSH/TTY session, and that your `DISPLAY` or Wayland environment is available.

## Controls

- **W / Up:** thrust; **S / Down:** reverse thrust
- **A / Left** and **D / Right:** rotate
- **Space:** fire
- **1:** single shot; **2:** three-way spread; **3:** rapid fire
- **R:** restart after game over

## Implementation walkthrough

The game is implemented in small, focused classes so the gameplay systems can be discussed separately:

1. **Shared configuration — `constants.py`:** centralizes screen size, movement tuning, spawn rates, lives, cooldowns, and power-up durations.
2. **Reusable movement and geometry — `circleshape.py`:** `CircleShape` owns position, velocity, radius, and screen wrapping. Polygon helpers test a circle against the player's triangle.
3. **Ship controls — `player.py`:** the player accelerates, caps speed, and applies frame-rate-aware friction. It owns lives, invulnerability, timed effects, and weapon selection.
4. **Asteroids — `asteroid.py`, `asteroidfield.py`:** asteroids have irregular polygon outlines, split when hit, and spawn from the playfield edges.
5. **Combat feedback — `shot.py`, `explosion.py`:** shots and particle effects provide combat and visual feedback.
6. **Collectibles — `powerup.py`:** asteroids can drop shield or speed pickups with timed effects.
7. **Game orchestration — `main.py`:** handles sprite groups, collisions, score, lives, restarts, the procedural starfield, and HUD.

## Presenting the design in an interview

A useful way to explain the design is: **entities own their behavior; the main loop coordinates interactions.** `Player.update()` handles movement and timers, `Asteroid.update()` handles asteroid motion, and `main()` decides what a collision means (score, split, power-up drop, or life loss). Shared mechanics such as wrapping live in the base class.

The background is generated on a `pygame.Surface` once at startup, so the game needs no external image assets. Asteroid collisions use their enclosing radius, while ship collisions check the actual triangular ship polygon.
