"""
Exemplo 03 | Criando as suas excecoes.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    O restaurante recusa um pedido por dois motivos: um produto esgotado
    ou um valor abaixo do pedido minimo. Crie uma excecao para cada motivo,
    as duas filhas de ErroDoPedido, e uma que carregue quanto falta para o
    minimo.

Rode:  python3 ex_03_excecoes_proprias.py
"""


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


# --- solucao ---------------------------------------------------------
class ErroDoPedido(Exception):  # noqa: N818
    pass


class ProdutoEsgotado(ErroDoPedido):
    pass


class ValorMinimo(ErroDoPedido):
    def __init__(self, faltam: int) -> None:
        super().__init__(f"faltam {reais(faltam)} para o pedido minimo")
        self.faltam = faltam


class Produto:
    def __init__(self, codigo: int, nome: str, preco: int) -> None:
        self.codigo = codigo
        self.nome = nome
        self.preco = preco


class Restaurante:
    MINIMO = 2000                                   # pedido minimo: R$ 20,00

    def __init__(self) -> None:
        self._cardapio: dict[int, Produto] = {}
        self._esgotados: set[int] = set()

    def cadastrar(self, produto: Produto) -> None:
        self._cardapio[produto.codigo] = produto

    def esgotar(self, codigo: int) -> None:
        self._esgotados.add(codigo)

    def fechar_pedido(self, codigos: list[int]) -> int:
        """
        Devolve o total do pedido.

        Lanca ProdutoEsgotado se algum produto estiver esgotado e
        ValorMinimo se o total nao chegar ao pedido minimo.
        """
        total = 0
        for codigo in codigos:
            if codigo in self._esgotados:
                nome = self._cardapio[codigo].nome
                raise ProdutoEsgotado(f"{nome} esgotado")  # noqa: EM102
            total += self._cardapio[codigo].preco
        if total < self.MINIMO:
            raise ValorMinimo(self.MINIMO - total)
        return total


# --- demonstracao ----------------------------------------------------
casa = Restaurante()
casa.cadastrar(Produto(1, "Feijoada", 4500))
casa.cadastrar(Produto(2, "Suco de caju", 800))
casa.cadastrar(Produto(3, "Tapioca", 1500))
casa.esgotar(1)

for codigos in [[3, 2], [1, 2], [2]]:
    try:
        total = casa.fechar_pedido(codigos)
    except ErroDoPedido as erro:                    # pega as duas filhas
        print(codigos, "recusado:", erro)
    else:
        print(codigos, "fechado:", reais(total))
# [3, 2] fechado: R$ 23,00
# [1, 2] recusado: Feijoada esgotado
# [2] recusado: faltam R$ 12,00 para o pedido minimo

try:
    casa.fechar_pedido([2])
except ValorMinimo as erro:                         # so a filha especifica
    print("sugira mais", reais(erro.faltam), "em itens")   # R$ 12,00

# --- por que assim ---------------------------------------------------
# Uma excecao e uma classe: basta herdar de Exception -- e a mesma
# heranca de sempre. O nome ja diz o problema, e permite um except so
# para ele. ValorMinimo usa construtor e super() como qualquer classe, e
# guarda o dado (faltam) num atributo. Com a mae ErroDoPedido, um unico
# except captura as duas filhas: e o polimorfismo de novo. Como o Python
# nao obriga ninguem a tratar, a docstring de fechar_pedido() diz o que
# ele pode lancar.
