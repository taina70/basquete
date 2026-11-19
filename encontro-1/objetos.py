import pygame
import sys

pygame.init()
tela = pygame.display.set_mode((600, 600))
pygame.display.set_caption("teste 2")

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False 

    tela.fill((255, 0, 0)) 

    pygame.draw.rect(tela, (0, 0, 0), (350, 250, 90, 90))

    pygame.display.flip()

pygame.quit()
sys.exit()
