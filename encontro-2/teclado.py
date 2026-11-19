import pygame
import sys

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Teclas")

quadrado_x = 375
quadrado_y = 275
velocidade = 0.5

rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False 

    teclas = pygame.key.get_pressed()
    
    if teclas[pygame.K_LEFT]:
        quadrado_x -= velocidade
    if teclas[pygame.K_RIGHT]:
        quadrado_x += velocidade
    if teclas[pygame.K_UP]:
        quadrado_y -= velocidade
    if teclas[pygame.K_DOWN]:
        quadrado_y += velocidade

    tela.fill((0, 255, 0))
    pygame.draw.rect(tela, (255, 0, 0), (quadrado_x, quadrado_y, 50, 50))

    pygame.display.flip() 

pygame.quit()
sys.exit()



#lefy - esqueda
#right - direito
#y - cima
#x - baixo