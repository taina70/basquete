import pygame
import random
import math

pygame.init()
pygame.display.set_caption("Jogo de Basquete")

largura, altura = 1200, 800
tela = pygame.display.set_mode((largura, altura))
relogio = pygame.time.Clock()

# Cores
verde = (0, 255, 0)
branca = (255, 255, 255)
vermelha = (255, 50, 50)
amarela = (255, 255, 0)
cinza = (50, 50, 50)

# Configurações dos tamanhos
TAMANHO_BOLA = 50
TAMANHO_CESTA = 80
imagem_fundo = pygame.image.load("fundo.png")
imagem_fundo = pygame.transform.scale(imagem_fundo, (largura, altura))

imagem_bola = pygame.image.load("bola.png")
imagem_bola = pygame.transform.scale(imagem_bola, (TAMANHO_BOLA, TAMANHO_BOLA))

imagem_cesta = pygame.image.load("cesta.png")
imagem_cesta = pygame.transform.scale(imagem_cesta, (TAMANHO_CESTA, TAMANHO_CESTA))

cesta_x = 1000
cesta_y = 250

def desenhar_painel(cestas, erros, angulo, forca_atual, carregando_forca):
    font = pygame.font.SysFont("Helvetica", 35, bold=True)
    
    texto_acertos = font.render(f"Acertos: {cestas}", True, verde)
    texto_erros = font.render(f"Erros: {erros}", True, vermelha)

    tela.blit(texto_acertos, (20, 20))
    tela.blit(texto_erros, (20, 60))
    
    texto_angulo = font.render(f"Ângulo: {int(angulo)}°", True, amarela)
    tela.blit(texto_angulo, (20, 100)) 
    
    texto_ajuda = font.render("Setas: Mira | Segure ESPAÇO: Força", True, branca)
    tela.blit(texto_ajuda, (20, altura - 50))
    
    if carregando_forca or forca_atual > 0:
        pygame.draw.rect(tela, cinza, [20, 150, 200, 25])
        largura_barra = int((forca_atual / 25.0) * 200)
        cor_barra = verde if forca_atual < 15 else (amarela if forca_atual < 21 else vermelha)
        pygame.draw.rect(tela, cor_barra, [20, 150, largura_barra, 25])
        pygame.draw.rect(tela, branca, [20, 150, 200, 25], 2)

def rodar_jogo():
    cestas = 0
    erros = 0

    x_inicial, y_inicial = 150, 650
    x, y = x_inicial, y_inicial
    
    velocidade_x = 0
    velocidade_y = 0
    gravidade = 0.4
    
    em_movimento = False
    angulo_mira = 45 
    
    forca_arremesso = 0
    carregando_forca = False
    fator_subida = 0.4 

    fim_jogo = False

    while not fim_jogo:
        tela.blit(imagem_fundo, (0, 0))

        if not em_movimento:
            radianos = math.radians(angulo_mira)
            comprimento_mira = 60 + int(forca_arremesso * 4) # Linha estica conforme ganha força
            linha_x = x + int(math.cos(radianos) * comprimento_mira)
            linha_y = y - int(math.sin(radianos) * comprimento_mira)
            pygame.draw.line(tela, verde, (x + TAMANHO_BOLA//2, y + TAMANHO_BOLA//2), (linha_x, linha_y), 4)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE and not em_movimento:
                    carregando_forca = True
                    forca_arremesso = 0
            
            elif evento.type == pygame.KEYUP:
                # Dispara a bola ao SOLTAR o espaço
                if evento.key == pygame.K_SPACE and carregando_forca:
                    carregando_forca = False
                    em_movimento = True
                    radianos = math.radians(angulo_mira)
                    # Aplica a força acumulada pelo usuário
                    velocidade_x = forca_arremesso * math.cos(radianos)
                    velocidade_y = -forca_arremesso * math.sin(radianos)

        if carregando_forca:
            forca_arremesso += fator_subida
            if forca_arremesso > 25: 
                forca_arremesso = 0 

        if not em_movimento and not carregando_forca:
            teclas = pygame.key.get_pressed()
            if teclas[pygame.K_UP] and angulo_mira < 85:
                angulo_mira += 1.5
            if teclas[pygame.K_DOWN] and angulo_mira > 5:
                angulo_mira -= 1.5

        # Física do arremesso ativo
        if em_movimento:
            velocidade_y += gravidade
            x += velocidade_x
            y += velocidade_y

            retangulo_bola = pygame.Rect(x, y, TAMANHO_BOLA, TAMANHO_BOLA)
            retangulo_cesta = pygame.Rect(cesta_x, cesta_y, TAMANHO_CESTA, 20)

            # Verificação de acerto
            if retangulo_bola.colliderect(retangulo_cesta) and velocidade_y > 0:
                cestas += 1
                x, y = x_inicial, y_inicial
                em_movimento = False
                forca_arremesso = 0
                velocidade_x, velocidade_y = 0, 0

            # Verificação de erro
            elif y > altura or x > largura or x < 0:
                erros += 1
                x, y = x_inicial, y_inicial
                em_movimento = False
                forca_arremesso = 0
                velocidade_x, velocidade_y = 0, 0

        # Desenhar tudo na tela
        tela.blit(imagem_cesta, (cesta_x, cesta_y))
        tela.blit(imagem_bola, (x, y))
        desenhar_painel(cestas, erros, angulo_mira, forca_arremesso, carregando_forca)

        pygame.display.update()
        relogio.tick(60)

    pygame.quit()

rodar_jogo()
