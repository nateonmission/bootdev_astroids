import pygame

from constants import LINE_WIDTH

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius, color=pygame.Color("white")):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()
        self.color = color
        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen, color = pygame.Color("green")):
        pygame.draw.polygon(screen, self.color, self.triangle(), LINE_WIDTH)

    def update(self, dt):
        # must override
        pass

    def collides_with(self, other):
        distance = self.position.distance_to(other.position)
        radial_sum = self.radius + other.radius
        return radial_sum >= distance

    def change_color(color):
        self.color = color
