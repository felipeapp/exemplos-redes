"""
Exemplo 03 | Objetos em arquivos: o restaurante que salva o cardapio.

Programacao Orientada a Objetos | IFRN

ENUNCIADO
    O Restaurante deve lembrar o cardapio de uma execucao para a outra.
    Crie salvar(), que grava o cardapio em JSON, e carregar(), que le de
    volta -- comecando vazio se o arquivo ainda nao existir.

Rode:  python3 ex_03_restaurante_que_salva.py
       Rode DUAS vezes: na segunda, o cardapio ja comeca preenchido.
       Para recomecar do zero, apague o arquivo cardapio_casa.json.
"""

import json


def reais(centavos: int) -> str:
    """Formata um valor em centavos como R$ 12,50."""
    return f"R$ {centavos // 100},{centavos % 100:02d}"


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


# --- solucao ---------------------------------------------------------
class Restaurante:
    def __init__(self, caminho: str) -> None:
        self.caminho = caminho  # onde o cardapio fica
        self._cardapio: dict[int, Produto] = {}

    def cadastrar(self, produto: Produto) -> None:
        self._cardapio[produto.codigo] = produto

    def produtos(self) -> list[Produto]:
        return sorted(self._cardapio.values(), key=lambda p: p.codigo)

    def salvar(self) -> None:
        dados = [p.para_dict() for p in self._cardapio.values()]
        with open(self.caminho, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=2)

    def carregar(self) -> None:
        try:
            with open(self.caminho, encoding="utf-8") as arquivo:
                dados = json.load(arquivo)
        except FileNotFoundError:
            return  # primeira vez: vazio
        for d in dados:
            produto = produto_de_dict(d)
            self._cardapio[produto.codigo] = produto


# --- demonstracao ----------------------------------------------------
casa = Restaurante("cardapio_casa.json")
casa.carregar()  # o que ficou da ultima vez
print("ao abrir:", len(casa.produtos()), "produtos")
# 1a execucao: ao abrir: 0 produtos
# 2a execucao: ao abrir: 3 produtos

casa.cadastrar(Produto(1, "Feijoada", 4500))
casa.cadastrar(Produto(2, "Suco de caju", 800))
casa.cadastrar(Produto(4, "Baiao de dois", 3800))
for p in casa.produtos():
    print(" ", p)

casa.salvar()  # para a proxima vez
print("salvo em", casa.caminho)

# --- por que assim ---------------------------------------------------
# A propria classe sabe se gravar e se ler: quem usa o Restaurante chama
# carregar() ao comecar e salvar() depois de mudar, sem saber que existe
# um arquivo JSON por tras. No caminho, tudo o que voce ja viu se junta:
# o dicionario do cardapio, a conversao objeto <-> dicionario, o with e o
# FileNotFoundError, que na primeira execucao e normal. Cadastrar de novo
# um codigo que ja existe so substitui o produto -- por isso a segunda
# execucao continua com 3 produtos.
