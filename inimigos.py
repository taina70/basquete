import pygame
import sys
import random

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Intermediário: Múltiplos Inimigos")
relogio = pygame.time.Clock()

fonte = pygame.font.SysFont("arial", 28, bold=True)
fonte_grande = pygame.font.SysFont("arial", 50, bold=True)

pontos = 0
tempo_restante = 30.0
game_over = False

jogador = pygame.Rect(375, 275, 50, 50)
velocidade_jogador = 5
moeda = pygame.Rect(200, 200, 30, 30)

# --- NOVIDADE: FUNÇÃO PARA CRIAR A LISTA DE INIMIGOS ---
def criar_inimigos(quantidade):
    lista = []
    for _ in range(quantidade):
        # Sorteia posições iniciais longe do centro (onde o jogador nasce)
        x = random.choice([random.randint(0, 250), random.randint(500, 760)])
        y = random.choice([random.randint(0, 150), random.randint(400, 560)])
        
        # Cada inimigo será um dicionário com seu Rect e suas velocidades próprias
        inimigo = {
            "rect": pygame.Rect(x, y, 40, 40),
            "vel_x": random.choice([-4, -3, 2, 3]),
            "vel_y": random.choice([-4, -3, 2, 3])
        }
        lista.append(inimigo)
    return lista

# Criamos 4 inimigos de uma só vez!
inimigos = criar_inimigos(4)

rodando = True
while rodando:
    dt = relogio.tick(60) / 1000.0

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        
        if game_over and evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                pontos = 0
                tempo_restante = 30.0
                jogador.x, jogador.y = 375, 275
                inimigos = criar_inimigos(4)  # Recria os 4 inimigos ao reiniciar
                game_over = False

    if not game_over:
        tempo_restante -= dt
        if tempo_restante <= 0:
            tempo_restante = 0
            game_over = True

        # Movimento do Jogador
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]: jogador.x -= velocidade_jogador
        if teclas[pygame.K_RIGHT]: jogador.x += velocidade_jogador
        if teclas[pygame.K_UP]: jogador.y -= velocidade_jogador
        if teclas[pygame.K_DOWN]: jogador.y += velocidade_jogador

        # Limites do Jogador
        if jogador.x < 0: jogador.x = 0
        if jogador.x > 750: jogador.x = 750
        if jogador.y < 0: jogador.y = 0
        if jogador.y > 550: jogador.y = 550

        # --- NOVIDADE: LOOP PARA ATUALIZAR TODOS OS INIMIGOS ---
        for inimigo in inimigos:
            inimigo["rect"].x += inimigo["vel_x"]
            inimigo["rect"].y += inimigo["vel_y"]

            # Quica nas bordas
            if inimigo["rect"].x <= 0 or inimigo["rect"].x >= 760:
                inimigo["vel_x"] *= -1
            if inimigo["rect"].y <= 0 or inimigo["rect"].y >= 560:
                inimigo["vel_y"] *= -1

            # Checa colisão com cada inimigo da lista
            if jogador.colliderect(inimigo["rect"]):
                game_over = True

        # Colisão com a Moeda
        if jogador.colliderect(moeda):
            pontos += 1
            moeda.x = random.randint(0, 770)
            moeda.y = random.randint(0, 570)

    # Desenho
    tela.fill((0, 255, 0))

    if not game_over:
        pygame.draw.rect(tela, (255, 0, 0), jogador)
        pygame.draw.rect(tela, (255, 255, 0), moeda)
        
        # --- NOVIDADE: LOOP PARA DESENHAR TODOS OS INIMIGOS ---
        for inimigo in inimigos:
            pygame.draw.rect(tela, (0, 0, 255), inimigo["rect"])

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

pygame.quit()
sys.exit()
