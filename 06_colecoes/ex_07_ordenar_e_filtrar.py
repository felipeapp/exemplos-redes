"""
Exercicio 07 | Ordenar e filtrar pedidos.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    Dada uma lista de pedidos, mostre-os ordenados por valor e por
    horario, o mais caro e o mais barato, e so os pedidos acima de
    R$ 50,00. Faca cada ordenacao de dois jeitos -- com uma funcao com
    nome e com lambda -- e cada filtro de dois jeitos -- com laco e com
    compreensao de lista.

Rode:  python3 ex_07_ordenar_e_filtrar.py
"""


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


# --- solucao ---------------------------------------------------------
class Pedido:
    def __init__(self, numero: int, cliente: str, valor: int, horario: str) -> None:
        self.numero = numero
        self.cliente = cliente
        self.valor = valor                # em centavos
        self.horario = horario            # "HH:MM"

    def __str__(self) -> str:
        return f"#{self.numero} {self.horario} {self.cliente:<6} {reais(self.valor)}"


def valor_do_pedido(p: Pedido) -> int:    # diz ao sorted O QUE comparar
    return p.valor


def horario_do_pedido(p: Pedido) -> str:
    return p.horario


# --- demonstracao ----------------------------------------------------
pedidos: list[Pedido] = [
    Pedido(101, "Ana", 5300, "19:05"),
    Pedido(102, "Bia", 2800, "18:40"),
    Pedido(103, "Caio", 9100, "19:20"),
    Pedido(104, "Davi", 1500, "18:55"),
]

print("por valor -- com funcao com nome:")
for p in sorted(pedidos, key=valor_do_pedido):
    print(" ", p)

print("por valor -- com lambda (da no mesmo):")
for p in sorted(pedidos, key=lambda p: p.valor):
    print(" ", p)

print("por horario, do mais recente ao mais antigo:")
for p in sorted(pedidos, key=horario_do_pedido, reverse=True):
    print(" ", p)

print("mais caro:  ", max(pedidos, key=valor_do_pedido))
print("mais barato:", min(pedidos, key=lambda p: p.valor))

print("acima de R$ 50,00 -- com laco:")
grandes: list[Pedido] = []
for p in pedidos:
    if p.valor > 5000:
        grandes.append(p)  # noqa: PERF401
for p in grandes:
    print(" ", p)

print("acima de R$ 50,00 -- com compreensao (da no mesmo):")
grandes = [p for p in pedidos if p.valor > 5000]
for p in grandes:
    print(" ", p)

clientes: list[str] = [p.cliente for p in pedidos]   # compreensao que TRANSFORMA
print("clientes:", clientes)
print("pedidos continuam na ordem original:", [p.numero for p in pedidos])

# --- por que assim ---------------------------------------------------
# sorted, max e min nao sabem comparar dois Pedidos. O key= diz o que
# olhar em cada um: valor_do_pedido(p) devolve p.valor. A lambda
# "lambda p: p.valor" e exatamente essa funcao, sem nome e numa linha so
# -- use a que ficar mais clara. A compreensao [p for p in pedidos if
# ...] e o laco com append() escrito em uma linha: tambem da no mesmo.
# sorted() devolve uma lista NOVA: a original continua como estava.
