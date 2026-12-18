"""
Exemplo 02 | Lancando excecoes com raise.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    Um pedido nao pode receber quantidade zero ou negativa, nem ser fechado
    vazio. Em vez de imprimir um aviso, a classe deve lancar uma excecao,
    e quem usa a classe decide o que fazer com ela.

Rode:  python3 ex_02_lancando_excecoes.py
"""


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


# --- solucao ---------------------------------------------------------
class Pedido:
    def __init__(self, cliente: str) -> None:
        self.cliente = cliente
        self.precos: list[int] = []

    def adicionar(self, preco: int, quantidade: int) -> None:
        if quantidade <= 0:
            raise ValueError("a quantidade deve ser positiva")  # noqa: EM101
        for _ in range(quantidade):
            self.precos.append(preco)

    def total(self) -> int:
        return sum(self.precos)


def cobrar(total: int) -> None:
    if total <= 0:
        raise ValueError("pedido vazio")          # 1. lancado aqui  # noqa: EM101
    print("  cobrado:", reais(total))


def fechar(pedido: Pedido) -> None:
    cobrar(pedido.total())                         # 2. passa por aqui


# --- demonstracao ----------------------------------------------------
pedido = Pedido("Ana")

try:
    pedido.adicionar(800, 0)
except ValueError as erro:
    print("nao adicionado:", erro)    # nao adicionado: a quantidade deve ser positiva

vazio = Pedido("Bia")
try:
    fechar(vazio)
except ValueError as erro:                         # 3. tratado aqui
    print("nao foi possivel fechar:", erro)        # ... pedido vazio

pedido.adicionar(4500, 1)
pedido.adicionar(800, 2)
try:
    fechar(pedido)                                 # cobrado: R$ 61,00
except ValueError as erro:
    print("nao foi possivel fechar:", erro)

# sem try, o erro sobe ate o topo e o programa para:
# fechar(vazio)       # ValueError: pedido vazio -- o Traceback mostra
#                     # o caminho: fechar -> cobrar

# --- por que assim ---------------------------------------------------
# Quem detecta o erro (adicionar, cobrar) nem sempre sabe o que fazer com
# ele: mostrar na tela? pedir de novo? registrar? Com raise, a classe so
# avisa, e quem chamou decide. Um print no lugar do raise deixaria o
# programa seguir como se nada tivesse acontecido. E a excecao atravessa
# as funcoes: lancada em cobrar(), ela passa por fechar() e e tratada so
# no try da demonstracao.
