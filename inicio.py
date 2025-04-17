import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS
from components import Botao, BotaoJogo  
import os

class TelaInicio:
    def __init__(self, jogador):
        """Inicializa a tela de início do jogo."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Inicializa o módulo de fonte explicitamente
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load(os.path.join('assets\img', 'tela_inicio.png'))
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_botao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 36)
        self.fonte_texto = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 28)
        
        # Campo de entrada de nome de usuário (inicializado com nome do jogador se existir)
        self.nome_usuario = self.jogador.nome if self.jogador.nome else "               Digite seu nome               "
        self.campo_usuario = pygame.Rect(38,384, 410, 63)
        self.campo_ativo = False
        self.label_usuario = self.fonte_texto.render("Nome de Usuário:", True, BRANCO)
        self.label_usuario_rect = self.label_usuario.get_rect(bottomleft=(self.campo_usuario.left, self.campo_usuario.top - 10))
        
        # Botões (usando a classe Botao)
        self.botao_jogar = Botao(38, 472, 410, 70, "JOGAR", self.fonte_botao)
        self.botao_sair = Botao(38, 647, 410, 50, "SAIR", self.fonte_botao)
        self.botao_instruções = Botao(38, 568, 410, 58, "INSTRUÇÕES", self.fonte_botao)

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela de início."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica se clicou no campo de texto
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.campo_usuario.collidepoint(evento.pos):
                    self.campo_ativo = True
                    # não apaga o texto se o campo já estiver ativo
                    if self.nome_usuario == "               Digite seu nome               ": 
                        self.nome_usuario = ""
                else:
                    self.campo_ativo = False
            
            # Verifica cliques nos botões usando a classe Botao
            if self.botao_jogar.atualizar(evento):
                if self.nome_usuario == "               Digite seu nome               ":
                    return "inicio"  
                if self.nome_usuario.strip():  # Só permite jogar se tiver um nome
                    # Retornar o formato "salao:nome_do_jogador" em vez de apenas "salao"
                    return f"salao:{self.nome_usuario.strip()}"
            if self.botao_instruções.atualizar(evento):
                return "inicio" # temporariamente, depois adicionar a tela de instruções
            if self.botao_sair.atualizar(evento):
                return "sair"
            
            
            # Processa entrada de texto
            if evento.type == pygame.KEYDOWN:
                if self.campo_ativo:
                    if evento.key == pygame.K_RETURN:
                        if self.nome_usuario.strip():  # Se o nome não estiver vazio
                            # Também retornar com o nome quando pressionar Enter
                            return f"salao:{self.nome_usuario.strip()}"
                    elif evento.key == pygame.K_BACKSPACE:
                        self.nome_usuario = self.nome_usuario[:-1]
                    else:
                        # Limita o tamanho do nome a 20 caracteres
                        if len(self.nome_usuario) < 20:
                            self.nome_usuario += evento.unicode
        
    # Continua na mesma tela
        return "inicio"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela de início."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        texto_campo = self.fonte_texto.render(self.nome_usuario, True, BRANCO)
        texto_rect = texto_campo.get_rect(midleft=(self.campo_usuario.left + 10, self.campo_usuario.centery))
        
        # Desenha o campo de entrada de texto
        cor_campo = DOURADO if self.campo_ativo else BRANCO
        pygame.draw.rect(tela, PRETO, self.campo_usuario, border_radius=5)
        pygame.draw.rect(tela, cor_campo, self.campo_usuario, width=2, border_radius=5)
        

                # Adiciona um cursor piscante quando o campo está ativo
        if self.campo_ativo and pygame.time.get_ticks() % 1000 < 500:
            cursor_x = texto_rect.right + 2
            pygame.draw.line(tela, BRANCO, 
                             (cursor_x, self.campo_usuario.top + 10),
                             (cursor_x, self.campo_usuario.bottom - 10), 2)
        
        # Desenha os botões usando a classe Botao

        self.botao_jogar.desenhar(tela)
        self.botao_sair.desenhar(tela)
        # Renderiza o texto do campo
        texto_campo = self.fonte_texto.render(self.nome_usuario, True, BRANCO)
        # Limita o texto ao tamanho do campo
        texto_rect = texto_campo.get_rect(midleft=(self.campo_usuario.left + 10, self.campo_usuario.centery))
        tela.blit(texto_campo, texto_rect)
        
        
        # Desenha os botões usando a classe Botao
        

        self.botao_jogar.desenhar(tela)
        self.botao_sair.desenhar(tela)
        self.botao_instruções.desenhar(tela)
        
        # Desenha mensagem de boas-vindas ou instrução se o usuário não estiver definido
				# Se o nome do usuário estiver definido, exibe uma mensagem de boas-vindas

