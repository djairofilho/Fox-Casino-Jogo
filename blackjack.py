import pygame
import random
import sys
import os
import cv2
import numpy as np
from components import BotaoJogo
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS, FPS, AZUL, VERDE_ESCURO, ROXO, ROXO_ESCURO, ROXO_NEON, VERMELHO_ESCURO, VERDE_BALATRO, AZUL_NEON
from gesture_detector import GestureDetector

# o processo de animação de viragem das cartas teve ajuda de inteligencia artificial, porem teve grande adaptação por parte do grupo
# Velocidade da animação de virada da carta
VELOCIDADE_VIRADA = 5  

class CartaAnimada:
    def __init__(self, naipe, valor):
        self.naipe = naipe
        self.valor = valor
        self.imagem = None
        self.imagem_verso = None
        self.virada = False
        
        # Controle da animação
        self.virando = False
        self.progresso_virada = 0  # 0 a 100
        self.direcao_virada = 1  # 1 = frente, -1 = verso
        
    def get_valor_numerico(self):
        # Converte o valor da carta para número
        if self.valor in ['11', '12', '13']:
            return 10
        elif self.valor == '1':
            return 11  # Ás inicialmente vale 11
        else:
            return int(self.valor)
            
    def __str__(self): # para dar nome as cartas 
        return f"{self.valor} de {self.naipe}"
    
    def iniciar_virada(self, para_frente=True):
        """Inicia a animação de virada da carta"""
        self.virando = True
        if para_frente:  # Virar de costas para frente
            self.direcao_virada = 1
            self.progresso_virada = 0
        else:  # Virar de frente para costas
            self.direcao_virada = -1
            self.progresso_virada = 100
    
    def atualizar_animacao(self):
        """Atualiza o progresso da animação de virada"""
        if not self.virando:
            return
            
        # Avança o progresso baseado na velocidade e direção
        self.progresso_virada += VELOCIDADE_VIRADA * self.direcao_virada
        
        # Verifica se terminou a animação
        if self.progresso_virada >= 100:  # Virou para frente
            self.progresso_virada = 100
            self.virando = False
            self.virada = False
        elif self.progresso_virada <= 0:  # Virou para trás
            self.progresso_virada = 0
            self.virando = False
            self.virada = True
    
    def desenhar(self, tela, pos_x, y):
        """Desenha a carta com efeito 3D de virada"""
        # Atualiza animação antes de desenhar
        self.atualizar_animacao()
        
        # Carta em animação de virada
        if self.virando:
            # Calcula largura aparente para o efeito 3D
            progresso_normalizado = self.progresso_virada / 100.0
            fator_largura = abs(progresso_normalizado - 1) * 2  # Efeito "squeeze"
            largura_aparente = max(5, int(70 * fator_largura))
            offset_x = (70 - largura_aparente) // 2
            
            # Define qual lado mostrar baseado no progresso
            mostrar_frente = self.progresso_virada > 50
            
            # Prepara superfície temporária para a carta
            carta_surf = pygame.Surface((largura_aparente, 130), pygame.SRCALPHA)
            
            # Escolhe qual imagem mostrar
            imagem_a_usar = self.imagem if mostrar_frente else self.imagem_verso
            if imagem_a_usar:
                imagem_redim = pygame.transform.scale(imagem_a_usar, (largura_aparente, 130))
                carta_surf.blit(imagem_redim, (0, 0))
            
            # Adiciona borda colorida
            cor_borda = AZUL_NEON if not mostrar_frente else ROXO_NEON
            pygame.draw.rect(carta_surf, cor_borda, (0, 0, largura_aparente, 130), 1, border_radius=3)
            
            # Posiciona na tela
            tela.blit(carta_surf, (pos_x + offset_x, y))

        else:
            # Carta sem animação - simplesmente mostra frente ou verso
            if self.virada and self.imagem_verso:
                tela.blit(self.imagem_verso, (pos_x, y))
            elif self.imagem:
                tela.blit(self.imagem, (pos_x, y))
            

