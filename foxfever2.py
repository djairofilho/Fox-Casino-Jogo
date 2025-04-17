import pygame
import random
import time
import math
import os 
from config import LARGURA, ALTURA, BRANCO, VINHO, DOURADO, VERDE, VERMELHO, DOURADO_ESCURO, AMARELO
from components import BotaoJogo
from components import Botao

class TelaFoxFever2:
    def __init__(self, jogador):
        """Inicializa a tela do Fox Fever com símbolos em imagens."""
        # Armazena a referência do jogador
        self.jogador = jogador
            
        # Inicializa o sistema de som se ainda não estiver inicializado
        if not pygame.mixer.get_init():
            pygame.mixer.init()
            
        # Carrega o som da slot machine
        self.som_slot = pygame.mixer.Sound("assets/som/som_slot_machine.wav")

        # Carrega a imagem de fundo e define tamanho
        imagem_original = pygame.image.load("assets/img/fundofever.png")
        tamanho_fundo = (LARGURA // 2 +40, ALTURA // 2 -20)  # 50% da tela
        self.imagem_fundo = pygame.transform.scale(imagem_original, tamanho_fundo)
        self.fundo_rect = self.imagem_fundo.get_rect(center=(LARGURA // 2 -10, ALTURA // 2 -120))
        
        # Carrega a moldura e usa o mesmo tamanho do fundo
        self.imagem_moldura = pygame.image.load("assets/img/moldura_foxfever2.png")
        self.imagem_moldura = pygame.transform.scale(self.imagem_moldura,(tamanho_fundo[0],tamanho_fundo[1]) )
        self.moldura_rect = self.imagem_moldura.get_rect()
        self.moldura_rect.center = self.fundo_rect.center
        
        # Carrega e posiciona a imagem da máquina
        self.imagem_maquina = pygame.image.load("assets/img/maquina_foxfever2.png")
        # Ajusta o tamanho para ser um pouco maior que o fundo do jogo
        tamanho_maquina = (LARGURA,ALTURA)
        self.imagem_maquina = pygame.transform.scale(self.imagem_maquina, tamanho_maquina)
        self.maquina_rect = self.imagem_maquina.get_rect()

        # Carrega as imagens dos símbolos
        self.simbolos_img = {
            'cereja': pygame.image.load("assets/img/cereja.png"),
            'ferradura': pygame.image.load("assets/img/ferradura.png"),
            'pata': pygame.image.load("assets/img/pata.png"),
            'wild': pygame.image.load("assets/img/wild.png"),
            'pote': pygame.image.load("assets/img/pote.png")
        }

        # Redimensiona as imagens dos símbolos (maiores)
        tamanho_simbolo = (80, 80)  # Aumentado de 60 para 80
        for chave in self.simbolos_img:
            self.simbolos_img[chave] = pygame.transform.scale(self.simbolos_img[chave], tamanho_simbolo)

        # Inicializa as fontes
        self.fonte_titulo = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 60)
        self.fonte_botao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 36)
        self.fonte_info = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 30)

        # Título e botões
        self.titulo_texto = self.fonte_titulo.render("FOX FEVER 2", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 40))

        # Offset para posicionamento dos controles de aposta
        self.aposta_offset_x = LARGURA // 2 + 70
        self.aposta_offset_y = self.fundo_rect.bottom + 80

        # Botões de controle de aposta com espaçamento melhorado usando offset
        self.botao_dividir = BotaoJogo(
        		self.aposta_offset_x - 340,
        		self.aposta_offset_y + 70,
        		60,
        		60,
        		"/2",
        		"assets/img/tela_vinho.jpg",
         		self.fonte_botao)
        self.botao_aposta_menos = BotaoJogo(
        		self.aposta_offset_x - 270,
        		self.aposta_offset_y + 70,
        		60,
        		60,
        		"-",
        		"assets/img/tela_vinho.jpg",
         		self.fonte_botao)
        
        self.botao_aposta_mais = BotaoJogo(
        		self.aposta_offset_x + 130,
        		self.aposta_offset_y + 70,
        		60,
        		60,
        		"+",
        		"assets/img/tela_vinho.jpg",
         		self.fonte_botao)
        
        self.botao_dobrar = BotaoJogo(
        		self.aposta_offset_x + 200,
        		self.aposta_offset_y + 70,
        		60,
        		60,
        		"2x",
        		"assets/img/tela_vinho.jpg",
         		self.fonte_botao)
        
        self.botao_jogar = BotaoJogo(
        		self.aposta_offset_x - 140,
        		self.aposta_offset_y + 100,
        		200,
        		60,
        		"JOGAR",
        		"assets/img/tela_vinho.jpg",
         		self.fonte_botao)
        
        self.botao_voltar = BotaoJogo(
        		20,
        		ALTURA - 70,
        		200,
        		60,
        		"VOLTAR",
        		"assets/img/tela_vinho.jpg",
         		self.fonte_botao)

        # Variáveis do jogo
        self.simbolos = ['cereja', 'ferradura', 'pata', 'wild', 'pote']
        self.reels = [[random.choice(self.simbolos) for _ in range(3)] for _ in range(3)]
        self.resultado = ""
        self.valor_aposta = 10

        # Variáveis de animação
        self.animando = False
        self.frames_animacao = 0
        self.max_frames = 90
        self.velocidade_spin = [15, 20, 25]
        self.posicao_y = [0, 0, 0]
        
        # Tabela de pagamentos
        self.pagamentos = {
            'cereja': 1.2,
            'ferradura': 1.5,
            'pote': 1.8,
            'pata': 1.4,
            'wild': 3,
        }

        # Adiciona variáveis de animação de bounce
        self.bounce_offset = 0
        self.bounce_speed = 0.3
        self.bounce_amplitude = 5
        self.bounce_time = 1
        self.machine_shake = 0
        self.machine_shake_amount = 0 # não vai ter shake
        self.is_bouncing = False

    def desenhar(self, tela):
        # Desenha o fundo preto
        tela.fill(VINHO)
        # Aplica shake na máquina quando estiver bouncing
        maquina_pos = self.maquina_rect.copy()
        if self.is_bouncing:
            maquina_pos.x += self.machine_shake
        tela.blit(self.imagem_maquina, maquina_pos)
        
        # Desenha o fundo do display dos símbolos
        tela.blit(self.imagem_fundo, self.fundo_rect)
        
        # Desenha a moldura
        tela.blit(self.imagem_moldura, self.moldura_rect)
        # Desenha o título
        pygame.draw.rect(tela, VINHO, (500, 7, 280, 70), border_radius=10)
        pygame.draw.rect(tela, DOURADO_ESCURO, (500, 7, 280, 70),width=3, border_radius=10)
        tela.blit(self.titulo_texto, self.titulo_rect)

        # Ajusta o display_rect para alinhar com a imagem de fundo
        display_width = self.fundo_rect.width * 0.9  # 90% da largura do fundo
        display_height = self.fundo_rect.height * 0.9  # 90% da altura do fundo
        display_rect = pygame.Rect(
            self.fundo_rect.centerx - display_width/2,
            self.fundo_rect.centery - display_height/2,
            display_width,
            display_height
        )

        # Desenha a grade dos símbolos
        for i in range(3):
            for j in range(3):
                if self.animando:
                    idx = (j + int(self.posicao_y[i] / 80)) % len(self.reels_animacao[i])
                    simbolo = self.reels_animacao[i][idx]
                    y_offset = self.posicao_y[i] % 80
                else:
                    simbolo = self.reels[i][j]
                    y_offset = 0

                # Calcula posições relativas ao display_rect
                celula_width = display_rect.width // 3
                celula_height = display_rect.height // 3
                
                # Centraliza os símbolos em cada célula
                x = display_rect.left + (i * celula_width) + (celula_width - self.simbolos_img[simbolo].get_width()) // 2
                y = display_rect.top + (j * celula_height) + (celula_height - self.simbolos_img[simbolo].get_height()) // 2 - y_offset
                
                # Aplica o efeito de bounce na posição Y
                if self.is_bouncing and not self.animando:
                    y += self.bounce_offset
                
                tela.blit(self.simbolos_img[simbolo], (x, y))

        # Desenha a moldura por cima dos símbolos
        tela.blit(self.imagem_moldura, self.moldura_rect)

        # Adiciona um fundo dourado para a área de apostas
        area_apostas = pygame.Rect(self.aposta_offset_x - 350, self.aposta_offset_y + 40, 620, 130)
        pygame.draw.rect(tela, DOURADO, area_apostas, border_radius=15)
        pygame.draw.rect(tela, VINHO, area_apostas.inflate(-4, -4), border_radius=15)
        

        # Desenha os controles de aposta
        self.botao_aposta_menos.desenhar(tela)
        self.botao_aposta_mais.desenhar(tela)
        self.botao_dobrar.desenhar(tela)
        self.botao_dividir.desenhar(tela)
        
        # Valor da aposta com texto "APOSTA:" acima
        texto_aposta = self.fonte_info.render("APOSTA", True, DOURADO)
        texto_aposta_rect = texto_aposta.get_rect(center=(self.aposta_offset_x, self.aposta_offset_y - 40))
        tela.blit(texto_aposta, texto_aposta_rect)
        
        # Valor da aposta com fundo preto e borda dourada
        valor_fundo = pygame.Rect(self.aposta_offset_x - 95, self.aposta_offset_y + 47, 120, 40)
        pygame.draw.rect(tela, DOURADO, valor_fundo, border_radius=10)
        pygame.draw.rect(tela, VINHO, valor_fundo.inflate(-4, -4), border_radius=10)
        
        valor_texto = self.fonte_botao.render(f"{self.valor_aposta}", True, DOURADO)
        valor_rect = valor_texto.get_rect(center=valor_fundo.center)
        tela.blit(valor_texto, valor_rect)

        # Botão jogar com efeito de brilho
        pygame.draw.rect(tela, DOURADO, self.botao_jogar.rect.inflate(4, 4), border_radius=10)
        self.botao_jogar.desenhar(tela)
        
        # Mostra o resultado abaixo do botão jogar
        if self.resultado:
            texto_resultado = self.fonte_info.render(self.resultado, True, VERDE if "ganhou" in self.resultado else VERMELHO)
            texto_rect = texto_resultado.get_rect(center=(LARGURA // 2, self.botao_jogar.rect.bottom + 30))
            tela.blit(texto_resultado, texto_rect)

        self.botao_voltar.desenhar(tela)

        # Mostra o saldo do jogador
        saldo_texto = self.fonte_info.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        saldo_rect = saldo_texto.get_rect(topleft=(20, 20))
        tela.blit(saldo_texto, saldo_rect)

        # Desenha tabela de pagamentos no canto superior direito
        tabela_rect = pygame.Rect(LARGURA - 200, 20, 180, 240)
        pygame.draw.rect(tela, DOURADO, tabela_rect, border_radius=10)
        pygame.draw.rect(tela, VINHO, tabela_rect.inflate(-4, -4), border_radius=10)
        
        # Título da tabela
        titulo_tabela = self.fonte_info.render("PAGAMENTOS", True, DOURADO)
        titulo_rect = titulo_tabela.get_rect(center=(tabela_rect.centerx, tabela_rect.top + 20))
        tela.blit(titulo_tabela, titulo_rect)
        
        # Lista de pagamentos
        y_offset = 50
        for simbolo, multiplicador in self.pagamentos.items():
            # Desenha o símbolo
            simbolo_img = pygame.transform.scale(self.simbolos_img[simbolo], (30, 30))
            tela.blit(simbolo_img, (tabela_rect.left + 20, tabela_rect.top + y_offset))
            
            # Desenha o multiplicador
            texto_mult = self.fonte_info.render(f"x{multiplicador}", True, DOURADO)
            tela.blit(texto_mult, (tabela_rect.left + 70, tabela_rect.top + y_offset + 5))
            
            y_offset += 35
        
        # Botões de jogo (removido estado de auto-play)
        pygame.draw.rect(tela, DOURADO, self.botao_jogar.rect.inflate(4, 4), border_radius=10)
        self.botao_jogar.desenhar(tela)

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            if not self.animando:
                # Verifica cliques nos botões de aposta
                if self.botao_aposta_menos.atualizar(evento):
                    self.valor_aposta = max(5, self.valor_aposta - 5)
                if self.botao_aposta_mais.atualizar(evento):
                    self.valor_aposta = self.valor_aposta + 5
                if self.botao_dobrar.atualizar(evento):
                    self.valor_aposta = self.valor_aposta * 2
                if self.botao_dividir.atualizar(evento):
                    self.valor_aposta = max(5, self.valor_aposta // 2)
                
                # Verifica se pode girar (tem saldo suficiente)
                if self.botao_jogar.atualizar(evento):
                    if self.jogador.obter_saldo() >= self.valor_aposta:
                        self.girar_reels()
                    else:
                        self.resultado = "Saldo insuficiente!"
            
            if self.botao_voltar.atualizar(evento):
                return "salao"
        
        # Atualiza a animação
        if self.animando:
            self.frames_animacao += 1
            
            # Atualiza posição de cada coluna
            for i in range(3):
                self.posicao_y[i] += self.velocidade_spin[i]
                
                # Reseta posição se passar do limite e rotaciona os símbolos
                if self.posicao_y[i] >= 30:
                    self.posicao_y[i] = 0
                    # Rotaciona a lista de símbolos para criar efeito de movimento contínuo
                    self.reels_animacao[i] = self.reels_animacao[i][1:] + [self.reels_animacao[i][0]]
            
            # Termina a animação gradualmente
            if self.frames_animacao >= self.max_frames:
                self.animando = False
                self.reels = self.reels_final
                self.verificar_resultado()
        
        # Atualiza animação de bounce
        if self.is_bouncing:
            self.bounce_time += self.bounce_speed
            self.bounce_offset = math.sin(self.bounce_time) * self.bounce_amplitude
            self.machine_shake = random.randint(-self.machine_shake_amount, self.machine_shake_amount)
            
            # Para a animação após alguns bounces
            if self.bounce_time > math.pi * 4:  # 2 ciclos completos
                self.is_bouncing = False
                self.bounce_offset = 0
                self.machine_shake = 0
                self.bounce_time = 0
        
        # Inicia bounce quando ganhar
        if not self.animando and 'ganhou' in self.resultado and not self.is_bouncing:
            self.is_bouncing = True
            
        return "foxfever2"

    def girar_reels(self):
        """Inicia o giro dos reels e registra a aposta."""
        if not self.animando and self.verificar_saldo():
            # Realiza a aposta
            if self.jogador.apostar(self.valor_aposta):
                # Toca o som da slot machine
                self.som_slot.play()
                
                self.animando = True
                self.frames_animacao = 0
                
                # Cria novas sequências embaralhadas para cada coluna
                self.reels_animacao = []
                for _ in range(3):
                    sequencia = self.simbolos * 3
                    random.shuffle(sequencia)
                    self.reels_animacao.append(sequencia)
                
                # Salva o resultado final
                self.reels_final = [[random.choice(self.simbolos) for _ in range(3)] for _ in range(3)]
                self.posicao_y = [0, 0, 0]
                self.resultado = ""
                
                # Força salvamento dos dados após cada jogada
                self.jogador.salvar_dados()
        else:
            self.resultado = "Saldo insuficiente!"

    def verificar_resultado(self):
        """Verifica as combinações vencedoras e registra o resultado."""
        ganho_total = 0
        combinacoes = []
        primeira_vitoria = True

        # Verifica linhas horizontais
        for i in range(3):
            linha = [self.reels[j][i] for j in range(3)]
            if len(set(linha)) == 1:  # Todos iguais
                simbolo = linha[0]
                ganho_base = int(self.valor_aposta * self.pagamentos[simbolo])
                
                # Na primeira vitória, ganha o valor total
                # Nas próximas, ganha apenas o lucro (ganho - aposta)
                if primeira_vitoria:
                    ganho = ganho_base
                    primeira_vitoria = False
                else:
                    ganho = ganho_base - self.valor_aposta
                
                ganho_total += ganho
                combinacoes.append(f"{simbolo}: {ganho}")
                
            elif 'wild' in linha:  # Tem wild na linha
                outros_simbolos = [s for s in linha if s != 'wild']
                if outros_simbolos and len(set(outros_simbolos)) == 1:
                    simbolo = outros_simbolos[0]
                    ganho_base = int(self.valor_aposta * self.pagamentos[simbolo])
                    
                    # Mesmo tratamento para combinações com wild
                    if primeira_vitoria:
                        ganho = ganho_base
                        primeira_vitoria = False
                    else:
                        ganho = ganho_base - self.valor_aposta
                    
                    ganho_total += ganho
                    combinacoes.append(f"{simbolo} + WILD: {ganho}")

        # Registra o resultado no histórico do jogador
        if ganho_total > 0:
            self.jogador.adicionar_fichas(ganho_total)
            self.resultado = f"Você ganhou {ganho_total} fichas!"
            # Registra vitória
            self.jogador.registrar_resultado(
                jogo="foxfever2",
                aposta=self.valor_aposta,
                resultado=f"Ganhou {ganho_total} fichas"
            )
            self.is_bouncing = True  # Inicia a animação de bounce
        else:
            self.resultado = "Tente novamente!"
            # Registra derrota
            self.jogador.registrar_resultado(
                jogo="foxfever2", 
                aposta=self.valor_aposta,
                resultado="Perdeu"
            )

    def verificar_saldo(self):
        """Verifica se o jogador tem saldo suficiente para apostar."""
        return self.jogador.obter_saldo() >= self.valor_aposta