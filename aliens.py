import pygame 
from alien_bullet import AlienBullet

crab_image = pygame.image.load("assets/crab1.png")
crab_image = pygame.transform.scale(crab_image, (crab_image.get_width() * 2, crab_image.get_height() * 2))
octopus_image = pygame.image.load("assets/octopus1.png")
octopus_image = pygame.transform.scale(octopus_image, (octopus_image.get_width() * 2, octopus_image.get_height() * 2))
squid_image = pygame.image.load("assets/squid1.png")
squid_image = pygame.transform.scale(squid_image, (squid_image.get_width() * 2, squid_image.get_height() * 2))

class Alien:
    def __init__(self, x, y, alien_type):
        self.alien_type = alien_type

        if alien_type == 1:
            self.image = squid_image
        elif alien_type == 2:
            self.image = crab_image
        else:
            self.image = octopus_image

        self.rect = self.image.get_rect(topleft=(x, y))
        self.x = float(x)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def move(self,speed):
        self.x += speed
        self.rect.x = round(self.x)

class AlienFormation:
    def __init__(self):
        self.aliens = []

        for row in range(5):
            for col in range(7):

                if row == 0:
                    alien_type = 2
                elif row == 1 or row == 2:
                    alien_type = 3
                else:
                    alien_type = 1

                alien = Alien(25 + col * 65, 40 + row * 55, alien_type)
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
            self.speed = 1 + destroyed * 0.1

    def update(self, screen_width):
        self.update_speed()
        self.move(self.speed * self.direction)

        if self.check_boundaries(screen_width):
            self.direction *= -1
            self.move_down(6)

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

    
    

    
            

    





    