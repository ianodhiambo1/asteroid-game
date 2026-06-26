import pygame
import sys
from constants import SCREEN_HEIGHT,SCREEN_WIDTH
from logger import log_state
from player import Player
from asteroids import Asteroid
from shot import Shot
from asteroidfield import AsteroidField
from logger import log_event

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    dt = 0.0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroidfield = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    shots = pygame.sprite.Group()
    Shot.containers = (shots,drawable,updatable)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        dt= clock.tick(60)/1000
        screen.fill('black')
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            for shot in shots:
                if(asteroid.collides_with(shot)):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.kill()
                    
            if(asteroid.collides_with(player)):
                log_event("player_hit")
                print("Game over!")
                sys.exit()  
        pygame.display.flip()
    
        




if __name__ == "__main__":
    main()
