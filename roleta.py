import pygame
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERMELHO
from components import Botao

class TelaRoleta:
    def __init__(self):
        """Inicializa a tela da Roleta."""

        if not pygame.font.get_init():
            pygame.font.init()

        self.imagem_fundo = pygame.image.load("assets/img/roleta.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))

        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)

        self.titulo_texto = self.fonte_titulo.render("ROLETA DA SORTE", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))

        self.botao_girar = Botao(LARGURA // 2 - 150, ALTURA // 2, 300, 60, "GIRAR ROLETA", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        self.mensagem = ""

    def atualizar(self):
        """Processa eventos e atualiza a tela da roleta."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if self.botao_girar.atualizar(evento):
                self.mensagem = "Você ganhou R$100!"  # Lógica de exemplo
            if self.botao_voltar.atualizar(evento):
                return "salao"
        return "roleta"

    def desenhar(self, tela):
        tela.blit(self.imagem_fundo, (0, 0))

        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        tela.blit(overlay, (0, 0))

        tela.blit(self.titulo_texto, self.titulo_rect)

        self.botao_girar.desenhar(tela)
        self.botao_voltar.desenhar(tela)

        if self.mensagem:
            fonte_msg = pygame.font.SysFont("arial", 32, bold=True)
            texto_msg = fonte_msg.render(self.mensagem, True, VERMELHO)
            texto_rect = texto_msg.get_rect(center=(LARGURA // 2, ALTURA // 2 + 100))
            tela.blit(texto_msg, texto_rect)
