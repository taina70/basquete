import pygame

pygame.init()

# Configuração da janela
tela = pygame.display.set_mode((800, 400))
pygame.display.set_caption("Simulação de Colisão - Física")

relogio = pygame.time.Clock()

# Posição e velocidade das bolas
x1 = 150
x2 = 650
y = 200

v1 = 3
v2 = -3

raio = 30

executando = True

while executando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            executando = False

    # Atualização das posições
    x1 += v1
    x2 += v2

    # Colisão entre as duas bolas
    if abs(x1 - x2) <= 2 * raio and v1 > v2:
        v1, v2 = v2, v1

    # Colisão com as paredes
    if x1 <= raio or x1 >= 800 - raio:
        v1 *= -1

    if x2 <= raio or x2 >= 800 - raio:
        v2 *= -1

    # Desenhar a simulação
    tela.fill((25, 25, 35))

    pygame.draw.circle(tela, (255, 80, 80),
                       (int(x1), y), raio)

    pygame.draw.circle(tela, (80, 150, 255),
                       (int(x2), y), raio)

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()