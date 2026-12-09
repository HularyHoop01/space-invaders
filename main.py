import pygame
import random
from aliens import AlienFormation
from player_bullet import PlayerBullet
from barrier import Barrier
pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode([500,500])
x = 250
y = 470
speed = 4

formation = AlienFormation()

bullets = []
player_bullets = []
last_player_shot = 0
player_shot_delay = 400
next_shot_time = pygame.time.get_ticks() + random.randint(800, 3000) #Adding a random delay for the bullets shootings
barriers = [Barrier(40, 380), Barrier(160, 380), Barrier(280, 380), Barrier(400, 380)]

running = True
while running: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False 
        
    keys = pygame.key.get_pressed()
        
    if keys[pygame.K_LEFT]:
        x -= speed
        
    if keys[pygame.K_RIGHT]:
        x += speed

    if keys[pygame.K_SPACE]:
        current_time = pygame.time.get_ticks()
        if current_time - last_player_shot >= player_shot_delay:
            if len(player_bullets) < 3:
                bullet = PlayerBullet(x, y - 20)
                player_bullets.append(bullet)
            last_player_shot = current_time

    if x < 75:
        x = 75
    if x > 425:
        x = 425
    
    formation.update(500)

    if formation.reached_bottom(500):
        print("GAME OVER!")
        running = False

    for bullet in bullets:
        bullet.move()

    for bullet in player_bullets:
        bullet.move()

    player_bullets = [bullet for bullet in player_bullets if not bullet.is_off_screen()]

    bullets = [bullet for bullet in bullets if not bullet.is_off_screen(500)]

    for bullet in bullets[:]:
        for barrier in barriers:
            if barrier.hit_by(bullet.rect):
                bullets.remove(bullet)
                break

    for player_bullet in player_bullets[:]:
        for alien in formation.aliens[:]:
            if player_bullet.rect.colliderect(alien.rect):
                player_bullets.remove(player_bullet)
                formation.remove_alien(alien)
                break

    if len(formation.aliens) == 0:
        print("YOU WIN!")
        running = False 
    
    current_time = pygame.time.get_ticks()

    if current_time >= next_shot_time:
        bullet = formation.shoot()

        if bullet is not None:
            bullets.append(bullet)

        next_shot_time = current_time + random.randint(800, 3000)

    screen.fill([0,0,0]) # black background
    formation.draw(screen)

    for bullet in bullets:
        bullet.draw(screen)

    for bullet in player_bullets:
        bullet.draw(screen)

    for barrier in barriers:
        if barrier.alive:
            pygame.draw.rect(screen, (0, 255, 0), barrier.rect)

    pygame.draw.circle(screen,(0,255,0), (x,y), 20) ## (0, 255, 0) = green
    
    pygame.display.flip()
    clock.tick(60)


pygame.quit()
pygame.display.quit()