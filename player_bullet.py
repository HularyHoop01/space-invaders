import pygame

class PlayerBullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 5, 12)
        self.speed = 7

    def move(self):
        self.rect.y -= self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 255), self.rect)

    def is_off_screen(self):
        return self.rect.bottom < 0