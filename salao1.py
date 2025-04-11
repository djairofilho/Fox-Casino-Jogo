import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS
from components import Botao

class TelaSalao1:
    def __init__(self, jogador):
        """Inicializa a segunda tela do salão do cassino."""
        
        # Inicializa o módulo de fonte
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/salao1.jpg")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        
        # Título do salão
        self.titulo_texto = self.fonte_titulo.render("SALÃO PRINCIPAL - 2", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Botões dos elementos
        self.botao_loja = Botao(LARGURA // 4 - 150, ALTURA // 2, 300, 60, "LOJA", self.fonte_botao)
        self.botao_foxfever2 = Botao(LARGURA * 3 // 4 - 150, ALTURA // 2, 300, 60, "FOX FEVER", self.fonte_botao)
        self.botao_ranking = Botao(LARGURA//2-150, ALTURA // 5, 300, 60, "RANKING", self.fonte_botao)
        self.botao_voltar = Botao(LARGURA // 2 - 150, ALTURA - 100, 300, 60, "VOLTAR", self.fonte_botao)
        
        # Adiciona os botões de seta
        self.botao_seta_esquerda = Botao(40, ALTURA // 2 - 30, 60, 60, "<", self.fonte_botao)

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela do salão."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica clique no botão seta
            if self.botao_seta_esquerda.atualizar(evento):
                return "salao"
            
            # Verifica cliques nos botões
            if self.botao_loja.atualizar(evento):
                return "loja"
            
            if self.botao_foxfever2.atualizar(evento):
                return "foxfever"
            
            if self.botao_ranking.atualizar(evento):
                return "ranking"
            
            if self.botao_voltar.atualizar(evento):
                return "inicio"
        
        # Continua na mesma tela
        return "salao1"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela do salão."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Adiciona overlay semi-transparente
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))  # Preto com 50% de transparência
        tela.blit(overlay, (0, 0))
        
        # Desenha o título
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Desenha os botões
        self.botao_loja.desenhar(tela)
        self.botao_foxfever2.desenhar(tela)
        self.botao_ranking.desenhar(tela)
        self.botao_voltar.desenhar(tela)
        
        # Desenha o botão de seta
        self.botao_seta_esquerda.desenhar(tela)
        
        # Desenha descrições dos elementos
        descricao_loja = self.fonte_botao.render("Compre itens exclusivos!", True, BRANCO)
        descricao_ranking = self.fonte_botao.render("Veja os melhores!", True, BRANCO)
        descricao_foxfever2 = self.fonte_botao.render("Jogo de cartas elegante!", True, BRANCO)
        
        # Posiciona as descrições abaixo dos botões
        desc_loja_rect = descricao_loja.get_rect(centerx=LARGURA // 4, top=ALTURA // 2 + 80)
        desc_foxfever2_rect = descricao_foxfever2.get_rect(centerx=LARGURA * 3 // 4, top=ALTURA // 2 + 80)
        desc_ranking_rect = descricao_ranking.get_rect(centerx=LARGURA // 2, top=ALTURA // 5 + 80)
        
        tela.blit(descricao_ranking, desc_ranking_rect)
        tela.blit(descricao_loja, desc_loja_rect)
        tela.blit(descricao_foxfever2, desc_foxfever2_rect)