"""
Exemplo 01 | Capturando e tratando erros.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    O cliente escolhe um item do cardapio pela posicao e diz a quantidade.
    O que ele digita pode estar errado: texto no lugar de numero, posicao
    que nao existe. Trate cada erro sem deixar o programa parar.

Rode:  python3 ex_01_capturando_erros.py
       (no fim, o programa pede uma quantidade: teste digitando errado)
"""


# --- solucao ---------------------------------------------------------
def escolher(itens: list[str], texto: str) -> str:
    try:
        posicao = int(texto)            # pode dar ValueError
        return itens[posicao]           # pode dar IndexError
    except ValueError:
        return "digite um numero"
    except IndexError:
        return "essa opcao nao existe"


def converter_quantidade(texto: str) -> int:
    try:
        quantidade = int(texto)
    except ValueError as erro:
        print("  quantidade invalida:", erro)
        quantidade = 0
    else:
        print("  ok:", quantidade)      # so roda se NAO deu erro
    finally:
        print("  fim da leitura")       # roda SEMPRE
    return quantidade


def ler_quantidade() -> int:
    while True:
        texto = input("Quantas pizzas? ")
        try:
            return int(texto)           # deu certo: sai da funcao
        except ValueError:
            print("digite um numero inteiro")


# --- demonstracao ----------------------------------------------------
cardapio = ["feijoada", "tapioca", "suco de caju"]
print(escolher(cardapio, "1"))          # tapioca
print(escolher(cardapio, "um"))         # digite um numero
print(escolher(cardapio, "9"))          # essa opcao nao existe

print("convertendo '3':")
converter_quantidade("3")               # ok: 3 / fim da leitura
print("convertendo 'duas':")
converter_quantidade("duas")            # quantidade invalida: ... / fim da leitura

precos: dict[str, int] = {"feijoada": 4500, "tapioca": 1500}
try:
    print(precos["pizza"])
except KeyError as erro:
    print("produto nao encontrado:", erro)   # produto nao encontrado: 'pizza'

# conferir antes (if) ou tentar e tratar (try): os dois funcionam
texto = "12"
if texto.isdigit():
    print("com if:", int(texto))
try:
    print("com try:", int(texto))
except ValueError:
    print("invalido")

quantidade = ler_quantidade()           # so termina com um numero valido
print("pedido de", quantidade, "pizzas")

# --- por que assim ---------------------------------------------------
# O try envolve so as linhas que podem dar o erro esperado, e cada
# except trata um tipo: assim um erro diferente, que voce nao previu,
# continua aparecendo em vez de ser escondido. O "as erro" guarda a
# mensagem do Python. O else separa o que so faz sentido se deu certo, e
# o finally roda de qualquer jeito -- ele vai ser util com arquivos. Para
# o que a pessoa digita, o laco com try e o padrao: so sai com um valor
# valido.
