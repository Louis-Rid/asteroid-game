import random
import pygame
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from circleshape import CircleShape
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        x = self.position[0]
        y = self.position[1]
        new_direction = random.uniform(20, 50)
        vector1 = self.velocity.rotate(new_direction)
        vector2 = self.velocity.rotate(-new_direction)

        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(x, y, new_radius)
        asteroid1.velocity = vector1 * 1.2
        asteroid2 = Asteroid(x, y, new_radius)
        asteroid2.velocity = vector2 * 1.2
