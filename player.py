import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH  # Import constants
from circleshape import CircleShape

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)  # Call parent constructor
        self.rotation = 0  # Initialize rotation

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        points = self.triangle()  # Get triangle points
        pygame.draw.polygon(screen, "white", points, LINE_WIDTH)  # Draw the player