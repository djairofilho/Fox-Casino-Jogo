import pygame
import os
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS, DOURADO_ESCURO, VINHO
from components import Botao, BotaoJogo




class TelaSalao:
    def __init__(self, jogador):
        """Inicializa a tela do salão do cassino com botões baseados em ícones."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Inicializa o módulo de fonte
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/salão_jogos.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 48)
        self.fonte_botao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 36)
        self.fonte_descricao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 24)
        
        # Título do salão
        self.titulo_texto = self.fonte_titulo.render("SALÃO PRINCIPAL", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Aumenta o tamanho dos botões
        largura_botao = 300  # Aumentado de 220
        altura_botao = 400   # Aumentado de 280
        
        # Calcula posições para os botões baseadas na largura da tela
        espaco_entre_botoes = 40
        posicao_y = ALTURA // 2 - altura_botao // 2
        
        # Calcula a largura total ocupada pelos 3 botões + 2 espaços
        largura_total = 3 * largura_botao + 2 * espaco_entre_botoes
        posicao_x_inicial = (LARGURA - largura_total) // 2
        
        # Cria os botões com ícones para os jogos
        self.botao_blackjack = BotaoJogo(
            posicao_x_inicial , 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "", 
            "assets/img/blackjack_icon.png", 
            self.fonte_botao
        )
        
        self.botao_foxfever = BotaoJogo(
            posicao_x_inicial + largura_botao + espaco_entre_botoes, 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "", 
            "assets/img/foxfever_icon.png", 
            self.fonte_botao
        )
        
        self.botao_foxwheel = BotaoJogo(
            posicao_x_inicial + 2 * (largura_botao + espaco_entre_botoes), 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "", 
            "assets/img/roleta_icon.png", 
            self.fonte_botao,
        )
        self.botao_ranking = BotaoJogo(
            1050 ,
            30,
            200,
            60,
            "RANKING",
            "assets/img/tela_vinho.jpg",
            self.fonte_botao,
				)
        self.botao_voltar = BotaoJogo(
            LARGURA // 2 - 180,
            ALTURA - 90,
            360,
            70,
            "VOLTAR",
            "assets/img/tela_vinho.jpg",
            self.fonte_botao,
				)
        # Botão para voltar 

        
        # Descrições dos jogos

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela do salão."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica cliques nos botões
            if self.botao_blackjack.atualizar(evento):
                return "blackjack"
            
            if self.botao_foxfever.atualizar(evento):
                return "foxfever2"
            
            if self.botao_foxwheel.atualizar(evento):
                return "foxwheel"
            
            if self.botao_voltar.atualizar(evento):
                return "inicio"
            
            if self.botao_ranking.atualizar(evento):
                return "ranking"
        
        # Continua na mesma tela
        return "salao"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela do salão."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Desenha o título
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Mostra nome e saldo do jogador
        nome_texto = self.fonte_botao.render(f"Jogador: {self.jogador.nome}", True, DOURADO)
        saldo_texto = self.fonte_botao.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        
        nome_rect = nome_texto.get_rect(topleft=(20, 20))
        saldo_rect = saldo_texto.get_rect(topleft=(20, 60))
        
        tela.blit(nome_texto, nome_rect)
        tela.blit(saldo_texto, saldo_rect)
        
        # Desenha os botões dos jogos
        self.botao_blackjack.desenhar(tela)
        self.botao_foxfever.desenhar(tela)
        self.botao_foxwheel.desenhar(tela)
        self.botao_ranking.desenhar(tela)
        
        # Desenha as descrições abaixo dos botões
        
        

        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)