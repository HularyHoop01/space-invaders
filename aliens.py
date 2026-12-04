import pygame 
from alien_bullet import AlienBullet

class Alien:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 30, 25)

    def draw(self, screen):
        pygame.draw.rect(screen, (0, 255, 0), self.rect)

    def move(self,speed):
        self.rect.x += speed 

class AlienFormation:
    def __init__(self):
        self.aliens = []

        for row in range(3):
            for col in range(5):
                alien = Alien(60 + col * 100, 50 + row * 60)
                self.aliens.append(alien)

        self.direction = 1
        self.speed = 1

    def move(self, speed):
        for alien in self.aliens:
            alien.move(speed)

    def check_boundaries(self, screen_width):
        for alien in self.aliens:
            if alien.rect.right >= screen_width:
                return True
            
            if alien.rect.left <= 0:
                return True

        return False

    def move_down(self, distance):
        for alien in self.aliens:
            alien.rect.y += distance

    def update(self, screen_width):
        self.move(self.speed * self.direction)

        if self.check_boundaries(screen_width):
            self.direction *= -1
            self.move_down(20)

    def draw(self, screen):
        for alien in self.aliens:
            alien.draw(screen)

    def get_random_alien(self):
        import random

        if self.aliens:
            return random.choice(self.aliens)

        return None

    def shoot(self):
        alien = self.get_random_alien()

        if alien is not None:
            x = alien.rect.centerx
            y = alien.rect.bottom

            return AlienBullet(x, y)

        return None
    

    
            

    





    