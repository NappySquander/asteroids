from constants import PLAYER_RADIUS, LINE_WIDTH
from circleshape import CircleShape
import pygame

class Player(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen, color, points, line_width):
        pygame.draw.polygon(screen, color, points, line_width)
        #self.screen = screen
        #self.color = color
        #self.points = points
        #self.line_width = line_width
        #pygame.draw.polygon
