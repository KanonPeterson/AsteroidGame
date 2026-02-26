import pygame
import sys
from constants import *
from logger import *
from player import *
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
# Intitializes the game
    pygame.init()

    x = SCREEN_WIDTH/2
    y = SCREEN_HEIGHT/2

# Creating groups from pygame for updatable objects and drawable obejcts
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable, )
    Shot.containers = (shots, drawable, updatable)

# Creating object and instances 
    player_one = Player(x, y)
    astroidfield_1 = AsteroidField()

    
    game_clock = pygame.time.Clock()
    dt = 0

# Sets Screen Pixel Size depending on Constant Variables
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for draw_objects in drawable:
            draw_objects.draw(screen)
        
        pygame.display.flip()

        delta_time_passed = game_clock.tick(60)
        dt = delta_time_passed/1000

        updatable.update(dt)

        # Checking to see if player has collided with a asteroid
        for asteroid in asteroids:
            potential_collision = asteroid.collides_with(player_one)
            if potential_collision == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Splitting Asteroids when hit
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()



        

if __name__ == "__main__":
    main()
