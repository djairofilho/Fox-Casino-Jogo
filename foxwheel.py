import pygame
import random
import math
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO
from components import Botao

class TelaFoxWheel:
    def __init__(self, jogador):
        """Inicializa a tela do Fox Wheel."""
        # Armazena a referência do jogador
        self.jogador = jogador

        if not pygame.font.get_init():
            pygame.font.init()

        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/fundo_foxwheel2.jpeg")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        self.fundo_rect = self.imagem_fundo.get_rect()
        
        # Carrega a imagem da roda
        self.imagem_roda = pygame.image.load("assets/img/wheel.png")
        self.imagem_roda = pygame.transform.scale(self.imagem_roda, (500, 500))
        # Posiciona a roda no topo central
        self.roda_rect = self.imagem_roda.get_rect()
        self.roda_rect.centerx = LARGURA // 2
        self.roda_rect.top = 50

        # Inicializa as fontes
        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        self.fonte_info = pygame.font.SysFont("arial", 24)

        # Botões
        self.botao_girar = Botao(LARGURA//2 - 150, ALTURA-100, 300, 60, "GIRAR RODA", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        # Variáveis de animação da roda
        self.angulo = 0
        self.velocidade_giro = 0
        self.girando = False
        self.desaceleracao = 0.98
        self.resultado = ""
        
        # Valor da aposta
        self.valor_aposta = 10

    def girar_roda(self):
        """Inicia o giro da roda."""
        if not self.girando and self.jogador.apostar(self.valor_aposta):
            self.girando = True
            self.velocidade_giro = random.uniform(20, 30)
            self.resultado = ""

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"

            if not self.girando:
                if self.botao_girar.atualizar(evento):
                    if self.jogador.obter_saldo() >= self.valor_aposta:
                        self.girar_roda()
                    else:
                        self.resultado = "Saldo insuficiente!"

            if self.botao_voltar.atualizar(evento):
                return "salao"

        # Atualiza a animação da roda
        if self.girando:
            self.angulo += self.velocidade_giro
            self.velocidade_giro *= self.desaceleracao

            if self.velocidade_giro < 0.1:
                self.girando = False
                self.velocidade_giro = 0
                # Calcula o resultado baseado no ângulo final
                posicao_final = (self.angulo % 360) // 45  # 8 segmentos de 45 graus
                multiplicadores = [2, 3, 0, 2, 4, 0, 3, 2]  # Valores em cada segmento
                mult = multiplicadores[int(posicao_final)]
                
                if mult > 0:
                    ganho = self.valor_aposta * mult
                    self.jogador.adicionar_fichas(ganho)
                    self.resultado = f"Você ganhou {ganho} fichas!"
                else:
                    self.resultado = "Tente novamente!"

        return "foxwheel"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Desenha a roda girada
        roda_surface = pygame.Surface(self.imagem_roda.get_size(), pygame.SRCALPHA)
        roda_girada = pygame.transform.rotate(self.imagem_roda, self.angulo)
        rect_girada = roda_girada.get_rect(center=self.roda_rect.center)
        tela.blit(roda_girada, rect_girada)

        # Desenha os botões
        self.botao_girar.desenhar(tela)
        self.botao_voltar.desenhar(tela)

        # Mostra o resultado
        if self.resultado:
            texto_resultado = self.fonte_info.render(self.resultado, True, 
                                                   VERDE if "ganhou" in self.resultado else VERMELHO)
            texto_rect = texto_resultado.get_rect(center=(LARGURA // 2, ALTURA - 150))
            tela.blit(texto_resultado, texto_rect)

        # Mostra o saldo do jogador
        saldo_texto = self.fonte_info.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        tela.blit(saldo_texto, (20, 20))