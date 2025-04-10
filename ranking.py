import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO
from components import Botao

class TelaRanking:
    def __init__(self):
        """Inicializa a tela de ranking."""
        
        # Inicializa o módulo de fonte
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/iniciocartoon.jpg")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_texto = pygame.font.SysFont("arial", 36)
        self.fonte_ranking = pygame.font.SysFont("arial", 32)
        
        # Título do ranking
        self.titulo_texto = self.fonte_titulo.render("RANKING DOS JOGADORES", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Botão de voltar
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_texto)
        
        # Dados do ranking (exemplo)
        self.ranking_data = [
            ("João", 10000),
            ("Maria", 8500),
            ("Pedro", 7200),
            ("Ana", 6800),
            ("Lucas", 5500),
            ("Julia", 4200),
            ("Carlos", 3800),
            ("Paula", 3000),
            ("Miguel", 2500),
            ("Sofia", 2000)
        ]

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela de ranking."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            if self.botao_voltar.atualizar(evento):
                return "salao1"
        
        return "ranking"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela de ranking."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Adiciona overlay semi-transparente
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        tela.blit(overlay, (0, 0))
        
        # Desenha o título
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Desenha o quadro do ranking
        ranking_rect = pygame.Rect(LARGURA//2 - 300, 100, 600, 500)
        pygame.draw.rect(tela, DOURADO, ranking_rect, border_radius=15)
        pygame.draw.rect(tela, PRETO, ranking_rect.inflate(-4, -4), border_radius=15)
        
        # Desenha cabeçalho
        header = self.fonte_ranking.render("Posição    Jogador    Pontuação", True, DOURADO)
        header_rect = header.get_rect(center=(LARGURA//2, 140))
        tela.blit(header, header_rect)
        
        # Desenha linha separadora
        pygame.draw.line(tela, DOURADO, 
                        (ranking_rect.left + 20, 170),
                        (ranking_rect.right - 20, 170), 2)
        
        # Desenha ranking
        for i, (nome, pontos) in enumerate(self.ranking_data):
            y = 200 + i * 40
            posicao = f"#{i+1}"
            texto_pos = self.fonte_ranking.render(posicao, True, DOURADO)
            texto_nome = self.fonte_ranking.render(nome, True, BRANCO)
            texto_pontos = self.fonte_ranking.render(str(pontos), True, VERDE)
            
            # Posiciona os textos
            tela.blit(texto_pos, (ranking_rect.left + 50, y))
            tela.blit(texto_nome, (ranking_rect.left + 200, y))
            tela.blit(texto_pontos, (ranking_rect.right - 150, y))
        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)