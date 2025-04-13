import json
import os
from datetime import datetime

class Jogador:
    def __init__(self, nome=""):
        """Inicializa um jogador com nome e saldo inicial."""
        self.nome = nome
        self.saldo = 1000  # Saldo inicial de 1000 fichas
        self.historico = []  # Lista para armazenar histórico de jogos
        self.data_criacao = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Tentar carregar dados se o jogador já existir
        self.carregar_dados()
    
    def obter_saldo(self):
        """Retorna o saldo atual do jogador."""
        return self.saldo
    
    def adicionar_fichas(self, quantidade):
        """Adiciona fichas ao saldo do jogador e salva."""
        if quantidade > 0:
            self.saldo += quantidade
            self.salvar_dados()  # Salva após adicionar fichas
            return True
        return False
    
    def remover_fichas(self, quantidade):
        """Remove fichas do saldo se houver saldo suficiente e salva."""
        if self.saldo >= quantidade:
            self.saldo -= quantidade
            self.salvar_dados()  # Salva após remover fichas
            return True
        return False
    
    def registrar_resultado(self, jogo, aposta, resultado):
        """Registra o resultado de um jogo no histórico do jogador."""
        #timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # # Calcula ganho/perda
        # ganho = 0
        # if resultado == "vitoria":
        #     # O valor do ganho depende do jogo e já foi adicionado ao saldo antes
        #     ganho = aposta  # Simplificação, o ganho real pode variar
        # elif resultado == "derrota":
        #     ganho = -aposta
        
        # registro = {
        #     "timestamp": timestamp,
        #     "jogo": jogo,
        #     "aposta": aposta,
        #     "resultado": resultado,
        #     "ganho": ganho,
        #     "saldo_apos": self.saldo
        # }
        
        #self.historico.append(registro)
        self.salvar_dados()  # Salva após cada registro
        
        return True
    
    def obter_historico(self, limite=10):
        """Retorna os últimos N registros do histórico."""
        return self.historico[-limite:] if limite > 0 else self.historico
    
    def obter_estatisticas(self):
        """Calcula e retorna estatísticas do jogador."""
        if not self.historico:
            return {
                "total_jogos": 0,
                "vitorias": 0,
                "derrotas": 0,
                "ganho_total": 0,
                "maior_ganho": 0,
                "maior_perda": 0
            }
        
        total_jogos = len(self.historico)
        vitorias = sum(1 for item in self.historico if item["resultado"] == "vitoria")
        derrotas = sum(1 for item in self.historico if item["resultado"] == "derrota")
        ganho_total = sum(item["ganho"] for item in self.historico)
        
        ganhos = [item["ganho"] for item in self.historico if item["ganho"] > 0]
        perdas = [item["ganho"] for item in self.historico if item["ganho"] < 0]
        
        maior_ganho = max(ganhos) if ganhos else 0
        maior_perda = min(perdas) if perdas else 0
        
        return {
            "total_jogos": total_jogos,
            "vitorias": vitorias,
            "derrotas": derrotas,
            "ganho_total": ganho_total,
            "maior_ganho": maior_ganho,
            "maior_perda": maior_perda
        }
    
    def salvar_dados(self):
        """Salva os dados do jogador em um arquivo JSON."""
        # Cria o diretório de dados se não existir
        if not os.path.exists("dados"):
            os.makedirs("dados")
        
        # Nome do arquivo baseado no nome do jogador (limpo)
        nome_arquivo = f"dados/{self.nome.lower().replace(' ', '_')}.json"
        
        dados = {
            "nome": self.nome,
            "saldo": self.saldo,
            "data_criacao": self.data_criacao,
            "ultima_atualizacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        try:
            with open(nome_arquivo, "w", encoding='utf-8') as arquivo:
                json.dump(dados, arquivo, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao salvar dados: {e}")
            return False
    
    def carregar_dados(self):
        """Carrega os dados do jogador de um arquivo JSON."""
        if not self.nome:
            return False
        
        nome_arquivo = f"dados/{self.nome.lower().replace(' ', '_')}.json"
        
        if not os.path.exists(nome_arquivo):
            return False
        
        try:
            with open(nome_arquivo, "r") as arquivo:
                dados = json.load(arquivo)
                
                self.nome = dados.get("nome", self.nome)
                self.saldo = dados.get("saldo", self.saldo)
                self.data_criacao = dados.get("data_criacao", self.data_criacao)
                self.historico = dados.get("historico", [])
                
            return True
        except Exception as e:
            print(f"Erro ao carregar dados: {e}")
            return False

    def apostar(self, valor):
        """Deduz o valor da aposta do saldo e salva."""
        if valor <= self.saldo:
            self.saldo -= valor
            self.salvar_dados()  # Salva após apostar
            return True
        return False