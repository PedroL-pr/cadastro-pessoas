"""Cadastro de pessoas no terminal, com os dados em um banco SQLite."""

from banco import Cadastro

MENU = """
1 Adicionar | 2 Listar | 3 Buscar | 4 Editar | 5 Apagar
6 Resumo por cidade | 7 Exportar para CSV | 0 Sair"""


def perguntar_numero(pergunta: str) -> int:
    while True:
        try:
            return int(input(pergunta))
        except ValueError:
            print("Digite um número, como 20")


def mostrar(pessoas: list[tuple]) -> None:
    if not pessoas:
        print("Nenhuma pessoa encontrada")
    for id_pessoa, nome, idade, cidade in pessoas:
        print(f"[{id_pessoa}] {nome}, {idade} anos, {cidade}")


def adicionar(cadastro: Cadastro) -> None:
    nome = input("Nome: ").strip()
    idade = perguntar_numero("Idade: ")
    cidade = input("Cidade: ").strip()
    try:
        cadastro.adicionar(nome, idade, cidade)
    except ValueError as erro:
        print("Não foi possível cadastrar:", erro)
    else:
        print(f"Cadastro feito: {nome}")


def escolher(cadastro: Cadastro) -> tuple | None:
    pessoa = cadastro.pegar(perguntar_numero("Número da pessoa (entre colchetes na lista): "))
    if pessoa is None:
        print("Pessoa não encontrada")
    return pessoa


def editar(cadastro: Cadastro) -> None:
    pessoa = escolher(cadastro)
    if pessoa is None:
        return
    id_pessoa, nome, idade, cidade = pessoa
    print("Aperte Enter para manter o valor atual")
    # Se a resposta for vazia, o "or" usa o valor que já existia
    nome = input(f"Nome ({nome}): ").strip() or nome
    nova_idade = input(f"Idade ({idade}): ").strip() or idade
    cidade = input(f"Cidade ({cidade}): ").strip() or cidade
    try:
        cadastro.editar(id_pessoa, nome, int(nova_idade), cidade)
    except ValueError as erro:
        print("Não foi possível editar:", erro)
    else:
        print("Dados atualizados")


def apagar(cadastro: Cadastro) -> None:
    pessoa = escolher(cadastro)
    if pessoa is None:
        return
    if input(f"Apagar {pessoa[1]}? Digite sim: ").strip().lower() == "sim":
        cadastro.apagar(pessoa[0])
        print("Pessoa apagada")
    else:
        print("Nada foi apagado")


def mostrar_resumo(cadastro: Cadastro) -> None:
    for cidade, quantidade, media in cadastro.resumo_por_cidade():
        print(f"{cidade}: {quantidade} pessoa(s), média de {media:.1f} anos")


def main() -> None:
    cadastro = Cadastro("pessoas.db")
    while True:
        print(MENU)
        opcao = input("Opção: ").strip()
        if opcao == "1":
            adicionar(cadastro)
        elif opcao == "2":
            mostrar(cadastro.listar())
        elif opcao == "3":
            mostrar(cadastro.buscar(input("Parte do nome: ").strip()))
        elif opcao == "4":
            editar(cadastro)
        elif opcao == "5":
            apagar(cadastro)
        elif opcao == "6":
            mostrar_resumo(cadastro)
        elif opcao == "7":
            print(cadastro.exportar("pessoas.csv"), "pessoa(s) salvas em pessoas.csv")
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida")
    cadastro.fechar()


if __name__ == "__main__":
    main()
