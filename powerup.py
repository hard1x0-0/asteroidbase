"""Collectible shield and speed power-ups."""

import pygame

from constants import POWERUP_RADIUS, SCREEN_HEIGHT, SCREEN_WIDTH


class PowerUp(pygame.sprite.Sprite):
    containers: tuple[pygame.sprite.Group, ...]

    def __init__(self, x: float, y: float, kind: str) -> None:
        super().__init__(*self.containers)
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = POWERUP_RADIUS
        self.kind = kind
        self.lifetime = 10.0

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt
        self.position.x %= SCREEN_WIDTH
        self.position.y %= SCREEN_HEIGHT
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.kill()

    def draw(self, screen: pygame.Surface) -> None:
        color = "cyan" if self.kind == "shield" else "lime"
        pygame.draw.circle(screen, color, self.position, self.radius, 2)
        if self.kind == "shield":
            pygame.draw.arc(screen, color, (self.position.x - 7, self.position.y - 7, 14, 14), 0.3, 2.8, 2)
        else:
            pygame.draw.polygon(screen, color, [
                (self.position.x + 2, self.position.y - 9),
                (self.position.x - 5, self.position.y + 1),
                (self.position.x, self.position.y + 1),
                (self.position.x - 2, self.position.y + 9),
                (self.position.x + 6, self.position.y - 2),
                (self.position.x + 1, self.position.y - 2),
            ])
