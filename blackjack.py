import pygame
import random
import sys
import os
from components import Botao
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS, FPS, AZUL, VERDE_ESCURO, ROXO, ROXO_ESCURO, ROXO_NEON, VERMELHO_ESCURO, VERDE_BALATRO, AZUL_NEON
# Constantes do jogo

class Carta:
    def __init__(self, naipe, valor):
        self.naipe = naipe
        self.valor = valor
        self.imagem = None
        self.imagem_verso = None
        self.virada = False
        
    def get_valor_numerico(self):
        if self.valor in ['11', '12', '13']:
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
        self.carregar_imagens()
        self.criar_baralho()
        
    def carregar_imagens(self): # Carregar imagens das cartas

        self.imagens_cartas = {}
        # Carregar imagem do verso da carta
        self.imagem_verso = pygame.image.load(os.path.join('assets\imagens', 'back.png'))
        # Redimensionar a imagem para o tamanho desejado
        self.imagem_verso = pygame.transform.scale(self.imagem_verso, (70, 100))
        
        # Definição dos naipes e valores
        naipes = ['Hearts', 'Spades', 'Diamond', 'Clubs']
        valores = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13']
        
        # Carregar imagens para cada combinação de naipe e valor
        for naipe in naipes:
            for valor in valores:
                nome_arquivo = f"{naipe} {valor}.png"
                imagem = pygame.image.load(os.path.join('assets\imagens', nome_arquivo))
                # Redimensionar a imagem para o tamanho desejado
                imagem = pygame.transform.scale(imagem, (70, 100))
                self.imagens_cartas[(valor, naipe)] = imagem
     
    def criar_baralho(self):
        naipes = ['Hearts', 'Spades', 'Diamond', 'Clubs']
        valores = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13']
        
        for naipe in naipes:
            for valor in valores:
                carta = Carta(naipe, valor)
                # Associar a imagem correta à carta
                carta.imagem = self.imagens_cartas.get((valor, naipe), None)
                carta.imagem_verso = self.imagem_verso
                self.cartas.append(carta)
                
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
            valor_carta = carta.get_valor_numerico() #determina se a carta é um ás ou não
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
        pygame.init()
        self.jogador = jogador  # Armazena referência do jogador
        self.baralho = Baralho()
        self.mao_jogador = Mao()
        self.mao_dealer = Mao()
        self.estado_jogo = "aguardando_aposta"
        self.resultado = None
        self.aposta_atual = 0
        
        self.fonte = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 20)
        self.fonte_grande = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 40)
                
        # Carregar fundo 
        self.fundo = pygame.image.load(os.path.join(CAMINHO_IMAGENS, "mesa_de_jogo.png"))
        self.fundo = pygame.transform.scale(self.fundo, (LARGURA, ALTURA))
        
        # Efeitos visuais adicionais

        
        # Criar botões estilizados como Balatro
        self.criar_botoes()

    
    def criar_botoes(self):
        # Estilo de botão Balatro: forma mais arredondada, brilho nos bordas
        largura_botao = 100
        altura_botao = 50
        
        # Botões de jogo
        self.botao_hit = BotaoBalatro(
            LARGURA // 2 - 120, 550, 
            largura_botao, altura_botao, 
            "HIT", 
            self.fonte, 
            cor_fundo=VERDE_BALATRO,
            cor_borda=AZUL_NEON
        )
        
        self.botao_stand = BotaoBalatro(
            LARGURA // 2 + 20, 550, 
            largura_botao, altura_botao, 
            "STAND", 
            self.fonte, 
            cor_fundo=VERMELHO_ESCURO,
            cor_borda=AZUL_NEON
        )
        
        # Botões de aposta com estilo de fichas
        self.botao_aposta_10 = BotaoBalatro(
            LARGURA // 2 - 180, 550, 
            80, 80, 
            "$10", 
            self.fonte, 
            cor_fundo=AZUL_NEON,
            cor_borda=DOURADO,
            formato='circular'
        )
        
        self.botao_aposta_50 = BotaoBalatro(
            LARGURA // 2 - 60, 550, 
            80, 80, 
            "$50", 
            self.fonte, 
            cor_fundo=ROXO_NEON,
            cor_borda=DOURADO,
            formato='circular'
        )
        
        self.botao_aposta_100 = BotaoBalatro(
            LARGURA // 2 + 60, 550, 
            80, 80, 
            "$100", 
            self.fonte, 
            cor_fundo=VERMELHO_ESCURO,
            cor_borda=DOURADO,
            formato='circular'
        )
        
        # Botão para nova rodada
        self.botao_nova_rodada = BotaoBalatro(
            LARGURA // 2 - 100, 550, 
            200, 50, 
            "NOVA RODADA", 
            self.fonte, 
            cor_fundo=DOURADO, 
            cor_borda=ROXO_NEON,
            cor_texto=PRETO
        )
        
        # Atualizar estado dos botões
        self.atualizar_estado_botoes()
    
    # Método que estava faltando
    def atualizar_estado_botoes(self):
        # Ajusta quais botões estão ativos com base no estado do jogo
        if self.estado_jogo == "aguardando_aposta":
            self.botao_hit.set_ativo(False)
            self.botao_stand.set_ativo(False)
            self.botao_nova_rodada.set_ativo(False)
            
            # Desativa botões de aposta com valor maior que o saldo
            saldo = self.jogador.obter_saldo()
            self.botao_aposta_10.set_ativo(saldo >= 10)
            self.botao_aposta_50.set_ativo(saldo >= 50)
            self.botao_aposta_100.set_ativo(saldo >= 100)
            
        elif self.estado_jogo == "jogando":
            self.botao_hit.set_ativo(True)
            self.botao_stand.set_ativo(True)
            self.botao_nova_rodada.set_ativo(False)
            self.botao_aposta_10.set_ativo(False)
            self.botao_aposta_50.set_ativo(False)
            self.botao_aposta_100.set_ativo(False)
            
        elif self.estado_jogo == "resultado":
            self.botao_hit.set_ativo(False)
            self.botao_stand.set_ativo(False)
            self.botao_nova_rodada.set_ativo(True)
            self.botao_aposta_10.set_ativo(False)
            self.botao_aposta_50.set_ativo(False)
            self.botao_aposta_100.set_ativo(False)
    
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
        self.atualizar_estado_botoes()
        
    def realizar_aposta(self, valor):
        if self.jogador.obter_saldo() >= valor and self.estado_jogo == "aguardando_aposta":
            self.aposta_atual = valor
            self.jogador.apostar(valor)
            self.iniciar_jogo()
            return True
        return False
        
    def jogador_pedir_carta(self):
        if self.estado_jogo == "jogando":
            nova_carta = self.baralho.dar_carta()
            self.mao_jogador.adicionar_carta(nova_carta)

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
                nova_carta = self.baralho.dar_carta()
                self.mao_dealer.adicionar_carta(nova_carta)
                
            # Determinar o resultado
            valor_jogador = self.mao_jogador.calcular_valor()
            valor_dealer = self.mao_dealer.calcular_valor()
            
            if valor_dealer > 21:
                self.finalizar_rodada("vitoria")
            elif valor_dealer > valor_jogador:
                self.finalizar_rodada("derrota")
            elif valor_dealer < valor_jogador:
                self.finalizar_rodada("vitoria")
            elif valor_dealer == valor_jogador:
                self.finalizar_rodada("empate")  # Corrigido de "derrota" para "empate"

    def finalizar_rodada(self, resultado):
        self.estado_jogo = "resultado"
        self.resultado = resultado
        
        if resultado == "vitoria":
            ganho = self.aposta_atual * 2
            self.jogador.adicionar_fichas(ganho)
            self.jogador.registrar_resultado("blackjack", self.aposta_atual, "vitoria")
        elif resultado == "empate":
            self.jogador.adicionar_fichas(self.aposta_atual)  # Devolve a aposta em caso de empate
            self.jogador.registrar_resultado("blackjack", self.aposta_atual, "empate")
        else:
            self.jogador.registrar_resultado("blackjack", self.aposta_atual, "derrota")
        
        # Salva os dados do jogador após cada rodada
        self.jogador.salvar_dados()
        self.atualizar_estado_botoes()
    
    def nova_rodada(self):
        if self.estado_jogo == "resultado":
            self.estado_jogo = "aguardando_aposta"
            self.aposta_atual = 0  # Zerar aposta atual ao iniciar nova rodada
            self.atualizar_estado_botoes()
    
    def atualizar(self):
        # Tratar eventos de mouse e teclado aqui
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "salao"  # Voltar para o salão do cassino
                
                elif self.estado_jogo == "resultado":
                    if evento.key == pygame.K_SPACE:
                        self.nova_rodada()
                        
                # Atalhos de teclado para hit e stand
                elif self.estado_jogo == "jogando":
                    if evento.key == pygame.K_h:
                        self.jogador_pedir_carta()
                    elif evento.key == pygame.K_s:
                        self.jogador_parar()

            # Processamento dos cliques nos botões
            if self.estado_jogo == "jogando":
                if self.botao_hit.atualizar(evento):
                    self.jogador_pedir_carta()
                elif self.botao_stand.atualizar(evento):
                    self.jogador_parar()
            
            elif self.estado_jogo == "aguardando_aposta":
                if self.botao_aposta_10.atualizar(evento):
                    self.realizar_aposta(10)
                elif self.botao_aposta_50.atualizar(evento):
                    self.realizar_aposta(50)
                elif self.botao_aposta_100.atualizar(evento):
                    self.realizar_aposta(100)
            
            elif self.estado_jogo == "resultado":
                if self.botao_nova_rodada.atualizar(evento):
                    self.nova_rodada()
            
            # Atualizar estado de hover para todos os botões
            if evento.type == pygame.MOUSEMOTION:
                pos = evento.pos
                self.botao_hit.hover = self.botao_hit.rect.collidepoint(pos)
                self.botao_stand.hover = self.botao_stand.rect.collidepoint(pos)
                self.botao_aposta_10.hover = self.botao_aposta_10.rect.collidepoint(pos)
                self.botao_aposta_50.hover = self.botao_aposta_50.rect.collidepoint(pos)
                self.botao_aposta_100.hover = self.botao_aposta_100.rect.collidepoint(pos)
                self.botao_nova_rodada.hover = self.botao_nova_rodada.rect.collidepoint(pos)
                        
        return "blackjack"  # Continuar na tela de blackjack
    
    def desenhar(self, tela):
        # Desenhar o fundo
        tela.blit(self.fundo, (0, 0))
        
        # Desenhar painéis de informação estilo Balatro (retângulos com bordas brilhantes)
        self.desenhar_painel(tela, 20, 15, 200, 70, ROXO_ESCURO, ROXO_NEON)
        
        # Desenhar informações do jogo com efeito brilhante
        saldo_texto = self.fonte.render(f"SALDO: ${self.jogador.saldo}", True, DOURADO)
        tela.blit(saldo_texto, (30, 25))
        
        aposta_texto = self.fonte.render(f"APOSTA: ${self.aposta_atual}", True, AZUL_NEON)
        tela.blit(aposta_texto, (30, 55))
        
        # Desenhar áreas das cartas com bordas neon
        self.desenhar_painel(tela, 95, 140, LARGURA - 190, 120, ROXO_ESCURO, ROXO_NEON, alpha=90)
        self.desenhar_painel(tela, 95, 320, LARGURA - 190, 120, ROXO_ESCURO, ROXO_NEON, alpha=90)
        
        # Desenhar as cartas do dealer
        self.desenhar_cartas(tela, self.mao_dealer.cartas, 100, 150, "DEALER")
        
        # Desenhar pontuação do dealer com efeito brilhante
        if self.estado_jogo == "resultado" or all(not carta.virada for carta in self.mao_dealer.cartas):
            pontos_dealer = self.mao_dealer.calcular_valor()
            texto_pontos = self.fonte.render(f"PONTOS: {pontos_dealer}", True, DOURADO)
            tela.blit(texto_pontos, (100, 100))
        
        # Desenhar as cartas do jogador
        self.desenhar_cartas(tela, self.mao_jogador.cartas, 100, 330, "JOGADOR")
        
        # Desenhar pontuação do jogador com efeito brilhante
        pontos_jogador = self.mao_jogador.calcular_valor()
        cor_pontos = DOURADO if pontos_jogador <= 21 else VERMELHO_ESCURO
        texto_pontos = self.fonte.render(f"PONTOS: {pontos_jogador}", True, cor_pontos)
        tela.blit(texto_pontos, (100, 280))
        
        # Desenhar botões de acordo com o estado do jogo
        if self.estado_jogo == "jogando":
            self.botao_hit.desenhar(tela)
            self.botao_stand.desenhar(tela)
            
        elif self.estado_jogo == "aguardando_aposta":
            self.botao_aposta_10.desenhar(tela)
            self.botao_aposta_50.desenhar(tela)
            self.botao_aposta_100.desenhar(tela)
            
            # Painel para instruções
            self.desenhar_painel(tela, LARGURA // 2 - 140, 490, 280, 40, ROXO_ESCURO, ROXO_NEON, alpha=150)
            texto_inst = self.fonte.render("SELECIONE SUA APOSTA", True, DOURADO)
            tela.blit(texto_inst, (LARGURA // 2 - texto_inst.get_width() // 2, 500))
        
        elif self.estado_jogo == "resultado":
            self.botao_nova_rodada.desenhar(tela)
            
            # Painel de resultado com brilho intenso
            if self.resultado == "vitoria":
                cor_resultado = DOURADO
                texto_res = self.fonte_grande.render("VOCÊ GANHOU!", True, cor_resultado)
                self.desenhar_painel(tela, LARGURA // 2 - texto_res.get_width() // 2 - 20, 440, 
                                    texto_res.get_width() + 40, 60, ROXO_ESCURO, VERDE_BALATRO, alpha=200)
            elif self.resultado == "derrota":
                cor_resultado = VERMELHO_ESCURO
                texto_res = self.fonte_grande.render("VOCÊ PERDEU!", True, cor_resultado)
                self.desenhar_painel(tela, LARGURA // 2 - texto_res.get_width() // 2 - 20, 440, 
                                    texto_res.get_width() + 40, 60, ROXO_ESCURO, VERMELHO_ESCURO, alpha=200)
            else:
                cor_resultado = BRANCO
                texto_res = self.fonte_grande.render("EMPATE!", True, cor_resultado)
                self.desenhar_painel(tela, LARGURA // 2 - texto_res.get_width() // 2 - 20, 440, 
                                    texto_res.get_width() + 40, 60, ROXO_ESCURO, AZUL_NEON, alpha=200)
            
            tela.blit(texto_res, (LARGURA // 2 - texto_res.get_width() // 2, 450))
            
            texto_cont = self.fonte.render("PRESSIONE ESPAÇO PARA CONTINUAR", True, AZUL_NEON)
            tela.blit(texto_cont, (LARGURA // 2 - texto_cont.get_width() // 2, 500))
    
    def desenhar_painel(self, tela, x, y, largura, altura, cor_fundo, cor_borda, alpha=128):
        # Criar superfície com transparência
        painel = pygame.Surface((largura, altura), pygame.SRCALPHA)
        
        # Desenhar fundo semitransparente
        pygame.draw.rect(painel, (cor_fundo[0], cor_fundo[1], cor_fundo[2], alpha), 
                         (0, 0, largura, altura), border_radius=10)
        
        # Desenhar borda brilhante
        pygame.draw.rect(painel, cor_borda, 
                         (0, 0, largura, altura), 2, border_radius=10)
        
        # Adicionar brilho extra nas bordas
        pygame.draw.rect(painel, (cor_borda[0], cor_borda[1], cor_borda[2], 100), 
                         (2, 2, largura-4, altura-4), 1, border_radius=8)
        
        tela.blit(painel, (x, y))
    
    def desenhar_cartas(self, tela, cartas, x, y, titulo):
        # Texto do título com efeito neon
        texto_titulo = self.fonte.render(titulo, True, ROXO_NEON)
        
        # Adicionar efeito de brilho ao título
        titulo_shadow = self.fonte.render(titulo, True, (ROXO_NEON[0]//4, ROXO_NEON[1]//4, ROXO_NEON[2]//4))
        tela.blit(titulo_shadow, (x+2, y-30+2))  # Sombra
        tela.blit(texto_titulo, (x, y-30))
        
        # Desenhar cada carta
        for i, carta in enumerate(cartas):
            pos_x = x + i * 80
            
            # Adicionar um brilho sutil atrás da carta (efeito Balatro)
            if not carta.virada:
                # Criar um efeito de brilho sutil atrás da carta
                glow = pygame.Surface((74, 104), pygame.SRCALPHA)
                pygame.draw.rect(glow, (ROXO_NEON[0], ROXO_NEON[1], ROXO_NEON[2], 40), 
                                (0, 0, 74, 104), border_radius=5)
                tela.blit(glow, (pos_x-2, y-2))
            
            # Desenhar a carta
            if carta.virada and carta.imagem_verso:
                tela.blit(carta.imagem_verso, (pos_x, y))
            elif carta.imagem:
                tela.blit(carta.imagem, (pos_x, y))
            
            # Adicionar uma borda brilhante à carta (estilo Balatro)
            pygame.draw.rect(tela, ROXO_NEON if not carta.virada else AZUL_NEON, 
                            (pos_x, y, 70, 100), 1, border_radius=3)

# Nova classe de botão estilizado como Balatro
class BotaoBalatro:
    def __init__(self, x, y, largura, altura, texto, fonte, 
                 cor_fundo=ROXO_NEON, cor_borda=DOURADO, cor_texto=BRANCO, formato='retangular'):
        self.x = x
        self.y = y
        self.largura = largura
        self.altura = altura
        self.texto = texto
        self.fonte = fonte
        self.cor_fundo = cor_fundo
        self.cor_borda = cor_borda
        self.cor_texto = cor_texto
        self.formato = formato
        self.rect = pygame.Rect(x, y, largura, altura)
        
        self.ativo = True
        self.hover = False
    
    def set_ativo(self, estado):
        self.ativo = estado
    
    def atualizar(self, evento):
        if not self.ativo:
            return False
        
        # Verificar se houve clique no botão
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect.collidepoint(evento.pos):
                return True
        
        # Verificar se o botão H foi pressionado para o botão Hit
        if evento.type == pygame.KEYDOWN and self.texto == "HIT":
            if evento.key == pygame.K_h:
                return True
        
        # Verificar se o botão S foi pressionado para o botão Stand
        if evento.type == pygame.KEYDOWN and self.texto == "STAND":
            if evento.key == pygame.K_s:
                return True
                
        return False
    
    def desenhar(self, tela):
            if not self.ativo:
                alpha = 128  # Semi-transparente quando inativo
            else:
                alpha = 255  # Opaco quando ativo
    
            # Criar superfície com transparência
            botao_surface = pygame.Surface((self.largura, self.altura), pygame.SRCALPHA)
    
            # Ajustar cores com base no estado do botão
            cor_fundo = self.cor_fundo
            cor_borda = self.cor_borda
    
            if self.hover and self.ativo:
                # Aumentar brilho no hover
                cor_fundo = tuple(min(c + 30, 255) for c in self.cor_fundo)
                cor_borda = (255, 255, 255)  # Borda branca no hover
    
            # Desenhar forma do botão
            if self.formato == 'circular':
                # Botão circular (ficha)
                raio = min(self.largura, self.altura) // 2
                centro = (self.largura // 2, self.altura // 2)
    
                # Desenhar círculo de fundo
                pygame.draw.circle(botao_surface, (cor_fundo[0], cor_fundo[1], cor_fundo[2], alpha), 
                                   centro, raio)
    
                # Removido o código da borda circular
                # Apenas adicionar efeito de brilho interno se estiver ativo
                if self.ativo:
                    pygame.draw.circle(botao_surface, (255, 255, 255, 30), 
                                       centro, raio - 4)
            else:
                # Botão retangular
                pygame.draw.rect(botao_surface, (cor_fundo[0], cor_fundo[1], cor_fundo[2], alpha), 
                                 (0, 0, self.largura, self.altura), border_radius=10)
    
                # Adicionar borda brilhante
                pygame.draw.rect(botao_surface, cor_borda, 
                                 (0, 0, self.largura, self.altura), 2, border_radius=10)
    
                # Modificado o efeito de brilho interno para não criar o quadrado verde
                if self.ativo:
                    # Ajustando apenas um sutil brilho na parte superior
                    highlight = pygame.Surface((self.largura-4, self.altura//4), pygame.SRCALPHA)
                    highlight.fill((255, 255, 255, 20))
                    botao_surface.blit(highlight, (2, 2))
    
            # Renderizar texto
            texto_renderizado = self.fonte.render(self.texto, True, self.cor_texto)
            texto_rect = texto_renderizado.get_rect(center=(self.largura//2, self.altura//2))
    
            # Adicionar uma sombra sutil ao texto para efeito 3D
            if self.ativo:
                texto_shadow = self.fonte.render(self.texto, True, (0, 0, 0))
                shadow_rect = texto_shadow.get_rect(center=(self.largura//2+1, self.altura//2+1))
                botao_surface.blit(texto_shadow, shadow_rect)
    
            botao_surface.blit(texto_renderizado, texto_rect)
    
            # Desenhar na tela
            tela.blit(botao_surface, (self.x, self.y))