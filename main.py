import pygame
from inicio import TelaInicio
from salao import TelaSalao
from roleta import TelaRoleta
from foxfever import TelaFoxFever
from foxfever2 import TelaFoxFever2
from salao1 import TelaSalao1
from blackjack import TelaBlackjack  
from ranking import TelaRanking
from foxwheel import TelaFoxWheel 
from jogador import Jogador
from config import LARGURA, ALTURA, FPS

class Main:
    def __init__(self):
        """Inicializa os atributos principais do jogo."""
        self.tela = None
        self.relogio = None
        self.jogador = Jogador()  # Inicializa um jogador vazio
        self.telas = {}  # Será preenchido depois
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
            resultado = self.telas[self.tela_atual].atualizar()
            
            # Lidando com o caso especial da tela de início
            if resultado == "sair":
                self.rodando = False
            elif resultado != self.tela_atual:
                if ":" in resultado:
                    # Formato esperado: "salao:nome_do_jogador"
                    tela, nome_jogador = resultado.split(":", 1)
                    self.criar_jogador(nome_jogador)
                    self.tela_atual = tela
                else:
                    # Se estiver entrando na tela de ranking, salva os dados do jogador
                    if resultado == "ranking" and self.jogador.nome:
                        self.telas["ranking"].carregar_ranking()  # Força atualização do ranking
                    self.tela_atual = resultado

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