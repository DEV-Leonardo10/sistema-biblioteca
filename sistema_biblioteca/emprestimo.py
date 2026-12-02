from datetime import date

from sistema_biblioteca import funcoes
from sistema_biblioteca.livro import Livro
from sistema_biblioteca.usuario import Usuario


class Emprestimo:
    def __init__(
        self,
        identificador,
        livro,
        usuario,
        data_emprestimo,
        data_prevista_devolucao,
    ):
        if not isinstance(identificador, str) or not identificador.strip():
            raise ValueError("O identificador do emprestimo deve ser preenchido.")
        if not isinstance(livro, Livro):
            raise TypeError("O emprestimo deve estar associado a um Livro.")
        if not isinstance(usuario, Usuario):
            raise TypeError("O emprestimo deve estar associado a um Usuario.")
        if not isinstance(data_emprestimo, date) or not isinstance(
            data_prevista_devolucao, date
        ):
            raise TypeError("As datas do emprestimo devem ser do tipo date.")
        if data_prevista_devolucao < data_emprestimo:
            raise ValueError(
                "A data prevista de devolucao nao pode ser anterior a data do emprestimo."
            )
        self._identificador = identificador
        self._livro = livro
        self._usuario = usuario
        self._data_emprestimo = data_emprestimo
        self._data_prevista_devolucao = data_prevista_devolucao
        self._data_efetiva_devolucao = None

    @property
    def identificador(self):
        return self._identificador

    @property
    def livro(self):
        return self._livro

    @property
    def usuario(self):
        return self._usuario

    @property
    def data_emprestimo(self):
        return self._data_emprestimo

    @property
    def data_prevista_devolucao(self):
        return self._data_prevista_devolucao

    @property
    def data_efetiva_devolucao(self):
        return self._data_efetiva_devolucao

    def verificar_atraso(self, data_referencia):
        return (
            self._data_efetiva_devolucao is None
            and data_referencia > self._data_prevista_devolucao
        )

    def calcular_multa(self, data_referencia):
        if not self.verificar_atraso(data_referencia):
            return 0.0
        dias_atraso = funcoes.calcular_dias_atraso(
            self._data_prevista_devolucao, data_referencia
        )
        return funcoes.calcular_multa(dias_atraso, funcoes.VALOR_MULTA_DIARIA)

    def registrar_devolucao(self, data):
        if self._data_efetiva_devolucao is not None:
            raise ValueError("Este emprestimo ja foi devolvido.")
        if not isinstance(data, date):
            raise TypeError("A data de devolucao deve ser do tipo date.")
        if data < self._data_emprestimo:
            raise ValueError(
                "A data de devolucao nao pode ser anterior a data do emprestimo."
            )
        self._data_efetiva_devolucao = data

    def __repr__(self):
        return f"Emprestimo({self._identificador!r}, {self._livro.titulo!r})"
