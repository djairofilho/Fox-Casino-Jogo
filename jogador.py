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
        # registro = {
        #     "jogo": jogo,
        #     "aposta": aposta,
        #     "resultado": resultado,
        #     "saldo_final": self.saldo,
        #     "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # }
        #self.historico.append(registro)
        self.salvar_dados()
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
        """Salva os dados do jogador em um arquivo JSON único."""
        if not os.path.exists("dados"):
            os.makedirs("dados")
        
        nome_arquivo = "dados/dados.json"
        
        # Carrega dados existentes ou cria lista vazia
        todos_dados = []
        if os.path.exists(nome_arquivo):
            try:
                with open(nome_arquivo, "r", encoding='utf-8') as arquivo:
                    todos_dados = json.load(arquivo)
            except json.JSONDecodeError:
                todos_dados = []
        
        # Procura e atualiza dados do jogador atual
        dados_jogador = {
            "nome": self.nome,
            "saldo": self.saldo,
            "data_criacao": self.data_criacao,
            "ultima_atualizacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "historico": self.historico
        }
        
        # Atualiza ou adiciona dados do jogador
        jogador_encontrado = False
        for i, dados in enumerate(todos_dados):
            if dados.get("nome") == self.nome:
                todos_dados[i] = dados_jogador
                jogador_encontrado = True
                break
        
        if not jogador_encontrado:
            todos_dados.append(dados_jogador)
        
        # Salva todos os dados
        try:
            with open(nome_arquivo, "w", encoding='utf-8') as arquivo:
                json.dump(todos_dados, arquivo, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Erro ao salvar dados: {e}")
            return False
    
    def carregar_dados(self):
        """Carrega os dados do jogador do arquivo JSON único."""
        if not self.nome:
            return False
        
        nome_arquivo = "dados/dados.json"
        
        if not os.path.exists(nome_arquivo):
            return False
        
        try:
            with open(nome_arquivo, "r", encoding='utf-8') as arquivo:
                todos_dados = json.load(arquivo)
                
                # Procura dados do jogador atual
                for dados in todos_dados:
                    if dados.get("nome") == self.nome:
                        self.saldo = dados.get("saldo", self.saldo)
                        self.data_criacao = dados.get("data_criacao", self.data_criacao)
                        self.historico = dados.get("historico", [])
                        return True
                        
            return False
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