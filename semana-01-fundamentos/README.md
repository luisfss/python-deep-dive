# Semana 1 — Fundamentos

Foco: estruturas de dados nativas (list, dict, set, tuple), quando usar cada uma, e comprehensions.

## Dia 1 — List, Tuple, Dict, Set: quando usar cada um

### Teoria (10 min)

Em SQL você pensa em tabelas e colunas. Em Python, o equivalente "no dia a dia" são essas 4 estruturas:

- **list**: coleção ordenada, mutável, permite duplicados. Use quando a ordem importa e você vai alterar o conteúdo. Ex: `linhas = [1, 2, 3]`
- **tuple**: coleção ordenada, **imutável**. Use para dados que não devem mudar, ou como chave de dict/elemento de set. Ex: coordenadas `(lat, lon)`
- **dict**: par chave-valor, tipo um JSON ou uma linha de tabela com nomes de coluna. Acesso por chave é O(1), não O(n) como procurar em uma lista. Ex: `{"nome": "Luis", "cargo": "Analytics Engineer"}`
- **set**: coleção não-ordenada de valores **únicos**. Ótimo para checar pertencimento rápido ou remover duplicados. Ex: `tags = {"python", "dbt", "spark"}`

Analogia com o que você já conhece: pense em `dict` como um registro de uma tabela (linha), `list` de dicts como o resultado de uma query, e `set` como um `DISTINCT` que você consulta por pertencimento em vez de escanear tudo de novo.

A pegadinha mais comum: usar `list` quando deveria usar `dict` ou `set`, e isso deixa o código lento e verboso desnecessariamente.

### Prática (20 min)

Resolva os exercícios em `exercicios_dia_01.py`. Rode com:

```bash
python exercicios_dia_01.py
```

Quando terminar, me chame no chat para revisarmos juntos.
