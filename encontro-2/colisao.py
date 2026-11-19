import pygame
import sys
import random  

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Colisão e Pontos")
relogio = pygame.time.Clock()

fonte = pygame.font.SysFont("arial", 28, bold=True)
pontos = 0

jogador = pygame.Rect(375, 275, 50, 50)
velocidade = 5

moeda = pygame.Rect(200, 200, 30, 30)

rodando = True
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False 

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        jogador.x -= velocidade
    if teclas[pygame.K_RIGHT]:
        jogador.x += velocidade
    if teclas[pygame.K_UP]:
        jogador.y -= velocidade
    if teclas[pygame.K_DOWN]:
        jogador.y += velocidade

    jogador.x = max(0, min(jogador.x, 800 - 50))
    jogador.y = max(0, min(jogador.y, 600 - 50))

    if jogador.colliderect(moeda):
        pontos += 1  
        moeda.x = random.randint(0, 770)
        moeda.y = random.randint(0, 570)

    tela.fill((0, 255, 0)) 

    pygame.draw.rect(tela, (255, 0, 0), jogador)
    pygame.draw.rect(tela, (255, 255, 0), moeda)

    texto_pontos = fonte.render(f"Pontos: {pontos}", True, (0, 0, 0))
    tela.blit(texto_pontos, (15, 15))

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()
