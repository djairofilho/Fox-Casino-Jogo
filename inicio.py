import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS

class TelaInicio:
    def __init__(self):
        """Inicializa a tela de início do jogo."""
        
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
        
        # Campo de entrada de nome de usuário
        self.nome_usuario = ""
        self.campo_usuario = pygame.Rect(LARGURA // 2 - 200, ALTURA // 2 - 80, 400, 50)
        self.campo_ativo = False
        self.label_usuario = self.fonte_texto.render("Nome de Usuário:", True, BRANCO)
        self.label_usuario_rect = self.label_usuario.get_rect(bottomleft=(self.campo_usuario.left, self.campo_usuario.top - 10))
        
        # Botões
        self.botao_jogar = pygame.Rect(LARGURA // 2 - 150, ALTURA // 2 + 20, 300, 60)
        self.botao_sair = pygame.Rect(LARGURA // 2 - 150, ALTURA // 2 + 120, 300, 60)
        
        self.texto_jogar = self.fonte_botao.render("JOGAR", True, BRANCO)
        self.texto_jogar_rect = self.texto_jogar.get_rect(center=self.botao_jogar.center)
        
        self.texto_sair = self.fonte_botao.render("SAIR", True, BRANCO)
        self.texto_sair_rect = self.texto_sair.get_rect(center=self.botao_sair.center)
        
        # Estado dos botões (para efeito hover)
        self.botao_jogar_hover = False
        self.botao_sair_hover = False

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela de início."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica cliques nos botões
            if evento.type == pygame.MOUSEBUTTONDOWN:
                # Verifica se clicou no campo de texto
                if self.campo_usuario.collidepoint(evento.pos):
                    self.campo_ativo = True
                else:
                    self.campo_ativo = False
                
                # Verifica cliques nos botões
                if self.botao_jogar.collidepoint(evento.pos):
                    if self.nome_usuario.strip():  # Só permite jogar se tiver um nome
                        return "jogo"
                elif self.botao_sair.collidepoint(evento.pos):
                    return "sair"
            
            # Verifica mouse sobre os botões (hover)
            if evento.type == pygame.MOUSEMOTION:
                self.botao_jogar_hover = self.botao_jogar.collidepoint(evento.pos)
                self.botao_sair_hover = self.botao_sair.collidepoint(evento.pos)
            
            # Processa entrada de texto
            if evento.type == pygame.KEYDOWN:
                if self.campo_ativo:
                    if evento.key == pygame.K_RETURN:
                        if self.nome_usuario.strip():  # Se o nome não estiver vazio
                            return "jogo"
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
        
        # Desenha os botões (com efeito hover)
        cor_botao_jogar = VERMELHO if self.botao_jogar_hover else PRETO
        cor_botao_sair = VERMELHO if self.botao_sair_hover else PRETO
        
        # Botão jogar fica desativado se não houver nome
        if not self.nome_usuario.strip():
            cor_botao_jogar = (100, 100, 100)  # Cinza para indicar desativado
        
        pygame.draw.rect(tela, cor_botao_jogar, self.botao_jogar, border_radius=10)
        pygame.draw.rect(tela, cor_botao_sair, self.botao_sair, border_radius=10)
        
        # Adiciona borda aos botões
        pygame.draw.rect(tela, DOURADO, self.botao_jogar, width=2, border_radius=10)
        pygame.draw.rect(tela, DOURADO, self.botao_sair, width=2, border_radius=10)
        
        # Desenha o texto dos botões
        tela.blit(self.texto_jogar, self.texto_jogar_rect)
        tela.blit(self.texto_sair, self.texto_sair_rect)
        
        # Desenha mensagem de boas-vindas ou instrução
        if self.nome_usuario.strip():
            mensagem = self.fonte_botao.render(f"Bem-vindo, {self.nome_usuario}!", True, BRANCO)
        else:
            mensagem = self.fonte_botao.render("Digite seu nome para jogar", True, BRANCO)
        mensagem_rect = mensagem.get_rect(center=(LARGURA // 2, ALTURA - 100))
        tela.blit(mensagem, mensagem_rect)