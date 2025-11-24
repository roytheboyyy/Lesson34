import pygame
pygame.init()
screen = pygame.display.set_mode((550,650))

done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        

    screen.fill((0,0,0))
    pygame.draw.rect(screen, (255, 255, 255), (245, 295, 90, 90))
    pygame.draw.rect(screen, (0, 0, 0), (247, 297, 86, 86))  
    pygame.draw.circle(screen,(0,255,0),(247,337),15)
    pygame.display.flip()