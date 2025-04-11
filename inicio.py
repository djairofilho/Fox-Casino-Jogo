import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS
from components import Botao  

class TelaInicio:
    def __init__(self, jogador):
        """Inicializa a tela de início do jogo."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Inicializa o módulo de fonte explicitamente
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/inicio.jpg")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.SysFont("arial", 72, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        self.fonte_texto = pygame.font.SysFont("arial", 28)
        
        # Título do jogo
        self.titulo_texto = self.fonte_titulo.render("CASSINO FOX", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, ALTURA // 5))
        
        # Campo de entrada de nome de usuário (inicializado com nome do jogador se existir)
        self.nome_usuario = self.jogador.nome if self.jogador.nome else ""
        self.campo_usuario = pygame.Rect(LARGURA // 2 - 200, ALTURA // 2 - 80, 400, 50)
        self.campo_ativo = False
        self.label_usuario = self.fonte_texto.render("Nome de Usuário:", True, BRANCO)
        self.label_usuario_rect = self.label_usuario.get_rect(bottomleft=(self.campo_usuario.left, self.campo_usuario.top - 10))
        
        # Botões (usando a classe Botao)
        self.botao_jogar = Botao(LARGURA // 2 - 150, ALTURA // 2 + 20, 300, 60, "JOGAR", self.fonte_botao)
        self.botao_sair = Botao(LARGURA // 2 - 150, ALTURA // 2 + 120, 300, 60, "SAIR", self.fonte_botao)

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela de início."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica se clicou no campo de texto
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if self.campo_usuario.collidepoint(evento.pos):
                    self.campo_ativo = True
                else:
                    self.campo_ativo = False
            
            # Verifica cliques nos botões usando a classe Botao
            if self.botao_jogar.atualizar(evento):
                if self.nome_usuario.strip():  # Só permite jogar se tiver um nome
                    # Retornar o formato "salao:nome_do_jogador" em vez de apenas "salao"
                    return f"salao:{self.nome_usuario.strip()}"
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
        
        # Adiciona uma camada semi-transparente sobre o fundo para melhorar a legibilidade
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))  # Preto com 50% de transparência
        tela.blit(overlay, (0, 0))
        
        # Desenha o título
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Desenha o label do campo de usuário
        tela.blit(self.label_usuario, self.label_usuario_rect)
        
        # Desenha o campo de entrada de texto
        cor_campo = DOURADO if self.campo_ativo else BRANCO
        pygame.draw.rect(tela, PRETO, self.campo_usuario, border_radius=5)
        pygame.draw.rect(tela, cor_campo, self.campo_usuario, width=2, border_radius=5)
        
        # Renderiza o texto do campo
        texto_campo = self.fonte_texto.render(self.nome_usuario, True, BRANCO)
        # Limita o texto ao tamanho do campo
        texto_rect = texto_campo.get_rect(midleft=(self.campo_usuario.left + 10, self.campo_usuario.centery))
        tela.blit(texto_campo, texto_rect)
        
        # Adiciona um cursor piscante quando o campo está ativo
        if self.campo_ativo and pygame.time.get_ticks() % 1000 < 500:
            cursor_x = texto_rect.right + 2
            pygame.draw.line(tela, BRANCO, 
                             (cursor_x, self.campo_usuario.top + 10),
                             (cursor_x, self.campo_usuario.bottom - 10), 2)
        
        # Desenha os botões usando a classe Botao
        self.botao_jogar.set_ativo(bool(self.nome_usuario.strip()))  # Ativa/desativa o botão com base no nome
        self.botao_jogar.desenhar(tela)
        self.botao_sair.desenhar(tela)
        
        # Desenha mensagem de boas-vindas ou instrução
        if self.nome_usuario.strip():
            mensagem = self.fonte_botao.render(f"Bem-vindo, {self.nome_usuario}!", True, BRANCO)
        else:
            mensagem = self.fonte_botao.render("Digite seu nome para jogar", True, BRANCO)
        mensagem_rect = mensagem.get_rect(center=(LARGURA // 2, ALTURA - 100))
        tela.blit(mensagem, mensagem_rect)
        
        # Desenha informações do jogador se houver saldo
        # if self.jogador.obter_saldo() > 0:
        #     saldo_texto = self.fonte_texto.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        #     saldo_rect = saldo_texto.get_rect(topright=(LARGURA - 20, 20))
        #     tela.blit(saldo_texto, saldo_rect)