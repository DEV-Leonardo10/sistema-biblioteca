import unittest
from datetime import date

from sistema_biblioteca.biblioteca import Biblioteca
from sistema_biblioteca.emprestimo import Emprestimo
from sistema_biblioteca.livro import Livro
from sistema_biblioteca.paradigmas import (
    calcular_total_multas_funcional,
    calcular_total_multas_imperativo,
)
from sistema_biblioteca.usuario import Usuario

DATA_REFERENCIA = date(2026, 11, 25)


class TestBiblioteca(unittest.TestCase):
    def setUp(self):
        self.biblioteca = Biblioteca()
        self.livros = (
            Livro("L001", "A", "Autor A", "Computacao"),
            Livro("L002", "B", "Autor B", "Arquivologia"),
            Livro("L003", "C", "Autor C", "Matematica"),
        )
        self.ana = Usuario("U001", "Ana", "1")
        self.bruno = Usuario("U002", "Bruno", "2")
        for livro in self.livros:
            self.biblioteca.cadastrar_livro(livro)
        self.biblioteca.cadastrar_usuario(self.ana)
        self.biblioteca.cadastrar_usuario(self.bruno)

    def emprestar(self, identificador, livro, usuario, prevista):
        emprestimo = Emprestimo(identificador, livro, usuario, date(2026, 11, 1), prevista)
        self.biblioteca.registrar_emprestimo(emprestimo)
        return emprestimo

    def test_cadastro_com_identificador_duplicado_e_recusado(self):
        with self.assertRaises(ValueError):
            self.biblioteca.cadastrar_livro(Livro("L001", "X", "Y", "Z"))
        with self.assertRaises(ValueError):
            self.biblioteca.cadastrar_usuario(Usuario("U001", "Outra", "9"))

    def test_consultas_retornam_copias_imutaveis(self):
        livros = self.biblioteca.consultar_livros()
        self.assertIsInstance(livros, tuple)
        with self.assertRaises(AttributeError):
            livros.append(Livro("L009", "X", "Y", "Z"))
        self.assertEqual(len(self.biblioteca.consultar_livros()), 3)

    def test_livro_emprestado_fica_indisponivel(self):
        self.assertTrue(self.biblioteca.verificar_disponibilidade(self.livros[0]))
        self.emprestar("EMP001", self.livros[0], self.ana, date(2026, 11, 15))
        self.assertFalse(self.biblioteca.verificar_disponibilidade(self.livros[0]))

    def test_livro_nao_pode_ter_dois_emprestimos_ativos(self):
        self.emprestar("EMP001", self.livros[0], self.ana, date(2026, 11, 15))
        with self.assertRaises(ValueError):
            self.emprestar("EMP002", self.livros[0], self.bruno, date(2026, 11, 20))

    def test_devolucao_torna_livro_disponivel_e_preserva_historico(self):
        emprestimo = self.emprestar("EMP001", self.livros[0], self.ana, date(2026, 11, 15))
        self.biblioteca.registrar_devolucao(emprestimo, date(2026, 11, 14))
        self.assertTrue(self.biblioteca.verificar_disponibilidade(self.livros[0]))
        self.assertIn(emprestimo, self.biblioteca.consultar_emprestimos())
        self.emprestar("EMP002", self.livros[0], self.bruno, date(2026, 11, 30))

    def test_emprestimo_com_usuario_ou_livro_nao_cadastrado_e_recusado(self):
        externo = Usuario("U999", "Externo", "999")
        with self.assertRaises(ValueError):
            self.emprestar("EMP001", self.livros[0], externo, date(2026, 11, 15))
        livro_externo = Livro("L999", "X", "Y", "Z")
        with self.assertRaises(ValueError):
            self.emprestar("EMP002", livro_externo, self.ana, date(2026, 11, 15))

    def test_devolucao_de_emprestimo_nao_registrado_e_recusada(self):
        avulso = Emprestimo(
            "EMP777", self.livros[0], self.ana, date(2026, 11, 1), date(2026, 11, 15)
        )
        with self.assertRaises(ValueError):
            self.biblioteca.registrar_devolucao(avulso, date(2026, 11, 10))

    def test_relatorio_de_multas(self):
        self.emprestar("EMP001", self.livros[0], self.ana, date(2026, 11, 23))
        self.emprestar("EMP002", self.livros[1], self.bruno, date(2026, 11, 20))
        devolvido = self.emprestar("EMP003", self.livros[2], self.ana, date(2026, 11, 10))
        self.biblioteca.registrar_devolucao(devolvido, date(2026, 11, 20))
        relatorio = self.biblioteca.gerar_relatorio_multas(DATA_REFERENCIA)
        self.assertEqual(
            [emprestimo.identificador for emprestimo in relatorio["emprestimos_atrasados"]],
            ["EMP001", "EMP002"],
        )
        self.assertEqual(relatorio["multas"], (4.0, 10.0))
        self.assertEqual(relatorio["total"], 14.0)
        self.assertEqual(len(self.biblioteca.consultar_emprestimos()), 3)

    def test_estatisticas(self):
        self.emprestar("EMP001", self.livros[0], self.ana, date(2026, 11, 23))
        devolvido = self.emprestar("EMP002", self.livros[1], self.bruno, date(2026, 11, 20))
        self.biblioteca.registrar_devolucao(devolvido, date(2026, 11, 19))
        estatisticas = self.biblioteca.gerar_estatisticas(DATA_REFERENCIA)
        self.assertEqual(
            estatisticas["livros_por_categoria"],
            {"Computacao": 1, "Arquivologia": 1, "Matematica": 1},
        )
        self.assertEqual(estatisticas["emprestimos_por_usuario"], {"Ana": 1, "Bruno": 1})
        self.assertEqual(estatisticas["emprestimos_ativos"], 1)
        self.assertEqual(estatisticas["emprestimos_atrasados"], 1)
        self.assertEqual(estatisticas["total_multas"], 4.0)

    def test_versoes_imperativa_e_funcional_sao_equivalentes(self):
        self.emprestar("EMP001", self.livros[0], self.ana, date(2026, 11, 23))
        self.emprestar("EMP002", self.livros[1], self.bruno, date(2026, 11, 20))
        self.emprestar("EMP003", self.livros[2], self.ana, date(2026, 11, 30))
        emprestimos = self.biblioteca.consultar_emprestimos()
        self.assertEqual(
            calcular_total_multas_imperativo(emprestimos, DATA_REFERENCIA),
            calcular_total_multas_funcional(emprestimos, DATA_REFERENCIA),
        )
        self.assertEqual(calcular_total_multas_funcional((), DATA_REFERENCIA), 0.0)


if __name__ == "__main__":
    unittest.main()
