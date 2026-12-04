import pygame 
from alien_bullet import AlienBullet

class Alien:
    def __init__(self, x, y, alien_type):
        self.rect = pygame.Rect(x, y, 30, 25)
        self.alien_type = alien_type

    def draw(self, screen):

        if self.alien_type == 1:
            colour = (0, 255, 0) 

        elif self.alien_type == 2:
            colour = (255, 255, 0) 

        else:
            colour = (255, 0, 255) 

        pygame.draw.rect(screen, colour, self.rect)

    def move(self,speed):
        self.rect.x += speed 

class AlienFormation:
    def __init__(self):
        self.aliens = []

        for row in range(3):
            for col in range(5):
                alien = Alien(60 + col * 100, 50 + row * 60, row + 1)
                self.aliens.append(alien)

        self.direction = 1
        self.speed = 1
        self.total_aliens = len(self.aliens)

    def move(self, speed):
        for alien in self.aliens:
            alien.move(speed)

    def check_boundaries(self, screen_width):
        for alien in self.aliens:

            if self.direction == 1 and alien.rect.right >= screen_width:
                return True

            if self.direction == -1 and alien.rect.left <= 0:
                return True

        return False

    def reached_bottom(self, screen_height):
        for alien in self.aliens:
            if alien.rect.bottom >= screen_height:
                return True

        return False

    def move_down(self, distance):
        for alien in self.aliens:
            alien.rect.y += distance

    def update_speed(self):
            destroyed = self.total_aliens - len(self.aliens)
            self.speed = 1 + destroyed * 0.2

    def update(self, screen_width):
        self.update_speed()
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

    def remove_alien(self, alien):
        if alien in self.aliens:
            self.aliens.remove(alien)

    
    

    
            

    





    