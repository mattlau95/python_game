import pygame
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from logger import log_event
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from shot import Shot
from asteroidfield import AsteroidField
import sys

def main():   
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


    BLACK = (0, 0, 0)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    field = AsteroidField()

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 20)
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")

    while True:
        log_state()
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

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
