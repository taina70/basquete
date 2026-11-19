import pygame
import sys
import random

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Novo Gênero: Jogo de Plataforma")
relogio = pygame.time.Clock()

fonte = pygame.font.SysFont("arial", 26, bold=True)

# --- 1. JOGADOR E FÍSICA ---
jogador = pygame.Rect(100, 450, 40, 50)
vel_x = 0
vel_y = 0
velocidade_andar = 5
forca_pulo = -14   # Negativo porque no Pygame subir significa diminuir o Y
gravidade = 0.7
no_chao = False

# --- 2. CENÁRIO (Chão e Plataformas Suspensas) ---
# Lista de Rects: pygame.Rect(X, Y, Largura, Altura)
plataformas = [
    pygame.Rect(0, 550, 800, 50),    # Chão principal
    pygame.Rect(150, 430, 180, 20),  # Plataforma baixa
    pygame.Rect(450, 330, 180, 20),  # Plataforma média
    pygame.Rect(200, 220, 180, 20),  # Plataforma alta
    pygame.Rect(520, 140, 150, 20)   # Plataforma do topo
]

# Objetivo (Estrela/Moeda no topo)
objetivo = pygame.Rect(580, 100, 30, 30)
pontos = 0

rodando = True
while rodando:
    relogio.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        # Pular (só funciona se o jogador estiver pisando em algo!)
        if evento.type == pygame.KEYDOWN:
            if (evento.key == pygame.K_SPACE or evento.key == pygame.K_UP) and no_chao:
                vel_y = forca_pulo
                no_chao = False

    # --- MOVIMENTO HORIZONTAL (Eixo X) ---
    teclas = pygame.key.get_pressed()
    vel_x = 0
    if teclas[pygame.K_LEFT]:
        vel_x = -velocidade_andar
    if teclas[pygame.K_RIGHT]:
        vel_x = velocidade_andar

    jogador.x += vel_x

    # Impede sair das bordas da tela
    if jogador.x < 0: jogador.x = 0
    if jogador.x > 760: jogador.x = 760

    # --- MOVIMENTO VERTICAL E GRAVIDADE (Eixo Y) ---
    vel_y += gravidade
    jogador.y += vel_y
    no_chao = False  # Assume que está no ar até provar que encostou em um chão

    # --- COLISÃO COM AS PLATAFORMAS ---
    for plat in plataformas:
        if jogador.colliderect(plat):
            # Se o jogador está CAINDO (vel_y > 0) e os pés dele estavam acima da plataforma
            if vel_y > 0 and jogador.bottom - vel_y <= plat.top + 10:
                jogador.bottom = plat.top  # Cola os pés do jogador exatamente no topo da plataforma
                vel_y = 0                  # Zera a queda
                no_chao = True             # Libera o pulo novamente!

    # --- COLETA DO OBJETIVO ---
    if jogador.colliderect(objetivo):
        pontos += 1
        # Sorteia uma das plataformas suspensas para colocar o próximo objetivo
        plat_sorteada = random.choice(plataformas[1:])
        objetivo.centerx = plat_sorteada.centerx
        objetivo.bottom = plat_sorteada.top - 10

    # --- DESENHO ---
    tela.fill((40, 44, 52))  # Fundo cinza escuro moderno

    # Desenha todas as plataformas
    for plat in plataformas:
        pygame.draw.rect(tela, (100, 200, 100), plat)

    # Desenha o objetivo e o jogador
    pygame.draw.rect(tela, (255, 215, 0), objetivo)
    pygame.draw.rect(tela, (255, 80, 80), jogador)

    texto = fonte.render(f"Estrelas Coletadas: {pontos}", True, (255, 255, 255))
    tela.blit(texto, (20, 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
