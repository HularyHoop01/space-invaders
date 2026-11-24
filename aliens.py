import pygame

pygame.init()

screen = pygame.display.set_mode((600,500))
pygame.display.set_caption("Space Invaders - Aliens")

aliens = []

for row in range(3):
    for col in range(5):
        alien = pygame.Rect(60 + col * 100, 50 + row * 60, 30, 25)
        aliens.append(alien)

direction = 1
speed = 1

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move all aliens
    for alien in aliens:
        alien.x += direction * speed

    # Check if the formation reaches the screen edge
    if direction == 1 and any(alien.right >= 600 for alien in aliens):
        direction = -1

        for alien in aliens:
            alien.y += 20

    elif direction == -1 and any(alien.left <= 0 for alien in aliens):
        direction = 1

        for alien in aliens:
            alien.y += 20

    if any(alien.bottom >= 500 for alien in aliens):
        running = False

    # Draw everything
    screen.fill((0,0,0))

    for alien in aliens:
        pygame.draw.rect(screen, (0,255,0), alien)

    pygame.time.delay(15)

    pygame.display.flip()

pygame.quit()

    