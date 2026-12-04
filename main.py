import pygame # type: ignore
import random
from logger import log_state,log_event
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import *
import sys
from shot import Shot

def main():
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    shots=pygame.sprite.Group()


    Player.containers=(updatable,drawable)
    Asteroid.containers=(asteroids,updatable,drawable)
    AsteroidField.containers=(updatable,)
    AsteroidField()
    Shot.containers=(shots,drawable,updatable)
    # player.draw(screen)
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    x=SCREEN_WIDTH/2
    y=SCREEN_HEIGHT/2
    player=Player(x,y)
    while True:
        log_state()
        for event in pygame.event.get():
    	    if event.type == pygame.QUIT:
                return

        screen.fill("black")
        

        dt=clock.tick(60)/1000
        # player.update(dt)
        # player.draw(screen)
        updatable.update(dt)
        for sprite in drawable:
            sprite.draw(screen) 
        pygame.display.flip()
        for sprite in asteroids:
            if player.collides_with(sprite):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

    print(f"Starting Asteroids with pygame version: {pygame.versio}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")



if __name__ == "__main__":
    main()
