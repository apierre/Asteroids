import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    version = pygame.version.ver
    msg = f"Starting Asteroids with pygame version:  {version}"
    print(msg)
    # print("Starting Asteroids with pygame version: 2.6.1")
    
    msg = f"Screen width: {SCREEN_WIDTH}"
    print(msg)

    msg = f"Screen height: {SCREEN_HEIGHT}"
    print(msg)

    pygame.init()
    py_Clock = pygame.time.Clock()

    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        pygame.display.flip()
        dt = py_Clock.tick(60)

if __name__ == "__main__":
    main()
