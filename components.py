import pygame
from config import BRANCO, PRETO, VERMELHO, DOURADO, VINHO 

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
        
class BotaoJogo:
    def __init__(self, x, y, largura, altura, texto, imagem_path, fonte, cor_texto=DOURADO, cor_fundo=VINHO):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.fonte = fonte
        self.cor_texto = cor_texto
        self.cor_texto_hover = (255, 255, 200)  # Cor mais clara quando hover
        self.texto_renderizado = fonte.render(texto, True, cor_texto)
        self.texto_rect = self.texto_renderizado.get_rect(center=(x + largura//2, y + altura - 32))
        
        # Carrega a imagem do ícone
        self.imagem_original = pygame.image.load(imagem_path)
        self.imagem_original = pygame.transform.scale(self.imagem_original, (largura - 20, altura - 20))
        self.imagem = self.imagem_original.copy()
        self.imagem_rect = self.imagem.get_rect(center=(x + largura//2, y + altura//2 ))
        
        self.cor_borda = DOURADO
        self.cor_borda_hover = (255, 255, 180)  # Dourado mais claro para hover
        self.cor_fundo = cor_fundo
        self.hover = False
        self.ativo = True
        
        # Parâmetros para efeitos visuais
        self.largura_original = largura
        self.altura_original = altura
        self.escala_hover = 1.05  # Escala ao passar o mouse
    
    def atualizar(self, evento):
        if not self.ativo:
            return False
        
        mouse_pos = pygame.mouse.get_pos()
        hover_anterior = self.hover
        self.hover = self.rect.collidepoint(mouse_pos)
        
        # Se o estado de hover mudou, atualiza a aparência
        if hover_anterior != self.hover:
            self._atualizar_aparencia()
            
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect.collidepoint(evento.pos):
                return True
        return False
    
    def _atualizar_aparencia(self):
        centro_x = self.rect.centerx
        centro_y = self.rect.centery
        
        if self.hover and self.ativo:
            # Atualiza o texto para cor hover
            self.texto_renderizado = self.fonte.render(self.texto, True, self.cor_texto_hover)
            
            # Aumenta levemente o tamanho do botão
            nova_largura = int(self.largura_original * self.escala_hover)
            nova_altura = int(self.altura_original * self.escala_hover)

        else:
            # Retorna ao normal
            self.texto_renderizado = self.fonte.render(self.texto, True, self.cor_texto)
            nova_largura = self.largura_original
            nova_altura = self.altura_original
        
        # Atualiza o retângulo mantendo o centro
        self.rect.width = nova_largura
        self.rect.height = nova_altura
        self.rect.centerx = centro_x
        self.rect.centery = centro_y
        
        # Atualiza posições
        self.imagem_rect = self.imagem.get_rect(center=(centro_x, self.rect.y + nova_altura//2 ))
    
    def desenhar(self, tela):
        # Desenha o fundo do botão (agora sempre com a mesma cor)
        cor_fundo_atual = self.cor_fundo
        if not self.ativo:
            cor_fundo_atual = (100, 100, 100)  # Cinza para botões inativos
        
        # Desenha o botão com a cor de fundo atual
        pygame.draw.rect(tela, cor_fundo_atual, self.rect, border_radius=15)
        
        # Desenha a borda com cor diferente ao passar o mouse
        cor_borda_atual = self.cor_borda_hover if self.hover and self.ativo else self.cor_borda
        largura_borda = 6 if self.hover and self.ativo else 4  # Borda mais grossa no hover
        
        pygame.draw.rect(tela, cor_borda_atual, self.rect, width=largura_borda, border_radius=15)
        
        # Desenha um brilho ao redor quando hover (opcional)
        if self.hover and self.ativo:
            # Cria um retângulo ligeiramente maior para o efeito de brilho
            rect_brilho = self.rect.inflate(8, 8)
            pygame.draw.rect(tela, (255, 255, 200, 128), rect_brilho, width=2, border_radius=18)
        
        # Desenha o ícone e o texto
        tela.blit(self.imagem, self.imagem_rect)
        tela.blit(self.texto_renderizado, self.texto_rect)
    
    def set_ativo(self, ativo):
        if self.ativo != ativo:
            self.ativo = ativo
            self._atualizar_aparencia()