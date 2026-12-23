import pygame
import sys
import random

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Meu Primeiro Jogo Completo")
relogio = pygame.time.Clock()

fonte = pygame.font.SysFont("arial", 28, bold=True)
fonte_grande = pygame.font.SysFont("arial", 50, bold=True)

pontos = 0
tempo_restante = 30.0
game_over = False

velocidade_jogador = 4
vel_ini_x = 2
vel_ini_y = 3

jogador = pygame.Rect(375, 275, 50, 50)
moeda = pygame.Rect(200, 200, 30, 30)
inimigo = pygame.Rect(100, 100, 40, 40)

rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if game_over and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                pontos = 0
                tempo_restante = 30.0
                jogador.x, jogador.y = 375, 275
                inimigo.x, inimigo.y = 100, 100
                game_over = False

    if not game_over:
        # tempo 
        tempo_restante -= 1 / 60
        if tempo_restante <= 0:
            tempo_restante = 0
            game_over = True

        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            jogador.x -= velocidade_jogador
        if teclas[pygame.K_RIGHT]:
            jogador.x += velocidade_jogador
        if teclas[pygame.K_UP]:
            jogador.y -= velocidade_jogador
        if teclas[pygame.K_DOWN]:
            jogador.y += velocidade_jogador

        jogador.x = max(0, min(jogador.x, 750))
        jogador.y = max(0, min(jogador.y, 550))

        inimigo.x += vel_ini_x
        inimigo.y += vel_ini_y

        if inimigo.x <= 0 or inimigo.x >= 760:
            vel_ini_x *= -1
        if inimigo.y <= 0 or inimigo.y >= 560:
            vel_ini_y *= -1

        if jogador.colliderect(moeda):
            pontos += 1
            moeda.x = random.randint(0, 770)
            moeda.y = random.randint(0, 570)

        if jogador.colliderect(inimigo):
            game_over = True

    tela.fill((0, 255, 0))

    if not game_over:
        pygame.draw.rect(tela, (255, 0, 0), jogador)
        pygame.draw.rect(tela, (255, 255, 0), moeda)
        pygame.draw.rect(tela, (0, 0, 255), inimigo)

        texto_pontos = fonte.render(f"Pontos: {pontos}", True, (0, 0, 0))
        texto_tempo = fonte.render(f"Tempo: {int(tempo_restante)}s", True, (0, 0, 0))
        tela.blit(texto_pontos, (15, 15))
        tela.blit(texto_tempo, (630, 15))
    else:
        texto_fim = fonte_grande.render("FIM DE JOGO!", True, (255, 0, 0))
        texto_final = fonte.render(f"Pontuação Final: {pontos}", True, (0, 0, 0))
        texto_reiniciar = fonte.render("Pressione ESPAÇO para jogar novamente", True, (0, 0, 0))

        tela.blit(texto_fim, (230, 200))
        tela.blit(texto_final, (280, 270))
        tela.blit(texto_reiniciar, (160, 330))

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()
