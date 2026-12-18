"""
Exemplo 02 | JSON e pickle.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    Grave o cardapio em JSON e leia de volta. Veja o que acontece com cada
    tipo do Python no caminho. Depois grave uma lista de objetos Produto:
    em JSON, convertendo cada um para dicionario; com pickle, direto.

Rode:  python3 ex_02_json_e_pickle.py
       Cria cardapio.json, produtos.json e produtos.pkl na pasta atual.
"""

import json
import pickle


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


# --- solucao ---------------------------------------------------------
class Produto:
    def __init__(self, codigo: int, nome: str, preco: int) -> None:
        self.codigo = codigo
        self.nome = nome
        self.preco = preco

    def para_dict(self) -> dict[str, int | str]:
        return {"codigo": self.codigo, "nome": self.nome, "preco": self.preco}

    def __str__(self) -> str:
        return f"{self.codigo} {self.nome:<14} {reais(self.preco)}"


def produto_de_dict(d: dict[str, int | str]) -> Produto:
    return Produto(int(d["codigo"]), str(d["nome"]), int(d["preco"]))


# --- demonstracao ----------------------------------------------------
# 1) listas e dicionarios: direto para o JSON
cardapio = [
    {"codigo": 1, "nome": "Feijoada", "preco": 4500},
    {"codigo": 2, "nome": "Suco de caju", "preco": 800},
]

with open("cardapio.json", "w", encoding="utf-8") as arquivo:
    json.dump(cardapio, arquivo, ensure_ascii=False, indent=2)

with open("cardapio.json", encoding="utf-8") as arquivo:
    lido = json.load(arquivo)
print(lido[0]["nome"])  # Feijoada
print(lido[0]["preco"] + 100)  # 4600 -- voltou como int, nao como texto

# 2) o que vira o que: dumps/loads fazem o mesmo, mas com texto, sem arquivo
texto = json.dumps({"tupla": (1, 2), "ativo": True, "obs": None})
print(texto)  # {"tupla": [1, 2], "ativo": true, "obs": null}
print(json.loads(texto))  # {'tupla': [1, 2], 'ativo': True, 'obs': None}
# a tupla voltou como LISTA

# 3) objetos: o JSON nao conhece a classe Produto
produtos = [Produto(1, "Feijoada", 4500), Produto(2, "Suco de caju", 800)]
# json.dumps(produtos[0])           # TypeError: Object of type Produto is not JSON serializable

dados = [p.para_dict() for p in produtos]  # objetos -> dicionarios
with open("produtos.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False, indent=2)

with open("produtos.json", encoding="utf-8") as arquivo:
    de_volta = [produto_de_dict(d) for d in json.load(arquivo)]  # e de volta
for p in de_volta:
    print(" ", p)

# 4) pickle: o objeto inteiro, em bytes ("wb" e "rb": b de binario)
with open("produtos.pkl", "wb") as saida:
    pickle.dump(produtos, saida)

with open("produtos.pkl", "rb") as entrada:
    recuperados: list[Produto] = pickle.load(entrada)  # noqa: S301
print(recuperados[1])  # 2 Suco de caju   R$ 8,00

# --- por que assim ---------------------------------------------------
# JSON e texto: da para abrir no VS Code, e qualquer linguagem le -- por
# isso e o formato das APIs e de muita configuracao de equipamento de
# rede. Mas so entende dicionarios, listas, textos, numeros, booleanos e
# None: objetos precisam virar dicionario na ida (para_dict) e voltar na
# leitura (produto_de_dict, que tambem garante os tipos com int e str).
# O pickle grava o objeto como ele e, sem conversao, mas so o Python le o
# arquivo -- e nunca abra um pickle de origem desconhecida: ele pode
# executar codigo. Na duvida, JSON.
