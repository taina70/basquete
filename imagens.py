import pygame
import sys
import math  

pygame.init()
tela = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Basquete: Lançamento Oblíquo")
relogio = pygame.time.Clock()

# --- 1. CARREGANDO AS IMAGENS ---
try:
    # img_quadra = pygame.image.load("fundo.png").convert()
    img_quadra = pygame.image.load("quadra.png").convert()
    fundo = pygame.transform.scale(img_quadra, (800, 600))
except FileNotFoundError:
    fundo = None

try:
    img_cesta = pygame.image.load("cesta.png").convert_alpha()
    sprite_cesta = pygame.transform.scale(img_cesta, (100, 80))
except FileNotFoundError:
    sprite_cesta = None

try:
    img_bola = pygame.image.load("bola.png").convert_alpha()
    sprite_bola = pygame.transform.scale(img_bola, (40, 40))
except FileNotFoundError:
    sprite_bola = None

fonte = pygame.font.SysFont("arial", 24, bold=True)

# --- 2. OBJETOS E VARIÁVEIS DE FÍSICA ---
# Posição inicial da bola (canto esquerdo)
POS_INICIAL_X = 100
POS_INICIAL_Y = 480
bola = pygame.Rect(POS_INICIAL_X, POS_INICIAL_Y, 40, 40)

# Posição da cesta (lado direito, no alto)
cesta = pygame.Rect(630, 220, 100, 80)
# Criamos uma caixa menor dentro da cesta para detectar o ponto real (o aro)
aro = pygame.Rect(650, 240, 60, 20)

angulo = 45.0       # Em graus (entre 10 e 85)
forca = 16.0        # Velocidade inicial do arremesso
gravidade = 0.45    # Puxa a bola para baixo a cada frame

vel_x = 0.0
vel_y = 0.0
arremessada = False
pontos = 0
mensagem = "Setas: Angulo/Forca | ESPACO: Arremessar"

def resetar_bola():
    global arremessada, vel_x, vel_y
    bola.x = POS_INICIAL_X
    bola.y = POS_INICIAL_Y
    vel_x = 0.0
    vel_y = 0.0
    arremessada = False

rodando = True
while rodando:
    relogio.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        # Dispara o arremesso ao apertar ESPAÇO (se a bola estiver parada)
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and not arremessada:
                arremessada = True
                mensagem = ""
                # Converte o ângulo para radianos e calcula as velocidades X e Y
                radianos = math.radians(angulo)
                vel_x = forca * math.cos(radianos)
                vel_y = -forca * math.sin(radianos) # Negativo porque Y cresce para baixo

    # --- CONTROLES ANTES DO ARREMESSO ---
    if not arremessada:
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_UP] and angulo < 85:
            angulo += 1.0
        if teclas[pygame.K_DOWN] and angulo > 10:
            angulo -= 1.0
        if teclas[pygame.K_RIGHT] and forca < 28:
            forca += 0.2
        if teclas[pygame.K_LEFT] and forca > 8:
            forca -= 0.2

    # --- FÍSICA DO LANÇAMENTO OBLÍQUO ---
    if arremessada:
        # Atualiza a posição com base na velocidade atual
        bola.x += vel_x
        bola.y += vel_y
        
        # A gravidade atua apenas no eixo vertical (Y)
        vel_y += gravidade

        # Verifica se acertou o aro (e se a bola está descendo: vel_y > 0)
        if bola.colliderect(aro) and vel_y > 0:
            pontos += 2
            mensagem = "CESTA! +2 Pontos!"
            resetar_bola()

        # Verifica se a bola saiu da tela (chão ou lateral direita)
        elif bola.y > 600 or bola.x > 800:
            mensagem = "Errou! Tente ajustar a mira."
            resetar_bola()

    # --- DESENHO NA TELA ---
    if fundo:
        tela.blit(fundo, (0, 0))
    else:
        #trocar cor de fundo
        tela.fill((200, 140, 80))

    # Desenha a linha de mira enquanto a bola não foi arremessada
    if not arremessada:
        rad = math.radians(angulo)
        comprimento_mira = forca * 5
        fim_x = bola.centerx + comprimento_mira * math.cos(rad)
        fim_y = bola.centery - comprimento_mira * math.sin(rad)
        pygame.draw.line(tela, (255, 255, 255), bola.center, (fim_x, fim_y), 3)

    # Desenha a Cesta
    if sprite_cesta:
        tela.blit(sprite_cesta, cesta)
    else:
        pygame.draw.rect(tela, (255, 0, 0), cesta)

    # Desenha a Bola
    if sprite_bola:
        tela.blit(sprite_bola, bola)
    else:
        pygame.draw.rect(tela, (255, 140, 0), bola)

    # Informações na tela (HUD)
    texto_pontos = fonte.render(f"Placar: {pontos}", True, (255, 255, 255))
    texto_mira = fonte.render(f"Angulo: {int(angulo)}°  |  Forca: {int(forca)}", True, (255, 255, 255))
    texto_msg = fonte.render(mensagem, True, (255, 255, 0))

    tela.blit(texto_pontos, (20, 20))
    tela.blit(texto_mira, (20, 55))
    tela.blit(texto_msg, (250, 20))

    pygame.display.flip()

pygame.quit()
sys.exit()
