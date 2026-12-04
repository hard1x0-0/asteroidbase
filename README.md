# Asteroids

A small Pygame Asteroids game. Run it with `python main.py` (install dependencies with `uv sync` or `pip install pygame==2.6.1`).

## Controls

- **W / Up:** thrust; **S / Down:** reverse thrust
- **A / Left** and **D / Right:** rotate
- **Space:** fire
- **1:** single shot; **2:** three-way spread; **3:** rapid fire
- **R:** restart after game over

## Implementation walkthrough

The game is implemented in small, focused classes so the gameplay systems can be discussed separately:

1. **Shared configuration — `constants.py`:** centralizes screen size, movement tuning, spawn rates, lives, cooldowns, and power-up durations. This keeps balancing values out of the game loop.
2. **Reusable movement and geometry — `circleshape.py`:** `CircleShape` owns position, velocity, radius, and screen wrapping. The polygon helpers test a circle against the player's triangle instead of treating the ship as a circle.
3. **Ship controls — `player.py`:** `Player` accelerates when thrust is held, caps speed, and applies frame-rate-aware friction. It owns lives, respawn invulnerability, shield/speed timers, and weapon selection/firing.
4. **Asteroid visuals and splitting — `asteroid.py`, `asteroidfield.py`:** each asteroid generates a jittered radial polygon once at construction, so it remains lumpy rather than changing shape every frame. The field continues spawning asteroids at screen edges; all moving circles wrap around the playfield.
5. **Combat feedback — `shot.py`, `explosion.py`:** shots support the same wrap movement as other circular objects. `Explosion` emits short-lived particles when an asteroid is destroyed or the player is hit.
6. **Collectibles — `powerup.py`:** asteroids sometimes drop a shield or speed pickup. The player receives timed protection or increased thrust/speed when collecting one.
7. **Game orchestration — `main.py`:** creates sprite groups, handles input and collisions, awards score based on asteroid size, manages lives/restarts, draws the procedural starfield and HUD, and connects the individual systems.

## Presenting the design in an interview

A useful way to explain the design is: **entities own their behavior; the main loop coordinates interactions.** `Player.update()` handles movement and timers, `Asteroid.update()` handles asteroid motion, and `main()` decides what a collision means (score, split, power-up drop, life loss). Shared mechanics such as wrapping live in the base class. This avoids putting every rule into one large update method while keeping cross-entity decisions visible in one place.

The background is generated on a `pygame.Surface` once at startup, so it behaves like a background image without requiring an external asset. The visuals and collision model are intentionally separate: asteroid collisions use their enclosing radius, while the ship collision checks the actual triangular ship polygon.
