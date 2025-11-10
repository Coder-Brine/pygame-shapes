import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))

pygame.display.set_caption("My First Pygame Window")
Black = (0, 0, 0)
BLUE = (0, 120, 255)
running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(Black)

    pygame.draw.rect(screen, BLUE, (350, 250, 100, 100))

    pygame.display.flip()

pygame.quit()


