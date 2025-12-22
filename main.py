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

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    myPlayer = Player(x, y)

    running = True
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill("black")
        #myPlayer.update(dt)
        #myPlayer.draw(screen)

        updatable.update(dt)
        for draw in drawable:
            draw.draw(screen)
        pygame.display.flip()
        dt = py_Clock.tick(60)

if __name__ == "__main__":
    main()
