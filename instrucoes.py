import pygame
import os
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, DOURADO_ESCURO, VINHO
from components import Botao

class TelaInstrucoes:
    def __init__(self, jogador):
        """Inicializa a tela de instruções."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Inicializa o módulo de fonte
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        #self.imagem_fundo = pygame.image.load("assets/img/tela_vinho.jpg")
        #self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 48)
        self.fonte_texto = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 28)
        self.fonte_botao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 36)
        #self.fonte_emoji = pygame.font.SysFont('Segoe UI Emoji', 28) 
        
        # Título da tela
        self.titulo_texto = self.fonte_titulo.render("INSTRUÇÕES", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Botão para voltar
        self.botao_voltar = Botao(
            LARGURA // 2 - 100,
            ALTURA - 100,
            200,
            50,
            "VOLTAR",
            self.fonte_botao
        )
        
        # Lista de instruções
        self.instrucoes = [
            "BLACKJACK:",
            "- Levante x dedos para apostar: Um dedo para 10 créditos, Dois dedos para 50 créditos, Três dedos para 100 créditos",
            "- Use gestos para jogar: Joinha para HIT, Polegar para baixo para STAND",
            "- Use gestos para jogar novamente: Joinha ",
            "- Você pode fazer tudo isso com o mouse também, mas aí não tem muita graça, né?",
            "",
            "FOX WHEEL:                                                                      FOX FEVER:",
            "- Escolha um símbolo e aposte                                               - Slot machine com símbolos especiais",
            "- A roda girará e você ganha se o marcador parar no seu símbolo   - Ganhe com combinações de 3 símbolos iguais",
            "- Cada símbolo tem seu próprio multiplicador                             - Wild substitui qualquer símbolo (coringa)",
            "",
            "CONTROLES de APOSTA para FOX WHEEL e FOX FEVER:",
            "- Use o mouse para navegar pelos menus",
            "- Ajuste suas apostas com os botões +/- ou x2/:2 para colocar o valor que deseja jogar por rodada",
        ]

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica clique no botão voltar
            if self.botao_voltar.atualizar(evento):
                return "inicio"
        
        return "instrucoes"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela."""
        # Desenha o fundo
        #tela.blit(self.imagem_fundo, (0, 0))
        tela.fill(VINHO)
        # Desenha um overlay semi-transparente
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        tela.blit(overlay, (0, 0))
        
        # Desenha o título
        pygame.draw.rect(tela, VINHO, (LARGURA//2 - 150, 20, 300, 70), border_radius=10)
        pygame.draw.rect(tela, DOURADO, (LARGURA//2 - 150, 20, 300, 70), width=3, border_radius=10)
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Desenha as instruções
        y = 120
        for linha in self.instrucoes:
            if linha == "":
                y += 20  # Espaço extra entre seções
                continue
                
            if linha.endswith(":"):  # Títulos das seções
                texto = self.fonte_texto.render(linha, True, DOURADO)
                y += 10  # Espaço extra antes de nova seção
            else:
                texto = self.fonte_texto.render(linha, True, BRANCO)
            
            rect = texto.get_rect(midleft=(50, y))
            tela.blit(texto, rect)
            y += 35  # Espaço entre linhas
        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)