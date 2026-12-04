"""Player ship movement, weapons, hitbox, and temporary power-up effects."""

import pygame

from circleshape import CircleShape, circle_intersects_polygon
from constants import (
    LINE_WIDTH,
    PLAYER_ACCELERATION,
    PLAYER_FRICTION,
    PLAYER_MAX_SPEED,
    PLAYER_RADIUS,
    PLAYER_RESPAWN_INVULNERABILITY,
    PLAYER_SHOOT_COOLDOWN_SECONDS,
    PLAYER_SHOOT_SPEED,
    PLAYER_STARTING_LIVES,
    PLAYER_TURN_SPEED,
    SHIELD_DURATION_SECONDS,
    SPEED_DURATION_SECONDS,
)
from shot import Shot


class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shoot_timer = 0.0
        self.weapon = "single"
        self.lives = PLAYER_STARTING_LIVES
        self.invulnerability_timer = 0.0
        self.shield_timer = 0.0
        self.speed_timer = 0.0

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        return [
            self.position + forward * self.radius,
            self.position - forward * self.radius - right,
            self.position - forward * self.radius + right,
        ]

    def draw(self, screen: pygame.Surface) -> None:
        visible = self.invulnerability_timer <= 0 or int(self.invulnerability_timer * 10) % 2 == 0
        if visible:
            pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
        if self.shield_timer > 0:
            pygame.draw.circle(screen, "cyan", self.position, self.radius + 9, 2)

    def collides_with(self, other: CircleShape) -> bool:
        return circle_intersects_polygon(other.position, other.radius, self.triangle())

    def rotate(self, dt: float) -> None:
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            direction = pygame.Vector2(0, 1).rotate(self.rotation)
            acceleration = PLAYER_ACCELERATION * (1.65 if self.speed_timer > 0 else 1.0)
            self.velocity += direction * acceleration * dt
            max_speed = PLAYER_MAX_SPEED * (1.4 if self.speed_timer > 0 else 1.0)
            if self.velocity.length() > max_speed:
                self.velocity.scale_to_length(max_speed)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            direction = pygame.Vector2(0, 1).rotate(self.rotation)
            self.velocity -= direction * PLAYER_ACCELERATION * 0.55 * dt
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(-dt)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(dt)

        self.velocity *= PLAYER_FRICTION ** (dt * 60)
        self.move_and_wrap(dt)
        self.shoot_timer = max(0.0, self.shoot_timer - dt)
        self.invulnerability_timer = max(0.0, self.invulnerability_timer - dt)
        self.shield_timer = max(0.0, self.shield_timer - dt)
        self.speed_timer = max(0.0, self.speed_timer - dt)

        if keys[pygame.K_SPACE]:
            self.shoot()

    def shoot(self) -> None:
        if self.shoot_timer > 0:
            return
        cooldowns = {"single": PLAYER_SHOOT_COOLDOWN_SECONDS, "spread": 0.42, "rapid": 0.12}
        self.shoot_timer = cooldowns[self.weapon]
        spread_angles = (-15, 0, 15) if self.weapon == "spread" else (0,)
        forward = pygame.Vector2(0, 1)
        for angle in spread_angles:
            shot = Shot(self.position.x, self.position.y)
            direction = forward.rotate(self.rotation + angle)
            shot.velocity = self.velocity + direction * PLAYER_SHOOT_SPEED

    def select_weapon(self, weapon: str) -> None:
        if weapon in {"single", "spread", "rapid"}:
            self.weapon = weapon

    def activate_powerup(self, kind: str) -> None:
        if kind == "shield":
            self.shield_timer = SHIELD_DURATION_SECONDS
        elif kind == "speed":
            self.speed_timer = SPEED_DURATION_SECONDS

    def take_hit(self) -> bool:
        """Apply a hit; return True if a life was lost."""
        if self.shield_timer > 0 or self.invulnerability_timer > 0:
            return False
        self.lives -= 1
        self.position.update(640, 360)
        self.velocity.update(0, 0)
        self.invulnerability_timer = PLAYER_RESPAWN_INVULNERABILITY
        return True
