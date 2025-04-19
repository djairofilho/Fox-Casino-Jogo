import pygame
import random
import math
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, DOURADO_ESCURO
from components import Botao
from sprite_animation import SpriteAnimado
import cv2
import numpy as np
import mediapipe as mp

class TelaFoxWheel:
    def __init__(self, jogador):
        """Inicializa a tela do Fox Wheel."""
        # Armazena a referência do jogador
        self.jogador = jogador
        self.win = False

        if not pygame.font.get_init():
            pygame.font.init()
            
        # Inicializa o sistema de som se ainda não estiver inicializado
        if not pygame.mixer.get_init():
            pygame.mixer.init()
            
        # Carrega o som da roda
        self.som_wheel = pygame.mixer.Sound("assets/som/som_wheel.mp3")
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/fundo_wheel.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        self.fundo_rect = self.imagem_fundo.get_rect()
        
        # Carrega a imagem da roda
        self.imagem_roda = pygame.image.load("assets/img/wheel.png")
        self.imagem_roda = pygame.transform.scale(self.imagem_roda, (500, 500))
        # Posiciona a roda no topo central
        self.roda_rect = self.imagem_roda.get_rect()
        self.roda_rect.centerx = LARGURA // 2
        self.roda_rect.top = 50
        
        # Cria o sprite de vitória
        self.sprite_vitoria = SpriteAnimado(
            posicao=(self.roda_rect.centerx, self.roda_rect.centery),
            tamanho=(500, 500)
        )

        # Inicializa as fontes
        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        self.fonte_info = pygame.font.SysFont("arial", 24)

        # Carrega a fonte personalizada do casino
        self.fonte_casino = pygame.font.Font("assets/fonts/CasinoFlat-Italic.ttf", 36)
        self.fonte_casino_pequena = pygame.font.Font("assets/fonts/CasinoFlat-Italic.ttf", 24)

        # Botões
        self.botao_girar = Botao(LARGURA//2 - 150, ALTURA, 200, 40, "GIRAR", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        # Variáveis de animação da roda
        self.angulo = 0
        self.velocidade_giro = 0
        self.girando = False
        self.desaceleracao = 0.98
        self.resultado = ""
        
        # Adicionar variáveis para rotação da roda
        self.angulo_roda = 0
        self.tempo_inicial_giro = 0
        self.rodando = False
        
        # Modificar as variáveis de animação para o marcador
        self.angulo_marcador = 0
        self.velocidade_giro = 0
        self.girando = False
        self.desaceleracao = 0.98
        self.resultado = ""
        
        # Posição base do marcador (centro da roda)
        self.centro_roda = (self.roda_rect.centerx, self.roda_rect.centery)
        self.raio_marcador = 240  # Aumentado para afastar da roda
        self.angulo_marcador = 0  # Começa em 0 graus (direita)
        
        # Valor da aposta
        self.valor_aposta = 10.00

        # Carrega as imagens dos símbolos
        self.simbolos_img = {
            'cereja': pygame.image.load("assets/img/cereja.png"),
            'ferradura': pygame.image.load("assets/img/ferradura.png"),
            'pata': pygame.image.load("assets/img/pata.png"),
            'wild': pygame.image.load("assets/img/wild.png"),
            'pote': pygame.image.load("assets/img/pote.png")
        }

        # Define os símbolos e suas posições na roda (10 segmentos)
        #self.simbolos = ['cereja', 'wild', 'ferradura', 'pote', 'pata', 'cereja', 'pote', 'ferradura', 'pata', 'cereja']
        self.simbolos = ['wild','cereja','pote','pata','ferradura','pote','cereja','cereja','ferradura','pata']
        
        # Posição inicial do marcador (topo = 270)
        self.angulo_marcador = 0

        # Tabela de pagamentos
        self.pagamentos = {
            'cereja': 2,
            'ferradura': 3,
            'pata': 4,
            'wild': 5,
            'pote': 3
        }

        # Redimensiona símbolos
        tamanho_simbolo = (50, 50)
        for chave in self.simbolos_img:
            self.simbolos_img[chave] = pygame.transform.scale(self.simbolos_img[chave], tamanho_simbolo)

        # Botões de aposta para cada símbolo (2 por linha)
        espacamento_y = 120  # Aumentado de 100 para 120
        tamanho_botao = 80  # Tamanho do botão
        self.x_base = self.roda_rect.right + 150  # Aumentado de 100 para 150
        self.y_base = self.roda_rect.top + 50  # Posição Y inicial
        
        self.botoes_simbolos = {}
        simbolos = ['cereja', 'ferradura', 'pata', 'wild', 'pote']
        for i, simbolo in enumerate(simbolos):
            linha = i // 2  # Define a linha (0, 0, 1, 1, 2)
            coluna = i % 2  # Define a coluna (0, 1, 0, 1, 0)
            x = self.x_base + (coluna * (tamanho_botao + 50))  # Aumentado de 30 para 50
            y = self.y_base + (linha * espacamento_y)
            self.botoes_simbolos[simbolo] = Botao(x, y, tamanho_botao, tamanho_botao, "", self.fonte_botao)

        # Reposiciona o botão girar e voltar
        self.botao_girar = Botao(self.x_base, self.y_base + 370, 200, 50, "GIRAR", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        # Reposiciona o botão girar mais abaixo e aumenta tamanho
        self.botao_girar = Botao(self.x_base, self.y_base + 420, 200, 50, "GIRAR", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        # Símbolo selecionado para aposta
        self.simbolo_selecionado = None
        
        # Adicione após self.simbolo_selecionado = None
        self.ultima_escolha = None  # Armazena a última escolha do jogador
        
        # Posiciona botões de controle de aposta à esquerda da roda
        self.x_controles = self.roda_rect.left - 250  # Mantém a distância horizontal
        y_controles = self.roda_rect.top + 100  # Move mais para cima, próximo ao topo da roda
        
        # Botões de controle de aposta com tamanho padronizado
        tamanho_botao = (90, 45)  # Aumentado ligeiramente
        espacamento = 60  # Aumentado o espaçamento
        

        self.botao_aposta_menos = Botao(self.x_controles, y_controles, 
                                   tamanho_botao[0], tamanho_botao[1], "-", self.fonte_botao)
        self.botao_aposta_mais = Botao(self.x_controles + tamanho_botao[0] + 20, y_controles, 
                                  tamanho_botao[0], tamanho_botao[1], "+", self.fonte_botao)
        # Grupo inferior de botões (/2 e x2)
        self.botao_dividir = Botao(self.x_controles, y_controles + espacamento, 
                                  tamanho_botao[0], tamanho_botao[1], ":2", self.fonte_casino)
        self.botao_dobrar = Botao(self.x_controles + tamanho_botao[0] + 20, y_controles + espacamento, 
                                 tamanho_botao[0], tamanho_botao[1], "x2", self.fonte_casino)

        # Remover/modificar a inicialização da janela OpenCV no __init__
        self.cap = cv2.VideoCapture(0)
        self.show_camera = True
        # Definir área para a câmera na tela - agora abaixo dos botões
        camera_y = y_controles + espacamento * 3  # Posiciona abaixo dos botões com espaço extra
        self.camera_rect = pygame.Rect(self.x_controles-70, camera_y, 320, 240)

        # Inicializa o MediaPipe
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.5
        )
        self.mp_draw = mp.solutions.drawing_utils

    def detectar_joinha(self, frame):
        # Converte BGR para RGB
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(frame_rgb)
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Desenha os pontos da mão
                self.mp_draw.draw_landmarks(frame, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                
                # Pega os pontos necessários para detectar o joinha
                thumb_tip = hand_landmarks.landmark[4]  # Ponta do polegar
                thumb_ip = hand_landmarks.landmark[3]   # Junta intermediária do polegar
                index_tip = hand_landmarks.landmark[8]  # Ponta do indicador
                
                # Verifica se o polegar está para cima
                if thumb_tip.y < thumb_ip.y and thumb_tip.y < index_tip.y:
                    cv2.putText(frame, 
                               "JOINHA DETECTADO!", 
                               (10, 110), 
                               cv2.FONT_HERSHEY_SIMPLEX, 
                               1, 
                               (0, 255, 0), 
                               2)
                    return True
        return False

    def atualizar(self):
        joinha_detectado = False
        if self.show_camera:
            ret, frame = self.cap.read()
            if ret:
                # Espelha a imagem horizontalmente
                frame = cv2.flip(frame, 1)
                frame = cv2.resize(frame, (320, 240))
                joinha_detectado = self.detectar_joinha(frame)
                
                # Processa o joinha imediatamente se detectado
                if joinha_detectado and not self.girando:
                    if self.simbolo_selecionado:
                        if self.jogador.obter_saldo() >= self.valor_aposta:
                            if self.jogador.apostar(self.valor_aposta):
                                self.resultado = f"Apostou {self.valor_aposta} fichas em {self.simbolo_selecionado.upper()}"
                                self.girar_marcador()
                                self.rodando = True
                                self.tempo_inicial_giro = pygame.time.get_ticks()
                        else:
                            self.resultado = f"Saldo insuficiente! Necessario {self.valor_aposta} fichas"
                    else:
                        self.resultado = "Selecione um simbolo para apostar!"
                
                # Converte o frame OpenCV para superfície Pygame
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frame = np.rot90(frame)
                frame = pygame.surfarray.make_surface(frame)
                frame = pygame.transform.flip(frame, True, False)
                self.frame_surface = frame

        # O resto do código permanece o mesmo, mas remove a verificação do joinha do evento de girar
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"

            if not self.girando:
                # Controles de aposta
                if self.botao_aposta_menos.atualizar(evento):
                    self.valor_aposta = max(5, self.valor_aposta - 10)
                if self.botao_aposta_mais.atualizar(evento):
                    self.valor_aposta = self.valor_aposta + 10
                if self.botao_dividir.atualizar(evento):
                    self.valor_aposta = max(5, self.valor_aposta // 2)
                if self.botao_dobrar.atualizar(evento):
                    self.valor_aposta = self.valor_aposta * 2

                # Verifica cliques nos botões de símbolos
                for simbolo, botao in self.botoes_simbolos.items():
                    if botao.atualizar(evento):
                        self.simbolo_selecionado = simbolo
                        self.ultima_escolha = simbolo  # Salva a última escolha
                        self.resultado = f"Simbolo selecionado: {simbolo.upper()}"

                # Remove o joinha_detectado daqui
                if self.botao_girar.atualizar(evento):
                    if self.simbolo_selecionado:
                        if self.jogador.obter_saldo() >= self.valor_aposta:
                            if self.jogador.apostar(self.valor_aposta):
                                self.resultado = f"Apostou {self.valor_aposta} fichas em {self.simbolo_selecionado.upper()}"
                                self.girar_marcador()
                                # Inicia a rotação da roda
                                self.rodando = True
                                self.tempo_inicial_giro = pygame.time.get_ticks()
                        else:
                            self.resultado = f"Saldo insuficiente! Necessario {self.valor_aposta} fichas"
                    else:
                        self.resultado = "Selecione um simbolo para apostar!"

            if self.botao_voltar.atualizar(evento):
                self.cap.release()
                cv2.destroyAllWindows()
                return "salao"
                
        if self.girando:
            self.angulo_marcador += self.velocidade_giro
            self.velocidade_giro *= self.desaceleracao
            
            if self.velocidade_giro < 0.1:
                self.girando = False
                self.velocidade_giro = 0
                
                # Calcula resultado
                angulo_atual = self.angulo_marcador % 360
                posicao_final = round(angulo_atual // 36)
                simbolo_resultado = self.simbolos[posicao_final]
                
                # Verifica o resultado e aplica as recompensas
                if simbolo_resultado == self.simbolo_selecionado:
                    ganho = self.valor_aposta * self.pagamentos[simbolo_resultado]
                    self.jogador.adicionar_fichas(ganho)
                    self.resultado = f"GANHOU! {ganho} fichas (x{self.pagamentos[simbolo_resultado]})"

                    self.win = True
                    # Inicia a animação de vitória
                    self.sprite_vitoria.tocar()
                else:
                    self.win = False
                    self.resultado = f"Perdeu! Caiu em {simbolo_resultado.upper()}"
                
                # Registra o resultado
                self.jogador.registrar_resultado(
                    jogo="foxwheel",
                    aposta=self.valor_aposta,
                    resultado=self.resultado
                )
                self.jogador.salvar_dados()
                
                # Em vez de limpar completamente, restaura a última escolha
                self.simbolo_selecionado = self.ultima_escolha


        return "foxwheel"

    def desenhar(self, tela):
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        # Desenha um overlay com 50% de transparência
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))  # Preto com 50% de transparência (128 em 255)
        tela.blit(overlay, (0, 0))

        # Rotaciona a roda se estiver rodando
        if self.rodando:
            tempo_atual = pygame.time.get_ticks()
            tempo_decorrido = (tempo_atual - self.tempo_inicial_giro) / 1000.0  # Converte para segundos
            
            if tempo_decorrido <= 4.0:  # Durante 4 segundos
                # Calcula o ângulo baseado no tempo (720 graus = 2 voltas completas)
                self.angulo_roda = (tempo_decorrido) * 360
            else:
                self.rodando = False
                self.angulo_roda = 0
        
        # Rotaciona e desenha a roda
        roda_rotacionada = pygame.transform.rotate(self.imagem_roda, -self.angulo_roda)
        novo_rect = roda_rotacionada.get_rect(center=self.roda_rect.center)
        tela.blit(roda_rotacionada, novo_rect)

        # Desenha os botões de símbolos
        for simbolo, botao in self.botoes_simbolos.items():
            # Desenha fundo do botão
            cor_fundo = VERMELHO if simbolo == self.simbolo_selecionado else DOURADO_ESCURO
            pygame.draw.rect(tela, cor_fundo, botao.rect, border_radius=10)
            pygame.draw.rect(tela, PRETO, botao.rect.inflate(-4, -4), border_radius=10)
            
            # Desenha o símbolo
            simbolo_img = self.simbolos_img[simbolo]
            simbolo_rect = simbolo_img.get_rect(center=botao.rect.center)
            tela.blit(simbolo_img, simbolo_rect)
            
            # Desenha o multiplicador
            texto_mult = self.fonte_info.render(f"x{self.pagamentos[simbolo]}", True, DOURADO)
            mult_rect = texto_mult.get_rect(midtop=(botao.rect.centerx, botao.rect.bottom + 5))
            tela.blit(texto_mult, mult_rect)

        # Desenha os botões
        self.botao_girar.desenhar(tela)
        self.botao_voltar.desenhar(tela)

        # Mostra o saldo do jogador
        saldo_texto = self.fonte_info.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        tela.blit(saldo_texto, (20, 20))

        # Desenha o marcador
        angulo_rad = math.radians(self.angulo_marcador)
        marcador_x = self.centro_roda[0] + self.raio_marcador * math.cos(angulo_rad)
        marcador_y = self.centro_roda[1] + self.raio_marcador * math.sin(angulo_rad)
        
        # Desenha o triângulo do marcador
        pontos_marcador = [
            (-30,0),
            (15,15),
            (15,-15),
        ]
        
        # Rotaciona os pontos do marcador (matriz de rotação)
        pontos_rotacionados = []
        for px, py in pontos_marcador:
            x_rot = px * math.cos(angulo_rad) - py * math.sin(angulo_rad)
            y_rot = px * math.sin(angulo_rad) + py * math.cos(angulo_rad)
            pontos_rotacionados.append((x_rot + marcador_x, y_rot + marcador_y))
        
        pygame.draw.polygon(tela, DOURADO, pontos_rotacionados)
        pygame.draw.polygon(tela, PRETO, pontos_rotacionados, 2)  # Borda preta

        # Debug: mostra informações do marcador
        angulo_atual = self.angulo_marcador % 360
        posicao_atual = round(angulo_atual // 36)
        simbolo_atual = self.simbolos[posicao_atual]
        
        debug_texto = self.fonte_info.render(
            f"Angulo: {angulo_atual:.1f}° | Posicao: {posicao_atual+1} | Simbolo: {simbolo_atual}", 
            True, BRANCO
        )
        tela.blit(debug_texto, (20, 60))
       
        vel_texto = self.fonte_info.render(
            f"Velocidade: {self.velocidade_giro:.2f}", 
            True, BRANCO
        )
        tela.blit(vel_texto, (20, 90))

        # Desenha controles de aposta
        self.botao_aposta_menos.desenhar(tela)
        self.botao_aposta_mais.desenhar(tela)
        self.botao_dividir.desenhar(tela)
        self.botao_dobrar.desenhar(tela)
        
        # Mostra valor da aposta centralizado com os botões
        x_centro = self.x_controles + (self.botao_dobrar.rect.right - self.botao_dividir.rect.left) // 2
        y_texto = self.botao_dobrar.rect.bottom + 30
        
        texto_aposta = self.fonte_botao.render(f"APOSTA: {self.valor_aposta}", True, DOURADO)
        rect_aposta = texto_aposta.get_rect(center=(x_centro, y_texto))
        tela.blit(texto_aposta, rect_aposta)
        
        # Atualiza outros textos para usar a fonte do casino
        saldo_texto = self.fonte_casino_pequena.render(f"SALDO: {self.jogador.obter_saldo()}", True, DOURADO)
        debug_texto = self.fonte_casino_pequena.render(
            f"POSICAO: {posicao_atual+1} | {simbolo_atual.upper()}", 
            True, BRANCO
        )
        
        if self.resultado:
            cor_texto = VERDE if "GANHOU" in self.resultado else DOURADO
            texto_resultado = self.fonte_casino.render(self.resultado.upper(), True, cor_texto)
            rect_resultado = texto_resultado.get_rect(center=(LARGURA // 2, ALTURA - 100))
            tela.blit(texto_resultado, rect_resultado)

        if self.win:
            # Atualiza e desenha o sprite de vitória se estiver ativo
            if self.sprite_vitoria.esta_tocando:
                
                self.sprite_vitoria.atualiza(pygame.time.get_ticks())
                self.sprite_vitoria.desenha(tela)
            
        # Adicionar após desenhar outros elementos
        if hasattr(self, 'frame_surface'):
            tela.blit(self.frame_surface, self.camera_rect)

    def girar_marcador(self):
        """Inicia o giro do marcador."""
        if not self.girando:
            self.girando = True
            self.velocidade_giro = random.uniform(40,60)
            self.angulo_marcador = 0  # Reset para posição inicial
            # Toca o som quando começa a girar
            self.som_wheel.play()
            if "GANHOU" in self.resultado:
                self.sprite_vitoria.tocar()

    def __del__(self):
        # Cleanup method
        if hasattr(self, 'cap'):
            self.cap.release()
        if hasattr(self, 'hands'):
            self.hands.close()
        cv2.destroyAllWindows()
