import random
import pygame
from logger import log_event, log_state
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity *dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 5
        log_event("asteroid_split")
        random_angle = random.uniform(20,50)
        new_asteroid1_movement = self.velocity.rotate(random_angle) * 1.2
        new_asteroid2_movement = self.velocity.rotate(-random_angle) * 1.2
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        aster1 = Asteroid(self.position.x, self.position.y, new_radius)
        aster2 = Asteroid(self.position.x, self.position.y, new_radius)
        aster1.velocity = new_asteroid1_movement
        aster2.velocity = new_asteroid2_movement
        return 1




        





