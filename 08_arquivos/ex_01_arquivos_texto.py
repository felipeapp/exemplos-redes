"""
Exemplo 01 | Arquivos de texto.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    Grave os pedidos do dia em um arquivo de texto, leia-os de volta de
    tres jeitos, monte o cardapio a partir de um arquivo com campos
    separados por ";", registre um log sem apagar o que ja estava,
    trate o arquivo que nao existe e atualize um preco no arquivo.

Rode:  python3 ex_01_arquivos_texto.py
       Os arquivos pedidos.txt, cardapio.txt e registro.log sao criados na
       pasta em que o programa roda -- abra-os no VS Code depois.
"""


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


class Produto:
    def __init__(self, codigo: int, nome: str, preco: int) -> None:
        self.codigo = codigo
        self.nome = nome
        self.preco = preco

    def __str__(self) -> str:
        return f"{self.codigo} {self.nome:<14} {reais(self.preco)}"


# --- solucao ---------------------------------------------------------
def gravar_linhas(caminho: str, linhas: list[str]) -> None:
    with open(caminho, "w", encoding="utf-8") as arquivo:  # "w" apaga tudo
        for linha in linhas:
            arquivo.write(linha + "\n")  # write nao pula linha


def ler_linhas(caminho: str) -> list[str]:
    try:
        with open(caminho, encoding="utf-8") as arquivo:  # "r" e o padrao
            return [linha.strip() for linha in arquivo]
    except FileNotFoundError:
        return []  # ainda nao existe


def carregar_cardapio(caminho: str) -> list[Produto]:
    cardapio: list[Produto] = []
    for linha in ler_linhas(caminho):
        partes = linha.split(";")  # ['1', 'Feijoada', '4500']
        cardapio.append(Produto(int(partes[0]), partes[1], int(partes[2])))
    return cardapio


def registrar(mensagem: str) -> None:
    with open("registro.log", "a", encoding="utf-8") as arquivo:  # "a" acrescenta
        arquivo.write(mensagem + "\n")


# --- demonstracao ----------------------------------------------------
# 1) escrever
gravar_linhas("pedidos.txt", ["101;Ana;5300", "102;Bia;2800", "103;Caio;9100"])

# 2) ler de tres jeitos
with open("pedidos.txt", encoding="utf-8") as arquivo:
    texto = arquivo.read()  # tudo em um texto so
print(repr(texto))  # '101;Ana;5300\n102;Bia;2800\n103;Caio;9100\n'

with open("pedidos.txt", encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()  # lista de linhas, com o \n
print(linhas)  # ['101;Ana;5300\n', '102;Bia;2800\n', '103;Caio;9100\n']

with open("pedidos.txt", encoding="utf-8") as arquivo:
    for linha in arquivo:  # uma por vez -- o mais usado
        print(" ", linha.strip())

# 3) de linha de texto a objeto
gravar_linhas("cardapio.txt", ["1;Feijoada;4500", "2;Suco de caju;800", "3;Tapioca;1500"])
for produto in carregar_cardapio("cardapio.txt"):
    print(" ", produto)

# 4) acrescentar sem apagar
gravar_linhas("registro.log", [])  # comeca o log do zero nesta demonstracao
registrar("pedido 101 recebido")
registrar("pedido 101 saiu para entrega")
registrar("pedido 101 entregue")
print(ler_linhas("registro.log"))  # as tres mensagens, em ordem

# 5) arquivo que nao existe
print(ler_linhas("nao_existe.txt"))  # [] -- sem parar o programa

# 6) atualizar: ler tudo, mudar na memoria, gravar tudo de novo
linhas = ler_linhas("cardapio.txt")
linhas[1] = "2;Suco de caju;850"
gravar_linhas("cardapio.txt", linhas)
print(carregar_cardapio("cardapio.txt")[1])  # 2 Suco de caju   R$ 8,50

# --- por que assim ---------------------------------------------------
# O with fecha o arquivo sozinho, mesmo se der erro no meio. O
# encoding="utf-8" garante os acentos em qualquer computador. Do arquivo,
# tudo volta como texto: por isso o split(";") e o int(). Ler um arquivo
# que nao existe da FileNotFoundError -- normal na primeira execucao --,
# entao ler_linhas() trata e devolve a lista vazia. E arquivo de texto
# nao se edita no meio: le tudo, muda na memoria e grava de novo.