class Baralho:
    def __init__(self):
        self.cartas = []
        self.carregar_imagens()
        self.criar_baralho()
        
    def carregar_imagens(self):
        """Carrega todas as imagens das cartas"""
        self.imagens_cartas = {}
        
        # Carrega imagem do verso
        self.imagem_verso = pygame.image.load(os.path.join('assets\imagens', 'back.png'))
        self.imagem_verso = pygame.transform.scale(self.imagem_verso, (100, 130))
        
        # Lista todos os naipes e valores possíveis
        naipes = ['Hearts', 'Spades', 'Diamond', 'Clubs']
        valores = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13']
        
        # Carrega cada combinação de carta
        for naipe in naipes:
            for valor in valores:
                nome_arquivo = f"{naipe} {valor}.png"
                imagem = pygame.image.load(os.path.join('assets\imagens', nome_arquivo))
                imagem = pygame.transform.scale(imagem, (100, 130))
                self.imagens_cartas[(valor, naipe)] = imagem
     
    def criar_baralho(self):
        # cria o baralho com todas as cartas
        naipes = ['Hearts', 'Spades', 'Diamond', 'Clubs']
        valores = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13']
        
        for naipe in naipes:
            for valor in valores:
                carta = CartaAnimada(naipe, valor)
                carta.imagem = self.imagens_cartas.get((valor, naipe), None)
                carta.imagem_verso = self.imagem_verso
                self.cartas.append(carta)
                
    def embaralhar(self):
        # embralhar o baralho
        random.shuffle(self.cartas)
        
    def dar_carta(self):
        # da a ultima carta do baralho
        return self.cartas.pop()
        

class Mao:
    def __init__(self):
        self.cartas = []
        
    def adicionar_carta(self, carta):
        # adiciona carta a mão
        self.cartas.append(carta)
        
    def calcular_valor(self):
        # verifica valor do as
        valor = 0
        ases = 0
        
        for carta in self.cartas:
            valor_carta = carta.get_valor_numerico()
            if valor_carta == 11:  # É um ás
                ases += 1
            valor += valor_carta

        # Reduz o valor dos ases de 11 para 1 se necessário para evitar estourar
        while valor > 21 and ases > 0:
            valor -= 10  # Reduz 10 (diferença entre 11 e 1)
            ases -= 1
            
        return valor
        
    def limpar(self):
        # reseta a mão
        self.cartas = []

