import pygame
from inicio import TelaInicio
from salao import TelaSalao
from roleta import TelaRoleta
from foxfever import TelaFoxFever
from salao1 import TelaSalao1
from jogo_blackjack import TelaBlackjack  # Placeholder para a tela de Blackjack
from config import LARGURA, ALTURA, FPS

class Main:
    def __init__(self):
        """Inicializa os atributos principais do jogo."""
        self.tela = None
        self.relogio = None
        self.telas = {
            "inicio": TelaInicio(),
            "salao": TelaSalao(),
            "roleta": TelaRoleta(),
            "foxfever": TelaFoxFever(),
            "salao1": TelaSalao1(),
            "blackjack": TelaBlackjack(),  # Placeholder para a tela de Blackjack
        }
        self.tela_atual = "inicio"
        
        self.rodando = True


    def inicializa(self):
        """Inicializa o Pygame e configura a tela e o relógio."""
        pygame.init()
        pygame.font.init()
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption("Casino Fox")
        self.relogio = pygame.time.Clock()
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)

    def game_loop(self):
        """Executa o loop principal do jogo."""
        while self.rodando:
            proxima_tela = self.telas[self.tela_atual].atualizar()
            if proxima_tela == "sair":
                self.rodando = False
            elif proxima_tela != self.tela_atual:
                self.tela_atual = proxima_tela

            self.telas[self.tela_atual].desenhar(self.tela)
            pygame.display.flip()
            self.relogio.tick(FPS)

    def executar(self):
        """Inicia o jogo."""
        self.inicializa()
        self.game_loop()
        pygame.quit()
        
if __name__ == "__main__":
    jogo = Main()
    jogo.executar()