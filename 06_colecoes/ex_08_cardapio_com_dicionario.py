"""
Exercicio 08 | Colecoes dentro da classe: o restaurante.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    Crie a classe Restaurante, que guarda o cardapio num dicionario
    (codigo -> Produto), os codigos esgotados num conjunto e os pedidos
    numa fila. Ela deve permitir: cadastrar e buscar produtos pelo
    codigo, marcar um produto como esgotado, listar so os disponiveis
    em ordem de nome, receber um pedido (recusando codigos inexistentes
    ou esgotados) e entregar o proximo pedido para a cozinha.

Rode:  python3 ex_08_cardapio_com_dicionario.py
"""

from collections import deque


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


# --- solucao ---------------------------------------------------------
class Produto:
    def __init__(self, codigo: int, nome: str, preco: int) -> None:
        self.codigo = codigo
        self.nome = nome
        self.preco = preco

    def __str__(self) -> str:
        return f"{self.codigo:>3} {self.nome:<14} {reais(self.preco)}"


class Restaurante:
    def __init__(self, nome: str) -> None:
        self.nome = nome
        self._cardapio: dict[int, Produto] = {}       # achar pelo codigo
        self._esgotados: set[int] = set()             # "esta aqui?"
        self._fila: deque[list[Produto]] = deque()    # ordem de chegada

    def cadastrar(self, produto: Produto) -> None:
        self._cardapio[produto.codigo] = produto

    def buscar(self, codigo: int) -> Produto | None:  # Produto OU None
        return self._cardapio.get(codigo)

    def esgotar(self, codigo: int) -> None:
        self._esgotados.add(codigo)

    def disponiveis(self) -> list[Produto]:
        lista = [p for p in self._cardapio.values()
                 if p.codigo not in self._esgotados]
        return sorted(lista, key=lambda p: p.nome)   # lista NOVA: o dict fica protegido

    def receber_pedido(self, codigos: list[int]) -> bool:
        itens: list[Produto] = []
        for codigo in codigos:
            produto = self.buscar(codigo)
            if produto is None:
                print(f"  codigo {codigo} nao existe")
                return False
            if codigo in self._esgotados:
                print(f"  {produto.nome}: esgotado")
                return False
            itens.append(produto)
        self._fila.append(itens)
        return True

    def proximo_pedido(self) -> list[Produto]:
        if not self._fila:
            return []
        return self._fila.popleft()


# --- demonstracao ----------------------------------------------------
casa = Restaurante("Sabor da Terra")
casa.cadastrar(Produto(1, "Feijoada", 4500))
casa.cadastrar(Produto(2, "Suco de caju", 800))
casa.cadastrar(Produto(3, "Tapioca", 1500))
casa.cadastrar(Produto(4, "Baiao de dois", 3800))

print("busca pelo codigo 3:", casa.buscar(3))
print("busca pelo codigo 9:", casa.buscar(9))      # None

casa.esgotar(1)
print("disponiveis:")
for p in casa.disponiveis():
    print(" ", p)

print("pedidos:")
print("  [2, 3] aceito?", casa.receber_pedido([2, 3]))
print("  [1, 2] aceito?", casa.receber_pedido([1, 2]))
print("  [9]    aceito?", casa.receber_pedido([9]))
print("  [4]    aceito?", casa.receber_pedido([4]))

print("cozinha:")
pedido = casa.proximo_pedido()
while pedido:
    print("  preparando:", ", ".join([p.nome for p in pedido]))
    pedido = casa.proximo_pedido()

# --- por que assim ---------------------------------------------------
# Cada colecao responde a uma pergunta diferente: o dicionario acha o
# produto pelo codigo sem percorrer nada; o conjunto responde "esta
# esgotado?"; a fila garante a ordem de chegada. Todas ficam com
# underscore, dentro da classe: quem usa o Restaurante chama metodos,
# nao mexe nas colecoes. disponiveis() devolve uma lista NOVA, para que
# ninguem altere o cardapio por fora. E as anotacoes dict[int, Produto],
# set[int] e deque[list[Produto]] dizem, so de olhar, o que cada colecao
# guarda -- e o mesmo que list[Produto], que voce ja conhecia.
