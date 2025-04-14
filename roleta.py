import pygame
import random
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERMELHO, VERDE
from components import Botao

class TelaRoleta:
    def __init__(self, jogador):
        """Inicializa a tela da Roleta."""
        # Armazena a referência do jogador
        self.jogador = jogador

        if not pygame.font.get_init():
            pygame.font.init()

        #self.imagem_fundo = pygame.image.load("assets/img/roleta.png")
        #self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))

        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        self.fonte_info = pygame.font.SysFont("arial", 24)

        self.titulo_texto = self.fonte_titulo.render("ROLETA DA SORTE", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))

        self.botao_girar = Botao(LARGURA//2 - 150,ALTURA-100, 300, 60, "GIRAR ROLETA", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        self.valor_aposta = 10  # Valor inicial da aposta
        self.girando = False
        self.numero_escolhido = None
        self.numero_sorteado = None

        self.botao_aposta_menos = Botao(LARGURA//2 - 250, ALTURA//2 - 100, 40, 40, "-", self.fonte_botao)
        self.botao_aposta_mais = Botao(LARGURA//2 + 210, ALTURA//2 - 100, 40, 40, "+", self.fonte_botao)

        self.mensagem = ""

        # Adiciona variáveis de animação
        self.angulo_roleta = 0
        self.velocidade_giro = 0
        self.tempo_giro = 0
        self.giro_total = 0
        self.frames_girando = 0
        
        # Carrega imagem da roleta
        self.imagem_roleta = pygame.image.load("assets/img/roleta.png")
        self.imagem_roleta = pygame.transform.scale(self.imagem_roleta, (300, 300))
        self.rect_roleta = self.imagem_roleta.get_rect(center=(LARGURA // 2, ALTURA // 2))

    def atualizar(self):
        """Processa eventos e atualiza a tela da roleta."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"

            if not self.girando:
                # Ajusta valor da aposta
                if self.botao_aposta_menos.atualizar(evento):
                    self.valor_aposta = max(10, self.valor_aposta - 10)
                if self.botao_aposta_mais.atualizar(evento):
                    self.valor_aposta = min(100, self.valor_aposta + 10)
                
                # Gira a roleta se tiver saldo suficiente
                if self.botao_girar.atualizar(evento):
                    if self.jogador.obter_saldo() >= self.valor_aposta:
                        self.girar_roleta()
                    else:
                        self.mensagem = "Saldo insuficiente!"

            if self.botao_voltar.atualizar(evento):
                return "salao"
        
        # Atualiza a animação da roleta
        if self.girando:
            self.frames_girando += 1
            self.tempo_giro += 1/60  # Assumindo 60 FPS
            
            # Desacelera gradualmente
            if self.tempo_giro > 1:  # Começa a desacelerar após 1 segundo
                self.velocidade_giro *= 0.97
            
            self.angulo_roleta += self.velocidade_giro
            self.giro_total -= self.velocidade_giro
            
            # Termina o giro
            if self.velocidade_giro < 0.5:
                self.girando = False
                if self.numero_sorteado == 0:
                    self.mensagem = f"Saiu 0! A casa sempre ganha!"
                else:
                    ganho = self.valor_aposta * 2
                    self.jogador.adicionar_fichas(ganho)
                    self.mensagem = f"Você ganhou {ganho} fichas!"
                
        return "roleta"

    def girar_roleta(self):
        """Inicia o giro da roleta."""
        self.girando = True
        self.numero_sorteado = random.randint(0, 36)
        
        # Configurações da animação
        self.velocidade_giro = 20
        self.tempo_giro = 0
        self.giro_total = random.randint(5, 8) * 360  # 5 a 8 voltas completas
        self.frames_girando = 0
        self.mensagem = ""

    def desenhar(self, tela):
        #tela.blit(self.imagem_fundo, (0, 0))
        tela.fill(PRETO)
        tela.blit(self.titulo_texto, self.titulo_rect)

        # Mostra informações do jogador
        saldo_texto = self.fonte_info.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        aposta_texto = self.fonte_info.render(f"Aposta: {self.valor_aposta} fichas", True, DOURADO)
        
        tela.blit(saldo_texto, (20, 20))
        tela.blit(aposta_texto, (20, 50))

        # Desenha botões de aposta
        self.botao_aposta_menos.desenhar(tela)
        self.botao_aposta_mais.desenhar(tela)
        self.botao_girar.desenhar(tela)
        self.botao_voltar.desenhar(tela)

        # Mostra mensagem com cor baseada no resultado
        if self.mensagem:
            fonte_msg = pygame.font.SysFont("arial", 32, bold=True)
            cor = VERDE if "ganhou" in self.mensagem else VERMELHO
            texto_msg = fonte_msg.render(self.mensagem, True, cor)
            texto_rect = texto_msg.get_rect(center=(LARGURA // 2, ALTURA // 2 + 100))
            tela.blit(texto_msg, texto_rect)

        # Desenha a roleta girando
        roleta_surface = pygame.Surface((300, 300), pygame.SRCALPHA)
        roleta_girada = pygame.transform.rotate(self.imagem_roleta, self.angulo_roleta)
        rect_girada = roleta_girada.get_rect(center=self.rect_roleta.center)
        tela.blit(roleta_girada, rect_girada)
        
        # Desenha indicador/seta
        pygame.draw.polygon(tela, DOURADO, [
            (LARGURA//2, ALTURA//2 - 160),
            (LARGURA//2 - 10, ALTURA//2 - 180),
            (LARGURA//2 + 10, ALTURA//2 - 180)
        ])
