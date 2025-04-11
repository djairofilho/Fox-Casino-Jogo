import pygame
import random
import time
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO
from components import Botao

class TelaFoxFever2:
    def __init__(self, jogador):
        """Inicializa a tela do Fox Fever com símbolos em imagens."""
        # Armazena a referência do jogador
        self.jogador = jogador

        if not pygame.font.get_init():
            pygame.font.init()

        # Carrega a imagem de fundo e define tamanho
        imagem_original = pygame.image.load("assets/img/fundofever.png")
        tamanho_fundo = (LARGURA // 2, ALTURA // 2)  # 50% da tela
        self.imagem_fundo = pygame.transform.scale(imagem_original, tamanho_fundo)
        self.fundo_rect = self.imagem_fundo.get_rect()
        # Centraliza em X e move um pouco acima em Y
        self.fundo_rect.centerx = LARGURA // 2
        self.fundo_rect.centery = ALTURA // 2 - 100  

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
        self.fonte_titulo = pygame.font.SysFont("arial", 48, bold=True)
        self.fonte_botao = pygame.font.SysFont("arial", 36)
        self.fonte_info = pygame.font.SysFont("arial", 24)

        # Título e botões
        self.titulo_texto = self.fonte_titulo.render("FOX FEVER", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))

        # Botões de controle
        self.botao_voltar = Botao(20, ALTURA - 80, 200, 50, "VOLTAR", self.fonte_botao)
        
        # Botões de aposta
        offset_y = self.fundo_rect.bottom + 20  # 20 pixels abaixo do fundo
        self.botao_aposta_menos = Botao(LARGURA // 2 - 170, offset_y, 40, 40, "-", self.fonte_botao)
        self.botao_aposta_mais = Botao(LARGURA // 2 + 130, offset_y, 40, 40, "+", self.fonte_botao)
        self.botao_dobrar = Botao(LARGURA // 2 + 175, offset_y, 40, 40, "2x", self.fonte_botao)
        self.botao_dividir = Botao(LARGURA // 2 - 215, offset_y, 40, 40, "/2", self.fonte_botao)

        # Reposiciona o botão jogar
        self.botao_jogar = Botao(LARGURA // 2 - 150, offset_y + 60, 300, 60, "JOGAR", self.fonte_botao)

        # Variáveis do jogo
        self.simbolos = ['cereja', 'ferradura', 'pata', 'wild', 'pote']
        self.reels = [[random.choice(self.simbolos) for _ in range(3)] for _ in range(3)]
        self.resultado = ""
        self.valor_aposta = 10

        # Variáveis de animação
        self.animando = False
        self.frames_animacao = 0
        self.max_frames = 45
        self.velocidade_spin = [15, 20, 25]
        self.posicao_y = [0, 0, 0]
        
        # Tabela de pagamentos
        self.pagamentos = {
            'cereja': 1.2,
            'ferradura': 1.5,
            'pata': 2,
            'wild': 5,
            'pote': 3
        }

    def desenhar(self, tela):
        # Desenha o fundo preto e a imagem centralizada
        tela.fill(PRETO)
        tela.blit(self.imagem_fundo, self.fundo_rect)
        # Desenha o overlay semitransparente
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 50))  # Preto com 50% de opacidade
        tela.blit(overlay, (0, 0))
        # Desenha o título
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
                
                tela.blit(self.simbolos_img[simbolo], (x, y))

        # Desenha os controles de aposta
        self.botao_aposta_menos.desenhar(tela)
        self.botao_aposta_mais.desenhar(tela)
        self.botao_dobrar.desenhar(tela)
        self.botao_dividir.desenhar(tela)
        
        # Valor da aposta (reposicionado)
        valor_texto = self.fonte_botao.render(f"{self.valor_aposta}", True, DOURADO)
        valor_rect = valor_texto.get_rect(center=(LARGURA // 2, self.fundo_rect.bottom + 30))
        tela.blit(valor_texto, valor_rect)

        # Botões principais
        self.botao_jogar.desenhar(tela)
        self.botao_voltar.desenhar(tela)

        # Mostra o resultado se houver
        if self.resultado:
            texto_resultado = self.fonte_info.render(self.resultado, True, VERDE if "ganhou" in self.resultado else VERMELHO)
            texto_rect = texto_resultado.get_rect(center=(LARGURA // 2, ALTURA//2 - 180))
            tela.blit(texto_resultado, texto_rect)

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
                    self.valor_aposta = min(100, self.valor_aposta + 5)
                if self.botao_dobrar.atualizar(evento):
                    self.valor_aposta = min(100, self.valor_aposta * 2)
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
                if self.posicao_y[i] >= 80:
                    self.posicao_y[i] = 0
                    # Rotaciona a lista de símbolos para criar efeito de movimento contínuo
                    self.reels_animacao[i] = self.reels_animacao[i][1:] + [self.reels_animacao[i][0]]
            
            # Termina a animação gradualmente
            if self.frames_animacao >= self.max_frames:
                self.animando = False
                self.reels = self.reels_final
                self.verificar_resultado()
        
        return "foxfever2"

    def girar_reels(self):
        """Inicia o giro dos reels."""
        if not self.animando:
            #self.jogador.apostar(self.valor_aposta)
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

    def verificar_resultado(self):
        """Verifica as combinações vencedoras."""
        ganho_total = 0
        combinacoes = []

        # Verifica linhas horizontais
        for i in range(3):
            linha = [self.reels[j][i] for j in range(3)]
            if len(set(linha)) == 1:  # Todos iguais
                simbolo = linha[0]
                ganho = self.valor_aposta * self.pagamentos[simbolo]
                ganho_total += ganho
                combinacoes.append(f"{simbolo}: {ganho}")
            elif 'wild' in linha:  # Tem wild na linha
                outros_simbolos = [s for s in linha if s != 'wild']
                if outros_simbolos and len(set(outros_simbolos)) == 1:  # Todos os não-wild são iguais
                    simbolo = outros_simbolos[0]
                    ganho = self.valor_aposta * self.pagamentos[simbolo]
                    ganho_total += ganho
                    combinacoes.append(f"{simbolo} + WILD: {ganho}")

        # Adiciona o ganho ao saldo do jogador
        if ganho_total > 0:
            self.jogador.adicionar_fichas(ganho_total)
            combinacoes_str = ", ".join(combinacoes)
            self.resultado = f"Você ganhou {ganho_total} fichas! ({combinacoes_str})"
        else:
            self.resultado = "Tente novamente!"

    def verificar_saldo(self):
        """Verifica se o jogador tem saldo suficiente para apostar."""
        return self.jogador.obter_saldo() >= self.valor_aposta