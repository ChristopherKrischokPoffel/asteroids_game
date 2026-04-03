import pygame
import random

from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,"white", self.position, self.radius, LINE_WIDTH)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            split_rotation = random.uniform(20,50)
            rotation_positive = self.velocity.rotate(split_rotation)
            rotation_negative = self.velocity.rotate(-split_rotation)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            split_ast_one = Asteroid(self.position.x,self.position.y,new_radius)
            split_ast_two = Asteroid(self.position.x,self.position.y,new_radius)
            split_ast_one.velocity = rotation_positive * 1.2
            split_ast_two.velocity = rotation_negative * 1.2

    def update(self, dt):
        self.position += (self.velocity * dt)