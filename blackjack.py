import pygame
import random
import sys
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS, FPS, AZUL
# Constantes do jogo

class Carta:
    def __init__(self, naipe, valor):
        self.naipe = naipe
        self.valor = valor
        self.imagem = None
        self.virada = False
        
    def get_valor_numerico(self):
        if self.valor in ['J', 'Q', 'K']:
            return 10
        elif self.valor == 'A':
            return 11  # Ás inicialmente vale 11, mas pode valer 1
        else:
            return int(self.valor)
            
    def __str__(self):
        return f"{self.valor} de {self.naipe}"

class Baralho:
    def __init__(self):
        self.cartas = []
        self.criar_baralho()
        
    def criar_baralho(self):
        naipes = ['Copas', 'Espadas', 'Ouros', 'Paus']
        valores = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        
        for naipe in naipes:
            for valor in valores:
                self.cartas.append(Carta(naipe, valor))
                
    def embaralhar(self):
        random.shuffle(self.cartas)
        
    def dar_carta(self):
        if len(self.cartas) > 0:
            return self.cartas.pop()
        else:
            print("O baralho está vazio!")
            return None

class Mao:
    def __init__(self):
        self.cartas = []
        
    def adicionar_carta(self, carta):
        self.cartas.append(carta)
        
    def calcular_valor(self):
        valor = 0
        ases = 0
        
        for carta in self.cartas:
            valor_carta = carta.get_valor_numerico()
            if valor_carta == 11:
                ases += 1
            valor += valor_carta
            
        # Ajustar o valor dos ases se necessário
        while valor > 21 and ases > 0:
            valor -= 10
            ases -= 1
            
        return valor
        
    def limpar(self):
        self.cartas = []

