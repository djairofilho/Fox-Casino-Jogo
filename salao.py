import pygame
import os
from config import LARGURA, ALTURA, BRANCO, PRETO, DOURADO, VERDE, VERMELHO, CAMINHO_IMAGENS, DOURADO_ESCURO, VINHO
from components import Botao

class BotaoJogo:
    def __init__(self, x, y, largura, altura, texto, imagem_path, fonte, cor_texto=DOURADO, cor_fundo=VINHO):
        self.rect = pygame.Rect(x, y, largura, altura)
        self.texto = texto
        self.fonte = fonte
        self.cor_texto = cor_texto
        self.cor_texto_hover = (255, 255, 200)  # Cor mais clara quando hover
        self.texto_renderizado = fonte.render(texto, True, cor_texto)
        self.texto_rect = self.texto_renderizado.get_rect(center=(x + largura//2, y + altura - 30))
        
        # Carrega a imagem do ícone
        self.imagem_original = pygame.image.load(imagem_path)
        self.imagem_original = pygame.transform.scale(self.imagem_original, (largura - 20, altura - 20))
        self.imagem = self.imagem_original.copy()
        self.imagem_rect = self.imagem.get_rect(center=(x + largura//2, y + altura//2 ))
        
        self.cor_borda = DOURADO
        self.cor_borda_hover = (255, 255, 180)  # Dourado mais claro para hover
        self.cor_fundo = cor_fundo
        self.hover = False
        self.ativo = True
        
        # Parâmetros para efeitos visuais
        self.largura_original = largura
        self.altura_original = altura
        self.escala_hover = 1.05  # Escala ao passar o mouse
    
    def atualizar(self, evento):
        if not self.ativo:
            return False
        
        mouse_pos = pygame.mouse.get_pos()
        hover_anterior = self.hover
        self.hover = self.rect.collidepoint(mouse_pos)
        
        # Se o estado de hover mudou, atualiza a aparência
        if hover_anterior != self.hover:
            self._atualizar_aparencia()
            
        if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if self.rect.collidepoint(evento.pos):
                return True
        return False
    
    def _atualizar_aparencia(self):
        centro_x = self.rect.centerx
        centro_y = self.rect.centery
        
        if self.hover and self.ativo:
            # Atualiza o texto para cor hover
            self.texto_renderizado = self.fonte.render(self.texto, True, self.cor_texto_hover)
            
            # Aumenta levemente o tamanho do botão
            nova_largura = int(self.largura_original * self.escala_hover)
            nova_altura = int(self.altura_original * self.escala_hover)

        else:
            # Retorna ao normal
            self.texto_renderizado = self.fonte.render(self.texto, True, self.cor_texto)
            nova_largura = self.largura_original
            nova_altura = self.altura_original
        
        # Atualiza o retângulo mantendo o centro
        self.rect.width = nova_largura
        self.rect.height = nova_altura
        self.rect.centerx = centro_x
        self.rect.centery = centro_y
        
        # Atualiza posições
        self.imagem_rect = self.imagem.get_rect(center=(centro_x, self.rect.y + nova_altura//2 ))
    
    def desenhar(self, tela):
        # Desenha o fundo do botão (agora sempre com a mesma cor)
        cor_fundo_atual = self.cor_fundo
        if not self.ativo:
            cor_fundo_atual = (100, 100, 100)  # Cinza para botões inativos
        
        # Desenha o botão com a cor de fundo atual
        pygame.draw.rect(tela, cor_fundo_atual, self.rect, border_radius=15)
        
        # Desenha a borda com cor diferente ao passar o mouse
        cor_borda_atual = self.cor_borda_hover if self.hover and self.ativo else self.cor_borda
        largura_borda = 6 if self.hover and self.ativo else 4  # Borda mais grossa no hover
        
        pygame.draw.rect(tela, cor_borda_atual, self.rect, width=largura_borda, border_radius=15)
        
        # Desenha um brilho ao redor quando hover (opcional)
        if self.hover and self.ativo:
            # Cria um retângulo ligeiramente maior para o efeito de brilho
            rect_brilho = self.rect.inflate(8, 8)
            pygame.draw.rect(tela, (255, 255, 200, 128), rect_brilho, width=2, border_radius=18)
        
        # Desenha o ícone e o texto
        tela.blit(self.imagem, self.imagem_rect)
        tela.blit(self.texto_renderizado, self.texto_rect)
    
    def set_ativo(self, ativo):
        if self.ativo != ativo:
            self.ativo = ativo
            self._atualizar_aparencia()


class TelaSalao:
    def __init__(self, jogador):
        """Inicializa a tela do salão do cassino com botões baseados em ícones."""
        # Armazena a referência do jogador
        self.jogador = jogador
        
        # Inicializa o módulo de fonte
        if not pygame.font.get_init():
            pygame.font.init()
        
        # Carrega a imagem de fundo
        self.imagem_fundo = pygame.image.load("assets/img/salão_jogos.png")
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (LARGURA, ALTURA))
        
        # Inicializa as fontes
        self.fonte_titulo = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 48)
        self.fonte_botao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 36)
        self.fonte_descricao = pygame.font.Font(os.path.join('assets', 'font', 'fonte_padrao.ttf'), 24)
        
        # Título do salão
        self.titulo_texto = self.fonte_titulo.render("SALÃO PRINCIPAL", True, DOURADO)
        self.titulo_rect = self.titulo_texto.get_rect(center=(LARGURA // 2, 50))
        
        # Aumenta o tamanho dos botões
        largura_botao = 300  # Aumentado de 220
        altura_botao = 400   # Aumentado de 280
        
        # Calcula posições para os botões baseadas na largura da tela
        espaco_entre_botoes = 40
        posicao_y = ALTURA // 2 - altura_botao // 2
        
        # Calcula a largura total ocupada pelos 3 botões + 2 espaços
        largura_total = 3 * largura_botao + 2 * espaco_entre_botoes
        posicao_x_inicial = (LARGURA - largura_total) // 2
        
        # Cria os botões com ícones para os jogos
        self.botao_blackjack = BotaoJogo(
            posicao_x_inicial , 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "", 
            "assets/img/blackjack_icon.png", 
            self.fonte_botao
        )
        
        self.botao_foxfever = BotaoJogo(
            posicao_x_inicial + largura_botao + espaco_entre_botoes, 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "", 
            "assets/img/foxfever_icon.png", 
            self.fonte_botao
        )
        
        self.botao_foxwheel = BotaoJogo(
            posicao_x_inicial + 2 * (largura_botao + espaco_entre_botoes), 
            posicao_y, 
            largura_botao, 
            altura_botao, 
            "", 
            "assets/img/roleta_icon.png", 
            self.fonte_botao,
        )
        self.botao_ranking = BotaoJogo(
            1050 ,
            30,
            200,
            60,
            "Ranking",
            "assets/img/tela_vinho.jpg",
            self.fonte_botao,
				)
        # Botão para voltar 
        self.botao_voltar = Botao(LARGURA // 2 - 180, ALTURA - 90, 360, 70, "VOLTAR", self.fonte_botao,cor_hover = DOURADO_ESCURO)
        
        # Descrições dos jogos

    def atualizar(self):
        """Processa eventos e atualiza o estado da tela do salão."""
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            # Verifica cliques nos botões
            if self.botao_blackjack.atualizar(evento):
                return "blackjack"
            
            if self.botao_foxfever.atualizar(evento):
                return "foxfever2"
            
            if self.botao_foxwheel.atualizar(evento):
                return "foxwheel"
            
            if self.botao_voltar.atualizar(evento):
                return "inicio"
            
            if self.botao_ranking.atualizar(evento):
                return "ranking"
        
        # Continua na mesma tela
        return "salao"

    def desenhar(self, tela):
        """Desenha todos os elementos da tela do salão."""
        # Desenha o fundo
        tela.blit(self.imagem_fundo, (0, 0))
        
        # Desenha o título
        tela.blit(self.titulo_texto, self.titulo_rect)
        
        # Mostra nome e saldo do jogador
        nome_texto = self.fonte_botao.render(f"Jogador: {self.jogador.nome}", True, DOURADO)
        saldo_texto = self.fonte_botao.render(f"Saldo: {self.jogador.obter_saldo()} fichas", True, DOURADO)
        
        nome_rect = nome_texto.get_rect(topleft=(20, 20))
        saldo_rect = saldo_texto.get_rect(topleft=(20, 60))
        
        tela.blit(nome_texto, nome_rect)
        tela.blit(saldo_texto, saldo_rect)
        
        # Desenha os botões dos jogos
        self.botao_blackjack.desenhar(tela)
        self.botao_foxfever.desenhar(tela)
        self.botao_foxwheel.desenhar(tela)
        self.botao_ranking.desenhar(tela)
        
        # Desenha as descrições abaixo dos botões
        
        

        
        # Desenha o botão de voltar
        self.botao_voltar.desenhar(tela)