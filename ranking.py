import pygame
import json
import os
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO
from components import Botao

class TelaRanking:
    def __init__(self, jogador):
        """Inicializa a tela de ranking."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/fundo_ranking_transparente.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 48)
        self.fonte_texto = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 36)
        self.fonte_ranking = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 32)
        
        # Título do ranking
        self.titulo_texto = self.fonte_titulo.render("RANKING DOS JOGADORES", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Botão de voltar
        self.botao_voltar = Botao(400, ALTURA - 98, 400, 70, "VOLTAR", self.fonte_texto)
        
        # Carrega o ranking do arquivo
        self.carregar_ranking()

    def carregar_ranking(self):
        """Carrega o ranking do arquivo dados.json."""
        try:
            nome_arquivo = "dados/dados.json"
            
            if not os.path.exists(nome_arquivo):
                self.ranking_data = []
                return
            
            with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
                try:
                    dados_jogadores = json.load(arquivo)
                    
                    # Extrai nome e saldo de cada jogador
                    self.ranking_data = [[jogador["nome"], jogador["saldo"]] 
                                       for jogador in dados_jogadores]
                    
                    # Ordena o ranking por saldo
                    self.ranking_data.sort(key=lambda x: int(x[1]), reverse=True)
                    
                    # Mantém apenas os top 10
                    self.ranking_data = self.ranking_data[:10]
                    
                except json.JSONDecodeError:
                    print("Arquivo de dados corrompido.")
                    self.ranking_data = []
                    
        except Exception as e:
            print(f"Erro ao carregar ranking: {e}")
            self.ranking_data = []


    def atualizar(self):
        """Processa eventos e atualiza o estado da tela de ranking."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.salvar_ranking()
                return "sair"
            
            if self.botao_voltar.atualizar(evento):
                return "salao"
        
        return "ranking"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela de ranking."""

        # Desenha o quadro do ranking
        ranking_rect = pygame.Rect(LARGURA//2 - 645, 155, 695, 450)
        pygame.draw.rect(tela, DOURADO, ranking_rect, border_radius=15)
        pygame.draw.rect(tela, PRETO, ranking_rect.inflate(-4, -4), border_radius=15)
        
        #desenha o fundo pro braço da raposa cobrir o ranking
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Desenha ranking
        for i, (nome, pontos) in enumerate(self.ranking_data):
            y = 200 + i * 40
            posicao = f"#{i+1}"
            texto_pos = self.fonte_ranking.render(posicao, True, DOURADO)
            # Destaca o jogador atual
            cor_nome = VERDE if nome == self.jogador.nome else BRANCO
            texto_nome = self.fonte_ranking.render(nome, True, cor_nome)
            texto_pontos = self.fonte_ranking.render(str(pontos), True, DOURADO)
            
            tela.blit(texto_pos, (ranking_rect.left + 50, y))
            tela.blit(texto_nome, (ranking_rect.left + 200, y))
            tela.blit(texto_pontos, (ranking_rect.right - 150, y))
        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)