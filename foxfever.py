import pygame
import random
import time
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO
from components import Botao

class TelaFoxFever:
    def __init__(self, jogador):
        """Inicializa a tela do Fox Fever."""
        # Armazena a referência do jogador
        self.jogador = jogador

        if not pygame.font.get_init():
            pygame.font.init()

        self.imagem_fundo = pygame.image.load("assets/img/foxfever.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))

        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        self.fonte_simbolo = pygame.font.SysFont("Segoe UI Emoji", 64, bold=True)
        self.fonte_resultado = pygame.font.SysFont("Segoe UI Emoji", 32, bold=True)
        self.fonte_info = pygame.font.SysFont("arial", 24)

        self.titulo_texto = self.fonte_titulo.render("FOX FEVER", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))

        # Modificando os botões para incluir valores de aposta
        self.botao_jogar = Botao(LARGURA // 2 - 150, ALTURA - 150, 300, 60, "JOGAR", self.fonte_botao)
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)

        self.resultado = ""
        self.simbolos = ["🍒", "💰", "🦊", "⭐"]
        self.reels = [[random.choice(self.simbolos) for _ in range(3)] for _ in range(3)]

        # Modifica as variáveis de animação para incluir todos os símbolos
        self.animando = False
        self.frames_animacao = 0
        self.max_frames = 45  # Aumenta a duração da animação
        self.velocidade_spin = [15, 20, 25]  # Ajusta velocidades para melhor visualização
        self.posicao_y = [0, 0, 0]
        
        # Cria sequências de símbolos para cada coluna garantindo que todos apareçam
        self.sequencias_animacao = []
        for _ in range(3):
            sequencia = self.simbolos * 3  # Multiplica a lista de símbolos para ter repetições
            random.shuffle(sequencia)  # Embaralha a sequência
            self.sequencias_animacao.append(sequencia)

        # Adiciona botões de auto-play
        self.botao_auto = Botao(LARGURA // 2 - 150, ALTURA - 80, 150, 40, "AUTO", self.fonte_botao)
        self.botao_menos = Botao(LARGURA // 2 + 10, ALTURA - 80, 40, 40, "-", self.fonte_botao)
        self.botao_mais = Botao(LARGURA // 2 + 110, ALTURA - 80, 40, 40, "+", self.fonte_botao)
        
        # Variáveis de auto-play
        self.rodadas_auto = 10
        self.auto_play_ativo = False
        self.contador_auto = 0

        # Add timer variables for auto-play
        self.ultimo_giro = 0
        self.delay_auto = 1000  # 1000 milliseconds = 1 second
        
        # Adicionando variáveis para o sistema de apostas
        self.valor_aposta = 10  # Valor padrão de aposta
        self.aposta_atual = 0
        self.ganho_atual = 0
        
        # Adicionando botões para controlar o valor da aposta
        self.botao_aposta_menos = Botao(LARGURA // 2 - 170, ALTURA - 220+20, 40, 40, "-", self.fonte_botao)
        self.botao_aposta_mais = Botao(LARGURA // 2 + 130, ALTURA - 220+20, 40, 40, "+", self.fonte_botao)
        self.botao_dobrar = Botao(LARGURA // 2 + 175, ALTURA - 220+20, 40, 40, "2x", self.fonte_botao)
        self.botao_dividir = Botao(LARGURA // 2 -170 -45, ALTURA - 220+20, 40, 40, "/2", self.fonte_botao)
        
        # Tabela de pagamentos por símbolo
        self.pagamentos = {
            "🍒": 1.2,  # Cereja paga 2x
            "💰": 1.5,  # Bolsa de dinheiro paga 3x
            "⭐": 2,  # Estrela paga 4x
            "🦊": 5,  # Raposa (símbolo principal) paga 5x
        }

    def girar_reels(self):
        # Verifica se o jogador tem fichas suficientes para apostar
        if not self.animando and self.jogador.remover_fichas(self.valor_aposta):
            self.aposta_atual = self.valor_aposta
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
            self.ganho_atual = 0

    def atualizar(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
                
            # Verifica cliques nos botões quando não está animando
            if not self.animando:
                if self.botao_jogar.atualizar(evento):
                    self.girar_reels()
                if self.botao_auto.atualizar(evento):
                    # Só ativa auto-play se o jogador tiver saldo suficiente
                    if self.jogador.obter_saldo() >= self.valor_aposta:
                        self.auto_play_ativo = not self.auto_play_ativo
                        self.contador_auto = self.rodadas_auto
                if self.botao_menos.atualizar(evento):
                    self.rodadas_auto = max(10, self.rodadas_auto - 10)
                if self.botao_mais.atualizar(evento):
                    self.rodadas_auto = min(60, self.rodadas_auto + 10)
                
                # Botões para ajustar o valor da aposta
                if self.botao_aposta_menos.atualizar(evento):
                    self.valor_aposta = max(5, self.valor_aposta - 5)
                if self.botao_aposta_mais.atualizar(evento):
                    self.valor_aposta = self.valor_aposta + 5
                if self.botao_dobrar.atualizar(evento):
                    self.valor_aposta = self.valor_aposta * 2  # Limita a 100
                if self.botao_dividir.atualizar(evento):
                    self.valor_aposta = max(5,self.valor_aposta // 2)
                
            if self.botao_voltar.atualizar(evento):
                self.auto_play_ativo = False
                return "salao"
        
        # Auto-play logic with delay
        tempo_atual = pygame.time.get_ticks()
        if (self.auto_play_ativo and 
            not self.animando and 
            self.contador_auto > 0 and 
            tempo_atual - self.ultimo_giro >= self.delay_auto):
            
            # Só continua o auto-play se o jogador tiver saldo suficiente
            if self.jogador.obter_saldo() >= self.valor_aposta:
                self.girar_reels()
                self.contador_auto -= 1
                self.ultimo_giro = tempo_atual
            else:
                self.auto_play_ativo = False
                self.resultado = "Saldo insuficiente!"
            
            if self.contador_auto == 0:
                self.auto_play_ativo = False
        
        # Atualiza a animação
        if self.animando:
            self.frames_animacao += 1
            
            # Atualiza posição de cada coluna
            for i in range(3):
                self.posicao_y[i] += self.velocidade_spin[i]
                
                # Reseta posição se passar do limite e rotaciona os símbolos
                if self.posicao_y[i] >= 80:
                    self.posicao_y[i] = 0
                    # Rotaciona a lista de símbolos para criar efeito de movimento contínuo
                    self.reels_animacao[i] = self.reels_animacao[i][1:] + [self.reels_animacao[i][0]]
            
            # Termina a animação gradualmente
            if self.frames_animacao >= self.max_frames:
                self.animando = False
                self.reels = self.reels_final
                self.verificar_resultado()
        
        return "foxfever"

    def desenhar(self, tela):
        tela.blit(self.imagem_fundo, (0, 0))

        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        tela.blit(overlay, (0, 0))

        tela.blit(self.titulo_texto, self.titulo_rect)

        # Mostrar saldo do jogador
        saldo_texto = self.fonte_info.render(f"SALDO: {self.jogador.obter_saldo()} FICHAS", True, DOURADO)
        saldo_rect = saldo_texto.get_rect(topleft=(20, 20))
        tela.blit(saldo_texto, saldo_rect)
        
        # Mostrar valor da aposta
        aposta_texto = self.fonte_info.render(f"APOSTA: {self.valor_aposta}", True, DOURADO)
        aposta_rect = aposta_texto.get_rect(topleft=(20, 50))
        tela.blit(aposta_texto, aposta_rect)
        
        # Mostrar ganho da última rodada
        if self.ganho_atual > 0:
            ganho_texto = self.fonte_info.render(f"GANHO: +{self.ganho_atual}", True, VERDE)
            ganho_rect = ganho_texto.get_rect(topleft=(20, 80))
            tela.blit(ganho_texto, ganho_rect)

        self.botao_jogar.desenhar(tela)
        self.botao_voltar.desenhar(tela)

        # Mostrar resultado acima da máquina
        if self.resultado:
            texto_msg = self.fonte_resultado.render(self.resultado, True, VERDE if "ganhou" in self.resultado else VERMELHO)
            texto_rect = texto_msg.get_rect(center=(LARGURA // 2, ALTURA//2 - 180))  # Posicionado acima da máquina
            tela.blit(texto_msg, texto_rect)

        # Desenha a máquina de slot e seus elementos decorativos
        pygame.draw.rect(tela, DOURADO, (LARGURA//2 - 200, ALTURA//2 - 150, 400, 400), border_radius=20)
        pygame.draw.rect(tela, PRETO, (LARGURA//2 - 190, ALTURA//2 - 140, 380, 380), border_radius=15)
        
        # Display dos reels
        display_rect = pygame.Rect(LARGURA//2 - 150, ALTURA//2 - 100, 300, 240)
        pygame.draw.rect(tela, DOURADO, display_rect, border_radius=10)
        pygame.draw.rect(tela, (50, 50, 50), display_rect.inflate(-4, -4), border_radius=10)
        
        # Separadores verticais e horizontais
        for i in range(4):
            x = display_rect.left + i * (display_rect.width // 3)
            pygame.draw.rect(tela, DOURADO, (x, display_rect.top, 4, display_rect.height))
            y = display_rect.top + i * (display_rect.height // 3)
            pygame.draw.rect(tela, DOURADO, (display_rect.left, y, display_rect.width, 4))
        
        # Luzes superiores
        for i in range(5):
            x = display_rect.left + (i * display_rect.width // 4)
            pygame.draw.circle(tela, VERMELHO if i % 2 == 0 else DOURADO, 
                             (x, display_rect.top - 20), 10)

        # Desenha os emojis centralizados nas células
        for i in range(3):  # colunas
            for j in range(3):  # linhas
                if self.animando:
                    idx = (j + int(self.posicao_y[i] / 80)) % len(self.reels_animacao[i])
                    simbolo = self.reels_animacao[i][idx]
                    y_offset = self.posicao_y[i] % 80
                else:
                    simbolo = self.reels[i][j]
                    y_offset = 0
                
                texto = self.fonte_simbolo.render(simbolo, True, BRANCO)
                texto_rect = texto.get_rect()
                
                # Centraliza os símbolos nas células
                x = display_rect.left + (i * display_rect.width // 3) + (display_rect.width // 6) - texto_rect.width // 2
                y = display_rect.top + (j * (display_rect.height // 3)) + (display_rect.height // 6) - texto_rect.height // 2 - y_offset
                
                # Área visível dos reels com máscara
                mascara = pygame.Surface((display_rect.width // 3, display_rect.height // 3), pygame.SRCALPHA)
                mascara.fill((0, 0, 0, 0))
                mascara.blit(texto, ((display_rect.width // 3 - texto_rect.width) // 2, 
                                    (display_rect.height // 3 - texto_rect.height) // 2))
                tela.blit(mascara, (display_rect.left + i * (display_rect.width // 3), 
                                   display_rect.top + j * (display_rect.height // 3)))

        # Painel inferior com placar
        pygame.draw.rect(tela, DOURADO, (LARGURA//2 - 150, ALTURA//2 + 150, 300, 60), border_radius=10)
        pygame.draw.rect(tela, PRETO, (LARGURA//2 - 146, ALTURA//2 + 154, 292, 52), border_radius=8)

        # Ajusta o alinhamento dos emojis
        for i in range(3):  # colunas
            for j in range(3):  # linhas
                if self.animando:
                    idx = (j + int(self.posicao_y[i] / 80)) % len(self.reels_animacao[i])
                    simbolo = self.reels_animacao[i][idx]
                    y_offset = self.posicao_y[i] % 80
                else:
                    simbolo = self.reels[i][j]
                    y_offset = 0
                
                texto = self.fonte_simbolo.render(simbolo, True, BRANCO)
                texto_rect = texto.get_rect()
                # Centraliza os símbolos nas células
                x = display_rect.left + (i * display_rect.width // 3) + (display_rect.width // 6) - texto_rect.width // 2
                y = display_rect.top + (j * (display_rect.height // 3)) + (display_rect.height // 6) - texto_rect.height // 2 - y_offset
                
                # Área visível dos reels com máscara
                mascara = pygame.Surface((display_rect.width // 3, display_rect.height // 3), pygame.SRCALPHA)
                mascara.fill((0, 0, 0, 0))
                mascara.blit(texto, ((display_rect.width // 3 - texto_rect.width) // 2, 
                                    (display_rect.height // 3 - texto_rect.height) // 2))
                tela.blit(mascara, (display_rect.left + i * (display_rect.width // 3), 
                                display_rect.top + j * (display_rect.height // 3)))

        # Desenha os botões de controle de aposta
        self.botao_aposta_menos.desenhar(tela)
        self.botao_aposta_mais.desenhar(tela)
        self.botao_dobrar.desenhar(tela)  # Adiciona o botão de dobrar
        self.botao_dividir.desenhar(tela)  # Adiciona o botão de dividir
        
        # Mostra o valor da aposta entre os botões
        valor_texto = self.fonte_botao.render(f"{self.valor_aposta}", True, DOURADO)
        valor_rect = valor_texto.get_rect(center=(LARGURA // 2, ALTURA - 200 +20))  # Centraliza entre os botões
        tela.blit(valor_texto, valor_rect)

        # Desenha o botão jogar sobreposto à máquina
        self.botao_jogar.desenhar(tela)
        
        # Desenha botões e contador de auto-play
        self.botao_auto.desenhar(tela)
        self.botao_menos.desenhar(tela)
        self.botao_mais.desenhar(tela)
        
        # Mostra contador de rodadas automáticas
        texto_auto = self.fonte_botao.render(f"{self.rodadas_auto}", True, DOURADO)
        texto_auto_rect = texto_auto.get_rect(center=(LARGURA // 2 + 80, ALTURA - 60))
        tela.blit(texto_auto, texto_auto_rect)
        
        # Indica se auto-play está ativo
        if self.auto_play_ativo:
            texto_restante = self.fonte_botao.render(f"Restam: {self.contador_auto}", True, VERDE)
            texto_restante_rect = texto_restante.get_rect(midright=(LARGURA - 20, ALTURA - 60))
            tela.blit(texto_restante, texto_restante_rect)
            
        # Mostra tabela de pagamentos
        self.desenhar_tabela_pagamentos(tela)

    def desenhar_tabela_pagamentos(self, tela):
        """Desenha a tabela de pagamentos no canto da tela."""
        painel = pygame.Rect(LARGURA - 200, 100, 180, 200)
        pygame.draw.rect(tela, DOURADO, painel, border_radius=10)
        pygame.draw.rect(tela, PRETO, painel.inflate(-4, -4), border_radius=8)
        
        titulo = self.fonte_info.render("PAGAMENTOS", True, DOURADO)
        titulo_rect = titulo.get_rect(center=(painel.centerx, painel.top + 20))
        tela.blit(titulo, titulo_rect)
        
        # Linha decorativa
        pygame.draw.line(tela, DOURADO, (painel.left + 10, painel.top + 40), 
                        (painel.right - 10, painel.top + 40), 2)
        
        # Lista de símbolos e valores
        y_pos = painel.top + 60
        for i, (simbolo, multiplicador) in enumerate(self.pagamentos.items()):
            # Símbolo
            simbolo_texto = self.fonte_simbolo.render(simbolo, True, BRANCO)
            simbolo_texto = pygame.transform.scale(simbolo_texto, 
                                                (simbolo_texto.get_width() // 2, 
                                                simbolo_texto.get_height() // 2))
            simbolo_rect = simbolo_texto.get_rect(midleft=(painel.left + 20, y_pos))
            tela.blit(simbolo_texto, simbolo_rect)
            
            # Multiplicador
            mult_texto = self.fonte_info.render(f"x{multiplicador}", True, VERDE)
            mult_rect = mult_texto.get_rect(midright=(painel.right - 20, y_pos))
            tela.blit(mult_texto, mult_rect)
            
            y_pos += 35

    def verificar_resultado(self):
        """Verifica as linhas vencedoras após a animação terminar e calcula o ganho."""
        linhas_vencedoras = []
        ganho_total = 0

        # Verifica linhas horizontais
        for j in range(3):
            linha = [self.reels[i][j] for i in range(3)]
            if linha.count(linha[0]) == 3:
                simbolo = linha[0]
                multiplicador = self.pagamentos.get(simbolo, 1)
                ganho_linha = self.aposta_atual * multiplicador
                ganho_total += ganho_linha
                linhas_vencedoras.append(("linha", j, simbolo, ganho_linha))

        # Verifica diagonais
        diag1 = [self.reels[i][i] for i in range(3)]
        diag2 = [self.reels[i][2 - i] for i in range(3)]
        
        if diag1.count(diag1[0]) == 3:
            simbolo = diag1[0]
            multiplicador = self.pagamentos.get(simbolo, 1)
            ganho_linha = self.aposta_atual * multiplicador
            ganho_total += ganho_linha
            linhas_vencedoras.append(("diagonal", 1, simbolo, ganho_linha))
            
        if diag2.count(diag2[0]) == 3:
            simbolo = diag2[0]
            multiplicador = self.pagamentos.get(simbolo, 1)
            ganho_linha = self.aposta_atual * multiplicador
            ganho_total += ganho_linha
            linhas_vencedoras.append(("diagonal", 2, simbolo, ganho_linha))

        # Registra o resultado
        if linhas_vencedoras:
            # Adiciona o ganho ao saldo do jogador
            self.jogador.adicionar_fichas(ganho_total)
            self.ganho_atual = ganho_total
            
            # Registra no histórico do jogador
            self.jogador.registrar_resultado("Fox Fever", self.aposta_atual, "vitoria")
            
            # Texto do resultado
            detalhes = ", ".join([f"{tipo} {pos+1} ({simbolo})" for tipo, pos, simbolo, _ in linhas_vencedoras])
            self.resultado = f"Você ganhou {ganho_total} fichas! ({detalhes})"
        else:
            self.jogador.registrar_resultado("Fox Fever", self.aposta_atual, "derrota")
            self.resultado = "Tente novamente!"
            self.ganho_atual = 0
            
        # Reseta a aposta atual após verificar o resultado
        self.aposta_atual = 0