import unittest
from datetime import date

from sistema_biblioteca.emprestimo import Emprestimo
from sistema_biblioteca.livro import Livro
from sistema_biblioteca.usuario import Usuario


class TestLivroUsuario(unittest.TestCase):
    def test_consultar_dados_do_livro(self):
        livro = Livro("L001", "Python Fluente", "Luciano Ramalho", "Computacao")
        self.assertEqual(
            livro.consultar_dados(),
            {
                "identificador": "L001",
                "titulo": "Python Fluente",
                "autor": "Luciano Ramalho",
                "categoria": "Computacao",
            },
        )

    def test_atributos_do_livro_sao_somente_leitura(self):
        livro = Livro("L001", "Python Fluente", "Luciano Ramalho", "Computacao")
        with self.assertRaises(AttributeError):
            livro.titulo = "Outro"

    def test_livro_com_dado_vazio_e_recusado(self):
        with self.assertRaises(ValueError):
            Livro("L001", "", "Autor", "Computacao")

    def test_consultar_dados_do_usuario(self):
        usuario = Usuario("U001", "Ana", "20260001")
        self.assertEqual(
            usuario.consultar_dados(),
            {"identificador": "U001", "nome": "Ana", "matricula": "20260001"},
        )


class TestEmprestimo(unittest.TestCase):
    def setUp(self):
        self.emprestimo = Emprestimo(
            "EMP001",
            Livro("L001", "A", "Autor", "Computacao"),
            Usuario("U001", "Ana", "1"),
            date(2026, 11, 6),
            date(2026, 11, 20),
        )

    def test_data_igual_a_prevista_nao_e_atraso(self):
        self.assertFalse(self.emprestimo.verificar_atraso(date(2026, 11, 20)))
        self.assertEqual(self.emprestimo.calcular_multa(date(2026, 11, 20)), 0.0)

    def test_data_posterior_a_prevista_e_atraso(self):
        self.assertTrue(self.emprestimo.verificar_atraso(date(2026, 11, 25)))
        self.assertEqual(self.emprestimo.calcular_multa(date(2026, 11, 25)), 10.0)

    def test_devolucao_encerra_atraso(self):
        self.emprestimo.registrar_devolucao(date(2026, 11, 24))
        self.assertEqual(self.emprestimo.data_efetiva_devolucao, date(2026, 11, 24))
        self.assertFalse(self.emprestimo.verificar_atraso(date(2026, 11, 30)))

    def test_devolucao_duplicada_e_recusada(self):
        self.emprestimo.registrar_devolucao(date(2026, 11, 18))
        with self.assertRaises(ValueError):
            self.emprestimo.registrar_devolucao(date(2026, 11, 19))

    def test_devolucao_anterior_ao_emprestimo_e_recusada(self):
        with self.assertRaises(ValueError):
            self.emprestimo.registrar_devolucao(date(2026, 11, 1))

    def test_data_prevista_anterior_ao_emprestimo_e_recusada(self):
        with self.assertRaises(ValueError):
            Emprestimo(
                "EMP002",
                Livro("L002", "B", "Autor", "Computacao"),
                Usuario("U002", "Bruno", "2"),
                date(2026, 11, 20),
                date(2026, 11, 10),
            )


if __name__ == "__main__":
    unittest.main()
