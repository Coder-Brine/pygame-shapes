import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Hollow and Solid Ball ")
black = (0,0,0)
red = (255,0,0)
run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    screen.fill(black)
    pygame.draw.circle(screen, red, (300, 400), 50)
    pygame.draw.circle(screen, red, (150, 250), 50, 3)

    pygame.display.flip()

pygame.quit()