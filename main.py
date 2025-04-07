import pygame
import sys

# Inicialização
pygame.init()

# Configuração da tela
LARGURA, ALTURA = 800, 600
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Meu Jogo")

# Configuração do relógio
clock = pygame.time.Clock()
FPS = 60

# Cores
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)

# Loop principal
rodando = True
while rodando:
    # Processamento de eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    # Atualização
    # ... seu código de atualização aqui
    
    # Renderização
    tela.fill(PRETO)  # Limpa a tela
    # ... seu código de desenho aqui
    imagem = pygame.image.load("assets/Fox_Cassino.jpg")
    imagem = pygame.transform.scale(imagem,(LARGURA, ALTURA))
    tela.blit(imagem,(0,0))
    # Atualiza a tela
    pygame.display.flip()
    
    # Controle de FPS
    clock.tick(FPS)

# Finalização
pygame.quit()
sys.exit()