class TelaBlackjack:
    def __init__(self, jogador):
        # Inicialização das variáveis
        self.baralho = Baralho()
        self.mao_jogador = Mao()
        self.mao_dealer = Mao()
        self.estado_jogo = "aguardando_aposta"  # Estados: aguardando_aposta, jogando, resultado
        self.resultado = None
        self.saldo = 1000
        self.aposta_atual = 0
        self.fonte = None
        self.fonte_grande = None
        # Carregar imagens e sons aqui quando implementar
        
    def iniciar_jogo(self):
        self.baralho = Baralho()
        self.baralho.embaralhar()
        self.mao_jogador.limpar()
        self.mao_dealer.limpar()
        
        # Distribuir cartas iniciais
        self.mao_jogador.adicionar_carta(self.baralho.dar_carta())
        self.mao_dealer.adicionar_carta(self.baralho.dar_carta())
        self.mao_jogador.adicionar_carta(self.baralho.dar_carta())
        carta_escondida = self.baralho.dar_carta()
        carta_escondida.virada = True
        self.mao_dealer.adicionar_carta(carta_escondida)
        
        self.estado_jogo = "jogando"
        self.resultado = None
        
    def realizar_aposta(self, valor):
        if valor <= self.saldo and self.estado_jogo == "aguardando_aposta":
            self.aposta_atual = valor
            self.saldo -= valor
            self.iniciar_jogo()
            return True
        return False
        
    def jogador_pedir_carta(self):
        if self.estado_jogo == "jogando":
            self.mao_jogador.adicionar_carta(self.baralho.dar_carta())
            
            # Verificar se o jogador estourou
            if self.mao_jogador.calcular_valor() > 21:
                self.finalizar_rodada("derrota")
                
    def jogador_parar(self):
        if self.estado_jogo == "jogando":
            # Revelar a carta escondida do dealer
            for carta in self.mao_dealer.cartas:
                carta.virada = False
                
            # Dealer pede cartas até chegar a 17 ou mais
            while self.mao_dealer.calcular_valor() < 17:
                self.mao_dealer.adicionar_carta(self.baralho.dar_carta())
                
            # Determinar o resultado
            valor_jogador = self.mao_jogador.calcular_valor()
            valor_dealer = self.mao_dealer.calcular_valor()
            
            if valor_dealer > 21:
                self.finalizar_rodada("vitoria")
            elif valor_dealer > valor_jogador:
                self.finalizar_rodada("derrota")
            elif valor_dealer < valor_jogador:
                self.finalizar_rodada("vitoria")
            else:
                self.finalizar_rodada("empate")
    
    def finalizar_rodada(self, resultado):
        self.estado_jogo = "resultado"
        self.resultado = resultado
        
        if resultado == "vitoria":
            self.saldo += self.aposta_atual * 2
        elif resultado == "empate":
            self.saldo += self.aposta_atual
            
        self.aposta_atual = 0
    
    def nova_rodada(self):
        if self.estado_jogo == "resultado":
            self.estado_jogo = "aguardando_aposta"
    
    def atualizar(self):
        # Tratar eventos de mouse e teclado aqui
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "salao"  # Voltar para o salão do cassino
                
                if self.estado_jogo == "jogando":
                    if evento.key == pygame.K_h:  # 'h' para "hit" (pedir carta)
                        self.jogador_pedir_carta()
                    elif evento.key == pygame.K_s:  # 's' para "stand" (parar)
                        self.jogador_parar()
                
                elif self.estado_jogo == "resultado":
                    if evento.key == pygame.K_SPACE:
                        self.nova_rodada()
                
                elif self.estado_jogo == "aguardando_aposta":
                    if evento.key == pygame.K_1:
                        self.realizar_aposta(10)
                    elif evento.key == pygame.K_2:
                        self.realizar_aposta(50)
                    elif evento.key == pygame.K_3:
                        self.realizar_aposta(100)
            
            # Tratar cliques de mouse para botões da interface
            elif evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:  # Botão esquerdo do mouse
                    pos = pygame.mouse.get_pos()
                    # Aqui você pode adicionar lógica para verificar se o clique foi em botões
                    # Exemplo:
                    # if botao_hit.collidepoint(pos) and self.estado_jogo == "jogando":
                    #    self.jogador_pedir_carta()
                    
        return "blackjack"  # Continuar na tela de blackjack
    
    def desenhar(self, tela):
        # Desenhar o fundo
        tela.fill(VERDE)
        
        # Carregar fontes se não estiverem carregadas
        if self.fonte is None:
            self.fonte = pygame.font.SysFont("Arial", 24)
        if self.fonte_grande is None:
            self.fonte_grande = pygame.font.SysFont("Arial", 40)
        
        # Desenhar informações do jogo
        saldo_texto = self.fonte.render(f"Saldo: ${self.saldo}", True, BRANCO)
        tela.blit(saldo_texto, (20, 20))
        
        aposta_texto = self.fonte.render(f"Aposta: ${self.aposta_atual}", True, BRANCO)
        tela.blit(aposta_texto, (20, 50))
        
        # Desenhar as cartas do dealer
        self.desenhar_cartas(tela, self.mao_dealer.cartas, 100, 150, "Dealer")
        
        # Desenhar pontuação do dealer
        if self.estado_jogo == "resultado" or all(not carta.virada for carta in self.mao_dealer.cartas):
            texto_pontos = self.fonte.render(f"Pontos: {self.mao_dealer.calcular_valor()}", True, BRANCO)
            tela.blit(texto_pontos, (100, 120))
        
        # Desenhar as cartas do jogador
        self.desenhar_cartas(tela, self.mao_jogador.cartas, 100, 300, "Jogador")
        
        # Desenhar pontuação do jogador
        texto_pontos = self.fonte.render(f"Pontos: {self.mao_jogador.calcular_valor()}", True, BRANCO)
        tela.blit(texto_pontos, (100, 270))
        
        # Desenhar instruções ou resultado
        if self.estado_jogo == "aguardando_aposta":
            texto_inst = self.fonte.render("Selecione sua aposta: 1 ($10), 2 ($50), 3 ($100)", True, BRANCO)
            tela.blit(texto_inst, (LARGURA // 2 - texto_inst.get_width() // 2, 500))
        
        elif self.estado_jogo == "jogando":
            texto_inst = self.fonte.render("H: Pedir carta | S: Parar", True, BRANCO)
            tela.blit(texto_inst, (LARGURA // 2 - texto_inst.get_width() // 2, 500))
        
        elif self.estado_jogo == "resultado":
            if self.resultado == "vitoria":
                texto_res = self.fonte_grande.render("Você Ganhou!", True, DOURADO)
            elif self.resultado == "derrota":
                texto_res = self.fonte_grande.render("Você Perdeu!", True, VERMELHO)
            else:
                texto_res = self.fonte_grande.render("Empate!", True, BRANCO)
            
            tela.blit(texto_res, (LARGURA // 2 - texto_res.get_width() // 2, 450))
            
            texto_cont = self.fonte.render("Pressione ESPAÇO para continuar", True, BRANCO)
            tela.blit(texto_cont, (LARGURA // 2 - texto_cont.get_width() // 2, 500))
    
    def desenhar_cartas(self, tela, cartas, x, y, titulo):
        texto_titulo = self.fonte.render(titulo, True, BRANCO)
        tela.blit(texto_titulo, (x, y - 30))
        
        # Para implementação simples, desenhe retângulos representando cartas
        for i, carta in enumerate(cartas):
            # Ajusta posição para cada carta
            pos_x = x + i * 80
            
            # Desenha o fundo da carta
            if carta.virada:
                # Carta virada para baixo (vermelho)
                pygame.draw.rect(tela, VERMELHO, (pos_x, y, 70, 100))
                pygame.draw.rect(tela, BRANCO, (pos_x, y, 70, 100), 2)
            else:
                # Carta virada para cima (branco)
                pygame.draw.rect(tela, BRANCO, (pos_x, y, 70, 100))
                pygame.draw.rect(tela, PRETO, (pos_x, y, 70, 100), 2)
                
                # Desenha o valor e naipe da carta
                cor_texto = PRETO
                if carta.naipe in ['Copas', 'Ouros']:
                    cor_texto = VERMELHO
                
                valor_texto = self.fonte.render(carta.valor, True, cor_texto)
                tela.blit(valor_texto, (pos_x + 5, y + 5))
                
                naipe_texto = self.fonte.render(carta.naipe[0], True, cor_texto)
                tela.blit(naipe_texto, (pos_x + 5, y + 25))