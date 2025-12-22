import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player


def main():
    version = pygame.version.ver
    msg = f"Starting Asteroids with pygame version:  {version}"
    print(msg)
    
    msg = f"Screen width: {SCREEN_WIDTH}"
    print(msg)

    msg = f"Screen height: {SCREEN_HEIGHT}"
    print(msg)

    pygame.init()
    py_Clock = pygame.time.Clock()

    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    # create two empty groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # Player class will now contain both groups
    Player.containers = (updatable, drawable)
    myPlayer = Player(x, y)

    running = True
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # update all objects in the update group
        updatable.update(dt)

        screen.fill("black")

        # draw all object in the drawable group
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # limit our framerate to 60 FPS
        dt = py_Clock.tick(60) / 1000

if __name__ == "__main__":
    main()