class TelaBlackjack:
    def __init__(self, jogador):
        pygame.init()
        
        self.jogador = jogador
        self.baralho = Baralho()
        self.mao_jogador = Mao()
        self.mao_dealer = Mao()
        self.estado_jogo = "aguardando_aposta"  # Estados: aguardando_aposta, jogando, resultado
        self.resultado = None
        self.aposta_atual = 0
        
        # Sistema de animação
        self.animacoes_pendentes = []
        self.animacao_em_andamento = False
        self.temporizador_animacao = 0
        
        # Inicializa o detector de gestos
        self.gesture_detector = GestureDetector()
        self.show_camera = True
        
        # Fontes
        self.fonte = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 20)
        self.fonte_grande = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 40)
                
        # Fundo
        self.fundo = pygame.image.load(os.path.join(CAMINHO_IMAGENS, "mesa_de_jogo.png"))
        self.fundo = pygame.transform.scale(self.fundo, (LARGURA, ALTURA))
        
        # Inicializa botões
        self.criar_botoes()
  
    def criar_botoes(self):
        """Cria todos os botões do jogo com estilo Balatro"""
        largura_botao = 100
        altura_botao = 50
        
        # Botões de jogo
        self.botao_hit = BotaoJogo(
            LARGURA // 2 - 150, 550, 
            largura_botao, altura_botao, 
            "HIT", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
          
        )
        
        self.botao_stand = BotaoJogo(
            LARGURA // 2 + 20, 550, 
            largura_botao, altura_botao, 
            "STAND", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
          
        )
        
        # Botões de aposta (fichas)
        self.botao_aposta_10 = BotaoJogo(
            LARGURA // 2 - 210, 565, 
            110, 90, 
            "$10", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
          
        )
        
        self.botao_aposta_50 = BotaoJogo(
            LARGURA // 2 - 65 , 565, 
            110, 90, 
            "$50", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
          
        )
        
        self.botao_aposta_100 = BotaoJogo(
            LARGURA // 2 + 80, 565, 
            110, 90, 
            "$100", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
          
        )
        
        # Botão para nova rodada
        self.botao_nova_rodada = BotaoJogo(
            LARGURA // 2 - 100, 550, 
            200, 50, 
            "NOVA RODADA", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
          
        )
        self.botao_voltar = BotaoJogo(
            LARGURA // 2 - 560, 600, 
            200, 50, 
            "VOLTAR", 
            "assets/img/tela_vinho.jpg",
            self.fonte 
				)
        # Atualiza estado inicial dos botões
        self.atualizar_estado_botoes()
    
    def atualizar_estado_botoes(self):
        """Habilita/desabilita botões com base no estado atual do jogo"""
        self.botao_voltar.set_ativo(True)
        if self.estado_jogo == "aguardando_aposta":
            # Fase de apostas: só botões de fichas ativos
            self.botao_hit.set_ativo(False)
            self.botao_stand.set_ativo(False)
            self.botao_nova_rodada.set_ativo(False)
            
            # Desativa fichas com valor maior que o saldo do jogador
            saldo = self.jogador.obter_saldo()
            self.botao_aposta_10.set_ativo(saldo >= 10)
            self.botao_aposta_50.set_ativo(saldo >= 50)
            self.botao_aposta_100.set_ativo(saldo >= 100)
            
        elif self.estado_jogo == "jogando":
            # Fase de jogo: botões hit e stand ativos
            self.botao_hit.set_ativo(True and not self.animacao_em_andamento)
            self.botao_stand.set_ativo(True and not self.animacao_em_andamento)
            self.botao_nova_rodada.set_ativo(False)
            self.botao_aposta_10.set_ativo(False)
            self.botao_aposta_50.set_ativo(False)
            self.botao_aposta_100.set_ativo(False)
            
        elif self.estado_jogo == "resultado":
            # Fase de resultado: só botão de nova rodada ativo
            self.botao_hit.set_ativo(False)
            self.botao_stand.set_ativo(False)
            self.botao_nova_rodada.set_ativo(True and not self.animacao_em_andamento)
            self.botao_aposta_10.set_ativo(False)
            self.botao_aposta_50.set_ativo(False)
            self.botao_aposta_100.set_ativo(False)
    
    def iniciar_jogo(self):
        """Começa uma nova rodada distribuindo as cartas iniciais"""
        self.baralho = Baralho()
        self.baralho.embaralhar()
        self.mao_jogador.limpar()
        self.mao_dealer.limpar()
        
        # Distribui cartas com animação
        carta1_jogador = self.baralho.dar_carta()
        carta1_jogador.virada = True  # Começa virada para baixo
        self.mao_jogador.adicionar_carta(carta1_jogador)
        self.agendar_animacao(carta1_jogador)  # Agenda animação para virar
        
        carta1_dealer = self.baralho.dar_carta()
        carta1_dealer.virada = True
        self.mao_dealer.adicionar_carta(carta1_dealer)
        self.agendar_animacao(carta1_dealer)
        
        carta2_jogador = self.baralho.dar_carta()
        carta2_jogador.virada = True
        self.mao_jogador.adicionar_carta(carta2_jogador)
        self.agendar_animacao(carta2_jogador)
        
        # A segunda carta do dealer fica virada para baixo (não anima)
        carta2_dealer = self.baralho.dar_carta()
        carta2_dealer.virada = True
        self.mao_dealer.adicionar_carta(carta2_dealer)

        self.estado_jogo = "jogando"
        self.resultado = None
        self.atualizar_estado_botoes()
    
    def agendar_animacao(self, carta, atraso=0, virar_para_frente=True):
        """Adiciona uma animação à fila para ser executada depois"""
        self.animacoes_pendentes.append({
            'carta': carta,
            'atraso': atraso,
            'para_frente': virar_para_frente
        })
        self.animacao_em_andamento = True
    
    def processar_animacoes(self):
        """Gerencia a fila de animações pendentes"""
        # Verifica se não há animações acontecendo no momento
        if not any(carta.virando for mao in [self.mao_jogador, self.mao_dealer] for carta in mao.cartas):
            if self.animacoes_pendentes:
                # Se há um temporizador entre animações, espera
                if self.temporizador_animacao > 0:
                    self.temporizador_animacao -= 1
                else:
                    # Pega a próxima animação da fila
                    proxima_anim = self.animacoes_pendentes.pop(0)
                
                    # Verifica se é uma função de callback
                    if 'callback' in proxima_anim and proxima_anim['callback']:
                        proxima_anim['callback']()
                        self.temporizador_animacao = 0
                    # Ou se é uma animação de carta
                    elif proxima_anim['carta'] is not None:
                        carta = proxima_anim['carta']
                        carta.iniciar_virada(proxima_anim['para_frente'])
                        self.temporizador_animacao = proxima_anim['atraso']
            else:
                # Não há mais animações pendentes
                self.animacao_em_andamento = False
                self.atualizar_estado_botoes()
        
    def realizar_aposta(self, valor):
        """Processa a aposta do jogador e inicia a rodada"""
        if self.jogador.obter_saldo() >= valor and self.estado_jogo == "aguardando_aposta":
            self.aposta_atual = valor
            self.jogador.apostar(valor)
            self.iniciar_jogo()
            return True
        return False
        
    def jogador_pedir_carta(self):
        """Dá uma nova carta ao jogador (hit)"""
        if self.estado_jogo == "jogando" and not self.animacao_em_andamento:
            nova_carta = self.baralho.dar_carta()
            nova_carta.virada = True  # Começa virada para baixo
            self.mao_jogador.adicionar_carta(nova_carta)
            self.agendar_animacao(nova_carta)  # Agenda a virada
            
            # Verifica se vai estourar após a animação
            self.verificar_estouro_apos_animacao()
                
    def verificar_estouro_apos_animacao(self):
        """Verifica se o jogador estourou após as animações terminarem"""
        def verificar():
            if self.mao_jogador.calcular_valor() > 21:
                self.finalizar_rodada("derrota")
                
        # Agenda verificação após as animações
        self.animacoes_pendentes.append({
            'carta': None,
            'atraso': 5,
            'para_frente': True,
            'callback': verificar
        })
                
    def jogador_parar(self):
        """Processa quando o jogador decide parar (stand)"""
        if self.estado_jogo == "jogando" and not self.animacao_em_andamento:
            self.animacao_em_andamento = True
            
            # Mostra a segunda carta do dealer
            segunda_carta_dealer = self.mao_dealer.cartas[1]
            self.agendar_animacao(segunda_carta_dealer)
            
            # Depois continua o jogo
            self.animacoes_pendentes.append({
                'carta': None,
                'atraso': 10,
                'para_frente': True,
                'callback': self.continuar_jogada_dealer
            })
    
    def continuar_jogada_dealer(self):
        """Executa a lógica do dealer (pedir cartas até 17+)"""
        # Dealer pede cartas até atingir pelo menos 17
        while self.mao_dealer.calcular_valor() < 17:
            nova_carta = self.baralho.dar_carta()
            nova_carta.virada = True
            self.mao_dealer.adicionar_carta(nova_carta)
            self.agendar_animacao(nova_carta)
        
        # Depois de todas as cartas, verifica o resultado
        self.animacoes_pendentes.append({
            'carta': None,
            'atraso': 10,
            'para_frente': True,
            'callback': self.verificar_resultado_final
        })
    
    def verificar_resultado_final(self):
        """Compara as mãos e determina o vencedor"""
        valor_jogador = self.mao_jogador.calcular_valor()
        valor_dealer = self.mao_dealer.calcular_valor()
        
        if valor_dealer > 21:
            self.finalizar_rodada("vitoria")  # Dealer estourou
        elif valor_dealer > valor_jogador:
            self.finalizar_rodada("derrota")  # Dealer tem mais pontos
        elif valor_dealer < valor_jogador:
            self.finalizar_rodada("vitoria")  # Jogador tem mais pontos
        elif valor_dealer == valor_jogador:
            self.finalizar_rodada("empate")   # Empate

    def finalizar_rodada(self, resultado):
        """Processa o final da rodada e atualiza o saldo do jogador"""
        self.estado_jogo = "resultado"
        self.resultado = resultado
        
        # Atualizar o saldo do jogador com base no resultado
        if resultado == "vitoria":
            ganho = self.aposta_atual * 2
            self.jogador.adicionar_fichas(ganho)
            self.jogador.registrar_resultado("blackjack", self.aposta_atual, "vitoria")
        elif resultado == "empate":
            self.jogador.adicionar_fichas(self.aposta_atual)  # Devolve a aposta
            self.jogador.registrar_resultado("blackjack", self.aposta_atual, "empate")
        else:
            self.jogador.registrar_resultado("blackjack", self.aposta_atual, "derrota")
        
        # Salva os dados atualizados
        self.jogador.salvar_dados()
        self.atualizar_estado_botoes()
    
    def nova_rodada(self):
        """Prepara o jogo para uma nova rodada"""
        if self.estado_jogo == "resultado" and not self.animacao_em_andamento:
            self.estado_jogo = "aguardando_aposta"
            self.aposta_atual = 0
            self.atualizar_estado_botoes()
    
    def atualizar(self):

        # Gerencia animações
        self.processar_animacoes()
        
        # Atualiza animações das cartas
        for mao in [self.mao_jogador, self.mao_dealer]:
            for carta in mao.cartas:
                if hasattr(carta, 'atualizar_animacao'):
                    carta.atualizar_animacao()
        
        # Processa eventos
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "salao"  # Volta para o menu
                
                elif self.estado_jogo == "resultado" and not self.animacao_em_andamento:
                    if evento.key == pygame.K_SPACE:
                        self.nova_rodada()
                        
                # Atalhos de teclado
                elif self.estado_jogo == "jogando" and not self.animacao_em_andamento:
                    if evento.key == pygame.K_h:
                        self.jogador_pedir_carta()
                    elif evento.key == pygame.K_s:
                        self.jogador_parar()

            # Processa cliques nos botões
            if self.estado_jogo == "jogando" and not self.animacao_em_andamento:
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
                elif self.botao_voltar.atualizar(evento):
                    return "salao"
            
            elif self.estado_jogo == "resultado" and not self.animacao_em_andamento:
                if self.botao_nova_rodada.atualizar(evento):
                    self.nova_rodada()
                    self.mao_jogador.limpar()
                    self.mao_dealer.limpar()
                if self.botao_voltar.atualizar(evento):
                    return "salao"

        # Processa gestos se a câmera estiver ativa
        if self.show_camera:
            frame, landmarks = self.gesture_detector.processar_frame()
            if frame is not None and self.gesture_detector.pode_detectar_gesto():
                # Durante fase de apostas
                if self.estado_jogo == "aguardando_aposta":
                    dedos = self.gesture_detector.detectar_dedos(landmarks)
                    if dedos == 1 and self.jogador.obter_saldo() >= 10:
                        self.realizar_aposta(10)
                    elif dedos == 2 and self.jogador.obter_saldo() >= 50:
                        self.realizar_aposta(50)
                    elif dedos == 3 and self.jogador.obter_saldo() >= 100:
                        self.realizar_aposta(100)
                
                # Durante o jogo
                elif self.estado_jogo == "jogando" and not self.animacao_em_andamento:
                    if self.gesture_detector.detectar_joinha(landmarks):
                        self.jogador_pedir_carta()
                    elif self.gesture_detector.detectar_dislike(landmarks):
                        self.jogador_parar()
                
                # Na tela de resultado
                elif self.estado_jogo == "resultado" and not self.animacao_em_andamento:
                    if self.gesture_detector.detectar_joinha(landmarks):
                        self.nova_rodada()
                        self.mao_jogador.limpar()
                        self.mao_dealer.limpar()

        return "blackjack"  # Continua no jogo
    
    def desenhar(self, tela):
        """Renderiza todos os elementos do jogo na tela"""
        # Fundo
        tela.blit(self.fundo, (0, 0))
        
        # Painel de informações

        
        # Informações do jogo
        saldo_texto = self.fonte.render(f"SALDO: ${self.jogador.saldo}", True, DOURADO)
        tela.blit(saldo_texto, (85, 85))
        
        aposta_texto = self.fonte.render(f"APOSTA: ${self.aposta_atual}", True, DOURADO)
        tela.blit(aposta_texto, (85, 105))
        

        # Cartas e pontuação do dealer
        self.desenhar_cartas(tela, self.mao_dealer.cartas, 190, 180, "DEALER")
        
        if self.estado_jogo == "resultado" or all(not carta.virada for carta in self.mao_dealer.cartas):
            pontos_dealer = self.mao_dealer.calcular_valor()
            texto_pontos = self.fonte.render(f"PONTOS: {pontos_dealer}", True, DOURADO)
            tela.blit(texto_pontos, (190, 150))
        
        # Cartas e pontuação do jogador
        self.desenhar_cartas(tela, self.mao_jogador.cartas, 190, 380, "JOGADOR")
        
        pontos_jogador = self.mao_jogador.calcular_valor()
        cor_pontos = DOURADO if pontos_jogador <= 21 else VERMELHO_ESCURO
        texto_pontos = self.fonte.render(f"PONTOS: {pontos_jogador}", True, cor_pontos)
        tela.blit(texto_pontos, (190, 350))
        
        
        # Botões de acordo com o estado atual
        if self.estado_jogo == "jogando":
            self.botao_hit.desenhar(tela)
            self.botao_stand.desenhar(tela)
            
        elif self.estado_jogo == "aguardando_aposta":
            self.botao_aposta_10.desenhar(tela)
            self.botao_aposta_50.desenhar(tela)
            self.botao_aposta_100.desenhar(tela)
            self.botao_voltar.desenhar(tela)
            
            # Instruções

            texto_inst = self.fonte.render("SELECIONE SUA APOSTA", True, DOURADO)
            tela.blit(texto_inst, (LARGURA // 2 - texto_inst.get_width() // 2, 525))
        
        elif self.estado_jogo == "resultado":
            self.botao_nova_rodada.desenhar(tela)
            self.botao_voltar.desenhar(tela)
            
            # Mostra o resultado
            if self.resultado == "vitoria":
                cor_resultado = DOURADO
                texto_resposta = self.fonte_grande.render("VOCÊ GANHOU!", True, cor_resultado)

                tela.blit(texto_resposta, (LARGURA // 2 - texto_resposta.get_width() // 2, 80))
                
                # Mostra o valor ganho
                texto_ganho = self.fonte.render(f"+${self.aposta_atual * 2}", True, DOURADO)
                tela.blit(texto_ganho, (LARGURA // 2 - texto_ganho.get_width() // 2, 130))
                
            elif self.resultado == "derrota":
                cor_resultado = VERMELHO_ESCURO
                texto_resposta = self.fonte_grande.render("VOCÊ PERDEU!", True, cor_resultado)

                tela.blit(texto_resposta, (LARGURA // 2 - texto_resposta.get_width() // 2, 80))
                
                # Mostra o valor perdido
                texto_perda = self.fonte.render(f"-${self.aposta_atual}", True, VERMELHO)
                tela.blit(texto_perda, (LARGURA // 2 - texto_perda.get_width() // 2, 130))
                
            elif self.resultado == "empate":
                cor_resultado = AZUL_NEON
                texto_resposta = self.fonte_grande.render("EMPATE!", True, cor_resultado)

                tela.blit(texto_resposta, (LARGURA // 2 - texto_resposta.get_width() // 2, 80))
                
                # Mostra que a aposta foi devolvida
                texto_empate = self.fonte.render("Aposta devolvida", True, BRANCO)
                tela.blit(texto_empate, (LARGURA // 2 - texto_empate.get_width() // 2, 130))
        
        if self.show_camera:
            frame_surface = self.gesture_detector.get_frame_surface()
            if frame_surface:
                # Espelha a imagem horizontalmente
                frame_surface = pygame.transform.flip(frame_surface, True, False)
                camera_pos = (LARGURA - frame_surface.get_width() -30, ALTURA - 240 - 30)  # Move para o lado direito
                frame_surface = pygame.transform.flip(frame_surface, True, False)
                tela.blit(frame_surface, camera_pos)

                camera_rect = pygame.Rect(camera_pos[0] - 5, camera_pos[1] - 5, frame_surface.get_width() + 10, frame_surface.get_height() + 10)
                pygame.draw.rect(tela, DOURADO, camera_rect, 5)
    
    def desenhar_cartas(self, tela, cartas, x, y, titulo=None):
        """Desenha um conjunto de cartas na mesa com título opcional"""
        # Desenha o nome do jogador ou dealer
        if titulo:
            titulo_texto = self.fonte.render(titulo, True, DOURADO)
            tela.blit(titulo_texto, (x, y - 50))
        
        # Desenha cada carta com um pequeno deslocamento
        for i, carta in enumerate(cartas):
            pos_x = x + i * 100  # Espaçamento entre cartas
            carta.desenhar(tela, pos_x, y)

    def __del__(self):
        """Cleanup ao fechar"""
        if hasattr(self, 'gesture_detector'):
            del self.gesture_detector

