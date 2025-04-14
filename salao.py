import pygame
import os
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS
from components import Botao

class BotaoJogo:
    def __init__(self, x, y, largura, altura, texto, imagem_path, fonte, cor_texto=DOURADO):
        """Inicializa um botão de jogo com ícone."""
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.fonte = fonte
        self.texto_renderizado = fonte.render(texto, True, cor_texto)
        self.texto_rect = self.texto_renderizado.get_rect(center=(x + largura//2, y + altura - 30))
        
        # Carrega a imagem do ícone
        self.imagem = pygame.image.load(imagem_path)
        self.imagem = pygame.transform.scale(self.imagem, (largura - 20, altura - 60))
        self.imagem_rect = self.imagem.get_rect(center=(x + largura//2, y + altura//2 - 15))
        
        self.cor_borda = DOURADO
        self.cor_fundo = PRETO
        self.cor_hover = (80, 40, 0)  # Marrom escuro para hover
        self.hover = False
        self.ativo = True

    def atualizar(self, evento):
        if not self.ativo:
            return False
        if evento.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(evento.pos)
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect.collidepoint(evento.pos):
                return True
        return False

    def desenhar(self, tela):
        # Desenha o fundo do botão
        cor_atual = self.cor_hover if self.hover else self.cor_fundo
        if not self.ativo:
            cor_atual = (100, 100, 100)  # Cinza para botões inativos
            
        pygame.draw.rect(tela, cor_atual, self.rect, border_radius=15)
        pygame.draw.rect(tela, self.cor_borda, self.rect, width=4, border_radius=15)
        
        # Desenha o ícone e o texto
        tela.blit(self.imagem, self.imagem_rect)
        tela.blit(self.texto_renderizado, self.texto_rect)

    def set_ativo(self, ativo):
        self.ativo = ativo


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
        
        # Calcula posições para os botões baseadas na largura da tela
        espaco_entre_botoes = 40
        largura_botao = 220
        altura_botao = 280
        posicao_y = ALTURA // 2 - altura_botao // 2
        
        # Calcula a largura total ocupada pelos 3 botões + 2 espaços
        largura_total = 3 * largura_botao + 2 * espaco_entre_botoes
        posicao_x_inicial = (LARGURA - largura_total) // 2
        
        # Cria os botões com ícones para os jogos
        self.botao_blackjack = BotaoJogo(
            posicao_x_inicial, 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "BLACKJACK", 
            "assets/img/blackjack_icon.png", 
            self.fonte_botao
        )
        
        self.botao_foxfever = BotaoJogo(
            posicao_x_inicial + largura_botao + espaco_entre_botoes, 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "FOX FEVER", 
            "assets/img/foxfever_icon.png", 
            self.fonte_botao
        )
        
        self.botao_foxwheel = BotaoJogo(
            posicao_x_inicial + 2 * (largura_botao + espaco_entre_botoes), 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "ROLETA", 
            "assets/img/roleta_icon.png", 
            self.fonte_botao
        )
        
        # Botão para voltar
        self.botao_voltar = Botao(LARGURA // 2 - 150, ALTURA - 80, 300, 60, "VOLTAR", self.fonte_botao)
        
        # Descrições dos jogos
        self.descricao_blackjack = self.fonte_descricao.render("Jogue contra o dealer!", True, BRANCO)
        self.descricao_foxfever = self.fonte_descricao.render("Raposa tá pagando!", True, BRANCO)
        self.descricao_foxwheel = self.fonte_descricao.render("Aposte na sua sorte!", True, BRANCO)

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
        
        # Desenha as descrições abaixo dos botões
        descricao_blackjack_rect = self.descricao_blackjack.get_rect(
            center=(self.botao_blackjack.rect.centerx, self.botao_blackjack.rect.bottom + 30)
        )
        descricao_foxfever_rect = self.descricao_foxfever.get_rect(
            center=(self.botao_foxfever.rect.centerx, self.botao_foxfever.rect.bottom + 30)
        )
        descricao_foxwheel_rect = self.descricao_foxwheel.get_rect(
            center=(self.botao_foxwheel.rect.centerx, self.botao_foxwheel.rect.bottom + 30)
        )
        
        tela.blit(self.descricao_blackjack, descricao_blackjack_rect)
        tela.blit(self.descricao_foxfever, descricao_foxfever_rect)
        tela.blit(self.descricao_foxwheel, descricao_foxwheel_rect)
        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)

