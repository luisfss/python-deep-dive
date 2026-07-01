"""
Semana 1, Dia 1: List, Tuple, Dict, Set

Preencha as funções abaixo. Rode este arquivo para ver se passou nos
testes simples no final. Não use bibliotecas externas, só Python puro.
"""


def remover_duplicados_mantendo_ordem(itens: list) -> list:
    """
    Recebe uma lista com possiveis duplicados e retorna uma nova lista
    sem duplicados, mantendo a ordem da primeira ocorrência de cada item.

    Exemplo: [1, 2, 2, 3, 1] -> [1, 2, 3]

    Dica: um set sozinho não preserva ordem. Pense em combinar set + list.
    """
    # TODO: implemente aqui
    itens = list(dict.fromkeys(itens))
    return itens


def contar_frequencia(palavras: list) -> dict:
    """
    Recebe uma lista de palavras e retorna um dict com a contagem de
    quantas vezes cada palavra aparece.

    Exemplo: ["dbt", "spark", "dbt"] -> {"dbt": 2, "spark": 1}
    """
    # TODO: implemente aqui
    palavras_dict = {}
    for palavra in palavras:
        palavras_dict[palavra] = palavras.count(palavra)
    return palavras_dict



def tem_intersecao(grupo_a: list, grupo_b: list) -> bool:
    """
    Recebe duas listas e retorna True se elas tiverem pelo menos um
    elemento em comum, False caso contrário.

    Pense em performance: comparar todos com todos (O(n*m)) versus
    usar a estrutura certa para isso ser rápido.
    """
    # TODO: implemente aqui
    intersection = 0
    for item_a in grupo_a:
        for item_b in grupo_b:
            if item_a == item_b:
                intersection = intersection + 1
    if intersection > 0:
        return True
    else:
        return False


def linha_para_tupla_imutavel(linha: dict, colunas: list) -> tuple:
    """
    Recebe um dict representando uma linha de dados (ex: {"id": 1, "nome": "Luis"})
    e uma lista de nomes de colunas na ordem desejada (ex: ["nome", "id"]).
    Retorna uma tupla com os valores na ordem das colunas pedidas.

    Exemplo:
        linha = {"id": 1, "nome": "Luis", "cargo": "Engenheiro"}
        colunas = ["nome", "cargo"]
        -> ("Luis", "Engenheiro")
    """
    # TODO: implemente aqui
    mytuple = tuple(linha.get(coluna) for coluna in colunas)
    return mytuple



# ----------------------------------------------------------------------------
# Testes simples. Não precisa editar daqui para baixo.
# ----------------------------------------------------------------------------
def _run_tests():
    testes_ok = 0
    testes_total = 0

    def checar(nome, resultado, esperado):
        nonlocal testes_ok, testes_total
        testes_total += 1
        if resultado == esperado:
            print(f"[OK] {nome}")
            testes_ok += 1
        else:
            print(f"[FALHOU] {nome}: esperado {esperado!r}, obteve {resultado!r}")

    checar(
        "remover_duplicados_mantendo_ordem",
        remover_duplicados_mantendo_ordem([1, 2, 2, 3, 1]),
        [1, 2, 3],
    )

    checar(
        "contar_frequencia",
        contar_frequencia(["dbt", "spark", "dbt"]),
        {"dbt": 2, "spark": 1},
    )

    checar(
        "tem_intersecao (com interseção)",
        tem_intersecao([1, 2, 3], [3, 4, 5]),
        True,
    )

    checar(
        "tem_intersecao (sem interseção)",
        tem_intersecao([1, 2], [3, 4]),
        False,
    )

    checar(
        "linha_para_tupla_imutavel",
        linha_para_tupla_imutavel(
            {"id": 1, "nome": "Luis", "cargo": "Engenheiro"},
            ["nome", "cargo"],
        ),
        ("Luis", "Engenheiro"),
    )

    print(f"\n{testes_ok}/{testes_total} testes passaram.")


if __name__ == "__main__":
    _run_tests()
