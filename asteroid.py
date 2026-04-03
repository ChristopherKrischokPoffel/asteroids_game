import pygame
import random
import math

from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_PONTY_COUNT

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.points = self.rocky_points()
        
    def rocky_points(self):
        num_points = ASTEROID_PONTY_COUNT
        point_list = []
        for i in range(num_points):
            angle = i *(2 * math.pi / num_points)
            x = math.cos(angle) * (self.radius * random.uniform(0.8,1.2))
            y = math.sin(angle) * (self.radius * random.uniform(0.8,1.2))
            point_list.append(pygame.Vector2(x,y))
        return point_list
    def draw(self, screen):
        draw_list = []
        for point in self.points:
            absolute_point_x = point.x + self.position.x
            absolute_point_y = point.y + self.position.y
            draw_list.append(pygame.Vector2(absolute_point_x,absolute_point_y))
        pygame.draw.polygon(screen,"white", draw_list, LINE_WIDTH)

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