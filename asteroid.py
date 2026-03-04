import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        log_event("asteroid_split")
        self.kill()
        angle = random.uniform(20, 50)
        ma1v = self.velocity.rotate(angle)
        ma2v = self.velocity.rotate((angle * -1))
        mr = self.radius - ASTEROID_MIN_RADIUS
        ma1 = Asteroid(self.position.x, self.position.y, mr)
        ma2 = Asteroid(self.position.x, self.position.y, mr) 
        ma1.velocity = ma1v * 1.2
        ma2.velocity = ma2v * 1.2

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt