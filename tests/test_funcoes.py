import unittest
from datetime import date

from sistema_biblioteca import funcoes
from sistema_biblioteca.emprestimo import Emprestimo
from sistema_biblioteca.livro import Livro
from sistema_biblioteca.usuario import Usuario

DATA_REFERENCIA = date(2026, 11, 25)


def criar_emprestimos():
    ana = Usuario("U001", "Ana", "1")
    bruno = Usuario("U002", "Bruno", "2")
    livros = (
        Livro("L001", "A", "Autor A", "Computacao"),
        Livro("L002", "B", "Autor B", "Arquivologia"),
        Livro("L003", "C", "Autor C", "Matematica"),
        Livro("L004", "D", "Autor D", "Computacao"),
    )
    emprestimos = (
        Emprestimo("EMP001", livros[0], ana, date(2026, 11, 9), date(2026, 11, 23)),
        Emprestimo("EMP002", livros[1], bruno, date(2026, 11, 6), date(2026, 11, 20)),
        Emprestimo("EMP003", livros[2], ana, date(2026, 11, 8), date(2026, 11, 22)),
        Emprestimo("EMP004", livros[3], bruno, date(2026, 11, 16), date(2026, 11, 30)),
    )
    return livros, emprestimos


class TestFuncoesPuras(unittest.TestCase):
    def test_calcular_multa_produz_mesmo_resultado_para_mesmas_entradas(self):
        self.assertEqual(funcoes.calcular_multa(5, 2.0), 10.0)
        self.assertEqual(funcoes.calcular_multa(5, 2.0), funcoes.calcular_multa(5, 2.0))

    def test_calcular_multa_sem_atraso_e_zero(self):
        self.assertEqual(funcoes.calcular_multa(0, 2.0), 0.0)

    def test_calcular_dias_atraso(self):
        self.assertEqual(funcoes.calcular_dias_atraso(date(2026, 11, 20), date(2026, 11, 25)), 5)
        self.assertEqual(funcoes.calcular_dias_atraso(date(2026, 11, 20), date(2026, 11, 20)), 0)
        self.assertEqual(funcoes.calcular_dias_atraso(date(2026, 11, 20), date(2026, 11, 18)), 0)

    def test_filtrar_livros_por_categoria_preserva_colecao_original(self):
        livros, _ = criar_emprestimos()
        original = list(livros)
        resultado = funcoes.filtrar_livros_por_categoria(livros, "Computacao")
        self.assertEqual([livro.identificador for livro in resultado], ["L001", "L004"])
        self.assertEqual(list(livros), original)

    def test_filtrar_emprestimos_atrasados(self):
        _, emprestimos = criar_emprestimos()
        atrasados = funcoes.filtrar_emprestimos_atrasados(emprestimos, DATA_REFERENCIA)
        self.assertEqual(
            [emprestimo.identificador for emprestimo in atrasados],
            ["EMP001", "EMP002", "EMP003"],
        )

    def test_emprestimo_devolvido_nao_entra_como_atrasado(self):
        _, emprestimos = criar_emprestimos()
        emprestimos[1].registrar_devolucao(date(2026, 11, 24))
        atrasados = funcoes.filtrar_emprestimos_atrasados(emprestimos, DATA_REFERENCIA)
        self.assertNotIn(emprestimos[1], atrasados)

    def test_calcular_multas_e_somar_multas(self):
        _, emprestimos = criar_emprestimos()
        atrasados = funcoes.filtrar_emprestimos_atrasados(emprestimos, DATA_REFERENCIA)
        multas = funcoes.calcular_multas(atrasados, DATA_REFERENCIA)
        self.assertEqual(multas, (4.0, 10.0, 6.0))
        self.assertEqual(funcoes.somar_multas(multas), 20.0)
        self.assertEqual(funcoes.somar_multas(()), 0.0)

    def test_contar_livros_por_categoria(self):
        livros, _ = criar_emprestimos()
        self.assertEqual(
            funcoes.contar_livros_por_categoria(livros),
            {"Computacao": 2, "Arquivologia": 1, "Matematica": 1},
        )

    def test_contar_emprestimos_por_usuario(self):
        _, emprestimos = criar_emprestimos()
        self.assertEqual(
            funcoes.contar_emprestimos_por_usuario(emprestimos), {"Ana": 2, "Bruno": 2}
        )

    def test_contar_emprestimos_ativos_e_atrasados(self):
        _, emprestimos = criar_emprestimos()
        emprestimos[3].registrar_devolucao(date(2026, 11, 20))
        self.assertEqual(funcoes.contar_emprestimos_ativos(emprestimos), 3)
        self.assertEqual(funcoes.contar_emprestimos_atrasados(emprestimos, DATA_REFERENCIA), 3)

    def test_funcoes_nao_modificam_emprestimos_recebidos(self):
        _, emprestimos = criar_emprestimos()
        antes = [
            (emprestimo.identificador, emprestimo.data_efetiva_devolucao)
            for emprestimo in emprestimos
        ]
        funcoes.calcular_total_multas(emprestimos, DATA_REFERENCIA)
        funcoes.contar_emprestimos_ativos(emprestimos)
        depois = [
            (emprestimo.identificador, emprestimo.data_efetiva_devolucao)
            for emprestimo in emprestimos
        ]
        self.assertEqual(antes, depois)


if __name__ == "__main__":
    unittest.main()
