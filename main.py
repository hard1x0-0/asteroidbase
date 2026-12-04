"""Asteroids game loop and gameplay systems."""

import random
import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import (
    ASTEROID_MIN_RADIUS,
    EXPLOSION_DURATION_SECONDS,
    FPS,
    PLAYER_STARTING_LIVES,
    POWERUP_DROP_CHANCE,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)
from explosion import Explosion
from logger import log_event, log_state
from player import Player
from powerup import PowerUp
from shot import Shot


def make_background() -> pygame.Surface:
    """Create a deterministic starfield background without external assets."""
    background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    background.fill((5, 8, 24))
    random_generator = random.Random(42)
    for _ in range(180):
        x = random_generator.randrange(SCREEN_WIDTH)
        y = random_generator.randrange(SCREEN_HEIGHT)
        brightness = random_generator.randrange(90, 220)
        pygame.draw.circle(background, (brightness, brightness, min(255, brightness + 25)), (x, y), random_generator.choice((1, 1, 1, 2)))
    return background


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 28)
    title_font = pygame.font.Font(None, 64)
    background = make_background()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    explosions = pygame.sprite.Group()
    powerups = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, drawable, updatable)
    Explosion.containers = (explosions, drawable, updatable)
    PowerUp.containers = (powerups, drawable, updatable)

    def reset_game() -> tuple[Player, AsteroidField]:
        for group in (updatable, drawable, asteroids, shots, explosions, powerups):
            group.empty()
        player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
        return player, AsteroidField()

    player, asteroid_field = reset_game()
    score = 0
    game_over = False
    running = True

    while running:
        dt = min(clock.tick(FPS) / 1000.0, 0.05)
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    player.select_weapon("single")
                elif event.key == pygame.K_2:
                    player.select_weapon("spread")
                elif event.key == pygame.K_3:
                    player.select_weapon("rapid")
                elif event.key == pygame.K_r and game_over:
                    player, asteroid_field = reset_game()
                    score = 0
                    game_over = False

        if not game_over:
            updatable.update(dt)

            for asteroid in list(asteroids):
                if player.collides_with(asteroid):
                    if player.shield_timer > 0 or player.invulnerability_timer > 0:
                        continue
                    Explosion(player.position)
                    if player.take_hit():
                        log_event("player_hit")
                    if player.lives <= 0:
                        game_over = True
                        log_event("game_over")
                        break

            for asteroid in list(asteroids):
                for shot in list(shots):
                    if shot.alive() and asteroid.alive() and shot.collides_with(asteroid):
                        log_event("asteroid_shot")
                        Explosion(asteroid.position)
                        if random.random() < POWERUP_DROP_CHANCE:
                            PowerUp(asteroid.position.x, asteroid.position.y, random.choice(("shield", "speed")))
                        score += 50 if asteroid.radius > ASTEROID_MIN_RADIUS * 2 else 20 if asteroid.radius > ASTEROID_MIN_RADIUS else 10
                        asteroid.split()
                        shot.kill()
                        break

            for powerup in list(powerups):
                if player.position.distance_to(powerup.position) <= player.radius + powerup.radius:
                    player.activate_powerup(powerup.kind)
                    log_event(f"powerup_{powerup.kind}")
                    powerup.kill()

        screen.blit(background, (0, 0))
        for sprite in list(drawable):
            if sprite.alive():
                sprite.draw(screen)

        status = font.render(
            f"Score: {score}   Lives: {player.lives}   Weapon: {player.weapon.upper()}   "
            f"Shield: {max(0, player.shield_timer):.1f}s   Speed: {max(0, player.speed_timer):.1f}s",
            True,
            "white",
        )
        screen.blit(status, (18, 16))
        controls = font.render("WASD / arrows: move & turn   SPACE: fire   1/2/3: weapons", True, (170, 190, 220))
        screen.blit(controls, (18, SCREEN_HEIGHT - 32))

        if game_over:
            title = title_font.render("GAME OVER", True, "white")
            restart = font.render(f"Final score: {score}   Press R to restart", True, "white")
            screen.blit(title, title.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 30)))
            screen.blit(restart, restart.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 25)))

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
