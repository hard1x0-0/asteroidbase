"""Short-lived particle burst shown when an asteroid is destroyed."""

import math
import random

import pygame

from constants import EXPLOSION_DURATION_SECONDS, EXPLOSION_PARTICLES


class Explosion(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, position: pygame.Vector2) -> None:
        super().__init__(*self.containers)
        self.particles = []
        self.age = 0.0
        for _ in range(EXPLOSION_PARTICLES):
            angle = random.uniform(0, math.tau)
            speed = random.uniform(35, 180)
            velocity = pygame.Vector2(math.cos(angle), math.sin(angle)) * speed
            self.particles.append([pygame.Vector2(position), velocity, random.uniform(0.25, EXPLOSION_DURATION_SECONDS)])

    def update(self, dt: float) -> None:
        self.age += dt
        for particle in self.particles:
            particle[0] += particle[1] * dt
            particle[2] -= dt
        self.particles = [particle for particle in self.particles if particle[2] > 0]
        if self.age >= EXPLOSION_DURATION_SECONDS or not self.particles:
            self.kill()

    def draw(self, screen: pygame.Surface) -> None:
        for position, _velocity, remaining in self.particles:
            color = "orange" if remaining > 0.2 else "yellow"
            pygame.draw.circle(screen, color, position, max(1, int(remaining * 5)))
