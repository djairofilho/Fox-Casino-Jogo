[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/0Y5_N7_q)
# Projeto Pygame - Fox Casino

## Descrição do jogo

Bem-vindo ao Fox Casino, um jogo point and click repleto de estilo, diversão e uma boa dose de sorte! Comande suas apostas em um ambiente sofisticado e explore minigames variados que tornam cada jogada empolgante.

# 🃏 Minigames incluídos:

- Fox Fever: Uma máquina de slots vibrante e refinada, com símbolos premiados e efeitos brilhantes.

- Fox Wheel: Gire a roleta da sorte em um cenário envolvente. A raposa apresenta — e a sorte dita o rumo!

- Blackjack: O clássico das cartas em uma versão com visual moderno e responsivo.

# Fox Casino

- Jogabilidade point and click simples e intuitiva

- Visual com acabamento dourado e design sofisticado

- Sons imersivos e um ambiente visualmente marcante

## 🎰 Como Executar o Fox Casino

### ✅ Pré-requisitos

- Python **3.10**
- Pip atualizado (`pip install --upgrade pip`)
- Ambiente virtual (recomendado)

### 📦 Instalação

1. **Clone o repositório:**

   ```bash
   git clone https://github.com/seu-usuario/fox-casino.git
   cd fox-casino
   ```

2. **Crie e ative um ambiente virtual:**

   **Linux/macOS:**
   ```bash
   python3.10 -m venv venv
   source venv/bin/activate
   ```

   **Windows:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Instale as dependências:**

   ```bash
   pip install -r requirements.txt
   ```
   ou
   ```bash
   pip install mediapipe opencv-python
   pip install pygame
   ```

   Conteúdo do `requirements.txt`:
   ```
   pygame==2.6.1
   opencv-python==4.11.0.86
   numpy==1.26.4
   mediapipe==0.10.21
   ```

### 🕹️ Executando o jogo

Com tudo instalado, execute o jogo com:

```bash
python main.py
```


## Link para vídeo demostração

[ADICIONE O LINK PARA O VÍDEO DEMOSTRAÇÃO DO JOGO] (* O vídeo deve conter todas as funcionalidades do jogo.)

## A matemática por trás de Fox Casino

### Fox Wheel - Roleta Temática

1. **Mecânica de Rotação**
   - A roda é dividida em 10 segmentos de 36 graus cada
   - O movimento do marcador usa funções trigonométricas (seno e cosseno) para um movimento suave
   - A velocidade inicial é aleatória entre 20-30 unidades por frame
   - Desaceleração gradual usando um fator de 0.98 por frame

2. **Animações Físicas**
   - Movimento do marcador calculado usando matriz de rotação 2D
   - Ângulos convertidos de graus para radianos para cálculos precisos
   - Posicionamento dos elementos usando coordenadas polares convertidas para cartesianas

### Sistema de Coordenadas e Rotação do Fox Wheel

O Fox Wheel implementa um sofisticado sistema matemático para criar animações fluidas e precisas:

1. **Sistema de Coordenadas Cartesianas vs. Polares**
   - O jogo converte entre coordenadas polares e cartesianas para o marcador
   - Coordenadas polares definem um ponto usando:
     * Ângulo (θ) em relação ao eixo horizontal
     * Distância (r) do centro do círculo
   - Conversão para coordenadas cartesianas (x,y):
     ```python
     x = centro_x + raio * cos(θ)
     y = centro_y + raio * sen(θ)
     ```
   - Isso permite que o marcador percorra uma trajetória circular perfeita

2. **Matriz de Rotação 2D**
   - Para rotacionar o marcador (triângulo), usa-se uma matriz de rotação 2D:
     ```python
     x_rotacionado = x * cos(θ) - y * sen(θ)
     y_rotacionado = x * sen(θ) + y * cos(θ)
     ```
   - Onde:
     * (x,y) são as coordenadas originais do ponto
     * θ é o ângulo em radianos
     * (x_rotacionado,y_rotacionado) são as coordenadas após rotação

3. **Geometria do Marcador**
   - O marcador é um triângulo definido por três pontos:
     ```python
     [(-30,0),   # Ponta
      (15,15),   # Base direita
      (15,-15)]  # Base esquerda
     ```
   - Cada ponto é rotacionado individualmente pela matriz
   - Os pontos rotacionados são posicionados ao redor da roda
   - O sistema mantém o marcador sempre apontando para o centro

4. **Sistema de Animação**
   - Atualização gradual do ângulo:
     ```python
     angulo += velocidade
     velocidade *= 0.98  # Desaceleração
     ```
   - Fator de desaceleração de 0.98 para frenagem realista
   - Conversão automática entre graus e radianos
   - 10 segmentos de 36° cada (360° total)

Este sistema matemático garante que:
- O marcador gire suavemente
- Mantenha sua orientação correta
- Desacelere de forma natural
- Sempre pare alinhado com um segmento da roda

## Mas por que girar o marcador?

Na verdade, essa foi a forma mais simples que nós pensamos de vizualizar em qual simbolo o resultado fica após um giro de x graus. Assim foi mais fácil para conseguir relacionar a imagem com a mecânica implementada.

Mas depois disso funcionar, basta usar o conceito da física de mudança de referencial. Ao invés do marcador girar, ele fica fixo, e quem se move no sentido contrário é a roleta. Essa última parte não foi implementada porque o efeito visual já ficou interessante ao movimentar os dois objetos. A diferença é que o movimento da roleta não tem nenhum impacto, já que ela dá apenas giros completos de 2π rad, ou seja, só gira e volta para o mesmo lugar.
