"""Guarda e consulta as pessoas em um banco SQLite."""

import csv
import sqlite3


class Cadastro:
    def __init__(self, arquivo: str) -> None:
        self.conexao = sqlite3.connect(arquivo)
        # O id é preenchido pelo SQLite: 1, 2, 3...
        self.conexao.execute(
            "CREATE TABLE IF NOT EXISTS pessoas "
            "(id INTEGER PRIMARY KEY, nome TEXT, idade INTEGER, cidade TEXT)"
        )

    def validar(self, nome: str, idade: int, cidade: str) -> None:
        if nome == "":
            raise ValueError("o nome não pode ficar vazio")
        if cidade == "":
            raise ValueError("a cidade não pode ficar vazia")
        if idade < 0 or idade > 130:
            raise ValueError("a idade precisa estar entre 0 e 130")

    def adicionar(self, nome: str, idade: int, cidade: str) -> None:
        self.validar(nome, idade, cidade)
        self.conexao.execute(
            "INSERT INTO pessoas (nome, idade, cidade) VALUES (?, ?, ?)",
            (nome, idade, cidade),
        )
        self.conexao.commit()

    def listar(self) -> list[tuple]:
        busca = "SELECT id, nome, idade, cidade FROM pessoas ORDER BY idade"
        return self.conexao.execute(busca).fetchall()

    def buscar(self, texto: str) -> list[tuple]:
        """Acha todas as pessoas que têm o texto em qualquer parte do nome."""
        return [pessoa for pessoa in self.listar() if texto.lower() in pessoa[1].lower()]

    def pegar(self, id_pessoa: int) -> tuple | None:
        busca = "SELECT id, nome, idade, cidade FROM pessoas WHERE id = ?"
        return self.conexao.execute(busca, (id_pessoa,)).fetchone()

    def editar(self, id_pessoa: int, nome: str, idade: int, cidade: str) -> None:
        self.validar(nome, idade, cidade)
        self.conexao.execute(
            "UPDATE pessoas SET nome = ?, idade = ?, cidade = ? WHERE id = ?",
            (nome, idade, cidade, id_pessoa),
        )
        self.conexao.commit()

    def apagar(self, id_pessoa: int) -> None:
        self.conexao.execute("DELETE FROM pessoas WHERE id = ?", (id_pessoa,))
        self.conexao.commit()

    def resumo_por_cidade(self) -> list[tuple]:
        """Devolve (cidade, quantidade, média de idade), da maior para a menor."""
        busca = (
            "SELECT cidade, COUNT(*) AS quantidade, AVG(idade) FROM pessoas "
            "GROUP BY cidade ORDER BY quantidade DESC, cidade"
        )
        return self.conexao.execute(busca).fetchall()

    def exportar(self, arquivo: str) -> int:
        """Salva tudo em um CSV, que abre no Excel, e devolve quantas pessoas salvou."""
        pessoas = self.listar()
        with open(arquivo, "w", encoding="utf-8-sig", newline="") as saida:
            escritor = csv.writer(saida)
            escritor.writerow(["id", "nome", "idade", "cidade"])
            escritor.writerows(pessoas)
        return len(pessoas)

    def fechar(self) -> None:
        self.conexao.close()
