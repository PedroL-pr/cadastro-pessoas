"""Cadastro de pessoas no terminal, com os dados salvos em pessoas.json."""

import json

ARQUIVO = "pessoas.json"


# --- Salvar e carregar ---
def salvar(pessoas: list[dict]) -> None:
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(pessoas, arquivo, ensure_ascii=False, indent=4)


def carregar() -> list[dict]:
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []


# --- Criar uma ficha ---
def criar_pessoa(nome: str, idade: int, cidade: str) -> dict:
    if nome == "":
        raise ValueError("o nome não pode ficar vazio")
    if idade < 0:
        raise ValueError("a idade não pode ser negativa")
    return {"nome": nome, "idade": idade, "cidade": cidade}


# --- Perguntar um número até ser válido ---
def perguntar_numero(pergunta: str) -> int:
    while True:
        try:
            return int(input(pergunta))
        except ValueError:
            print("Digite um número, como 20")


# --- Consultar a lista ---
def buscar_pessoa(pessoas: list[dict], nome: str) -> dict | None:
    for pessoa in pessoas:
        if pessoa["nome"].lower() == nome.lower():
            return pessoa
    return None


def contar_por_cidade(pessoas: list[dict]) -> dict:
    contagem = {}
    for pessoa in pessoas:
        cidade = pessoa["cidade"]
        contagem[cidade] = contagem.get(cidade, 0) + 1
    return contagem


# --- Uma função para cada opção do menu ---
def adicionar(pessoas: list[dict]) -> None:
    nome = input("Nome: ").strip()
    idade = perguntar_numero("Idade: ")
    cidade = input("Cidade: ").strip()
    try:
        pessoa = criar_pessoa(nome, idade, cidade)
    except ValueError as erro:
        print("Não foi possível cadastrar:", erro)
        return
    pessoas.append(pessoa)
    salvar(pessoas)
    print(f"{nome} foi cadastrado(a)")


def listar(pessoas: list[dict]) -> None:
    for pessoa in sorted(pessoas, key=lambda p: p["idade"]):
        print(f"{pessoa['nome']}, {pessoa['idade']} anos, {pessoa['cidade']}")


def buscar(pessoas: list[dict]) -> None:
    pessoa = buscar_pessoa(pessoas, input("Nome: ").strip())
    if pessoa is None:
        print("Pessoa não encontrada")
    else:
        print(f"{pessoa['nome']} mora em {pessoa['cidade']}")


def mostrar_cidades(pessoas: list[dict]) -> None:
    for cidade, quantidade in contar_por_cidade(pessoas).items():
        print(f"{cidade}: {quantidade}")


# --- O menu, que junta tudo ---
def main() -> None:
    pessoas = carregar()
    while True:
        print("\n1 Adicionar | 2 Listar | 3 Buscar | 4 Cidades | 0 Sair")
        opcao = input("Opção: ").strip()
        if opcao == "1":
            adicionar(pessoas)
        elif opcao == "2":
            listar(pessoas)
        elif opcao == "3":
            buscar(pessoas)
        elif opcao == "4":
            mostrar_cidades(pessoas)
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida")


if __name__ == "__main__":
    main()
