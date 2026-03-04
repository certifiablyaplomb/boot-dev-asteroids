import pygame
import sys

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    #initialize screen
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    ##play around with delta time
    clock = pygame.time.Clock()
    dt = 0

    #make groups
    asteroids = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Player.containers = (updatable, drawable)
    Shot.containers = (updatable, drawable, shots)

    ##instantiate objects
    astroidField = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    

    #game loop
    while True:
        log_state()
        #handle just the quit event ig
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        #player events--> it's weird these aren't directly in the event loop
        for object in updatable:
            object.update(dt)
            
        
        #draw
        screen.fill("black")
        for object in drawable:
            object.draw(screen)
            if type(object) != Shot and player.collision_with(object):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if type(object) != Player and shot.collision_with(object):
                    log_event("asteroid_shot")
                    object.split() 

        pygame.display.flip()
        timePassed = clock.tick(60) 
        dt = timePassed/1000

if __name__ == "__main__":
    main()
