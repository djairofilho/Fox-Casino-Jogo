import pygame
import os

class SpriteAnimado(pygame.sprite.Sprite):
    def __init__(self, posicao, tamanho):
        """
        Inicializa o sprite animado
        posicao: tupla (x, y) com a posição central do sprite
        tamanho: tupla (largura, altura) com o tamanho desejado para os frames
        """
        super().__init__()
        self.frames = []
        self.frame_atual = 0
        self.tempo_animacao = 0
        self.atraso_animacao = 50  # Tempo entre frames em milissegundos
        self.esta_tocando = False
        self.tamanho = tamanho
        
        # Carrega os frames da animação
        self.carrega_frames()
        
        # Configura o primeiro frame
        self.image = self.frames[0] if self.frames else None
        self.rect = self.image.get_rect(center=posicao) if self.image else None
        
    def carrega_frames(self, caminho="assets/img/sprites"):
        """Carrega todos os frames da pasta de sprites"""
        self.frames = []
        # Lista todos os arquivos na pasta de sprites
        for i in range(3, 27):  # De 003 a 026
            caminho_frame = os.path.join(caminho, f"ezgif-frame-{i:03d}.png")
            if os.path.exists(caminho_frame):
                frame = pygame.image.load(caminho_frame)
                frame = pygame.transform.scale(frame, self.tamanho)
                self.frames.append(frame)
                
    def atualiza(self, tempo_atual):
        """
        Atualiza o frame atual da animação
        tempo_atual: tempo atual em milissegundos (de pygame.time.get_ticks())
        Retorna: True se a animação completou um ciclo, False caso contrário
        """
        if not self.esta_tocando:
            return False
            
        if tempo_atual - self.tempo_animacao > self.atraso_animacao:
            self.frame_atual = (self.frame_atual + 1) % len(self.frames)
            self.image = self.frames[self.frame_atual]
            self.tempo_animacao = tempo_atual
            
            # Retorna True se completou um ciclo
            if self.frame_atual == 0:
                self.esta_tocando = False
                return True
        return False
    
    def tocar(self):
        """Inicia a animação"""
        self.esta_tocando = True
        self.frame_atual = 0
        self.tempo_animacao = pygame.time.get_ticks()
        
    def desenha(self, superficie):
        """Desenha o sprite na superfície"""
        if self.image and self.rect:
            superficie.blit(self.image, self.rect)