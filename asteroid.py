import pygame
import random
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.x  = x
        self.y = y
        self.radius = radius

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            v = self.velocity
            v1 = v.rotate(random_angle)
            v2 = v.rotate(-(random_angle))
            new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
            split_one = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            split_two  = Asteroid(self.position.x, self.position.y, new_asteroid_radius)
            split_one.velocity = v1 * 1.2
            split_two.velocity = v2 * 1.2


            
            


    

