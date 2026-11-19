import pygame
import sys

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Movimento em Loop")

quadrado_x = 0

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False 

    quadrado_x = quadrado_x + 0.05

   
    if quadrado_x > 800:
        quadrado_x = -50  

    tela.fill((0, 255, 0))

    pygame.draw.rect(tela, (255, 0, 0), (quadrado_x, 250, 50, 50))

    pygame.display.flip()

pygame.quit()
sys.exit()
