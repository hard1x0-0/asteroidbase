"""Asteroids with a randomized, irregular outline."""

import math
import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.vertices = self._make_outline()

    def _make_outline(self) -> list[pygame.Vector2]:
        point_count = max(9, int(self.radius / 2))
        vertices = []
        for index in range(point_count):
            angle = math.tau * index / point_count
            distance = self.radius * random.uniform(0.78, 1.18)
            vertices.append(pygame.Vector2(math.cos(angle), math.sin(angle)) * distance)
        return vertices

    def draw(self, screen: pygame.Surface) -> None:
        points = [self.position + vertex for vertex in self.vertices]
        pygame.draw.polygon(screen, "white", points, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.move_and_wrap(dt)

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        for turn in (angle, -angle):
            child = Asteroid(self.position.x, self.position.y, new_radius)
            child.velocity = self.velocity.rotate(turn) * 1.2
