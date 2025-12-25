import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    version = pygame.version.ver
    msg = f"Starting Asteroids with pygame version:  {version}"
    print(msg)
    
    msg = f"Screen width: {SCREEN_WIDTH}"
    print(msg)

    msg = f"Screen height: {SCREEN_HEIGHT}"
    print(msg)

    pygame.init()
    clock = pygame.time.Clock()

    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    # create four empty groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    myPlayer = Player(x, y)
    asteroid_field = AsteroidField()

    running = True
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # update all objects in the update group
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(myPlayer):
                log_event("player_hit")
                msg = f"Game over!"
                print(msg)
                sys.exit()
            
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
    
        screen.fill("black")

        # draw all object in the drawable group
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # limit our framerate to 60 FPS
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
