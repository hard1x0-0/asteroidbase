"""Spawns asteroids from a random edge of the playfield."""

import random
from collections.abc import Callable

import pygame

from asteroid import Asteroid
from constants import ASTEROID_MAX_RADIUS, ASTEROID_MIN_RADIUS, ASTEROID_KINDS, ASTEROID_SPAWN_RATE_SECONDS, SCREEN_HEIGHT, SCREEN_WIDTH

Edge = tuple[pygame.Vector2, Callable[[float], pygame.Vector2]]


class AsteroidField(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]
    edges: list[Edge] = [
        (pygame.Vector2(1, 0), lambda y: pygame.Vector2(-ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT)),
        (pygame.Vector2(-1, 0), lambda y: pygame.Vector2(SCREEN_WIDTH + ASTEROID_MAX_RADIUS, y * SCREEN_HEIGHT)),
        (pygame.Vector2(0, 1), lambda x: pygame.Vector2(x * SCREEN_WIDTH, -ASTEROID_MAX_RADIUS)),
        (pygame.Vector2(0, -1), lambda x: pygame.Vector2(x * SCREEN_WIDTH, SCREEN_HEIGHT + ASTEROID_MAX_RADIUS)),
    ]

    def __init__(self) -> None:
        super().__init__(*self.containers)
        self.spawn_timer = 0.0

    def spawn(self, radius: float, position: pygame.Vector2, velocity: pygame.Vector2) -> None:
        asteroid = Asteroid(position.x, position.y, radius)
        asteroid.velocity = velocity

    def update(self, dt: float) -> None:
        self.spawn_timer += dt
        if self.spawn_timer >= ASTEROID_SPAWN_RATE_SECONDS:
            self.spawn_timer %= ASTEROID_SPAWN_RATE_SECONDS
            direction, position_factory = random.choice(self.edges)
            velocity = direction * random.randint(40, 100)
            velocity = velocity.rotate(random.randint(-30, 30))
            position = position_factory(random.uniform(0, 1))
            kind = random.randint(1, ASTEROID_KINDS)
            self.spawn(ASTEROID_MIN_RADIUS * kind, position, velocity)
