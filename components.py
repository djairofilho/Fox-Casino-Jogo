import pygame
from config import BRANCO, PRETO, VERMELHO, DOURADO

class Botao:
    def __init__(self, x, y, largura, altura, texto, fonte, cor_texto=BRANCO, cor_fundo=PRETO, cor_hover=VERMELHO, cor_borda=DOURADO):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = fonte.render(texto, True, cor_texto)
        self.texto_rect = self.texto.get_rect(center=self.rect.center)
        self.cor_fundo = cor_fundo
        self.cor_hover = cor_hover
        self.cor_borda = cor_borda
        self.hover = False
        self.ativo = True  # Novo: estado do botão (ativo/desativado)

    def atualizar(self, evento):
        if not self.ativo:
            return False
        if evento.type == pygame.MOUSEMOTION:
            self.hover = self.rect.collidepoint(evento.pos)
        if evento.type == pygame.MOUSEBUTTONDOWN and self.rect.collidepoint(evento.pos):
            return True
        return False

    def desenhar(self, tela):
        if not self.ativo:
            cor_atual = (100, 100, 100)  # Cinza para indicar desativado
        else:
            cor_atual = self.cor_hover if self.hover else self.cor_fundo
        pygame.draw.rect(tela, cor_atual, self.rect, border_radius=10)
        pygame.draw.rect(tela, self.cor_borda, self.rect, width=2, border_radius=10)
        tela.blit(self.texto, self.texto_rect)

    def set_ativo(self, ativo):
        self.ativo = ativo