import pygame 
pygame.init()

screen = pygame.display.set_mode([500,500])
x = 250
y = 425
speed = 0.3

invaders = []
for row in range(3):
    for col in range(5):
        invader = pygame.Rect(60 + col * 80, 50 + row * 55, 30, 20)
        invaders.append(invader)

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

        
    screen.fill([0,0,0]) # black background
    for invader in invaders:
        pygame.draw.rect(screen, (255,0,0), invader)
    
    pygame.draw.circle(screen,(0,255,0), (x,y), 75) ## (0, 255, 0) = green
    
    pygame.display.flip()


pygame.quit()
pygame.display.quit()