import pygame 
from aliens import AlienFormation
pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode([500,500])
x = 250
y = 425
speed = 4

formation = AlienFormation()

bullets = []
last_shot_time = 0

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
        
    if x < 75:
        x = 75
    if x > 425:
        x = 425
    
    formation.update(500)

    for bullet in bullets:
        bullet.move()

    bullets = [bullet for bullet in bullets if not bullet.is_off_screen(500)]
    
    current_time = pygame.time.get_ticks()

    if current_time - last_shot_time > 1500:
        bullet = formation.shoot()

        if bullet is not None:
            bullets.append(bullet)

        last_shot_time = current_time

    screen.fill([0,0,0]) # black background
    formation.draw(screen)

    for bullet in bullets:
        bullet.draw(screen)

    pygame.draw.circle(screen,(0,255,0), (x,y), 75) ## (0, 255, 0) = green
    
    pygame.display.flip()
    clock.tick(60)


pygame.quit()
pygame.display.quit()