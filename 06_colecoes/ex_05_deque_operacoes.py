"""
Exemplo 05 | deque: a fila (e por que nao usar lista para isso).

Programacao Orientada a Objetos | IFRN

Uma operacao por bloco: o comentario diz o que ela faz e o que deve
aparecer na tela. Rode e acompanhe linha a linha.

PILHA: o ultimo a entrar e o primeiro a sair (como pratos empilhados).
FILA:  o primeiro a entrar e o primeiro a sair (como a fila do caixa).

Rode:  python3 ex_05_deque_operacoes.py
"""

from collections import deque  # deque vem com o Python, sem instalar nada

# --- pilha: a lista ja resolve ----------------------------------------
pilha: list[str] = []
pilha.append("feijoada")          # entra no topo (o fim da lista)
pilha.append("suco")
pilha.append("pudim")
print(pilha)                      # ['feijoada', 'suco', 'pudim']
print(pilha[-1])                  # pudim -- espiar o topo sem tirar
print(pilha.pop())                # pudim -- sai do topo: o ultimo que entrou
print(pilha)                      # ['feijoada', 'suco']

# --- fila: com lista funciona, mas... ---------------------------------
fila_lista: list[str] = ["pedido 101", "pedido 102", "pedido 103"]
print(fila_lista.pop(0))          # pedido 101 -- sai o primeiro
print(fila_lista)                 # ['pedido 102', 'pedido 103']
# ...ao tirar o primeiro, a lista empurra TODOS os outros uma posicao
# para a frente. Com 3 pedidos nao se nota; com milhares, sim.

# --- fila: o deque foi feito para isso --------------------------------
fila: deque[str] = deque(["pedido 101", "pedido 102"])
print(fila)                       # deque(['pedido 101', 'pedido 102'])
fila.append("pedido 103")         # entra no FIM da fila
print(fila.popleft())             # pedido 101 -- sai do COMECO, sem empurrar ninguem
print(fila)                       # deque(['pedido 102', 'pedido 103'])
print(fila[0])                    # pedido 102 -- espiar o proximo sem tirar
print(len(fila))                  # 2

# --- as duas pontas ---------------------------------------------------
fila.appendleft("pedido 900")     # entra no COMECO: passa na frente (urgente)
print(fila)                       # deque(['pedido 900', 'pedido 102', 'pedido 103'])
print(fila.pop())                 # pedido 103 -- tambem sai pelo fim
print("pedido 102" in fila)       # True

# --- a fila esta vazia? -----------------------------------------------
while fila:                       # deque vazio conta como False
    print("preparando", fila.popleft())
print(len(fila))                  # 0
# fila.popleft()                  # IndexError: pop from an empty deque

# --- converter --------------------------------------------------------
print(list(deque(["a", "b"])))    # ['a', 'b']

# --- resumo -----------------------------------------------------------
# lista: rapida no FIM (append, pop)  -> boa para PILHA
# deque: rapido nas DUAS PONTAS (append, appendleft, pop, popleft)
#        -> boa para FILA
