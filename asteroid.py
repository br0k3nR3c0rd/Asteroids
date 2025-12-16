import pygame
import random
from logger import log_event
from circleshape import *
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        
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
            angle = random.uniform(20,50)
            a_rotation = self.velocity.rotate(angle)
            b_rotation = self.velocity.rotate(-angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            a = Asteroid(self.position.x, self.position.y, new_radius)
            b = Asteroid(self.position.x, self.position.y, new_radius)

            a.velocity = a_rotation * 1.2
            b.velocity = b_rotation * 1.2