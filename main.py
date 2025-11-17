import pygame
import  constants
from logger import log_state
from player import Player

def main():
    pygame.get_init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    player =  Player(x = constants.SCREEN_WIDTH / 2, y=constants.SCREEN_HEIGHT / 2)
    clock = pygame.time.Clock()
    dt = 0

    while True:

        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        player.update(dt)
        screen.fill('black')
        player.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000

        print(dt)
       



if __name__ == "__main__":
    main()
