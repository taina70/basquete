import pygame

pygame.init()

# =====================================
# 1. CONFIGURAÇÃO DA JANELA
# =====================================

LARGURA = 800
ALTURA = 400

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Simulador de Colisões - Física")

relogio = pygame.time.Clock()

# =====================================
# 2. CONFIGURAÇÃO DAS BOLAS
# =====================================

raio = 30

# Posições iniciais (x, y)
pos1 = pygame.Vector2(150, 200)
pos2 = pygame.Vector2(650, 200)

# Velocidades (x, y)
vel1 = pygame.Vector2(0, 0)
vel2 = pygame.Vector2(-3, 0)

# Propriedades do movimento
aceleracao = 0.3
atrito = 0.98
velocidade_maxima = 7

# Cores
VERMELHO = (255, 80, 80)
AZUL = (80, 150, 255)
FUNDO = (25, 25, 35)

# =====================================
# 3. COLISÃO COM AS PAREDES
# =====================================

def colisao_parede(pos, vel):

    if pos.x <= raio:
        pos.x = raio
        vel.x = abs(vel.x)

    if pos.x >= LARGURA - raio:
        pos.x = LARGURA - raio
        vel.x = -abs(vel.x)

    if pos.y <= raio:
        pos.y = raio
        vel.y = abs(vel.y)

    if pos.y >= ALTURA - raio:
        pos.y = ALTURA - raio
        vel.y = -abs(vel.y)


# =====================================
# 4. LOOP PRINCIPAL
# =====================================

executando = True

while executando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # =================================
    # 5. CONTROLE PELO TECLADO
    # =================================

    teclas = pygame.key.get_pressed()

    direcao = pygame.Vector2(0, 0)

    # Direita
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        direcao.x += 1

    # Esquerda
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        direcao.x -= 1

    # Cima
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        direcao.y -= 1

    # Baixo
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        direcao.y += 1

    # Normalizar movimento diagonal
    if direcao.length_squared() > 0:
        direcao = direcao.normalize()

    # =================================
    # 6. ACELERAÇÃO E ATRITO
    # =================================

    vel1 += direcao * aceleracao

    vel1 *= atrito

    # Limitar velocidade
    if vel1.length() > velocidade_maxima:
        vel1.scale_to_length(velocidade_maxima)

    # =================================
    # 7. ATUALIZAR POSIÇÕES
    # =================================

    pos1 += vel1
    pos2 += vel2

    # =================================
    # 8. COLISÃO ENTRE AS BOLAS
    # =================================

    diferenca = pos2 - pos1

    distancia = diferenca.length()

    if distancia <= 2 * raio:

        # Vetor normal da colisão
        if distancia > 0:
            normal = diferenca / distancia
        else:
            normal = pygame.Vector2(1, 0)

        # Corrigir sobreposição
        sobreposicao = 2 * raio - distancia

        pos1 -= normal * (sobreposicao / 2)
        pos2 += normal * (sobreposicao / 2)

        # Velocidade relativa
        velocidade_relativa = vel1 - vel2

        impacto = velocidade_relativa.dot(normal)

        # Só aplicar impulso se estiverem se aproximando
        if impacto > 0:

            vel1 -= normal * impacto
            vel2 += normal * impacto

    # =================================
    # 9. COLISÃO COM AS PAREDES
    # =================================

    colisao_parede(pos1, vel1)
    colisao_parede(pos2, vel2)

    # =================================
    # 10. DESENHAR AS BOLAS
    # =================================

    tela.fill(FUNDO)

    pygame.draw.circle(
        tela,
        VERMELHO,
        (int(pos1.x), int(pos1.y)),
        raio
    )

    pygame.draw.circle(
        tela,
        AZUL,
        (int(pos2.x), int(pos2.y)),
        raio
    )

    # Atualizar a tela
    pygame.display.flip()

    # 60 quadros por segundo
    relogio.tick(60)
