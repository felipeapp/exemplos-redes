"""
Exercicio 06 | Pilha e fila no restaurante.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    Crie um Carrinho em que desfazer() tira o ULTIMO item colocado
    (pilha, com lista) e uma Cozinha que prepara os pedidos na ORDEM em
    que chegaram (fila, com deque). Pedidos urgentes passam na frente.

Rode:  python3 ex_06_pilha_e_fila.py
"""

from collections import deque


# --- solucao ---------------------------------------------------------
class Carrinho:
    def __init__(self) -> None:
        self.itens: list[str] = []        # pilha: entra e sai pelo fim

    def adicionar(self, item: str) -> None:
        self.itens.append(item)

    def desfazer(self) -> str:
        if not self.itens:
            return ""
        return self.itens.pop()           # sai o ultimo que entrou


class Cozinha:
    def __init__(self) -> None:
        self.fila: deque[str] = deque()   # fila: entra no fim, sai do comeco

    def receber(self, pedido: str) -> None:
        self.fila.append(pedido)

    def urgente(self, pedido: str) -> None:
        self.fila.appendleft(pedido)      # passa na frente de todos

    def proximo(self) -> str:
        if not self.fila:
            return ""
        return self.fila.popleft()        # sai o primeiro que entrou

    def __len__(self) -> int:
        return len(self.fila)


# --- demonstracao ----------------------------------------------------
carrinho = Carrinho()
carrinho.adicionar("feijoada")
carrinho.adicionar("suco")
carrinho.adicionar("pudim")
print("desfeito:", carrinho.desfazer())   # pudim
print("desfeito:", carrinho.desfazer())   # suco
print("no carrinho:", carrinho.itens)     # ['feijoada']

cozinha = Cozinha()
cozinha.receber("pedido 101")
cozinha.receber("pedido 102")
cozinha.receber("pedido 103")
cozinha.urgente("pedido 900")
print("na fila:", len(cozinha))           # 4
while len(cozinha) > 0:
    print("preparando", cozinha.proximo())
# preparando pedido 900 / 101 / 102 / 103

# --- por que assim ---------------------------------------------------
# Desfazer pede o ULTIMO que entrou: e uma pilha, e a lista ja faz isso
# bem com append() e pop(). A cozinha pede o PRIMEIRO que entrou: e uma
# fila. Com lista, pop(0) funciona, mas empurra todos os outros pedidos
# uma posicao; o deque tira do comeco sem mexer no resto -- e ainda
# deixa o urgente entrar pela frente com appendleft(). Escolher a
# colecao certa e metade da solucao.
