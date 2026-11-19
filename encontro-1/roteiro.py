import pygame
import sys

pygame.init()

tela = pygame.display.set_mode((800, 600))

pygame.display.set_caption("teste 3")

tela.fill((0, 0, 0))

pygame.display.flip()

rodando = True
while rodando:
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False 

    pygame.display.flip()

pygame.quit()
sys.exit()
