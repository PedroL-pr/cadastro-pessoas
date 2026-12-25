# Cadastro de pessoas

Programa de terminal em Python para cadastrar, listar e buscar pessoas. Os dados ficam salvos em um arquivo JSON e continuam lá ao abrir o programa de novo.

## O que ele faz

- Cadastra nome, idade e cidade
- Lista as pessoas da mais nova para a mais velha
- Busca pelo nome, sem diferenciar maiúsculas de minúsculas
- Conta quantas pessoas há em cada cidade
- Recusa nome vazio, idade negativa e texto no lugar da idade

## Como rodar

Precisa do Python 3.10 ou mais novo. Não usa bibliotecas externas.

```
python cadastro.py
```

## Exemplo

```
1 Adicionar | 2 Listar | 3 Buscar | 4 Cidades | 0 Sair
Opção: 2
Bruno, 20 anos, Recife
Ana, 30 anos, Recife
```

## O que pratiquei

Dicionários, funções, tratamento de erros, `lambda` e arquivos JSON.

## Limitações

- Ainda não edita nem apaga pessoas
- A busca só encontra o nome completo e mostra apenas a primeira pessoa com aquele nome

## Sobre

Projeto de estudo, feito com ajuda de IA enquanto aprendo Python.
