import pygame

class AlienBullet:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 5, 12)
        self.speed = 5 

    def move(self):
        self.rect.y += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, (255, 0, 0), self.rect)

    def is_off_screen(self, screen_height):
        return self.rect.top > screen_height
    