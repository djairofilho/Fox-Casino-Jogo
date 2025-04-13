import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS
from components import Botao

class TelaSalao:
    def __init__(self, jogador):
        """Inicializa a tela do salão do cassino."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Inicializa o módulo de fonte
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/salao.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        
        # Título do salão
        self.titulo_texto = self.fonte_titulo.render("SALÃO PRINCIPAL", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Botões dos jogos
        self.botao_blackjack = Botao(LARGURA // 4 - 150, ALTURA // 2, 300, 60, "BLACKJACK", self.fonte_botao)
        self.botao_foxwheel = Botao(LARGURA * 3 // 4 - 150, ALTURA // 2, 300, 60, "FOX WHEEL", self.fonte_botao)
        self.botao_foxfever = Botao(LARGURA//2-150, ALTURA // 5, 300, 60, "FOX FEVER 2", self.fonte_botao)
        self.botao_voltar = Botao(LARGURA // 2 - 150, ALTURA - 100, 300, 60, "VOLTAR", self.fonte_botao)
        
        # Adiciona o botão de seta direita
        self.botao_seta = Botao(LARGURA - 100, ALTURA // 2 - 30, 60, 60, ">", self.fonte_botao)

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela do salão."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica cliques nos botões
            if self.botao_blackjack.atualizar(evento):
                return "blackjack"
            
            if self.botao_foxwheel.atualizar(evento):
                return "foxwheel"
            
            if self.botao_foxfever.atualizar(evento):
                return "foxfever2"
            
            if self.botao_seta.atualizar(evento):
                return "salao1"
            
            if self.botao_voltar.atualizar(evento):
                return "inicio"
        
        # Continua na mesma tela
        return "salao"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela do salão."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Adiciona overlay semi-transparente
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        tela.blit(overlay, (0, 0))
        
        # Desenha o título
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Mostra nome e saldo do jogador
        nome_texto = self.fonte_botao.render(f"Jogador: {self.jogador.nome}", True, DOURADO)
        saldo_texto = self.fonte_botao.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        
        nome_rect = nome_texto.get_rect(topleft=(20, 20))
        saldo_rect = saldo_texto.get_rect(topleft=(20, 60))
        
        tela.blit(nome_texto, nome_rect)
        tela.blit(saldo_texto, saldo_rect)
        
        # Desenha os botões
        self.botao_blackjack.desenhar(tela)
        self.botao_foxwheel.desenhar(tela)
        self.botao_foxfever.desenhar(tela)
        self.botao_voltar.desenhar(tela)
        
        # Desenha o botão de seta
        self.botao_seta.desenhar(tela)
        
        # Desenha descrições dos jogos
        descricao_blackjack = self.fonte_botao.render("Jogue contra o dealer!", True, BRANCO)
        descricao_foxfever = self.fonte_botao.render("Raposa tá pagando!", True, BRANCO)
        descricao_foxwheel = self.fonte_botao.render("Aposte na sua sorte!", True, BRANCO)
        
        # Posiciona as descrições abaixo dos botões
        desc_blackjack_rect = descricao_blackjack.get_rect(centerx=LARGURA // 4, top=ALTURA // 2 + 80)
        desc_foxwheel_rect = descricao_foxwheel.get_rect(centerx=LARGURA * 3 // 4, top=ALTURA // 2 + 80)
        desc_foxfever_rect = descricao_foxfever.get_rect(centerx=LARGURA // 2, top=ALTURA // 5 + 80)
        
        tela.blit(descricao_foxfever, desc_foxfever_rect)
        tela.blit(descricao_blackjack, desc_blackjack_rect)
        tela.blit(descricao_foxwheel, desc_foxwheel_rect)