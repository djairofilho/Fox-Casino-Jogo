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
        
        # Carrega o ranking do arquivo
        self.carregar_ranking()

    def carregar_ranking(self):
        """Carrega o ranking do arquivo JSON e atualiza com dados do jogador atual."""
        try:
            # Cria o diretório para o arquivo se não existir
            ranking_dir = os.path.dirname('ranking.json')
            if ranking_dir and not os.path.exists(ranking_dir):
                os.makedirs(ranking_dir)
            
            # Carrega ou inicializa o ranking
            if os.path.exists('ranking.json'):
                with open('ranking.json', 'r', encoding='utf-8') as arquivo:
                    try:
                        self.ranking_data = json.load(arquivo)
                    except json.JSONDecodeError:
                        print("Arquivo de ranking corrompido. Criando novo ranking.")
                        self.ranking_data = []
            else:
                self.ranking_data = []
            
            # Atualiza ou adiciona o jogador atual
            if self.jogador.nome and self.jogador.obter_saldo() > 0:
                # Remove entrada antiga do jogador se existir
                self.ranking_data = [x for x in self.ranking_data if x[0] != self.jogador.nome]
                # Adiciona entrada atualizada
                self.ranking_data.append([self.jogador.nome, self.jogador.obter_saldo()])
            
            # Ordena o ranking por pontuação
            self.ranking_data.sort(key=lambda x: int(x[1]), reverse=True)
            
            # Mantém apenas os top 10
            self.ranking_data = self.ranking_data[:10]
            
            # Salva o ranking atualizado
            self.salvar_ranking()
            
        except Exception as e:
            print(f"Erro ao carregar ranking: {e}")
            self.ranking_data = []

    def salvar_ranking(self):
        """Salva o ranking em um arquivo JSON."""
        try:
            # Garante que os dados são serializáveis
            dados_para_salvar = []
            for entrada in self.ranking_data:
                nome = str(entrada[0])
                pontos = int(entrada[1])
                dados_para_salvar.append([nome, pontos])
            
            # Salva o arquivo com encoding UTF-8
            with open('ranking.json', 'w', encoding='utf-8') as arquivo:
                json.dump(dados_para_salvar, arquivo, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Erro ao salvar ranking: {e}")

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela de ranking."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                self.salvar_ranking()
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
        
        # Mostra informações do jogador atual
        saldo_texto = self.fonte_texto.render(f"Seu saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        saldo_rect = saldo_texto.get_rect(topright=(LARGURA - 20, 20))
        tela.blit(saldo_texto, saldo_rect)

        # Desenha o quadro do ranking
        ranking_rect = pygame.Rect(LARGURA//2 - 300, 100, 600, 500)
        pygame.draw.rect(tela, DOURADO, ranking_rect, border_radius=15)
        pygame.draw.rect(tela, PRETO, ranking_rect.inflate(-4, -4), border_radius=15)
        
        # Desenha cabeçalho
        header = self.fonte_ranking.render("Posição    Jogador    Fichas", True, DOURADO)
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
            # Destaca o jogador atual
            cor_nome = VERDE if nome == self.jogador.nome else BRANCO
            texto_nome = self.fonte_ranking.render(nome, True, cor_nome)
            texto_pontos = self.fonte_ranking.render(str(pontos), True, DOURADO)
            
            tela.blit(texto_pos, (ranking_rect.left + 50, y))
            tela.blit(texto_nome, (ranking_rect.left + 200, y))
            tela.blit(texto_pontos, (ranking_rect.right - 150, y))
        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)