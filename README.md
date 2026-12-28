# Cadastro de pessoas

Programa de terminal em Python que cadastra, busca, edita e apaga pessoas, com os dados em um banco **SQLite**.

A primeira versão salvava tudo em um arquivo JSON. Nesta, o banco faz o trabalho de ordenar, agrupar e calcular, e o código do banco ficou separado do código do menu.

## O que ele faz

- Cadastra, edita e apaga pessoas (pede confirmação antes de apagar)
- Busca por qualquer parte do nome, sem diferenciar maiúsculas de minúsculas
- Mostra a quantidade de pessoas e a média de idade de cada cidade
- Exporta tudo para um CSV, que abre no Excel
- Recusa nome vazio, cidade vazia e idade fora de 0 a 130

## Como rodar

Precisa do Python 3.10 ou mais novo. Não usa bibliotecas externas.

```
python cadastro.py
```

## Exemplo

```
1 Adicionar | 2 Listar | 3 Buscar | 4 Editar | 5 Apagar
6 Resumo por cidade | 7 Exportar para CSV | 0 Sair
Opção: 2
[2] Bruno, 20 anos, Recife
[1] Ana Souza, 30 anos, Recife
[3] Érica, 40 anos, Brasília

Opção: 6
Recife: 2 pessoa(s), média de 25.0 anos
Brasília: 1 pessoa(s), média de 40.0 anos
```

## Como o código está organizado

| Arquivo | O que tem |
|---|---|
| `banco.py` | a classe `Cadastro`, com todos os comandos SQL |
| `cadastro.py` | o menu e as perguntas |
| `test_banco.py` | os testes |

O resumo por cidade é feito pelo próprio banco:

```sql
SELECT cidade, COUNT(*) AS quantidade, AVG(idade) FROM pessoas
GROUP BY cidade ORDER BY quantidade DESC, cidade
```

Os valores digitados entram no SQL por `?`, e não por f-string, para evitar *SQL injection*.

## Testes

```
python -m pip install pytest
python -m pytest
```

## O que pratiquei

SQL (`INSERT`, `SELECT`, `UPDATE`, `DELETE`, `GROUP BY`), classes, módulos, tratamento de erros e arquivos CSV.

## Limitações

- "Recife" e "recife" contam como cidades diferentes
- Não importa os dados do `pessoas.json` da primeira versão

## Sobre

Projeto de estudo, feito com ajuda de IA enquanto aprendo Python.
