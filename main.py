import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player
from circleshape import CircleShape

def main():   
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


    BLACK = (0, 0, 0)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 20)
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")

    while True:
        log_state()
        updatable.update(dt)
        dt = clock.tick(60) / 1000.0
        #player.update(dt)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            #dt = clock.tick(60) / 1000.0

            #screen.fill(BLACK)
            #  = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 20)
            #player.draw(screen)
            #x = SCREEN_WIDTH / 2
            #y = SCREEN_HEIGHT / 2

        screen.fill(BLACK)   
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
            
    
            
        log_state()

    

if __name__ == "__main__":
    main()
